<div align="center">

# 👥 Instagram Follower Checker

**Script em Python que mostra quem você segue no Instagram e não te segue de volta.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Instaloader](https://img.shields.io/badge/Instaloader-E4405F?style=flat-square&logo=instagram&logoColor=white)

</div>

---

## ✨ Como funciona

1. 🌐 Abre o Instagram num Chrome controlado pelo Selenium para você fazer **login manualmente** (o script nunca pede nem guarda sua senha).
2. 🍪 Reaproveita os cookies dessa sessão no Instaloader.
3. 📋 Busca a lista de seguidores e de quem você segue.
4. ➖ Faz a diferença entre os dois conjuntos e imprime quem não te segue de volta, com o total.

## 🚀 Uso

```bash
pip install -r requirements.txt
python instagram_follower_checker.py
```

Digite seu usuário, faça login na janela que abrir e aguarde o resultado no terminal.

> ⚠️ Uso pessoal. O Instagram limita requisições; em contas grandes a coleta pode demorar ou ser interrompida temporariamente.

---

<div align="center">Feito por <a href="https://guilhermemiserski.github.io/">Guilherme Miserski</a></div>
