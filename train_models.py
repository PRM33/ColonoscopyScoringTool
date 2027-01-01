"""Three-model prototype: human-only, mouse-only, mixed human+mouse.
Common binary task: 0=normal/mild, 1=moderate-severe (human Mayo 2-3; mouse weak label).
90/10 stratified split (seed 42). Simple color/texture features + logistic regression (numpy).
No deep learning, no sklearn. Honest baseline only."""
import csv, json, os, random
import numpy as np
from PIL import Image
BASE=os.path.dirname(os.path.abspath(__file__))
def features(path):
    im=Image.open(path).convert("RGB")
    w,h=im.size; im=im.crop((int(w*0.15),int(h*0.15),int(w*0.85),int(h*0.85))).resize((64,64))
    a=np.asarray(im,dtype=np.float32)/255.0
    # mask near-black corners/borders
    mask=a.mean(axis=2)>0.08
    if mask.sum()<100: mask=np.ones((64,64),bool)
    px=a[mask]
    feats=[]
    feats+=list(px.mean(0)); feats+=list(px.std(0))
    feats+=[float((px[:,0]-px[:,1]).mean()),float((px[:,0]-px[:,2]).mean()),
            float((px.max(1)-px.min(1)).mean())]  # redness, saturation proxy
    for c in range(3):
        hist,_=np.histogram(px[:,c],bins=8,range=(0,1)); feats+=list(hist/len(px))
    gray=a.mean(2); gx=np.abs(np.diff(gray,axis=1)); gy=np.abs(np.diff(gray,axis=0))
    feats+=[float(gx.mean()),float(gy.mean()),float(gx.std()),float((gray[mask]<0.25).mean()),
            float((gray[mask]>0.8).mean())]
    # quadrant means (spatial)
    for i in range(2):
        for j in range(2):
            q=a[i*32:(i+1)*32,j*32:(j+1)*32].reshape(-1,3); feats+=list(q.mean(0))
    return np.array(feats,dtype=np.float64)
def load_manifest():
    rows=list(csv.DictReader(open(os.path.join(BASE,"manifest.csv"))))
    for r in rows:
        r["y"]=int(r["label_binary"]); r["x"]=features(os.path.join(BASE,r["file"]))
    return rows
def split90(rows,seed=42):
    rng=random.Random(seed); train=[];test=[]
    for y in sorted(set(r["y"] for r in rows)):
        idx=[r for r in rows if r["y"]==y]; rng.shuffle(idx)
        ntest=max(1,round(len(idx)*0.10)) if len(idx)>1 else 0
        test+=idx[:ntest]; train+=idx[ntest:]
    return train,test
def train_logreg(train,epochs=800,lr=0.5,l2=1.0,class_weight=True,sample_weight=None):
    X=np.stack([r["x"] for r in train]); y=np.array([r["y"] for r in train],dtype=float)
    mu,sd=X.mean(0),X.std(0)+1e-6; Xn=(X-mu)/sd
    w=np.zeros(X.shape[1]); b=0.0
    sw=np.ones(len(y))
    if class_weight:
        for c in (0,1): sw[y==c]=len(y)/(2*max(1,(y==c).sum()))
    if sample_weight is not None: sw=sw*np.array(sample_weight)
    sw=sw/sw.mean()
    for ep in range(epochs):
        z=Xn@w+b; p=1/(1+np.exp(-z)); err=(p-y)*sw
        gw=Xn.T@err/len(y)+l2*w/len(y); gb=err.mean()
        w-=lr*gw; b-=lr*gb
    return dict(w=w,b=b,mu=mu,sd=sd)
def predict(model,rows):
    if not rows: return np.array([])
    X=np.stack([r["x"] for r in rows]); Xn=(X-model["mu"])/model["sd"]
    return 1/(1+np.exp(-(Xn@model["w"]+model["b"])))
def metrics(rows,p):
    if len(rows)==0: return dict(n=0)
    y=np.array([r["y"] for r in rows]); pred=(p>=0.5).astype(int)
    acc=float((pred==y).mean())
    # AUC rank
    order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
    # average ties roughly ignored
    npos=y.sum(); nneg=len(y)-npos
    auc=float((ranks[y==1].sum()-npos*(npos+1)/2)/(npos*nneg)) if npos and nneg else None
    return dict(n=int(len(y)),pos=int(npos),accuracy=round(acc,4),auc=round(auc,4) if auc is not None else None,
                majority_baseline=round(float(max(npos,nneg)/len(y)),4),
                confusion=dict(tp=int(((pred==1)&(y==1)).sum()),fp=int(((pred==1)&(y==0)).sum()),
                               tn=int(((pred==0)&(y==0)).sum()),fn=int(((pred==0)&(y==1)).sum())))
