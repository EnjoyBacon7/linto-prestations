---
title: "Sous-titrer une conférence avec LinTO"
subtitle: "ATEM Mini Pro · LinTO Live · jour J"
version: "Version 2.0"
date: "Novembre 2026"
lang: fr
---

# Principe

Une source vidéo et une source audio entrent dans l'**ATEM Mini Pro**. L'ATEM les envoie en USB-C
au **PC LinTO**. **LinTO Live** envoie le son à LinTO et affiche la vidéo sous-titrée sur le
vidéoprojecteur.

| Mode | Quand |
|-----------------------|-----------------------------------------|
| **LinTO Live** | Toujours en premier |
| **Sans LinTO Live** : OBS + LinTO Studio | LinTO Live ne fonctionne pas |
| **Sans réseau** | LinTO injoignable : on enregistre, on transcrit après |

::: note
LinTO ne transcrit que le son qu'il reçoit. Un bon son = une bonne transcription.
:::

# Matériel

| Qté | Élément |
|---|--------------------------------------------------|
| 1 | ATEM Mini Pro + alimentation 12 V |
| 1 | PC LinTO : Mac Apple Silicon ou Ubuntu 24.04+, LinTO Live et OBS installés |
| 1 | Câble USB-C, USB 3 (données) |
| 2 | Câbles HDMI : source → ATEM, PC → vidéoprojecteur (+ adaptateur USB-C → HDMI si besoin) |
| 1 | Câble audio vers jack 3,5 mm stéréo (+ adaptateurs XLR / jack 6,35) |
| 1 | Casque |
| 1 | Câble Ethernet (+ adaptateur USB-C → RJ45) |
| 1 | Routeur 4G/5G (secours réseau) |
| 1 | Clé USB exFAT (mode sans réseau) |
| 1 | Multiprise |

**Réseau :** le son part vers LinTO en **SRT (UDP)**. Vérifier que le réseau du lieu laisse passer
l'UDP sortant ; sinon, routeur 4G/5G.

# Branchements

![Branchements : prises grisées = non utilisées](diagrams/branchements.svg)

| De | Vers | Câble |
|-------------------|-------------------|----------------------|
| Caméra ou PC orateur | ATEM **HDMI 1** | HDMI |
| Console ou micro | ATEM **MIC 1** | jack 3,5 mm |
| ATEM **USB-C** | PC LinTO | USB-C, USB 3 |
| PC LinTO | Vidéoprojecteur | HDMI |
| PC LinTO | Internet | Ethernet |

**Ordre :** ATEM sous tension → HDMI 1 et MIC 1 → USB-C vers le PC → lancer LinTO Live.

# Logiciels

![LinTO Live pilote un OBS embarqué et invisible](diagrams/logiciel-linto-live.svg)

- LinTO Live reçoit l'image et le son de l'ATEM (*Blackmagic Design*).
- Le son part vers LinTO ; les sous-titres reviennent et sont incrustés sur l'image.
- Sorties : vidéoprojecteur, enregistrement ou diffusion, caméra virtuelle.

# Réglages

## ATEM Mini Pro

Dans **ATEM Software Control**, onglet Audio :

| Entrée | Réglage |
|-------------|--------------------------------------------|
| MIC 1 | **ON**. *Line* si console, *Mic* si micro direct. Crêtes vers −12 dB. |
| HDMI 1 | **OFF** (sauf si la source a un son à transcrire). |

Enregistrer la configuration (*Fichier › Enregistrer sous…*) pour la recharger le jour J.

## LinTO Live

| Réglage | Valeur |
|---------------------|-----------------------------|
| Caméra | *Blackmagic Design* |
| Micro | *Blackmagic Design* |
| Écouter le retour audio | Oui, au casque |
| Taille des sous-titres | Grande |
| Nombre de lignes | 2 |
| Lissage | 2 à 4 s |
| QR code | Oui (session publique uniquement) |
| Source de secours | Logo de l'événement |

## Sorties

| Sortie | Comment |
|-------------------|----------------------------------------------------|
| Vidéoprojecteur | Fenêtre de sortie (⌘1 / Ctrl+1) sur l'écran de la salle, clic droit › *Plein écran* |
| Sous-titres seuls | Bouton sous-titres : bande à poser par-dessus des diapositives |
| Enregistrement | *Enregistrer le direct* (MKV, sous-titres incrustés) |
| Diffusion | *Diffuser en ligne* (RTMP). Exclut l'enregistrement |
| Visio | *Caméra virtuelle* (« OBS Virtual Camera ») |
| Transcription | Après *Arrêter* : *Exporter…* (texte, SRT, WebVTT) |

# Préparer la transcription

