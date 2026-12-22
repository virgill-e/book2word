<div align="center">

<img src="docs/images/logo.png" alt="Icône de book2word : un livre ouvert devant un soleil levant" width="120">

# book2word

**Transformez un livre PDF en document Word, prêt à relire et à modifier.**

[**Télécharger pour Mac**](https://github.com/virgill-e/book2word/releases/latest/download/book2word-mac.zip)
&nbsp;·&nbsp;
[**Télécharger pour Windows**](https://github.com/virgill-e/book2word/releases/latest/download/book2word-windows.zip)

[Installation](#1-installation-une-seule-fois) ·
[Convertir un livre](#2-convertir-un-livre) ·
[Options](#3-options) ·
[En cas de problème](#5-en-cas-de-problème)

</div>

<img src="docs/images/avant-apres.png" alt="À gauche, une page d'album avec son texte imprimé. À droite, le résultat dans Word : la même image sans le texte, et le texte recopié en dessous.">

Chaque page du livre devient une image, suivie de son texte.

- **Simple** : tout se fait depuis une page dans votre navigateur, sans connaissances techniques.
- **Privé** : vos livres restent sur votre ordinateur, rien n'est envoyé sur internet.
- **Hors ligne** : une connexion n'est nécessaire que pour l'installation et la première conversion.
- **Sans risque** : vos fichiers d'origine ne sont jamais modifiés.

### Deux types de livres

| | Album illustré | Livre classique |
|---|---|---|
| **Mise en page** | Le texte est imprimé sur les images | Le texte est à gauche, l'image à droite |
| **Image** | Gardée en pleine page, texte effacé | Gardée seule (moitié droite de la page) |
| **Texte** | Recopié sous l'image | Recopié sous l'image |

---

## 1. Installation (une seule fois)

1. Téléchargez l'application :
   [Mac](https://github.com/virgill-e/book2word/releases/latest/download/book2word-mac.zip) ou
   [Windows](https://github.com/virgill-e/book2word/releases/latest/download/book2word-windows.zip).
2. Dézippez le fichier téléchargé (double-clic dessus), puis :
   - **Mac** : double-cliquez sur `book2word.app`. La première fois, macOS bloque l'ouverture
     (« développeur non identifié » ou « book2word ne peut pas être ouvert »). Allez alors dans
     **Réglages Système → Confidentialité et sécurité**, faites défiler vers le bas jusqu'à
     « book2word a été bloqué… », cliquez sur **Ouvrir quand même**, confirmez avec votre mot
     de passe ou Touch ID, puis double-cliquez à nouveau sur `book2word.app`.
     Conseil : glissez `book2word.app` dans votre dossier **Applications** pour le retrouver
     facilement.
   - **Windows** : ouvrez le dossier dézippé et double-cliquez sur `book2word.exe`. Si Windows
     affiche « Windows a protégé votre ordinateur », cliquez sur **Informations
     complémentaires** puis **Exécuter quand même**. Gardez bien tout le dossier : l'application
     ne fonctionne pas si on copie le fichier `.exe` seul ailleurs.
3. Une page s'ouvre dans votre navigateur : c'est prêt.

Ces avertissements n'apparaissent qu'au premier lancement. Ils sont normaux : l'application
n'est pas enregistrée auprès d'Apple ou de Microsoft (démarche payante, inutile pour un usage
associatif).

> [!NOTE]
> **Première conversion :** l'application télécharge une seule fois son moteur de
> reconnaissance de texte (environ 90 Mo, quelques minutes selon la connexion). Une connexion
> internet est donc nécessaire ce jour-là ; la page affiche la progression. Si l'application est
> fermée ou la connexion coupée entre-temps, relancez simplement une conversion : le
> téléchargement reprend là où il s'était arrêté. Ensuite, tout fonctionne hors ligne.

---

## 2. Convertir un livre

Lancez l'application (double-clic sur `book2word.app` ou `book2word.exe`). La page s'ouvre dans
votre navigateur.

### Étape 1 : choisir le livre et lancer la conversion

<img src="docs/images/accueil.png" alt="Page d'accueil : choix du livre, du type de livre et des réglages, puis bouton Convertir le livre" width="700">

1. **Choisissez le livre** : glissez votre PDF dans la zone prévue (ou cliquez dessus pour le
   choisir). S'il a déjà été importé, sélectionnez-le juste en dessous.
2. **Quel type de livre ?** : **Album illustré** ou **Livre classique** (voir plus haut).
3. **Réglages** : les valeurs par défaut conviennent la plupart du temps. Cliquez sur
   **Convertir le livre**.

### Étape 2 : patienter

<img src="docs/images/conversion.png" alt="Conversion en cours : page 3 sur 5, avec une barre de progression" width="700">

La durée dépend de l'ordinateur et du livre (plusieurs minutes est normal). Si vous fermez
l'onglet par erreur, la conversion continue : relancez l'application (double-clic), un bandeau
**Conversion en cours** permet de reprendre le suivi.

### Étape 3 : ouvrir le document Word

<img src="docs/images/termine.png" alt="Conversion terminée : nom du document Word, page à vérifier et bouton Afficher dans le dossier" width="700">

Cliquez sur **Afficher dans le dossier** pour retrouver le document Word généré. Les éventuelles
**pages à vérifier** sont indiquées (voir [Comprendre le résultat](#4-comprendre-le-résultat)).

### Où sont mes fichiers ?

Vos fichiers sont rangés dans le dossier **Documents/book2word** :

- `input` : les copies des PDF importés (vos fichiers d'origine ne sont jamais modifiés) ;
- `output` : les documents Word générés, nommés comme le PDF. Si ce nom existe déjà, un
  numéro est ajouté (`mon livre (2).docx`) : rien n'est jamais écrasé.

### Quitter l'application

Cliquez sur **Quitter l'application** en haut à droite. Si vous fermez simplement l'onglet,
l'application s'arrête toute seule après 20 minutes sans utilisation (jamais pendant une
conversion).

### Faire de la place

Les PDF importés et les images de vérification prennent de la place avec le temps. En bas de
la page d'accueil, ouvrez **Faire de la place** (l'espace occupé y est indiqué) :

- **PDF importés** : supprimez-les un par un (icône corbeille) ou d'un coup avec **Tout
  supprimer**. Seules les copies gardées par l'application sont supprimées, pas vos fichiers
  d'origine ni les documents Word.
- **Images de vérification** : **Supprimer ces images** (si vous en avez enregistré).

Les documents Word se suppriment un par un, volontairement, pour éviter de perdre un travail
par erreur.

---

## 3. Options

**Lire le texte sur les images des pages** (activé par défaut, recommandé) : l'application
lit le texte directement sur l'image de chaque page (reconnaissance de texte, ou OCR). Vous
pouvez le désactiver si le PDF contient déjà un texte fiable (PDF créé par ordinateur, pas un
scan) : le traitement est alors beaucoup plus rapide.

Dans **Plus de réglages** :

<img src="docs/images/reglages.png" alt="Section Plus de réglages : langue, qualité des images, bordures noires, images avant/après et modèle de mise en page" width="700">

- **Qualité des images** : « Haute » par défaut. Plus haut = images plus nettes mais document
  plus lourd et traitement plus long ; « Bonne » suffit souvent si le fichier Word est trop gros.
- **Langue du livre** : français (par défaut), néerlandais, allemand ou anglais. Choisissez
  la langue dans laquelle le livre est écrit : la reconnaissance du texte (accents, lettres
  spécifiques) en dépend. La première conversion en anglais télécharge un petit complément
  (environ 15 Mo, connexion internet nécessaire une seule fois).
- **Retirer les bordures noires** : recadre automatiquement les pages photographiées ou
  scannées.
- **Garder les images avant/après nettoyage** : garde une image de chaque page avant et
  après effacement du texte, pour vérifier le résultat de près.
- **Modèle de mise en page** : le document Word généré reprend la police et la mise en page
  (marges, taille de page) du fichier `template.docx`. Pour les changer, cliquez sur **Afficher
  le modèle dans le dossier**, ouvrez ce fichier dans Word et modifiez le style *Normal* (dans
  Word : clic droit sur « Normal » dans les styles → Modifier → choisir la police), puis
  enregistrez.

---

## 4. Comprendre le résultat

Le document Word contient, pour chaque page du livre, l'image nettoyée suivie du texte.

En fin de conversion, la page indique les **pages à vérifier** : celles où l'effacement du
texte sur l'image n'est pas certain à 100 %. Ouvrez le document Word et regardez ces pages en
particulier.

---

## 5. En cas de problème

Cliquez sur votre problème pour afficher la solution.

<details>
<summary><strong>La page reste longtemps sur « Téléchargement du moteur de reconnaissance de texte »</strong></summary>

C'est la première conversion (voir Installation) : le téléchargement dépend de votre
connexion. Le compteur en Mo doit avancer.

</details>

<details>
<summary><strong>« Impossible de télécharger le moteur de reconnaissance de texte »</strong></summary>

Vérifiez votre
connexion internet, puis relancez la conversion. Le téléchargement reprend là où il s'était
arrêté.

</details>

<details>
<summary><strong>Le texte obtenu est incohérent, tronqué ou plein de caractères bizarres</strong></summary>

Relancez la
conversion en laissant activé **Lire le texte sur les images des pages**.

</details>

<details>
<summary><strong>Les images gardent une bordure noire ou sont mal recadrées</strong></summary>

Sur des pages photographiées
de façon irrégulière (main ou reflet visible), l'application préfère ne pas recadrer plutôt
que de mal recadrer. Retouchez l'image dans Word, ou désactivez **Retirer les bordures
noires** dans « Plus de réglages ».

</details>

<details>
<summary><strong>Le document Word est très lourd</strong></summary>

Relancez avec une **Qualité des images** plus basse
(par exemple « Bonne ») dans « Plus de réglages ».

</details>

<details>
<summary><strong>« Afficher dans le dossier » n'ouvre rien</strong></summary>

L'application affiche alors l'emplacement
exact du fichier : ouvrez ce dossier vous-même dans le Finder ou l'Explorateur.

</details>

<details>
<summary><strong>L'application ne s'ouvre pas</strong></summary>

Au premier lancement, patientez une trentaine de secondes
(l'application est volumineuse). Sur Mac, vérifiez l'étape « Ouvrir quand même » de
l'installation. Si rien ne se passe, relancez-la.

</details>

<details>
<summary><strong>Un message d'erreur s'affiche pendant une conversion</strong></summary>

Un fichier `.log` portant le nom
du livre se trouve dans **Documents/book2word/output** : transmettez-le à la personne qui
s'occupe de l'outil, il contient le détail technique.

</details>

---

## 6. Limites à connaître

- L'effacement du texte sur l'image n'est pas toujours parfait, notamment sur de grandes zones
  de texte proches d'illustrations très contrastées. Les pages concernées sont signalées en
  fin de conversion.
- La reconnaissance de texte n'est jamais garantie à 100 %, en particulier sur des polices très
  stylisées ou manuscrites : une relecture reste recommandée.
- L'application ne contourne aucune protection PDF (mot de passe, DRM) : utilisez-la uniquement
  sur des fichiers dont vous avez le droit d'extraire le contenu.

---

## Pour les développeurs

Installation depuis les sources, ligne de commande et fonctionnement interne :
voir [CLAUDE.md](CLAUDE.md).

---

## Contact

[virgill-e.com](https://virgill-e.com/)
