# Portfolio — Patch note

**Version 2.1 · 5 décembre 2026**
https://lem4d.github.io

Un portfolio qui se visite comme un terminal : 33 commandes, une visite guidée en
9 étapes pour les recruteurs, une page autonome, aucun framework.

Mesures relevées sur la version en ligne : **79 830 octets** de HTML,
**23 082 octets** transférés en gzip (−71 %), TTFB ~0,03 s, **0 dépendance
JavaScript**.

---

## 1. Refonte du moteur (v2.1)

Le script est passé d'un bloc unique de 865 lignes à des modules à
responsabilité unique, dans le même fichier :

| Module | Rôle |
|---|---|
| `PROFILE` | toutes les données éditoriales, isolées du code |
| `FileSystem` | arborescence virtuelle (`~`, `projets/`, `experiences/`), résolution des chemins |
| `Renderer` | écriture dans `#output` : lignes, cartes, bannière, jauges |
| `History` | historique des commandes (↑ / ↓) |
| `commands` | registre par domaine : contenu, live, contact, navigation, easter eggs |
| `Terminal` | saisie, exécution, complétion Tab |
| `Tour` | visite guidée (état, progression, clavier) |
| `boot` | séquence d'accueil et liens profonds |

Principes appliqués :

- données séparées du rendu, aucune chaîne éditoriale dans la logique ;
- fonctions courtes, une responsabilité par fonction, JSDoc sur les API internes ;
- constantes nommées (`HOME_FILES`, `HONEYPOT`, `ALIASES`, `TOUR_STEPS`) au lieu de
  valeurs en dur ;
- erreurs d'exécution capturées par commande : une commande qui échoue affiche un
  message, elle ne casse pas le terminal ;
- aucun état global implicite : le dossier courant, l'historique et la visite sont
  portés par leurs objets.

## 2. Interactions

### Commandes (33)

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
- **`copy`** copie l'email, le profil GitHub ou l'URL du site (délai maximal 1,2 s : le
  terminal n'attend jamais le presse-papiers).
- **`resume`** produit une page propre à imprimer (`Ctrl+P` / `⌘P`).
- **`changelog`** affiche ce patch note dans le terminal, lu depuis `PATCH-NOTE.md`
  (alias `/#patchnote`, `cat PATCH-NOTE.md`).

## 3. Animations

- **Boot** tapé ligne par ligne, avec validation `[ OK ]` et flash de confirmation.
- **Visite guidée** : frappe à 46 ms par caractère, narration lisible, barre de progression
  animée en `width .6s`.
- **4 animations CSS** (`cardIn`, `lineIn`, `okFlash`, `pulse`) et **9 transitions** —
  aucun défilement animé, aucun parallaxe.
- **Scanlines** discrètes sur la fenêtre terminal ; **`matrix`** s'affiche en canvas puis
  se nettoie tout seul.
- **`prefers-reduced-motion`** : la frappe, les reveals et la matrice sont neutralisés ;
  le contenu s'affiche directement.

## 4. Textes

Ton direct, sans superlatif ni formule marketing :

- **`whoami`** : d'où je viens (BTS SIO SISR, DEC au Québec, B3 à l'École 2600), ce que
  je cherche (alternance 2027-2028, infra + SOC) et comment je travaille.
- **4 formations** avec l'année seule (2027 en cours, 2026, 2025, 2023).
- **3 expériences** : Audilab (FOG sous Hyper-V, Zabbix, solution reprise au siège),
  Armatis (support, déploiement, durcissement), intérim + projets personnels.
- **7 certifications** (CCNA ENSA, Junior Cybersecurity Analyst, CCNA SRWE, Cybersecurity
  Essentials, CCNA ITN, English for IT 1, SecNumAcadémie) avec lien Credly vérifiable.
- **4 entrées CTF** : Root-Me (395 pts, 36 challenges), YesWeHack (CWE-235/502 validées),
  Hack'n'Flag, Trophées de robotique.
- **Contact** : email pro uniquement, pas de téléphone public — le CV reste la pièce jointe.

## 5. Design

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

## 6. Performances

