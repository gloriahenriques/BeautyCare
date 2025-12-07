# Loja de Beleza Distribuída 💄✨

Mini-projeto académico em que no meu caso usei como se fosse uma loja de beleza, usando o Bruno e o Docker Compose.
---

## 🎯 Objetivo
- Simular pedidos de produtos de beleza (orders)
- Processar pagamentos (payments)
- Enviar notificações (notifications)
- Testar APIs com Bruno

## 📂 Estrutura de pastas
mini-projeto/
├── docker-compose.yml
├── orders/
│ ├── app.py
│ └── Dockerfile
├── payments/
│ ├── app.py
│ └── Dockerfile
├── notifications/ 
│ ├── app.py 
│ └── Dockerfile 
├── gateway/ 
│ └── nginx.conf 
└── bruno/ 
└── (requests .bru)

---

## 🚀 Como levantar o projeto
```bash
docker-compose up --build
