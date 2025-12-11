# Python Flask API

API RESTful construída com Python Flask.

## Instalação

```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Desenvolvimento

```bash
python run.py
```

## Produção

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:3001 run:app
```

## Endpoints

- `GET /` - Mensagem de boas-vindas
- `GET /health` - Health check da API
