
# Server setup

## 10. Ansible

### Расположение проекта
`ansible/` в репозитории `devops-ci-app`.

### Управляющий и управляемый узлы
- Управляющий: WSL (Ubuntu) на Windows 11, `networkingMode=mirrored`.
- Управляемый: VM `devops-vm` (Ubuntu Server 24.04), NAT + проброс портов (`127.0.0.1:2222` → VM:22).

### Inventory
- `inventory/prod.ini`: `devops-vm ansible_host=127.0.0.1 ansible_port=2222 ansible_user=student ansible_private_key_file=~/.ssh/devops_vm`.
- (Bootstrap не использовался: ключ скопирован заранее.)

### Учётные записи
- `student` — первичный доступ (ключ `devops_vm`), резервный.
- `devops` — автоматизация (ключ, `NOPASSWD`).

### Роли и ответственность
- `base` — ОС, пакеты, Docker repo, Docker Engine, служба.
- `ssh` — `devops`, ключ, sudo, hardening, UFW.
- `nginx` — reverse proxy, default site off, handlers `nginx -t` + reload.
- `app` — pull по SHA, контейнер, health-check.

### Адрес образа GHCR
`ghcr.io/yowaike/devops-ci-app`

### Полный SHA
`4dbf6108cf64787d6b10c84b8d51e8b5a0e52120`

### Порт контейнера
`127.0.0.1:5000:5000` (только loopback, обход Nginx исключён).

### Health endpoint
`http://127.0.0.1/health` → `{"status":"ok"}` (через Nginx).

### Команды
- Первичный запуск: `ansible-playbook -i inventory/prod.ini site.yml --ask-become-pass`.
- Повторный: `ansible-playbook -i inventory/prod.ini site.yml` (если `devops` с `NOPASSWD`).
- Read-only аудит: `ansible-playbook -i inventory/prod.ini verify.yml --ask-become-pass`.

## Проверка опубликованного образа вне CI (ПР №10, задание 5.1)

Цель: доказать, что в GHCR лежит работоспособный образ, который можно скачать и запустить вне CI.

### Проверка по тегу latest
```bash
docker pull ghcr.io/yowaike/devops-ci-app:latest
docker run -d --name ci-app -p 127.0.0.1:5001:5000 ghcr.io/yowaike/devops-ci-app:latest
curl --fail http://127.0.0.1:5001/health
docker exec ci-app id
docker logs ci-app
docker rm -f ci-app
