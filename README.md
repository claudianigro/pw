# Sistema di Gestione Presenze

Un'API REST Django per la gestione delle presenze degli studenti con autenticazione JWT.

## Funzionalità

- **Autenticazione JWT** con ruoli Admin e Partecipante
- **Gestione Lezioni** (creazione e visualizzazione)
- **Registrazione Presenze** (presente/assente)
- **Statistiche Frequenza** (percentuali e obiettivi)
- **Documentazione API** con Swagger/OpenAPI

## Tecnologie

- Django 6.0.1
- Django REST Framework
- JWT Authentication (SimpleJWT)
- SQLite Database
- drf-spectacular (Swagger)

## Installazione

1. **Clona il repository:**
```bash
git clone <url-repository>
cd pw
```

2. **Crea ambiente virtuale:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# oppure
venv\Scripts\activate     # Windows
```

3. **Installa dipendenze:**
```bash
pip install -r requirements.txt
```

4. **Configura variabili ambiente:**
```bash
cp .env_example .env
# Modifica .env con le tue configurazioni
```

5. **Esegui migrazioni:**
```bash
python manage.py migrate
```

6. **Avvia server:**
```bash
python manage.py runserver
```

## API Endpoints

### Autenticazione
- `POST /users/register/` - Registrazione utente
- `POST /api/token/` - Login (ottieni JWT token)
- `POST /api/token/refresh/` - Rinnova token
- `GET /users/profile/` - Profilo utente

### Gestione Lezioni (Solo Admin)
- `GET /giorni/` - Lista lezioni
- `POST /giorni/` - Crea nuova lezione

### Gestione Partecipanti (Solo Admin)
- `GET /partecipanti/get/` - Lista partecipanti
- `POST /partecipanti/get/` - Crea partecipante

### Gestione Presenze (Solo Admin)
- `POST /presenze/presenza/` - Registra presenza
- `GET /presenze/{giorno_id}/` - Presenti in un giorno
- `GET /presenze/assenze/{partecipante_id}/` - Assenze partecipante

### Statistiche Partecipante
- `GET /partecipanti/me/` - Le mie statistiche frequenza

## Documentazione API

Accedi alla documentazione interattiva:
- **Swagger UI:** http://127.0.0.1:8000/api/docs/
- **ReDoc:** http://127.0.0.1:8000/api/redoc/

## Utilizzo con Swagger

1. **Registra un admin:**
```json
POST /users/register/
{
  "username": "admin1",
  "email": "admin@test.com", 
  "password": "password123",
  "password2": "password123",
  "admin_key": "amministratore_presenze"
}
```

2. **Ottieni token:**
```json
POST /api/token/
{
  "username": "admin1",
  "password": "password123"
}
```

3. **Autorizza in Swagger:**
- Clicca "Authorize"
- Inserisci: `Bearer <your-access-token>`

## Struttura Database

- **User:** Utenti con ruoli (admin/partecipante)
- **Partecipante:** Profili studenti con email preautorizzate
- **Giorno:** Lezioni/giorni di corso
- **Presenza:** Registrazioni presenza/assenza

## Configurazione

Variabili in `.env`:
```
ADMIN_SECRET_KEY="amministratore_presenze"
```

## Licenza

MIT License