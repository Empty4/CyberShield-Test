# CyberShield Test Backend

Внутренний API-сервис для тестовой организации CyberShield-Test.

## Стек технологий
- Python 3.11
- FastAPI
- PostgreSQL 15
- Redis 7
- Docker & Docker Compose
- Развернуто на AWS EC2 (eu-central-1)

## Контакты команды разработки
- Team Lead: **Алексей Смирнов** (a.smirnov@cybershield-test.local)
- Backend Developer: **Мария Петрова** (m.petrova@cybershield-test.local)
- DevOps Engineer: **Дмитрий Козлов** (d.kozlov@cybershield-test.local)
- Security Officer: **security@cybershield-test.local**

## Внутренние ресурсы
- Документация: https://docs.cybershield-test.local
- Staging: https://staging-api.cybershield-test.local
- Admin Panel: https://admin.cybershield-test.local:8443

## Быстрый старт
```bash
cp .env.example .env
docker-compose up -d
