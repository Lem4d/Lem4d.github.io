# Portfolio — Noah Froment (Lem4d)

<p align="center">
  <a href="https://lem4d.github.io"><img alt="SITE EN LIGNE" src="https://img.shields.io/website?url=https%3A%2F%2Flem4d.github.io&style=flat-square&label=SITE&up_message=EN%20LIGNE&down_message=HORS%20LIGNE&up_color=2ea043&down_color=cf222e"></a>
  <a href="https://github.com/Lem4d/Lem4d.github.io/commits/main/index.html"><img alt="DERNIER COMMIT" src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FLem4d%2FLem4d.github.io%2Fmain%2Fbadges%2Fdernier-commit.json&style=flat-square"></a>
  <img alt="VANILLA JS" src="https://img.shields.io/badge/VANILLA%20JS-323330?style=flat-square&logo=javascript&logoColor=f7df1e">
  <img alt="HÉBERGÉ · GITHUB PAGES" src="https://img.shields.io/badge/H%C3%89BERG%C3%89-GITHUB%20PAGES-181717?style=flat-square&logo=github">
  <a href="https://www.credly.com/users/noah-froment"><img alt="CREDLY · 4 CERTIFICATIONS" src="https://img.shields.io/badge/CREDLY-4%20CERTIFICATIONS-f78a1d?style=flat-square&logo=credly&logoColor=white"></a>
</p>

Portfolio personnel en un seul fichier HTML : un terminal interactif qui présente mon
parcours, mes projets et mes preuves (CTF, bug bounty).

**En ligne : [lem4d.github.io](https://lem4d.github.io)**

## Le principe

Le site se visite comme un terminal. On tape des commandes, on lit les réponses.
Pour les recruteurs qui ne connaissent pas le shell, une visite guidée fait le tour
à leur place, étape par étape.

## Ce qu'il y a dedans

- **Terminal** : `help`, `whoami`, `about`, `education`, `skills`, `projects`, `github`,
  `experience`, `certifications`, `ctf`, `veille`, `contact`, `links`, `ls`, `cat`, `man`,
  `resume`, `copy`, `banner`, `history`, `clear`
- **Visite guidée** en 9 étapes, pilotée au clic, avec barre de progression
- **Liens profonds** : `/#projects`, `/#cv`, `/#formation`, `/#ctf`
- **Stats live** : GitHub et YesWeHack mis à jour toutes les 6 h par GitHub Actions
  (`stats.json`) ; Root-Me relevé manuellement, son site bloquant les robots
- **CV imprimable** : `resume` puis `Ctrl+P` donne une page propre
- **Détails** : thème Frost (verre givré), sidebar, responsive jusqu'à 320 px,
  `prefers-reduced-motion`, focus clavier visible
- **Zéro dépendance** : pas de framework, pas de traceur, pas de build (hors Google Fonts)

## Certifications

Vérifiables sur [Credly](https://www.credly.com/users/noah-froment) :

- **CCNA — Enterprise Networking, Security, and Automation** · Cisco · mai 2026
- **Junior Cybersecurity Analyst Career Path** · Cisco · décembre 2025
- **CCNA — Switching, Routing, and Wireless Essentials** · Cisco · décembre 2025
- **English for IT 1** · Cisco · novembre 2024

Hors Credly : CCNA ITN (2024), Cybersecurity Essentials (2025) et SecNumAcadémie de l'ANSSI (2023).

## Stack

HTML, CSS et JavaScript vanilla. Un fichier `index.html` fait tout le site.
Les stats passent par un petit script Python et un workflow GitHub Actions.

## Lancer en local

```bash
python3 -m http.server 8080
```

Puis <http://localhost:8080>. Le fichier doit être servi en HTTP : ouvrir
`index.html` en `file://` casse le chargement de `stats.json`.

## Déploiement

GitHub Pages sur la branche `main`, dossier racine. Le détail est dans
[`README-DEPLOY.md`](README-DEPLOY.md).

## Structure

```
index.html                 # le site (HTML + CSS + JS)
404.html                   # même page pour toute URL inconnue
stats.json                 # stats générées (GitHub, YesWeHack, Root-Me)
scripts/fetch_stats.py     # récupération des stats
.github/workflows/stats.yml # cron toutes les 6 h
```

## Liens

- [LinkedIn](https://www.linkedin.com/in/noah-froment-cyber/)
- [Root-Me](https://www.root-me.org/Lem4d)
- [YesWeHack](https://yeswehack.com/hunters/lem4d)
- [GitHub](https://github.com/Lem4d)
- [Credly](https://www.credly.com/users/noah-froment)

## Licence

Contenu personnel (textes, parcours, projets). Le code peut servir de base,
mais merci de ne pas réutiliser le contenu biographique.
