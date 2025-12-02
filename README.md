# Loja de Beleza Distribuída 💄✨

Mini-projeto académico que simula uma loja online de produtos de beleza, com arquitetura distribuída, APIs em Flask, gateway Nginx, observabilidade com Prometheus/Grafana e testes com Bruno.

---

## 🎯 Objetivo
- Simular pedidos de produtos de beleza (orders)
- Processar pagamentos (payments)
- Enviar notificações (notifications)
- Integrar observabilidade (Prometheus + Grafana)
- Testar APIs com Bruno

---

## 🧩 Arquitetura
- **Orders**: registo de pedidos
- **Payments**: processamento de pagamentos
- **Notifications**: envio de notificações simuladas
- **Gateway (Nginx)**: expõe os serviços via `/api/...`
- **Prometheus**: recolhe métricas
- **Grafana**: visualiza métricas em dashboards

---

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
├── observability/ 
│ ├── prometheus.yml 
│ └── grafana/ 
└── bruno/ 
└── (requests .bru)

---

## 🚀 Como levantar o projeto
```bash
docker-compose up --build