def main():
    rows=load_manifest()
    human=[r for r in rows if r["species"]=="human"]; mouse=[r for r in rows if r["species"]=="mouse"]
    results={}
    # shared mouse test set from mouse 90/10 split, so all models judged on same mouse test
    m_train,m_test=split90(mouse); h_train,h_test=split90(human)
    # 1 human only
    m1=train_logreg(h_train)
    results["human_only"]=dict(train_n=len(h_train),
        human_test=metrics(h_test,predict(m1,h_test)),
        mouse_test=metrics(m_test,predict(m1,m_test)),
        mouse_all=metrics(mouse,predict(m1,mouse)))
    # 2 mouse only
    m2=train_logreg(m_train)
    results["mouse_only"]=dict(train_n=len(m_train),
        mouse_test=metrics(m_test,predict(m2,m_test)),
        human_test=metrics(h_test,predict(m2,h_test)))
    # leave-one-out mouse (supplementary, tiny n)
    loo_p=[]
    for i,r in enumerate(mouse):
        mm=train_logreg([x for j,x in enumerate(mouse) if j!=i],epochs=400)
        loo_p.append(float(predict(mm,[r])[0]))
    results["mouse_only"]["mouse_leave_one_out"]=metrics(mouse,np.array(loo_p))
    # 3 mixed: human train + mouse train, mouse upweighted x20 so 24 mouse not drowned
    mixed=h_train+m_train; sw=[1.0]*len(h_train)+[20.0]*len(m_train)
    m3=train_logreg(mixed,sample_weight=sw)
    results["mixed_human_mouse"]=dict(train_n=len(mixed),mouse_weight=20,
        human_test=metrics(h_test,predict(m3,h_test)),
        mouse_test=metrics(m_test,predict(m3,m_test)),
        mouse_all=metrics(mouse,predict(m3,mouse)))
    # mixed leave-one-mouse-out (fair mouse estimate, human train fixed)
    loo=[]
    for i,r in enumerate(mouse):
        tr=h_train+[x for j,x in enumerate(mouse) if j!=i]
        mm=train_logreg(tr,epochs=400,sample_weight=[1.0]*len(h_train)+[20.0]*(len(mouse)-1))
        loo.append(float(predict(mm,[r])[0]))
    results["mixed_human_mouse"]["mouse_leave_one_out"]=metrics(mouse,np.array(loo))
    # human 4-class Mayo secondary (one-vs-rest logreg)
    mayo=[r for r in human if r["score_label"].startswith("Mayo")]
    for r in mayo: r["mayo"]=int(r["score_label"].split()[1])
    rng=random.Random(42); tr=[];te=[]
    for c in range(4):
        idx=[r for r in mayo if r["mayo"]==c]; rng.shuffle(idx)
        nt=max(1,round(len(idx)*0.10)); te+=idx[:nt]; tr+=idx[nt:]
    probs=[]
    for c in range(4):
        trc=[dict(r,y=int(r["mayo"]==c)) for r in tr]
        # train_logreg reads r["y"]; dict copy keeps x
        mm=train_logreg(trc,epochs=500); probs.append(predict(mm,te))
    pred=np.argmax(np.stack(probs,1),axis=1); y=np.array([r["mayo"] for r in te])
    results["human_mayo_4class_secondary"]=dict(train_n=len(tr),test_n=len(te),
        accuracy=round(float((pred==y).mean()),4),
        majority_baseline=round(float(max([(y==c).sum() for c in range(4)])/len(y)),4))
    results["counts"]=dict(human=len(human),mouse=len(mouse),
        human_pos=int(sum(r["y"] for r in human)),mouse_pos=int(sum(r["y"] for r in mouse)),
        mouse_test_files=[r["file"] for r in m_test])
    json.dump(results,open(os.path.join(BASE,"results.json"),"w"),indent=2)
    print(json.dumps(results,indent=2))
if __name__=="__main__": main()
