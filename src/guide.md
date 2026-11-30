---
title: "Sous-titrer une conférence avec LinTO"
subtitle: "Guide de prestation : matériel, câblage avec l'ATEM Mini Pro, LinTO Live, préparation et jour J"
version: "Version 1.0"
date: "Novembre 2026"
lang: fr
---

# Vue d'ensemble

LinTO transcrit en temps réel ce qui se dit dans la salle et l'affiche en **sous-titres
incrustés** sur l'image projetée, avec traductions possibles. Pour une conférence, le dispositif
s'organise autour de trois éléments :

- **l'ATEM Mini Pro** : il réunit les caméras et le PC de l'orateur (4 entrées HDMI), mélange le son
  des micros et fournit l'image et le son du programme au PC LinTO par son port **USB-C**, vu comme
  une webcam ;
- **le PC LinTO** : il fait tourner **LinTO Live**, qui envoie le son à LinTO, reçoit les
  sous-titres et les incruste sur la vidéo ;
- **LinTO** (par défaut `studio.linto.ai`) : la transcription et les traductions, dans une
  **session** préparée à l'avance.

Selon ce qui fonctionne le jour J, on choisit l'un des quatre modes ci-dessous. Le mode nominal est
de loin le plus simple ; les autres sont des secours, à préparer quand même avant chaque prestation.