| Mesure | Valeur |
|---|---|
| HTML brut | 79 830 o |
| HTML transféré (gzip) | 23 082 o |
| Requêtes | 1 HTML + police + `stats.json` |
| Frameworks / build | aucun |
| Traceurs | aucun |
| TTFB (serveur de test) | ~0,03 s |

- Police chargée avec `preconnect` et `display=swap` : pas de blocage du rendu.
- `stats.json` (GitHub + YesWeHack) est récupéré **après** le rendu, hors chemin critique,
  et régénéré par GitHub Actions toutes les 6 h.
- Rendu statique servi par le CDN de GitHub Pages, aucune exécution serveur.

## 7. Accessibilité

- Sortie du terminal en `aria-live="polite"` : les commandes sont annoncées.
- 3 `aria-label` (terminal, sections, commande), 5 règles `:focus-visible`.
- **Landmark `main`** sur la zone terminal (`role="main"`).
- Contrastes mesurés : texte principal **18:1**, texte secondaire **9:1** (AA/AAA).
- Fallback `<noscript>` : nom, rôle et email lisibles sans JavaScript.
- Visite guidée utilisable au clavier (`→` / `Échap`), boutons natifs.

## 8. Audit du 5 décembre 2026 — défauts trouvés et corrigés

| Défaut | Impact | Correctif |
|---|---|---|
| `og:description` mal fermée (`">>"`) | balise invalide, aperçu social approximatif | balise réécrite proprement |
| Aucune `og:image` | partage LinkedIn/X/Discord sans visuel | image 1200×630 (`og.png`), `og:url`, `og:site_name`, `og:locale`, `twitter:large_image` |
| `404.html` = copie obsolète du site (63 Ko, 3 déc.) | une URL inconnue affichait une version périmée | page 404 dédiée, légère, cohérente avec le thème |
| Slugs d'expériences illisibles (`audilab-ressource-saint-pierre-des-corps`) | `cat experiences/audilab` échouait | slugs courts : `audilab`, `armatis`, `interim` |
| `copy` pouvait rester en attente (permissions presse-papiers) | aucun retour, terminal silencieux | course de 1,2 s + message de repli |
| Pas de landmark principal | navigation lecteur d'écran moins claire | `role="main"` sur la zone terminal |
| Compteur statique « Étape 1 / 7 » | incohérence avant démarrage de la visite | remis à « 1 / 9 » |

## 9. Corrections depuis la v1

- Glyphe `㉿` (U+327F) absent de JetBrains Mono → remplacé par un `@` stylé.
- Échappement HTML systématique des sorties : plus de XSS via `cat` ou les noms de projets.
- Erreur 403 de l'API GitHub expliquée au lieu d'un échec silencieux.
- Barre de visite rendue fixe en bas sur mobile (`position: fixed`, padding de page ajusté).
- Certifications mises à jour depuis Credly, Root-Me pointé sur `/Lem4d`, téléphone retiré.

## 10. Limites connues

- **Root-Me** : les chiffres restent datés — le site bloque les robots (Anubis), donc pas de
  mise à jour automatique ; la date de relevé est affichée.
- **API GitHub** : 60 requêtes/heure par IP ; la commande `github` affiche un message clair
  en cas de limite atteinte.
- **Google Fonts** est la seule requête tierce ; sans elle, la pile monospace système prend
  le relais.
- **Audit axe-core** non exécuté : Playwright n'est pas installé dans l'environnement de
  test ; les contrastes, landmarks et libellés ont été vérifiés manuellement.

## Vérifications

- 33 commandes exécutées, visite complète en 9 étapes : aucune erreur JavaScript.
- `/#projets`, `/#cv`, `/#formation`, `/#patchnote` : chaque alias ouvre la bonne commande.
- `cd`, `cd ..`, `pwd`, `ls`, `cat` et complétion Tab testés dans `projets/` et `experiences/`.
- Mobile 500 px : aucun débordement (`scrollWidth == clientWidth`), barre de visite fixe.
- `prefers-reduced-motion` : aucune animation bloquante, contenu immédiat.
- Site en ligne : HTTP 200, HTTPS forcé, `stats.json` chargé, image sociale servie.
