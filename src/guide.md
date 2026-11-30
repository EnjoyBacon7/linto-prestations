---
title: "Sous-titrer une conférence avec LinTO"
subtitle: "ATEM Mini Pro · LinTO Live · jour J"
version: "Version 2.1"
date: "Novembre 2026"
lang: fr
---

# Principe

L'ATEM Mini Pro envoie l'image et le son à **LinTO Live**, qui affiche la vidéo sous-titrée.

![](diagrams/logiciel-linto-live.svg)

| Mode | Quand |
|-----------------------|-----------------------------------------|
| **LinTO Live** | Par défaut |
| **Sans LinTO Live** | LinTO Live ne fonctionne pas : OBS + LinTO Studio |
| **Sans réseau** | LinTO injoignable : enregistrer, transcrire après |

# Matériel

| Qté | Élément |
|---|--------------------------------------------------|
| 1 | ATEM Mini Pro + alimentation 12 V |
| 1 | PC LinTO |
| 1 | Câble USB-C (USB 3) |
| 2 | Câbles HDMI |
| 1 | Câble audio jack 3,5 mm (+ adaptateurs selon la console) |
| 1 | Câble Ethernet |
| 1 | Casque |
| 1 | Clé USB exFAT (sans réseau) |
| 1 | Multiprise |

**Réseau :** le lieu doit autoriser l'UDP sortant (envoi du son à LinTO).

# Branchements

![Prises grisées : non utilisées](diagrams/branchements.svg)

**Ordre :** ATEM sous tension → HDMI 1 et MIC 1 → USB-C vers le PC → lancer LinTO Live.

# Réglages {.page}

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

## Sorties

| Sortie | Comment |
|-------------------|----------------------------------------------------|
| Vidéoprojecteur | Fenêtre de sortie (⌘1 / Ctrl+1) sur l'écran de la salle, clic droit › *Plein écran* |
| Sous-titres seuls | Fenêtre de sous-titres, par-dessus des diapositives |
| Enregistrement | *Enregistrer le direct* |
| Diffusion | *Diffuser en ligne* (pas en même temps que l'enregistrement) |
| Visio | *Caméra virtuelle* |

# Préparer la transcription {.page}

La veille, avec le compte du jour J (rôle **Gestionnaire de réunion**).
Dans LinTO Live : **Nouvelle session…** (⌘N / Ctrl+N).

| Champ | Choix |
|-------------------|------------------------------------------|
| Nom | `AAAA-MM-JJ Événement Salle` |
| Profil de transcription | Langue parlée dans la salle |
| Traductions | Langues demandées |
| Sous-titres croisés | Salle bilingue uniquement |
| Visibilité | **Public** pour le QR code |

::: checklist

- [ ] Session du jour et **session de test** créées.
- [ ] [Réglages](#linto-live) LinTO Live faits.
- [ ] Test avec la session de test : sous-titres affichés.
- [ ] **Lien public** et **adresse SRT** de la session (LinTO Studio) notés dans la [fiche](#fiche-prestation).

:::

# Jour J {.page}

::: checklist

**Installation**

- [ ] [Branchements](#branchements) faits, configuration ATEM rechargée.
- [ ] PC sur secteur, veille et notifications désactivées.

**Test**

- [ ] Fenêtre de sortie en plein écran sur le vidéoprojecteur.
- [ ] Session **de test** › **Démarrer** › parler au micro : sous-titres lisibles du fond de la salle.
- [ ] **Arrêter**.

**Direct**

- [ ] Choisir la **session du jour**.
- [ ] **Démarrer** (⌘↩ / Ctrl+Entrée) avant la première prise de parole.

**Fin**

- [ ] **Arrêter** (⌘. / Ctrl+.).
- [ ] **Exporter…** la transcription.
- [ ] Session › **Terminer la session…** (définitif : la transcription passe dans LinTO Studio).

:::

**Pauses :** *Arrêter* puis *Démarrer* ; la session continue.

# Dépannage

| Problème | Solution |
|-------------------------|---------------------------------------------|
| Pas de *Blackmagic Design* | Brancher l'ATEM, relancer LinTO Live. Sinon, changer de câble USB. |
| Pas de sous-titres | Écouter au casque : MIC 1 sur ON, bon micro choisi. Sinon, réseau : UDP bloqué. |
| Transcription mauvaise | Micro plus près, HDMI 1 sur OFF. |
| Sous-titres instables | Monter le lissage. |
| QR code inutilisable | Rendre la session publique. |
| *Démarrer* grisé | Se connecter avec le compte propriétaire de la session. |

# Secours {.page}

## Sans LinTO Live

Mêmes branchements. OBS remplace LinTO Live.

![](diagrams/logiciel-secours.svg)

1. **Chrome** : ouvrir le lien public de la session. Ne pas réduire la fenêtre.
2. **Sources OBS** :
   - *Périphérique de capture vidéo* : *Blackmagic Design*, plein cadre ;
   - *Capture audio d'entrée* : *Blackmagic Design* (couper l'audio du bureau) ;
   - *Capture de fenêtre* : Chrome, recadrée sur le texte (⌥ / Alt + glisser), en bas de l'image.
3. **Paramètres › Stream** : service *Personnalisé*, serveur = **adresse SRT** de la session, clé vide.
4. **Démarrer le streaming** : les sous-titres apparaissent dans Chrome.
5. **Vidéoprojecteur** : clic droit sur l'aperçu › *Projecteur plein écran*.
6. **Enregistrement** si besoin : *Démarrer l'enregistrement*.

## Sans réseau

1. **USB-C de l'ATEM** : remplacer le PC par la clé USB.
2. **HDMI OUT de l'ATEM** → vidéoprojecteur (sans sous-titres).
3. **REC** sur l'ATEM.
4. Après l'événement : importer l'enregistrement dans **LinTO Studio**.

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
