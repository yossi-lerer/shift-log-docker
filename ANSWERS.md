# תשובות – מבחן Docker: אריזת אפליקציה עם Redis, שבוע 9

**קישור ל־Repository ב־GitHub:** [______________](https://github.com/yossi-lerer/shift-log-docker)

**שם:** yossi lerer

**איך ממלאים:**
- בכל שלב כותבים את **כל** הפקודות שהרצתם, לפי הסדר שבו הרצתם אותן.
- את `Dockerfile`, את `.dockerignore` ואת `compose.yaml` כותבים בתוך `shift-log/`, לא כאן.

---

## שלב 1 – תיקון ה־`Dockerfile`

**הפקודות שהרצתי:**
```powershell
docker build .  --no-cache -t shift-log:1.0
docker run --rm shift-log:1.0   
```

---

## שלב 2 – `.dockerignore`

**הפקודות שהרצתי** (בנייה מחדש, ואז בדיקה של מה שנכנס ל־Image):
```powershell
docker build .  --no-cache -t shift-log:1.0
docker run --rm -it  shift-log:1.0 sh    
```

**הפלט של פקודת הבדיקה:**
```
# ls
app  requirements.txt
# cd app
# ls
__init__.py  main.py
# 
```

---

## שלב 3 – הרצה ידנית עם רשת

**הפקודות שהרצתי** (רשת, Redis, השרת ושלוש הבדיקות):
```powershell
docker run --network=shift-net --volume redis-data:/data --name shift-redis redis:7.4
docker run --name shift-log --network=shift-net -p8080:8000 --env STATION_NAME=north --env REDIS_HOST=shift-redis --env REDIS_PORT=6379 shift-log:1.0
$ curl.exe http://localhost:8080/health
{"status":"ok","station":"north","redis":"ok"}(.venv) 
$ curl.exe http://localhost:8081/health
curl: (7) Failed to connect to localhost port 8081 after 2227 ms: Could not connect to server
$ curl.exe -X POST "http://localhost:8080/entries?text=radio-check"
{"time":"2026-12-31T10:00:23+00:00","station":"north","text":"radio-check"}(.venv) 
$ curl.exe http://localhost:8080/entries
[{"time":"2026-12-31T10:00:23+00:00","station":"north","text":"radio-check"}](.venv) 
```
כי הגישה היא לcontainer אחר
**ההסבר – למה `REDIS_HOST` הוא לא `localhost`:**


---

## שלב 4 – החלפת Container

**הפקודות שהרצתי:**
```powershell
docker rm shift-log  
docker run --name shift-log --network=shift-net -p8080:8000 --env STATION_NAME=north --env REDIS_HOST=shift-redis --env REDIS_PORT=6379 shift-log:1.0
$ curl.exe http://localhost:8080/entries

```
**הפלט של `GET /entries` אחרי ההרצה מחדש:**
```
[{"time":"2026-12-31T10:00:23+00:00","station":"north","text":"radio-check"}](.venv) 
```

**ההסבר – למה הרשומה לא נמחקה:**
זה לא נמחק כי הנתונים נשמרים בשרת של radis


---

## שלב 5 – `compose.yaml`

**הפקודות שהרצתי** (העלאה, ואחריה כל פקודות הבדיקה):
```powershell
docker compose up -d --build
docker compose ps
curl.exe http://localhost:8080/health
curl.exe http://localhost:8081/health
curl.exe -X POST "http://localhost:8081/entries?text=fuel-check"
curl.exe http://localhost:8081/entries
curl.exe http://localhost:8080/entries

```

---

## שלב 6 – פקודות Compose

```powershell
# 1 docker compose up -d --build

# 2 docker compose ps 

# 3 docker compose logs south  

# 4 "{\"time\": \"2026-12-31T10:26:57+00:00\", \"station\": \"south\", \"text\": \"fuel-check\"}"

# 5 docker compose up -d --build 

# 6

# 7 docker compose rm

# 8 docker compose down

```

**הפלט של `GET /entries` ב־8081, אחרי משימה 7 והעלאה מחדש:**
```

```
