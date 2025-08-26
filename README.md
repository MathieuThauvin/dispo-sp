# SaaS Pompiers

Application de démonstration pour la gestion des disponibilités et du planning des pompiers volontaires.

## Hypothèses
- Implementation minimale basée sur les spécifications. Certaines fonctionnalités avancées (rappels, exports PDF/XLSX) sont stubs.
- L'algorithme de planification est simplifié: chaque disponibilité devient une affectation.

## Installation

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python backend/manage.py migrate
python backend/manage.py seed_demo
python backend/manage.py runserver
```

## Docker

```bash
docker compose up --build
```

## Tests

```bash
pytest
```
