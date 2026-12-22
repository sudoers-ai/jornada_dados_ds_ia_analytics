# 🪟 Preparando o Windows (WSL2)

A maioria da turma está no Windows. Faça isto uma vez, com calma (uns 20 minutos).

## 1. Instale o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Isso instala o **Ubuntu** dentro do Windows.

## 2. Instale o Docker Desktop

Baixe em https://www.docker.com/products/docker-desktop e, na instalação, deixe
marcado **"Use WSL2 based engine"**. Abra o Docker Desktop e espere ficar verde.

## 3. Instale o `make` no Ubuntu

Abra o terminal do **Ubuntu** (menu Iniciar → "Ubuntu") e rode:

```bash
sudo apt update && sudo apt install make git
```

## 4. Baixe o repositório **dentro do Ubuntu**

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_ia_analytics.git
cd jornada_dados_ds_ia_analytics
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

> ⚠️ Todos os comandos da trilha são digitados no terminal do **Ubuntu (WSL)**, nunca
> no PowerShell. O JupyterLab, esse sim, você abre no navegador do Windows.

Agora volte ao [README](../README.md), no passo **Confira o terreno** (`make verificar`).
