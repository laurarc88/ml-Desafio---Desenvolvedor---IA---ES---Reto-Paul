import os, csv, random
from datetime import datetime, timedelta

random.seed(42)

def gen_log(ts, ip, user, method, path, status, ua):
    return {
        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
        "ip": ip, "user": user, "method": method, "path": path,
        "status": status, "user_agent": ua
    }

def generate_dataset(n_normal=1200, n_anom=150):
    base = datetime(2025,1,1,8,0,0)
    normals, anoms = [], []
    users = ["alice","bob","carol",None,None]
    methods = ["GET","POST","GET","GET","POST"]
    paths = ["/","/home","/login","/products","/cart","/api/v1/items"]
    uas = ["Mozilla","Chrome","Firefox","okhttp","curl","Safari"]

    # normales
    for _ in range(n_normal):
        ts = base + timedelta(minutes=random.randint(0, 60*24*20))
        normals.append(gen_log(
            ts, f"192.168.1.{random.randint(2,200)}", random.choice(users),
            random.choice(methods), random.choice(paths),
            random.choices([200,201,204,301,302,400,404,500],[60,5,5,5,5,10,8,2])[0],
            random.choice(uas)
        ))

    # anomalías "creíbles"
    evil_ips = ["10.0.5.13", "172.16.9.4"]
    evil_paths = ["/admin","/wp-admin","/wp-login.php","/api/secret"]
    evil_uas = ["sqlmap/1.6","dirbuster","python-requests/2.31","curl/7.58 -k"]
    for _ in range(n_anom):
        ts = base + timedelta(minutes=random.randint(0, 60*24*20))
        anoms.append(gen_log(
            ts, random.choice(evil_ips), random.choice([None,"root","admin"]),
            random.choice(["GET","POST","PUT","DELETE"]),
            random.choice(evil_paths),
            random.choice([401,403,404,500]),
            random.choice(evil_uas)
        ))

    data = []
    for r in normals: 
        r2 = r.copy(); r2["label"] = "normal"; data.append(r2)
    for r in anoms:  
        r2 = r.copy(); r2["label"] = "anomalous"; data.append(r2)
    random.shuffle(data)
    return data

def save_csv(rows, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fieldnames = ["timestamp","ip","user","method","path","status","user_agent","label"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k,"") for k in fieldnames})

def main():
    data = generate_dataset()
    save_csv(data, "data/logs_sinteticos.csv")
    # muestra de 50 filas para evidencias
    save_csv(data[:50], "docs/muestra_logs.csv")
    print("✓ Dataset completo: data/logs_sinteticos.csv")
    print("✓ Muestra (50 filas): docs/muestra_logs.csv")
    print("Total de filas:", len(data))

if __name__ == "__main__":
    main()
