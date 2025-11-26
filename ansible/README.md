# Ansible Deployment for Examin DevOps

## Prerequisites

Install Ansible on Windows using pip:
```powershell
pip install ansible
```

Or use WSL (recommended for Windows):
```bash
sudo apt update
sudo apt install ansible
```

## Quick Start - Local Deployment

Deploy the application locally on your machine:

```powershell
cd ansible
ansible-playbook local_playbook.yml
```

Stop the application:
```powershell
ansible-playbook stop_playbook.yml
```

## Remote Server Deployment

1. **Update inventory.ini** with your server details:
   - Replace `192.168.1.100` with your server IP
   - Update `ansible_user` if different
   - Set correct SSH key path

2. **Run the playbook**:
```bash
ansible-playbook -i inventory.ini playbook.yml
```

3. **Check deployment**:
```bash
ansible webservers -i inventory.ini -m shell -a "docker ps"
```

## Playbooks

- **`local_playbook.yml`** - Deploy locally (Windows/WSL)
- **`playbook.yml`** - Deploy to remote server
- **`stop_playbook.yml`** - Stop and remove container

## Commands

**Test connection to servers:**
```bash
ansible webservers -i inventory.ini -m ping
```

**View application logs:**
```bash
ansible webservers -i inventory.ini -m shell -a "docker logs examin-devops-container"
```

**Restart application:**
```bash
ansible-playbook -i inventory.ini playbook.yml --tags restart
```

**Deploy with verbose output:**
```bash
ansible-playbook -i inventory.ini playbook.yml -v
```