À faire **la veille au plus tard**, sur le compte utilisé le jour J
(rôle **Gestionnaire de réunion**).

Dans LinTO Live : **Nouvelle session…** (⌘N / Ctrl+N).

| Champ | Choix |
|-------------------|------------------------------------------|
| Nom | `AAAA-MM-JJ Événement Salle` |
| Profil de transcription | Langue parlée dans la salle |
| Traductions | Langues demandées |
| Sous-titres croisés | Salle bilingue uniquement |
| Visibilité | **Public** pour le QR code |

::: checklist

- [ ] Session du jour créée, plus une **session de test**.
- [ ] Réglages LinTO Live faits (voir [Réglages](#linto-live)).
- [ ] Test complet avec la session de test : son envoyé, sous-titres affichés.
- [ ] Noter le **lien public** et l'**adresse SRT** de la session (LinTO Studio) : utiles sans LinTO Live.

:::

# Jour J {.page}

::: checklist

**Installation**

- [ ] Branchements (voir [Branchements](#branchements)), configuration ATEM rechargée.
- [ ] PC sur secteur, en Ethernet ; veille et notifications désactivées.

**Test**

- [ ] LinTO Live : caméra et micro *Blackmagic Design*, fenêtre de sortie en plein écran.
- [ ] Session **de test** › **Démarrer** : la barre d'état confirme que LinTO reçoit le son.
- [ ] Parler au micro : sous-titres lisibles du fond de la salle.
- [ ] **Arrêter**.

**Direct**

- [ ] Choisir la **session du jour**.
- [ ] **Démarrer** (⌘↩ / Ctrl+Entrée) avant la première prise de parole.

**Fin**

- [ ] **Arrêter** (⌘. / Ctrl+.).
- [ ] **Exporter…** la transcription.
- [ ] Session › **Terminer la session…** (définitif : la transcription devient un média dans LinTO Studio).

:::

**Pauses :** *Arrêter* puis *Démarrer* ; la session continue.

# Sans LinTO Live {.page}

Mêmes branchements. OBS remplace LinTO Live, la page publique de la session fournit les
sous-titres.

![OBS envoie le son à LinTO et capture la page des sous-titres](diagrams/logiciel-secours.svg)

## OBS

1. **Chrome** : ouvrir le lien public de la session. Ne pas réduire la fenêtre.
2. **Sources OBS** :
   - *Périphérique de capture vidéo* : *Blackmagic Design*, plein cadre ;
   - *Capture audio d'entrée* : *Blackmagic Design* (couper l'audio du bureau) ;
   - *Capture de fenêtre* : Chrome, recadrée sur le texte (⌥ / Alt + glisser), en bas de l'image.
3. **Paramètres › Stream** : service *Personnalisé*, serveur = **adresse SRT** de la session, clé vide.
4. **Démarrer le streaming** : la transcription apparaît dans Chrome.
5. **Vidéoprojecteur** : clic droit sur l'aperçu › *Projecteur plein écran*.
6. **Enregistrement** si besoin : *Démarrer l'enregistrement*.

## Sans réseau

1. Débrancher le PC de l'USB-C de l'ATEM, brancher la **clé USB** à la place.
2. **Sortie HDMI de l'ATEM** → vidéoprojecteur (vidéo sans sous-titres).
3. **REC** sur l'ATEM.
4. Après l'événement : importer l'enregistrement dans **LinTO Studio** pour le transcrire.

# Dépannage {.page}

| Problème | Solution |
|-------------------------|---------------------------------------------|
| Pas de *Blackmagic Design* | Brancher l'ATEM, puis relancer LinTO Live. Changer de câble USB. |
| LinTO ne reçoit pas le son | UDP bloqué : passer en 4G/5G. |
| Son reçu, pas de sous-titres | Vérifier MIC 1 sur ON et le micro choisi ; écouter au casque. |
| Transcription mauvaise | Micro plus près, HDMI 1 sur OFF, pas de musique. |
| Sous-titres instables | Monter le lissage. |
| QR code inutilisable | Rendre la session publique. |
| Envoi du son grisé | Se connecter avec le compte propriétaire de la session. |

# Fiche prestation {.page}

| Rubrique | Valeur |
|-------------------------|---------------------------------------------|
| Événement, date, horaires | |
| Lieu, salle | |
| Contact organisateur | |
| Contact technique salle | |
| Compte LinTO | |
| Session du jour | |
| Session de test | |
| Langues, traductions | |
| Lien public | |
| Adresse SRT | |
| Source vidéo (HDMI 1) | |
| Source audio (MIC 1) | |
| Sorties prévues | |
| Réseau (UDP testé ?) | |
| Remarques | |
