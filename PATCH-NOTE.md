# Portfolio — Patch note

**Version 2.0 · 3 décembre 2026**
https://lem4d.github.io

Un portfolio qui se visite comme un terminal : 33 commandes, une visite guidée en
9 étapes pour les recruteurs, un seul fichier HTML, aucun framework.

Mesures relevées sur la version en ligne : **63 675 octets** de HTML,
**19 326 octets** transférés en gzip (−70 %), TTFB ~0,07 s depuis le serveur de
test, **0 dépendance JavaScript**.

---

## 1. Interactions

### Commandes (30)

| Famille | Commandes |
|---|---|
| Navigation | `help`, `tour`, `banner`, `ls`, `cd`, `pwd`, `cat`, `man`, `history`, `clear`, `changelog`, `exit` |
| Profil | `whoami`, `about`, `education`, `skills`, `projects`, `experience`, `certifications`, `ctf`, `veille` |
| Liens | `links`, `contact`, `copy`, `resume` |
| Live | `github` (API GitHub), `date`, `uname` |
| Easter eggs | `sudo`, `nmap`, `hack`, `matrix`, `whoareyou` |

- **Système de fichiers virtuel** : `~` contient `projets/`, `experiences/` et les fichiers
  `.txt`/`.md`. Chaque projet est un dossier (`projets/arduino-rpi-sensor-hub/`) avec
  `README.md` (la fiche) et `lien.txt` (l'URL du dépôt). `cd`, `cd ..`, `cd /`, `pwd` ;
  `cd` est silencieux, le prompt affiche le dossier courant, `ls` et `cat` suivent le répertoire.
- **Tab** complète les commandes, puis les chemins : `cd pro⇥` → `projets/`,
  `cat ab⇥` → `about.txt`, `cat pw⇥` dans `projets/` → `PWN_Kerberos`.
  **↑/↓** rejoue l'historique.
- **Chips** sous le terminal et **sidebar 01→09** : chaque section est accessible au clic.
- **Liens profonds** : `/#projets`, `/#cv`, `/#formation`, `/#competences`, `/#experiences`,
  `/#accueil` — les alias français pointent vers les commandes correspondantes.
- **Visite guidée** : 9 étapes, pilotée au clic (« Étape suivante → »), barre de progression,
  raccourcis `→` et `Échap`, bouton « Recommencer ↺ » à la fin.
- **`copy`** copie l'email, le profil GitHub ou l'URL du site dans le presse-papiers.
- **`resume`** produit une page propre à imprimer (`Ctrl+P` / `⌘P`).
- **`changelog`** affiche ce patch note dans le terminal, lu depuis `PATCH-NOTE.md` (alias `/#patchnote`, `cat PATCH-NOTE.md`).

## 2. Animations

- **Boot** tapé ligne par ligne, avec validation `[ OK ]` et flash de confirmation.
- **Visite guidée** : frappe à 46 ms par caractère, narration lisible, barre de progression
  animée en `width .6s`.
- **4 animations CSS** (`cardIn`, `lineIn`, `okFlash`, `pulse`) et **9 transitions** —
  aucun défilement animé, aucun parallaxe.
- **Scanlines** discrètes sur la fenêtre terminal ; **`matrix`** s'affiche en canvas puis
  se nettoie tout seul.
- **`prefers-reduced-motion`** : 2 blocs dédiés neutralisent la frappe, les reveals et la
  matrice ; le contenu s'affiche directement.

## 3. Textes

Réécriture complète, ton direct, sans superlatif ni formule marketing :

- **`whoami`** : un paragraphe qui dit d'où je viens (BTS SIO SISR, DEC au Québec, B3 à
  l'École 2600), ce que je cherche (alternance 2027-2028, infra + SOC) et comment je travaille.
- **4 formations** avec l'année seule (2027 en cours, 2026, 2025, 2023) — pas de dates
  inventées.
- **3 expériences** : Audilab (FOG sous Hyper-V, Zabbix, solution reprise au siège),
  Armatis (support, déploiement, durcissement), intérim + projets personnels.
- **7 certifications** (CCNA ENSA, Junior Cybersecurity Analyst, CCNA SRWE, Cybersecurity
  Essentials, CCNA ITN, English for IT 1, SecNumAcadémie) avec lien Credly vérifiable.
- **4 entrées CTF** : Root-Me (395 pts, 36 challenges), YesWeHack (CWE-235/502 validées),
  Hack'n'Flag, Trophées de robotique.
- **Contact** : email pro uniquement, pas de téléphone public — le CV reste la pièce jointe.

## 4. Design

- **Frost** : fenêtre en verre givré (`backdrop-filter` 26 px), hairline
  `rgba(255,255,255,.14)`, fond bleu nuit `#05060a`.
- **Sidebar identité** : nom, rôle, statut de disponibilité, navigation numérotée 01→09,
  contact direct.
- **Typographie** : JetBrains Mono en trois graisses (400/500/700), échelle fixe,
  `letter-spacing` resserré sur les titres.
- **Prompt zsh** sur deux lignes (`┌──(visitor@lem4d)-[~]` / `└─$`), barre de fenêtre
  macOS, chips de commandes.
- **Responsive** jusqu'à 320 px : sidebar repliée, barre de visite fixée en bas de l'écran
  sur mobile, pas de débordement horizontal.

## 5. Performances

| Mesure | Valeur |
|---|---|
| HTML brut | 63 675 o |
| HTML transféré (gzip) | 19 326 o |
| Requêtes | 1 HTML + police + `stats.json` |
| Frameworks / build | aucun |
| Traceurs | aucun |
| TTFB (serveur de test) | ~0,07 s |

- Police chargée avec `preconnect` et `display=swap` : pas de blocage du rendu.
- `stats.json` (GitHub + YesWeHack) est récupéré **après** le rendu, hors chemin critique,
  et régénéré par GitHub Actions toutes les 6 h.
- Rendu statique servi par le CDN de GitHub Pages, aucune exécution serveur.

## 6. Accessibilité

- Sortie du terminal en `aria-live="polite"` : les commandes sont annoncées.
- 3 `aria-label` (terminal, sections, commande), 5 règles `:focus-visible`.
- Contrastes vérifiés sur les textes secondaires (`--muted-2` éclairci pour l'AA).
- Fallback `<noscript>` : nom, rôle et email lisibles sans JavaScript.
- Visite guidée utilisable au clavier (`→` / `Échap`), boutons natifs.

## 7. Corrections depuis la v1

- Glyphe `㉿` (U+327F) absent de JetBrains Mono → remplacé par un `@` stylé (tofu garanti
  sur plusieurs systèmes).
- Échappement HTML systématique des sorties : plus de XSS via `cat` ou les noms de projets.
- Erreur 403 de l'API GitHub expliquée au lieu d'un échec silencieux.
- Barre de visite rendue fixe en bas sur mobile (`position: fixed`, padding de page ajusté).
- `og:description` mal fermée (`">>"`) corrigée.
- Certifications mises à jour depuis Credly, Root-Me pointé sur `/Lem4d`, téléphone retiré.

## 8. Limites connues

- **Root-Me** : les chiffres restent datés — le site bloque les robots (Anubis), donc pas de
  mise à jour automatique ; la date de relevé est affichée.
- **API GitHub** : 60 requêtes/heure par IP ; la commande `github` affiche un message clair
  en cas de limite atteinte.
- **Google Fonts** est la seule requête tierce ; sans elle, la pile monospace système prend
  le relais.

## Vérifications

- 33 commandes exécutées, visite complète en 9 étapes : aucune erreur JavaScript.
- `/#projets`, `/#cv`, `/#formation` : chaque alias ouvre la bonne commande.
- Mobile 390 px : aucun débordement (`scrollWidth == clientWidth`).
- `prefers-reduced-motion` : aucune animation bloquante, contenu immédiat.
- Site en ligne : HTTP 200, HTTPS forcé, `stats.json` chargé.
