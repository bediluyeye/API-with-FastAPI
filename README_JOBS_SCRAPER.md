# 🕷️ Jobs Scraper - Web Scraping pour Fake Jobs

Un projet complet de web scraping pour récupérer les annonces d'emploi du site [https://realpython.github.io/fake-jobs/](https://realpython.github.io/fake-jobs/)

## 📋 Fonctionnalités

✅ **Scraping automatique** des annonces d'emploi  
✅ **Cache local** des données pour éviter les requêtes répétées  
✅ **API RESTful** avec FastAPI pour accéder aux données  
✅ **Recherche** par mot-clé  
✅ **Filtrage** par entreprise  
✅ **Statistiques** sur les annonces  
✅ **Logging** détaillé  
✅ **Gestion des erreurs** robuste  

## 🚀 Installation

### 1. Activer l'environnement virtuel

```bash
# Windows
env\Scripts\Activate.ps1

# Linux/Mac
source env/bin/activate
```

### 2. Installer les dépendances

```bash
pip install beautifulsoup4 lxml requests
```

## 📦 Structure du projet

```
jobs_scraper/
├── __init__.py           # Package init
├── models.py             # Modèles Pydantic (JobPost, ScraperResponse)
├── scraper.py            # Logique de scraping principal
└── main.py               # API FastAPI

Bank_Churn_Classification_Dataset.csv
main.py                  # API Bank Churn (existante)
README.md                # Cette documentation
jobs_cache.json          # Cache des jobs (généré après scraping)
```

## 🔧 Utilisation

### Option 1 : Lancer l'API Jobs Scraper

```bash
cd jobs_scraper
python -m uvicorn main:app --reload --port 8001
```

L'API sera disponible à : `http://localhost:8001`

### Option 2 : Utiliser le scraper directement

```python
from jobs_scraper.scraper import JobScraper

scraper = JobScraper()
result = scraper.scrape()

print(f"✓ {result['total_jobs']} annonces trouvées")
for job in result['jobs']:
    print(f"- {job['title']} at {job['company']}")
```

## 📚 Endpoints API

### Informations générales
- `GET /` - Page d'accueil avec liste des endpoints

### Récupérer les annonces
- `GET /jobs` - Obtenir toutes les annonces (depuis le cache)
- `POST /scrape` - Lancer le scraping du site
- `GET /jobs/{job_id}` - Obtenir une annonce spécifique
- `GET /jobs/search?q=keyword` - Rechercher par mot-clé
- `GET /jobs/company/{company_name}` - Filtrer par entreprise

### Statistiques
- `GET /stats` - Statistiques globales

### Gestion du cache
- `GET /clear-cache` - Effacer le cache local

## 💡 Exemples d'utilisation

### 1. Scraper le site

```bash
curl -X POST http://localhost:8001/scrape
```

Réponse :
```json
{
  "success": true,
  "total_jobs": 35,
  "jobs": [...],
  "message": "✓ 35 annonces d'emploi scrapées avec succès"
}
```

### 2. Récupérer les annonces en cache

```bash
curl http://localhost:8001/jobs
```

### 3. Rechercher des annonces

```bash
curl "http://localhost:8001/jobs/search?q=python"
```

### 4. Chercher par entreprise

```bash
curl "http://localhost:8001/jobs/company/Acme"
```

### 5. Obtenir les statistiques

```bash
curl http://localhost:8001/stats
```

### 6. Obtenir une annonce spécifique

```bash
curl http://localhost:8001/jobs/1
```

## 🔍 Détails du Scraper

### Éléments scrapés

- **ID** : Numéro séquentiel de l'annonce
- **Title** (Titre) : Nom du poste
- **Company** (Entreprise) : Nom de l'entreprise
- **Location** (Lieu) : Localisation du poste
- **Job Type** (Type) : CDI, CDD, Stage, Freelance, etc.
- **Experience Level** (Niveau) : Junior, Mid-Level, Senior, etc.
- **Posted Date** (Date) : Date de publication
- **URL** : Lien vers le site

### Parser HTML

Le scraper utilise BeautifulSoup pour parser les éléments HTML :

```python
job_cards = soup.find_all('div', class_='card-content')
```

Extraction des informations :
```python
title = card.find('h2', class_='title').get_text(strip=True)
company = card.find('h3', class_='company').get_text(strip=True)
location = card.find('p', class_='location').get_text(strip=True)
```

## 📊 Format du cache

Les annonces sont sauvegardées dans `jobs_cache.json` :

```json
{
  "jobs": [
    {
      "id": "1",
      "title": "Senior Python Developer",
      "company": "Acme Corp",
      "location": "New York, NY",
      "job_type": "Full Time",
      "experience_level": "Senior",
      "posted_date": "Posted 2 days ago",
      "url": "https://realpython.github.io/fake-jobs/"
    },
    ...
  ],
  "last_updated": "2024-04-14T15:30:45.123456",
  "total": 35
}
```

## ⚙️ Configuration

### Headers HTTP personnalisés

Le scraper utilise un User-Agent pour éviter les blocages :

```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
```

### Timeout

- Timeout pour les requêtes : **10 secondes**

## 🛠️ Dépannage

### Les imports ne fonctionnent pas

```bash
# Assurez-vous que le dossier jobs_scraper existe et contient __init__.py
ls jobs_scraper/__init__.py
```

### Le scraping échoue

```bash
# Vérifiez la connexion Internet
# Vérifiez que le site n'est pas bloqué
# Vérifiez les logs pour les détails
```

### AttributeError lors du parsing

Le site peut avoir changé sa structure. Inspectez la page avec :
```bash
# Ouvrez https://realpython.github.io/fake-jobs/ dans votre navigateur
# Inspectez les éléments (F12) pour voir la structure HTML actuelle
```

## 📝 Notes

- ✅ Le cache persiste entre les redémarrages de l'API
- ✅ Les requêtes sont sécurisées avec un User-Agent valide
- ✅ Gestion complète des erreurs et logging
- ✅ Réponses en format JSON standard
- ✅ Validations des données avec Pydantic

## 🔐 Considérations légales

- Vérifiez toujours le `robots.txt` du site
- Respectez les conditions d'utilisation
- N'effectuez pas de scraping excessif
- Ce site est un site de démonstration, le scraping est autorisé

## 🚀 Prochaines améliorations possibles

- [ ] Scraping périodique automatique
- [ ] Base de données (SQLite/PostgreSQL)
- [ ] Notifications pour nouvelles annonces
- [ ] Scraping de plusieurs sites
- [ ] Export en CSV/Excel
- [ ] Système de favori
- [ ] Alertes par email

## 📝 Licence

Ce projet est fourni à titre d'exemple éducatif.

---

**Créé le:** 14 avril 2026  
**Version:** 1.0.0