| Mode | Quand | Sous-titres sur l'image | Section |
|---------------|---------------|------------|-----------------|
| **Nominal : LinTO Live** | Toujours en premier choix | Oui, incrustés par LinTO Live | [Mode nominal](#mode-nominal-linto-live) |
| **Secours A : OBS + LinTO Studio** | LinTO Live ne démarre pas ou plante | Oui, page LinTO capturée dans OBS | [Secours A](#secours-a-obs-et-linto-studio) |
| **Secours B : incrustation par l'ATEM** | Le PC LinTO ne sait plus produire l'image | Oui, bande incrustée par l'ATEM | [Secours B](#secours-b-incrustation-par-latem) |
| **Dégradé : sans réseau** | LinTO injoignable | Non (transcription après coup) | [Mode dégradé](#mode-dégradé-sans-réseau) |

::: note
**Le principe à retenir :** LinTO ne transcrit que **le son qu'on lui envoie**. Un mauvais son
(micro trop loin, niveau trop faible, musique, son d'une vidéo projetée) donne une mauvaise
transcription, quel que soit le mode. La moitié de la qualité d'une prestation se joue sur l'audio.
:::

# Matériel

## Liste commune à tous les modes

| Qté | Élément | Remarques |
|---|------------------------|-----------------------------------|
| 1 | **ATEM Mini Pro** + alimentation 12 V | Mettre à jour (ATEM Setup) avant la prestation, pas sur place. |
| 1 | **PC LinTO** | Mac Apple Silicon (M1 et suivants), ou PC Linux Ubuntu 24.04+ avec accélération graphique. Secteur obligatoire. |
| 1 | PC de secours | Même configuration, LinTO Live et OBS installés, compte LinTO déjà connecté. |
| 1 | Câble **USB-C ↔ USB-C (ou USB-A) USB 3** | ATEM → PC LinTO. Câble de données, pas un câble de charge seule. |
| 4+ | Câbles **HDMI** | Longueurs adaptées à la salle ; prévoir 1 de rechange. Au-delà de 10 m : HDMI actif ou extendeur HDMI sur RJ45. |
| 1 | Adaptateur **USB-C → HDMI** (si le PC n'a pas de sortie HDMI) | Pour envoyer la fenêtre de sortie au vidéoprojecteur. |
| 1 | Écran de régie HDMI | Branché sur la sortie HDMI de l'ATEM, en Multiview. |
| 1–2 | Caméras à **sortie HDMI propre** | Sans menus ni repères à l'écran (« clean HDMI »), alimentées sur secteur, mise en veille désactivée. |
| 1 | Câble audio **sortie console → jack 3,5 mm stéréo** | Vers l'entrée MIC 1 de l'ATEM. Prévoir adaptateurs XLR / jack 6,35 → 3,5. |
| 1 | Micro de secours | Micro cravate ou micro USB, au cas où la console de la salle ne fournit pas de sortie. |
| 1 | **Casque** fermé | Pour écouter le son tel qu'il part vers LinTO. |
| 1 | Câble **Ethernet** (10 m+) + adaptateur USB-C/RJ45 | Le Wi-Fi d'un lieu de conférence est rarement fiable. |
| 1 | Routeur 4G/5G | Connexion de secours si le réseau du lieu tombe ou bloque l'UDP (voir [Réseau](#réseau)). |
| 1 | Clé ou disque USB (exFAT) | Enregistrement par l'ATEM en mode dégradé. |
| 1 | Multiprise + rallonges | Tout le dispositif sur secteur. |
| — | Gaffer, colliers, étiquettes | Étiqueter chaque câble aux deux bouts (« HDMI 1 », « USB ATEM »…). |

## Réseau

LinTO Live et OBS envoient le son en **SRT**, un protocole qui passe par **UDP**. Beaucoup de
réseaux d'entreprise ou de lieux publics bloquent l'UDP sortant : c'est la panne la plus fréquente,
et elle se voit tout de suite (la barre d'état de LinTO Live indique que LinTO ne reçoit pas le
son). À vérifier **lors du repérage** et à nouveau le jour J.

| Flux | Sens | Débit |
|---------------------------------------|------|---------------|
| Son vers LinTO (SRT, UDP, port indiqué dans l'adresse de la session) | Montant | faible (< 1 Mbit/s) |
| Interface et sous-titres (HTTPS / WebSocket vers l'instance LinTO) | Descendant | faible |
| Diffusion en ligne, si utilisée (RTMP/RTMPS) | Montant | 6 à 8 Mbit/s pour du 1080p |

::: warning
Si l'UDP est bloqué et que l'informatique du lieu ne peut pas l'ouvrir, passer sur le routeur 4G/5G
pour le PC LinTO. Le prévoir dès le repérage plutôt que le découvrir le jour J.
:::

# Mode nominal : LinTO Live

## Câblage

### Vue d'ensemble

![Câblage du mode nominal : qui envoie quoi à qui](diagrams/nominal.svg)

### Branchements de l'ATEM Mini Pro

Chaque prise de la face arrière, ce qui s'y branche et avec quel câble. Les entrées sont en
haut, les sorties en bas.

![Face arrière de l'ATEM Mini Pro en mode nominal](diagrams/branchements-atem.svg)

### Branchements du PC LinTO

![Prises du PC LinTO en mode nominal](diagrams/branchements-pc.svg)

### Ordre de branchement

ATEM sous tension → sources HDMI → écran de régie → micro /
console → USB-C vers le PC LinTO → seulement ensuite, lancer LinTO Live (la caméra « Blackmagic
Design » doit exister quand l'application liste les périphériques).

## Entrées

### Vidéo (entrées HDMI de l'ATEM)

Garder la même affectation d'une prestation à l'autre : les techniciens prennent les bons réflexes.

| Entrée ATEM | Source | Remarques |
|-----|------------------------|-------------------------------|
| HDMI 1 | Caméra 1 : plan large / orateur | Plan par défaut. |
| HDMI 2 | Caméra 2 : plan serré ou public | Facultative. |
| HDMI 3 | PC de l'orateur (diapositives) | Demander une sortie en 1920×1080 ; l'ATEM convertit les autres formats. |
| HDMI 4 | Libre : visio, 2e PC, **ou incrustation du secours B** | Garder libre si possible. |

L'ATEM sort toujours en 1080p, ce qui correspond à la sortie de LinTO Live (1920×1080).

### Audio (ce que LinTO va transcrire)

| Source | Branchement | Réglage dans ATEM Software Control (onglet Audio) |
|------------------|------|-----------------------------------|
| Console de la salle (sortie ligne / auxiliaire) | MIC 1 (jack 3,5) | **ON** en permanence. Entrée en niveau *Line* si la console le permet ; viser des crêtes vers −12 dB. |
| Micro direct (cravate, micro main) | MIC 2 | **ON** ; niveau *Mic*. |
| Son des HDMI (PC orateur, caméras) | HDMI 1 à 4 | **OFF** par défaut. Passer en **AFV** seulement si l'orateur passe une vidéo dont le son doit être transcrit. |

::: note
Ce qui part vers LinTO est le **son du programme** de l'ATEM (sortie USB). Le micro intégré des
caméras est à couper dans l'ATEM : il ajoute la réverbération de la salle et dégrade la
transcription.
:::

## Logiciels

Tout se passe dans **LinTO Live**, qui pilote un **OBS Studio embarqué** et invisible (sa
configuration est séparée de celle d'un OBS déjà installé sur la machine). Personne n'a à ouvrir
OBS : il fait le mélange image + sous-titres et produit toutes les sorties.

![Logiciels du mode nominal : chemin du son, de l'image et des sous-titres](diagrams/logiciel-nominal.svg)

1. OBS reçoit l'image et le son de l'ATEM (*Blackmagic Design*) et **envoie le son à la session
   LinTO** en SRT.
2. LinTO transcrit (et traduit), puis renvoie les **sous-titres** à LinTO Live, qui les lisse.
3. LinTO Live fait dessiner la **bande de sous-titres** par le navigateur intégré à OBS, posée sur
   l'image de l'ATEM dans la scène programme.
4. OBS produit les sorties : fenêtre de sortie (vidéoprojecteur), enregistrement MKV ou diffusion
   (relayée par LinTO Live, qui garde la clé de stream), caméra virtuelle.
5. En parallèle, le public peut suivre la **page publique** de la session (QR code) sur son
   téléphone, dans sa langue.

## Réglages de l'ATEM Mini Pro

À faire une fois avec **ATEM Software Control** (PC relié en USB ou en Ethernet), puis à
enregistrer :

1. **Sortie HDMI** : *Multiview* (bouton **M/V** du panneau) pour l'écran de régie. En mode
   nominal, le vidéoprojecteur n'est **pas** branché sur l'ATEM mais sur le PC LinTO.
2. **USB-C** : sortie webcam (comportement par défaut quand un ordinateur est branché).
3. **Audio** : niveaux et ON/OFF/AFV selon le tableau ci-dessus. Activer au besoin le compresseur
   et le filtre passe-haut (onglet Fairlight) sur MIC 1 : les voix sont plus régulières, la
   transcription aussi.
4. **Enregistrer la configuration** (menu *Fichier › Enregistrer sous…*) dans ce dépôt, à côté
   de la fiche prestation, pour la recharger telle quelle le jour J.

::: warning
Sur l'ATEM Mini Pro, le port USB-C sert **soit de webcam, soit à l'enregistrement sur disque**, pas
les deux à la fois. En mode nominal, il est pris par la webcam : l'enregistrement se fait donc dans
LinTO Live (avec sous-titres). L'ATEM peut en revanche diffuser en ligne par Ethernet en parallèle
(sans sous-titres).
:::

## Réglages de LinTO Live

Panneau de droite de la fenêtre principale. Les valeurs ci-dessous sont un bon point de départ pour
une salle de conférence ; elles sont gardées d'un lancement à l'autre.

| Réglage | Valeur conseillée | Pourquoi |
|-----------|--------------|-----------------------------------|
| **Caméra** | *Blackmagic Design* | Le programme de l'ATEM, déjà mélangé. |
| **Micro** | *Blackmagic Design* | Le son du programme de l'ATEM : c'est lui qui est transcrit. |
| Écouter le retour audio | Activé, au casque | Entendre exactement ce que reçoit LinTO. |
| Taille des sous-titres | Grande | Lisible du fond de la salle. |
| Nombre de lignes | **2** | Bon compromis lecture / place sur l'image. 3 pour les grands écrans. |
| Position de la bande | En bas | Remonter un peu si le bas de l'écran est caché par les têtes du public. |
| Lissage | 2 à 4 s | Mots stables, lignes qui défilent régulièrement. « Direct » pour un échange rapide (questions-réponses). |
| Langue des sous-titres | Langue de la salle, ou une traduction | Voir [Préparer la transcription](#préparer-la-transcription-j-7-à-j-1). |
| QR code | Afficher, périodique (60 s / 15 s) | Le public suit sur son téléphone, dans sa langue. **Session publique uniquement.** |
| Source de secours | Image (logo de l'événement) | Prend le relais en 2 s si le câble USB de l'ATEM est débranché. |
| Écran noir = source absente | Activé | L'ATEM envoie du noir quand il perd une entrée. |
| Enregistrer le direct | Selon le contrat | Fichier MKV 1080p avec sous-titres incrustés et son. |

## Sorties

| Sortie | Comment | Sous-titres | Son |
|--------------|-------------------------|-----|----------------|
| **Vidéoprojecteur** | Fenêtre de sortie (⌘1 / Ctrl+1), glissée sur l'écran de la salle, clic droit › *Plein écran* | Oui | — |
| **Sous-titres seuls par-dessus les diapositives** | Bouton sous-titres : fenêtre sans cadre, toujours au premier plan, à placer sur l'écran projeté | Oui (bande seule) | — |
| **Enregistrement** | *Enregistrer le direct* (MKV, dossier Vidéos › LinTO Live) | Oui | Oui |
| **Diffusion en ligne** | *Diffuser en ligne* (YouTube, PeerTube, RTMP…) ; exclut l'enregistrement | Oui | Oui |
| **Visio (Zoom, Teams, Visio…)** | *Caméra virtuelle* : webcam « OBS Virtual Camera » | Oui | Non (choisir le micro *Blackmagic Design* dans la visio) |
| **Écran de régie** | Sortie HDMI de l'ATEM en Multiview | Non | — |
| **Diffusion par l'ATEM** | Bouton ON AIR de l'ATEM (Ethernet) | Non | Oui |
| **Transcription écrite** | Après *Arrêter* : *Exporter…* (texte, SRT, WebVTT, JSON), et média dans LinTO Studio après *Terminer la session* | — | — |

::: note
L'enregistrement et la diffusion en ligne de LinTO Live s'excluent (un seul des deux). S'il faut
les deux, diffuser depuis LinTO Live et enregistrer côté plateforme, ou diffuser depuis l'ATEM
(sans sous-titres).
:::

# Préparer la transcription (J-7 à J-1)

La transcription se prépare dans une **session LinTO**, créée à l'avance et reprise telle quelle le
jour J. Rien ne doit être créé dans l'urgence le matin de l'événement.

## Compte et droits

| Action | Rôle minimum dans l'organisation LinTO |
|------------------------------|------------------------------|
| Voir les sessions, recevoir les sous-titres | Membre |
| Envoyer le son à une session | Propriétaire de la session, ou Gestionnaire de réunion |
| Lister les profils de transcription | Réunion rapide |
| Créer une session, régler son filigrane, effacer sa transcription, la terminer | **Gestionnaire de réunion** (option « Sessions » activée dans l'organisation) |

Le compte utilisé le jour J doit être **Gestionnaire de réunion** et **propriétaire** de la
session : c'est le seul cas où tout fonctionne sans surprise. Vérifier aussi que le PC de secours
est connecté au même compte (« Se souvenir de moi »).

## Créer la session

Dans LinTO Live : **Nouvelle session…** (⌘N / Ctrl+N). Ou dans LinTO Studio, si LinTO Live n'est
pas disponible (la session est la même pour les deux).

| Champ | Choix | Conseil |
|----------|----------------|----------------------------------|
| **Nom** | `AAAA-MM-JJ – Événement – Salle` | Un nom unique et lisible. Un nom déjà utilisé reprend la session existante. |
| **Organisation** | Celle du client ou de la prestation | |
| **Profil de transcription** | Langue parlée dans la salle | Profil bilingue si la salle alterne deux langues. |
| **Traductions** | Langues demandées par le client | Proposées par le profil choisi. |
| **Sous-titres croisés** | Cocher pour une salle bilingue | Chaque phrase s'affiche dans l'autre langue. |
| **Visibilité** | **Public** si QR code, sinon Organisation | Le lien public (QR code) ne marche que pour une session publique. *Protégée par mot de passe* si le contenu est confidentiel. |

Une session par salle et par jour est la règle la plus simple. Pour plusieurs journées, créer une
session par journée : chaque session devient un média séparé dans LinTO Studio, plus facile à
livrer.

## Préréglages et répétition

1. **Préréglages LinTO Live** (sur le PC LinTO et le PC de secours) : taille, lignes, position,
   lissage, filigrane, QR code, image de secours, dossier d'enregistrement, et si besoin paramètres
   de diffusion (serveur et clé de stream fournis par le client).
2. **Répétition à blanc** avec la session de test (pas la session du jour : sa transcription
   resterait dans le média final) : ATEM branché, lire un extrait audio ou parler dans le micro,
   vérifier les sous-titres, la traduction et le QR code.
3. **Secours** : vérifier qu'OBS est installé et configuré (voir [Secours A](#secours-a-obs-et-linto-studio)),
   relever le **lien public** et l'**adresse SRT** de la session du jour, et les noter dans la
   [fiche prestation](#fiche-prestation).
4. **Repérage** de la salle si possible : sortie son de la console, longueurs de câble, position
   du vidéoprojecteur, réseau filaire, test UDP.

# Le jour J

## Installation et tests

::: checklist

**H-3 : installation**

- [ ] Tout sur secteur, câbles étiquetés et scotchés.
- [ ] ATEM alimenté, configuration du jour rechargée dans ATEM Software Control.
- [ ] Caméras et PC orateur branchés ; chaque entrée visible dans le Multiview.
- [ ] Sortie console → MIC 1 ; niveaux vérifiés avec l'ingénieur son de la salle.
- [ ] PC LinTO en Ethernet ; mise en veille, économiseur d'écran et notifications désactivés
      (macOS : mode Concentration ; Linux : Ne pas déranger).

**H-2 : LinTO Live**

- [ ] USB-C de l'ATEM branché, **puis** LinTO Live lancé.
- [ ] Connecté à l'instance LinTO ; la session du jour est visible dans la barre latérale.
- [ ] Caméra et micro *Blackmagic Design* sélectionnés ; aperçu caméra correct.
- [ ] Fenêtre de sortie ouverte, sur le vidéoprojecteur, en plein écran.

**H-1 : test de bout en bout**

- [ ] Session **de test** choisie, **Démarrer** : la barre d'état indique que LinTO reçoit le son.
- [ ] Quelqu'un parle au pupitre : sous-titres lisibles du fond de la salle, retard acceptable.
- [ ] Traduction et sous-titres croisés corrects ; QR code qui s'ouvre sur un téléphone.
- [ ] Débrancher puis rebrancher l'USB de l'ATEM : l'image de secours prend le relais, puis l'ATEM revient.
- [ ] **Arrêter**, puis sélectionner la **session du jour** (sans démarrer).
- [ ] PC de secours allumé, connecté, OBS prêt.

:::

## Appliquer la session préparée

1. Dans la barre latérale, **choisir la session du jour** (et non la session de test).
2. Vérifier dans le panneau de droite : langue des sous-titres, QR code, enregistrement ou
   diffusion cochés selon le contrat (ces deux réglages s'appliquent au **prochain** Démarrer).
3. Quelques minutes avant la première prise de parole : **Démarrer** (⌘↩ / Ctrl+Entrée).
   La pastille **REC** ou **EN LIGNE** confirme l'enregistrement ou la diffusion.
4. Garder le casque sur une oreille et un œil sur la barre d'état.

## Pendant l'événement

- **Pauses** : **Arrêter** (⌘. / Ctrl+.) coupe le son envoyé et les sous-titres **sans terminer**
  la session ; **Démarrer** la reprend, la transcription continue dans la même session.
  Arrêter aussi pendant une musique ou une vidéo sans paroles utiles.
- **Changement d'orateur sur un autre micro** : vérifier son niveau dans ATEM Software Control.
- **Transcription polluée** (test, propos hors micro à retirer) : *Effacer la transcription…*
  efface tout sur LinTO, y compris dans LinTO Studio. À utiliser seulement avant le début réel.
- **Changement de langue des sous-titres** : dans le panneau de droite, sans arrêter le direct.
- **Incident** : voir [Dépannage](#dépannage), et basculer sur un secours au bout de 2 minutes sans
  solution.

## Clôture

::: checklist

- [ ] **Arrêter** à la fin de la dernière intervention.
- [ ] **Exporter…** la transcription (SRT pour la vidéo, texte pour le client).
- [ ] Session ▸ **Terminer la session…** : la transcription et ses traductions deviennent un média
      dans LinTO Studio. **Définitif** : ne le faire qu'une fois sûr que l'événement est fini.
- [ ] Récupérer le fichier MKV (dossier Vidéos › LinTO Live) et le vérifier.
- [ ] Noter les incidents dans la fiche prestation.
- [ ] Débrancher, ranger, compter les câbles.

:::

# Sans LinTO Live (secours)

## Quand basculer

| Symptôme | Mode à utiliser |
|--------------------------------|----------------------------|
| LinTO Live ne démarre pas, plante en boucle, ou OBS embarqué ne se lance pas | **Secours A** sur le PC LinTO, ou mode nominal sur le PC de secours |
| PC LinTO hors service, pas de PC de secours avec OBS | **Secours B** avec n'importe quel ordinateur muni d'un navigateur |
| Plus de sortie HDMI utilisable sur le PC LinTO | **Secours B** |
| LinTO injoignable (réseau coupé, 4G comprise) | **Mode dégradé** |

Les secours A et B utilisent **la même session LinTO** que le mode nominal : la transcription
continue au même endroit, le QR code reste valable.

## Ce qui change pour la transcription

Sans LinTO Live, deux choses sont à faire à la main :

1. **Envoyer le son** à la session : soit depuis le navigateur, en démarrant la session dans
   LinTO Studio avec le micro de l'ordinateur (*Blackmagic Design*), si l'instance le propose ;
   soit avec **OBS**, en « diffusant » vers l'**adresse SRT** de la session (relevée la veille
   dans LinTO Studio, voir la [fiche prestation](#fiche-prestation)).
2. **Afficher les sous-titres** : la **page publique de la session** dans LinTO Studio, ouverte
   dans un navigateur, puis capturée (secours A) ou incrustée par l'ATEM (secours B).

::: note
Pendant la préparation, ouvrir la session du jour dans LinTO Studio sur le PC de secours, relever
son adresse SRT et son lien public, et faire un essai d'envoi du son en SRT avec OBS sur la
session de test. Cinq minutes la veille en font gagner trente le jour J.
:::

## Secours A : OBS et LinTO Studio

On refait avec un OBS Studio classique ce que LinTO Live fait seul : envoyer le son, capturer la
page des sous-titres et la poser sur l'image de l'ATEM. Le câblage est **identique au mode
nominal** : seul le logiciel du PC change.

### Matériel en plus

- OBS Studio 30 ou plus récent, installé et testé (macOS : autoriser *Caméra*, *Micro* et
  *Enregistrement de l'écran*).
- Google Chrome (ou Chromium).
- Sur macOS, la configuration toute prête du dépôt `linto-obs-setup` (scènes « LinTO Live »,
  « Salle seule », « LinTO plein écran »).

### Logiciels

![Logiciels du secours A : OBS fait ce que faisait LinTO Live](diagrams/logiciel-secours-a.svg)

Différences avec le mode nominal : OBS est ouvert et réglé à la main, et les sous-titres ne
viennent plus directement de LinTO mais d'une **capture de la fenêtre Chrome** qui affiche la
page publique de la session (pas de lissage, pas de réglage du nombre de lignes : on recadre).

### Entrées dans OBS

| Source OBS | Réglage |
|---------------|---------------------------------------------|
| Périphérique de capture vidéo | *Blackmagic Design* (programme de l'ATEM), 1920×1080, en plein canvas |
| Capture audio d'entrée | *Blackmagic Design* (son du programme de l'ATEM) |
| Rectangle de couleur | Noir à ~60 % d'opacité, en bas de l'image : bande de lisibilité |
| Capture de fenêtre | Fenêtre Chrome affichant la page publique de la session, **recadrée** (Alt / ⌥ + glisser les bords) sur la zone de texte et posée sur la bande |

### Envoi du son à LinTO

1. OBS › Paramètres › **Stream** : Service *Personnalisé*, Serveur = **adresse SRT de la session**
   (`srt://…`), clé de stream **vide**.
2. Paramètres › Audio : seule la *Capture audio d'entrée* (Blackmagic Design) est active ; couper
   l'audio du bureau, sinon les sons du système partent aussi vers LinTO.
3. **Démarrer le streaming** : dans LinTO Studio, la session passe en direct et le texte apparaît.

### Sorties

| Sortie | Comment |
|----------|--------------------------------------------------|
| Vidéoprojecteur | Clic droit sur l'aperçu › *Projecteur plein écran (aperçu)* › écran de la salle |
| Enregistrement | *Démarrer l'enregistrement* (indépendant du streaming vers LinTO) |
| Diffusion publique | Impossible en même temps : la seule sortie streaming d'OBS est prise par LinTO. Diffuser depuis l'ATEM (sans sous-titres). |
| Écran de régie | Inchangé : Multiview de l'ATEM |

::: warning
Ne jamais **réduire** la fenêtre Chrome des sous-titres (macOS arrête alors de la dessiner et la
capture se fige). Elle peut rester derrière d'autres fenêtres ou sur un autre écran.
:::

## Secours B : incrustation par l'ATEM

L'ATEM fait lui-même l'incrustation : un ordinateur quelconque affiche la page des sous-titres,
sa sortie HDMI entre dans l'ATEM, et une **incrustation en amont (Upstream Key) en mode DVE**
découpe la bande de texte et la pose en bas de l'image. Le vidéoprojecteur est alors branché
**sur la sortie HDMI de l'ATEM**.

![Câblage du secours B](diagrams/secours-atem.svg)

### Branchements de l'ATEM Mini Pro

Seules deux prises changent par rapport au mode nominal : **HDMI 4** reçoit l'ordinateur de
secours, **HDMI OUT** va au vidéoprojecteur.

![Face arrière de l'ATEM Mini Pro en secours B](diagrams/branchements-atem-secours-b.svg)

### Logiciels

![Logiciels du secours B : le navigateur affiche, l'ATEM incruste](diagrams/logiciel-secours-b.svg)

### Câblage et entrées

| Élément | Branchement |
|--------------------------|----------------------------------|
| Ordinateur de secours (sortie HDMI, en 1920×1080, **écran étendu**) | HDMI 4 de l'ATEM |
| Vidéoprojecteur | Sortie HDMI de l'ATEM, réglée sur **PGM** (programme), au lieu du Multiview |
| Son vers LinTO | USB-C de l'ATEM → ordinateur ; envoi par le navigateur ou par OBS (voir plus haut) |
| Écran de régie | Plus de Multiview : suivre le programme sur le vidéoprojecteur ou sur ATEM Software Control |

### Réglages de l'ATEM (ATEM Software Control)

1. Sur l'ordinateur, ouvrir la page publique de la session en plein écran sur l'écran relié à
   l'ATEM, police agrandie (⌘ + / Ctrl +) pour remplir la largeur.
2. Onglet *Switcher* › **Upstream Key** › type **DVE**, source de remplissage **HDMI 4**.
3. Régler le **masque** (haut, bas, gauche, droite) pour ne garder que les dernières lignes de
   texte, puis la **position** et la **taille** pour poser la bande en bas de l'image.
4. Activer la clé **ON AIR** : elle reste au-dessus de toutes les sources (caméras, diapositives).
5. Sortie HDMI de l'ATEM sur **PGM** (bouton du panneau).

::: note
Les réglages de la clé sont enregistrés dans la configuration de l'ATEM. Les préparer une fois
avec une page de test, puis enregistrer une configuration « Secours B » à côté de la configuration
nominale : le jour J, il suffit de la charger.
:::

### Sorties

| Sortie | Sous-titres |
|-------------------|-----------------------------------------|
| Vidéoprojecteur (HDMI de l'ATEM en PGM) | Oui |
| Diffusion par l'ATEM (Ethernet, ON AIR) | Oui : la clé fait partie du programme |
| Enregistrement par l'ATEM | Impossible tant que l'USB-C sert au son ; enregistrer côté plateforme de diffusion |

## Mode dégradé : sans réseau

LinTO injoignable : plus de sous-titres en direct, mais la transcription reste possible après
coup.

1. Revenir au câblage le plus simple : sortie HDMI de l'ATEM en **PGM** vers le vidéoprojecteur.
2. Débrancher l'ordinateur de l'USB-C et y brancher la **clé ou le disque USB** : **enregistrer
   par l'ATEM** (bouton REC). L'enregistrement contient le son du programme.
3. Prévenir l'organisateur que les sous-titres sont interrompus (un carton sur l'entrée HDMI 4
   peut l'annoncer au public).
4. Dès que le réseau revient : revenir au mode nominal sur la même session.
5. Après l'événement : importer l'enregistrement dans **LinTO Studio** (nouveau média) avec le
   même profil de transcription, puis livrer la transcription et les sous-titres SRT au client.

# Dépannage

| Symptôme | Cause probable | Action |
|----------------|---------------------|-----------------------|
| Pas de caméra *Blackmagic Design* dans LinTO Live | ATEM branché après le lancement, ou câble USB de charge seule | Rebrancher, relancer LinTO Live ; changer de câble. |
| Image noire dans la fenêtre de sortie | Entrée de l'ATEM perdue, ou source de secours sur un écran noir | Vérifier le Multiview ; la source de secours doit être une image. |
| La barre d'état dit que LinTO ne reçoit pas le son | UDP (SRT) bloqué par le réseau | Basculer le PC LinTO sur le routeur 4G/5G. |
| Le son arrive mais pas de sous-titres | Mauvais micro choisi, MIC 1 sur OFF, niveau trop bas | Écouter le retour au casque ; vérifier l'onglet Audio de l'ATEM. |
| Transcription médiocre | Réverbération, micro de caméra actif, musique | Couper les HDMI dans l'ATEM ; demander une sortie console sans effets. |
| Le son d'une vidéo projetée n'est pas transcrit | HDMI 3 sur OFF | Passer HDMI 3 en AFV ou ON le temps de la vidéo. |
| Sous-titres trop rapides / instables | Lissage sur « Direct » | Monter le lissage à 2–4 s. |
| Le QR code n'ouvre rien | Session non publique | Rendre la session publique dans LinTO Studio. |
| Envoi du son impossible, bouton grisé | Le compte n'est pas propriétaire ni Gestionnaire de réunion | Se connecter avec le compte propriétaire de la session. |
| Fenêtre de sortie sur le mauvais écran (Linux) | Session Wayland | La déplacer à la main, F11 ; préférer une session X11. |
| Capture Chrome figée (secours A) | Fenêtre Chrome réduite | La rouvrir, ne plus la réduire. |

# Fiche prestation

À remplir pour chaque prestation et à garder avec le matériel le jour J.

| Rubrique | Valeur |
|-----------------------------------------------|-------------|
| Événement, date, horaires | |
| Lieu, salle | |
| Contact organisateur (nom, téléphone) | |
| Contact technique de la salle (son, vidéo, réseau) | |
| Instance LinTO | `studio.linto.ai` |
| Compte utilisé (Gestionnaire de réunion) | |
| Organisation LinTO | |
| Session du jour (nom exact) | |
| Session de test (nom exact) | |
| Profil de transcription, langues, traductions | |
| Visibilité de la session | |
| Lien public de la session | |
| Adresse SRT de la session (secours) | |
| Affectation ATEM : HDMI 1 / 2 / 3 / 4 | |
| Source audio (console, micros) et niveau | |
| Sorties prévues (projecteur, enregistrement, diffusion, visio) | |
| Serveur de diffusion (clé : dans LinTO Live, jamais sur papier) | |
| Réseau : filaire / Wi-Fi / 4G, UDP testé le | |
| Incidents et remarques | |
