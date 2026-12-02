---
title: "Sous-titrer une conférence avec LinTO"
subtitle: "ATEM Mini Pro · LinTO Live · Jour J"
version: "Version 2.2"
date: "Décembre 2026"
lang: fr
---

# Matériel et logiciels

Mode par défaut : **LinTO Live**. En secours, avec le même matériel :
[sans LinTO Live](#sans-linto-live) (OBS + LinTO Studio) ou [sans réseau](#sans-réseau)
(enregistrement sur l'ATEM, transcription après).

## Matériel

| Qté | Élément |
|---|--------------------------------------------------|
| 1 | ATEM Mini Pro + alimentation 12 V |
| 1 | PC LinTO + chargeur |
| 1 | Adaptateur USB-C → HDMI + Ethernet (si le PC n'a pas ces prises) |
| 2 | Câbles USB-C données USB 3 (dont 1 de rechange) |
| 3 | Câbles HDMI : source → ATEM, PC → vidéoprojecteur (10 m), 1 de rechange |
| 1 | Câble audio jack 3,5 mm + adaptateurs selon la console |
| 1 | Isolateur de masse jack 3,5 mm (contre le ronflement) |
| 1 | Câble Ethernet |
| 1 | Casque |
| 1 | Multiprise |
| 1 | Clé USB exFAT (ou SSD USB-C), testée en REC sur l'ATEM |

## Logiciels

Installés sur le PC LinTO et testés avant la prestation.

| Logiciel | Sert à | Après l'installation |
|---------------------|---------------------------|---------------------------------------------|
| ATEM Software Control | Réglages audio de l'ATEM | Paquet *ATEM Switchers* (site Blackmagic Design). Vérifier que l'ATEM est détecté en USB. |
| LinTO Live | Sessions, sous-titres, sorties | Se connecter (compte au rôle **Gestionnaire de réunion**). macOS : autoriser *Caméra* et *Micro*. |
| OBS Studio 30+ | Secours : flux SRT vers LinTO, sorties | macOS : autoriser *Caméra*, *Micro* et *Enregistrement de l'écran*. |
| Google Chrome | LinTO Studio, page publique de la session | Se connecter une fois à LinTO Studio. |

# Branchements {.page}

![](diagrams/branchements.svg)

## À demander au lieu

| Besoin | Détail |
|-------------------------|---------------------------------------------|
| Source vidéo | Sortie **HDMI** propre (sans menus), 1080p max, veille désactivée |
| Son | Départ **voix** de la console (sans musique), ou micro direct, en **jack 3,5 mm** |
| Vidéoprojecteur | Entrée **HDMI** à 10 m max du PC (au-delà : HDMI actif ou liaison du lieu) |
| Réseau | Prise **Ethernet** avec Internet, **UDP sortant** autorisé |
| Électricité | Une prise secteur à la régie |

**Ordre :** ATEM sous tension → source sur HDMI 1, son sur MIC 1 → Ethernet, vidéoprojecteur et
casque sur le PC → USB-C de l'ATEM au PC, **en direct** (sans hub) → lancer LinTO Live.

# La veille : préparer LinTO Live {.page}

![](diagrams/logiciel-linto-live.svg)

Avec le compte LinTO qui lancera le direct (sinon *Démarrer* reste grisé).

## 1. Régler l'ATEM {#reglages-atem}

Dans **ATEM Software Control**, onglet Audio :

| Entrée | Réglage |
|-------------|--------------------------------------------|
| MIC 1 | **ON**. *Line* si console, *Mic* si micro direct (niveau réglé sur place). |
| HDMI 1 | **OFF** (sauf si la source a un son à transcrire). |

*Fichier › Enregistrer l'état de démarrage* : l'ATEM garde ces réglages, même sans PC.

## 2. Créer les sessions {#sessions}

Dans LinTO Live : **Nouvelle session…** (⌘N / Ctrl+N). Créer la session du jour et une **session de test**.

| Champ | Choix |
|-------------------|------------------------------------------|
| Nom | `AAAA-MM-JJ Événement Salle` |
| Profil de transcription | Langue parlée dans la salle |
| Traductions | Langues demandées |
| Sous-titres croisés | Salle bilingue uniquement |
| Visibilité | **Public** pour le QR code |

## 3. Régler LinTO Live {#reglages-linto-live .page}

| Réglage | Valeur |
|---------------------|-----------------------------|
| Caméra | *Blackmagic Design* |
| Micro | *Blackmagic Design* |
| Écouter le retour audio | Oui, au casque |
| Taille des sous-titres | Grande |
| Nombre de lignes | 2 |
| Lissage | 2 à 4 s |
| QR code | Oui |

## 4. Choisir les sorties {#sorties}

| Sortie | Comment |
|-------------------|----------------------------------------------------|
| Vidéoprojecteur | Fenêtre de sortie (⌘1 / Ctrl+1) sur le vidéoprojecteur, clic droit › *Plein écran* |
| Sous-titres seuls | Fenêtre de sous-titres, par-dessus des diapositives |
| Enregistrement | *Enregistrer le direct* |
| Diffusion | *Diffuser en ligne* (pas en même temps que l'enregistrement) |
| Visio | *Caméra virtuelle* |

## 5. Vérifier

::: checklist

- [ ] Test avec la session de test : sous-titres affichés.
- [ ] **Lien public** et **adresse SRT** des deux sessions (LinTO Studio) notés dans la [fiche](#fiche-prestation).
- [ ] OBS prêt pour le [secours](#sans-linto-live) (étapes 2 et 3), testé avec la session de test.
- [ ] Clé USB : un enregistrement test sur l'ATEM se relit sur le PC.

:::

# Jour J {.page}

::: checklist

**Mise en place** (arriver 1 h avant)

- [ ] [Branchements](#branchements) faits dans l'ordre.
- [ ] PC sur secteur, veille, notifications et mises à jour désactivées.
- [ ] Écrans en mode **étendu** (pas recopie).

**Test**

- [ ] Son réel de la régie : crêtes MIC 1 vers −12 dB (ATEM Software Control), net au casque.
- [ ] Fenêtre de sortie en plein écran sur le vidéoprojecteur.
- [ ] Session **de test** › **Démarrer** : sous-titres lisibles du fond de la salle, puis **Arrêter**.

**Direct**

- [ ] Choisir la **session du jour**.
- [ ] *Enregistrer le direct* (copie de secours), sauf si diffusion.
- [ ] **Démarrer** (⌘↩ / Ctrl+Entrée) avant la première prise de parole.
- [ ] Pauses : *Arrêter*, puis *Démarrer* **avant la reprise**.

**Fin**

- [ ] **Arrêter** (⌘. / Ctrl+.).
- [ ] **Exporter…** la transcription.
- [ ] Session › **Terminer la session…** (définitif : la transcription passe dans LinTO Studio).

:::

# Dépannage

| Problème | Solution |
|-------------------------|---------------------------------------------|
| *Blackmagic Design* absent des listes | ATEM branché en direct, relancer LinTO Live. Sinon, câble USB-C de rechange. |
| Pas de son au casque | MIC 1 sur ON, micro *Blackmagic Design* choisi. Sinon, demander à la régie. |
| Son au casque, pas de sous-titres | Réseau : Internet ou UDP sortant bloqué (contact technique salle). |
| Ronflement | Isolateur de masse sur l'audio, ATEM et PC sur la même multiprise. |
| Rien sur le vidéoprojecteur | Bonne entrée HDMI, écrans en mode étendu, ⌘1 / Ctrl+1. |
| Transcription de mauvaise qualité | Départ voix seule de la régie, HDMI 1 sur OFF. |
| Sous-titres instables | Monter le lissage. |
| QR code inutilisable | Rendre la session publique. |
| *Démarrer* grisé | Se connecter avec le compte propriétaire de la session. |

# Secours {.page}

| Situation | Faire |
|-------------------------|---------------------------------------------|
| Sous-titres arrêtés en direct | *Arrêter* › *Démarrer*. Pas repartis en 1 min : [sans LinTO Live](#sans-linto-live). |
| LinTO Live planté ou sans ATEM | Une seule relance, puis [sans LinTO Live](#sans-linto-live). |
| Réseau coupé ou UDP bloqué | Pas revenu en 2 min : [sans réseau](#sans-réseau). Prévenir l'organisateur. |

## Sans LinTO Live

Mêmes branchements. OBS remplace LinTO Live, préparé la veille.

![](diagrams/logiciel-secours.svg)

1. **Quitter LinTO Live** (libère l'ATEM) sans terminer la session.
2. **Chrome** : ouvrir le lien public de la session du jour. Ne pas réduire la fenêtre.
3. **Sources OBS** :
   - *Périphérique de capture vidéo* : *Blackmagic Design*, plein cadre ;
   - *Capture audio d'entrée* : *Blackmagic Design*, seule source active dans le mélangeur audio ;
   - *Capture de fenêtre* (macOS : *Capture d'écran macOS*) : Chrome, recadrée (⌥/Alt + glisser), en bas.
4. **Paramètres › Stream** : service *Personnalisé*, serveur = **adresse SRT** de la session du jour, clé vide.
5. **Démarrer le streaming** : les sous-titres apparaissent dans Chrome.
6. **Vidéoprojecteur** : clic droit sur l'aperçu › *Projecteur plein écran*.
7. **Démarrer l'enregistrement** (copie de secours). À la fin : tout arrêter, terminer la session dans LinTO Studio.

## Sans réseau

1. **USB-C de l'ATEM** : débrancher le PC, brancher la clé USB.
2. **HDMI OUT de l'ATEM** → vidéoprojecteur (câble du PC), *VIDEO OUT* sur **PGM** (pas M/V).
3. **REC** sur l'ATEM avant la première prise de parole, **STOP** à la fin.
4. Après l'événement : importer l'enregistrement dans **LinTO Studio**.

# Fiche prestation {.page}

| Rubrique | Valeur |
|-------------------------|---------------------------------------------|
| Événement, date, horaires | |
| Heure d'arrivée | |
| Lieu, salle, accès régie | |
| Contact organisateur | |
| Contact technique salle | |
| Compte LinTO | |
| Langues, traductions | |
| Session du jour : lien public | |
| Session du jour : adresse SRT | |
| Session de test : lien public | |
| Session de test : adresse SRT | |
| Source vidéo (HDMI 1) | |
| Son (MIC 1) | |
| Sorties prévues | |
| Réseau (UDP testé ?) | |
| Remarques, incidents | |
