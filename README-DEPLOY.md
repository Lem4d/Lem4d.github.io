# Portfolio — Noah Froment (Lem4d)

Site statique en un seul fichier (index.html) : terminal interactif, thèmes, visite guidée.

## Déploiement GitHub Pages (5 minutes, sans CLI)

1. Va sur https://github.com/new
   - Repository name : `portfolio`
   - Visibilité : **Public** (obligatoire pour Pages en gratuit)
   - Ne coche rien d'autre → **Create repository**

2. Sur la page du repo vide : clique **"uploading an existing file"**
   - Glisse `index.html`, `404.html` et `.nojekyll` (ce dossier `deploy/`)
   - Message de commit : `portfolio` → **Commit changes**

3. **Settings** (onglet du repo) → **Pages** (menu gauche)
   - Source : **Deploy from a branch**
   - Branch : `main` · dossier `/ (root)`
   - **Save**

4. Attends ~1 minute, recharge la page Settings → Pages :
   ton site est en ligne sur
   **https://lem4d.github.io/**

## Variante URL racine (https://frtdev.github.io)

Nomme le repo `Lem4d.github.io` (au lieu de `portfolio`) : le site sera servi à la racine.

## Domaine perso (plus tard)

Settings → Pages → Custom domain → `noahfroment.fr` (ou autre).
Chez ton registrar : CNAME `www` → `Lem4d.github.io`, et les 4 A records GitHub
pour le domaine nu (185.199.108.153, .109.153, .110.153, .111.153).

## Mise à jour

Remplace `index.html` dans le repo (Add file → Upload files) : Pages republie en ~1 min.

## Notes

- Aucune dépendance locale : seule Google Fonts est chargée en externe.
- Le téléphone n'est pas affiché sur le site (CV uniquement).
- Liens profonds : `/portfolio/#projets`, `/#cv`, `/#formation` fonctionnent.

## Stats automatiques

`stats.json` est mis à jour par `.github/workflows/stats.yml` toutes les 6 heures :
GitHub (API) et YesWeHack (page publique) sont rafraîchis automatiquement.
Root-Me bloque les robots (Anubis) : ses chiffres gardent la date du dernier relevé manuel.
Le site lit `stats.json` au chargement de la commande `ctf`.
