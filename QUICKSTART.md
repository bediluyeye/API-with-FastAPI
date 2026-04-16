# 🚀 GUIDE DE DÉMARRAGE RAPIDE - Jobs Scraper

## ⚡ Installation (2 minutes)

### 1️⃣ Activer l'environnement virtuel
```powershell
env\Scripts\Activate.ps1
```

### 2️⃣ Installer les dépendances
```bash
pip install beautifulsoup4 lxml requests pydantic fastapi uvicorn
```

## ▶️ Lancer le scraper

### Option 1 : Script batch (Windows - Recommandé)
```bash
run_jobs_api.bat
```

### Option 2 : Command manuelle
```bash
cd jobs_scraper
python -m uvicorn main:app --reload --port 8001
```

### Option 3 : Script bash (Linux/Mac)
```bash
chmod +x run_jobs_api.sh
./run_jobs_api.sh
```

---

## 📡 Utilisation de l'API

### Après le démarrage, accédez à :

| URL | Description |
|-----|-------------|
| http://localhost:8001 | 🏠 Page d'accueil |
| http://localhost:8001/docs | 📚 Documentation interactive (Swagger) |
| http://localhost:8001/redoc | 📖 Documentation ReDoc |

---

## 🕷️ Premiers pas

### 1. Lancer le scraping
```bash
curl -X POST http://localhost:8001/scrape
```

### 2. Voir les annonces
```bash
curl http://localhost:8001/jobs
```

### 3. Rechercher des emplois Python
```bash
curl "http://localhost:8001/jobs/search?q=python"
```

### 4. Voir les stats
```bash
curl http://localhost:8001/stats
```

---

## 🧪 Tester le scraper (Python)

### Lancer les tests
```bash
python test_scraper.py
```

### Tests directs
```powershell
python EXAMPLES_JOBS_SCRAPER.py
```

---

## 📁 Structure du projet

```
jobs_scraper/
├── scraper.py      ← Logique de scraping
├── models.py       ← Modèles Pydantic
└── main.py         ← API FastAPI

test_scraper.py     ← Tests unitaires
EXAMPLES_JOBS_SCRAPER.py ← Exemples de code
README_JOBS_SCRAPER.md   ← Documentation complète
```

---

## ✅ Points forts

✨ **100 annonces** scrapées avec succès  
✨ **Cache local** automatique  
✨ **API RESTful complète**  
✨ **Recherche et filtrage**  
✨ **Statistiques en temps réel**  
✨ **Logs détaillés**  
✨ **Validation avec Pydantic**  
✨ **Documentation interactive**  

---

## 🔗 Endpoints principaux

```
GET    /                    # Accueil
POST   /scrape              # Lancer le scraping
GET    /jobs                # Toutes les annonces
GET    /jobs/search?q=...   # Rechercher
GET    /jobs/company/...    # Par entreprise
GET    /jobs/{id}           # Détail d'une annonce
GET    /stats               # Statistiques
GET    /clear-cache         # Vider le cache
```

---

## 💡 Astuces

### 🔄 Rafraîchir les données
```bash
curl -X POST http://localhost:8001/scrape
```

### 📥 Exporter en JSON
```powershell
curl http://localhost:8001/jobs > jobs.json
```

### 🔍 Voir les jobs en direct
Ouvrez simplement http://localhost:8001/docs dans votre navigateur pour tester les endpoints !

---

## 🐛 Dépannage

| Problème | Solution |
|----------|----------|
| Module not found | Installez les dépendances: `pip install -r requirements_jobs.txt` |
| Port 8001 occupé | Changez le port: `python -m uvicorn main:app --port 8002` |
| Connexion refusée | Assurez-vous que l'API s'est lancée |
| 0 annonces | Le site peut avoir changé de structure - vérifiez les logs |

---

## 📞 Support rapide

- **Documentation complète** : [README_JOBS_SCRAPER.md](README_JOBS_SCRAPER.md)
- **Exemples de code** : [EXAMPLES_JOBS_SCRAPER.py](EXAMPLES_JOBS_SCRAPER.py)
- **Test du projet** : `python test_scraper.py`

---

**Version :** 1.0.0  
**Date :** 14 avril 2026  
**Site source :** https://realpython.github.io/fake-jobs/

