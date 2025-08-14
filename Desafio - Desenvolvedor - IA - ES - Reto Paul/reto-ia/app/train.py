import os, random
from datetime import datetime, timedelta
from sklearn.ensemble import IsolationForest
import joblib
from .agents import IngestionAgent

random.seed(42)

def gen_log(ts, ip, user, method, path, status, ua):
    return {"timestamp":ts.strftime("%Y-%m-%d %H:%M:%S"),"ip":ip,"user":user,"method":method,"path":path,"status":status,"user_agent":ua}

def generate_dataset(n_normal=1200, n_anom=150):
    base = datetime(2025,1,1,8,0,0); normals=[]; anoms=[]
    users=["alice","bob","carol",None,None]
    methods=["GET","POST","GET","GET","POST"]
    paths=["/","/home","/login","/products","/cart","/api/v1/items"]
    uas=["Mozilla","Chrome","Firefox","okhttp","curl","Safari"]
    for _ in range(n_normal):
        ts=base+timedelta(minutes=random.randint(0,60*24*20))
        normals.append(gen_log(
            ts, f"192.168.1.{random.randint(2,200)}", random.choice(users),
            random.choice(methods), random.choice(paths),
            random.choices([200,201,204,301,302,400,404,500],[60,5,5,5,5,10,8,2])[0],
            random.choice(uas)))
    evil_ips=["10.0.5.13","172.16.9.4"]
    for _ in range(n_anom):
        ts=base+timedelta(minutes=random.randint(0,60*24*20))
        anoms.append(gen_log(
            ts, random.choice(evil_ips), random.choice([None,"root","admin"]),
            random.choice(["GET","POST","PUT","DELETE"]),
            random.choice(["/admin","/wp-admin","/wp-login.php","/api/secret"]),
            random.choice([401,403,404,500]),
            random.choice(["sqlmap/1.6","dirbuster","python-requests/2.31","curl/7.58 -k"])))
    return normals+anoms

def main():
    data=generate_dataset()
    ing=IngestionAgent()
    X,_=ing.transform(data)
    clf=IsolationForest(n_estimators=300, contamination=0.1, random_state=42)
    clf.fit(X)
    os.makedirs("models", exist_ok=True)
    joblib.dump(clf,"models/isoforest.joblib")
    print("Modelo entrenado en models/isoforest.joblib. Muestras:", len(data))

if __name__=="__main__":
    main()
