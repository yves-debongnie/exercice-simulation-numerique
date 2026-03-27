# Simulation numérique d’un système masse-ressort amorti

Ce projet implémente et analyse la résolution numérique d’un système masse-ressort amorti en une dimension.

L’objectif est de :

* modéliser un système physique à partir d’une équation différentielle du second ordre
* implémenter des méthodes numériques de résolution (Euler, Runge-Kutta 4)
* analyser la stabilité des méthodes et les régimes dynamiques du système

## Équation du modèle

Le système étudié est décrit par l’équation suivante :

m x'' + μ x' + k x = 0

## Résultats

Les résultats incluent :

* une mise en évidence de l’instabilité de la méthode d’Euler pour des pas de temps trop grands
* une comparaison entre les méthodes d’Euler et de Runge-Kutta (RK4)
* une étude de la convergence des méthodes numériques
* l’identification des différents régimes du système (oscillant amorti, apériodique, critique)
* une cartographie des régimes en fonction des paramètres (μ, k)

---

## Accéder aux résultats

Les résultats sont documentés sous forme de notebooks Quarto.

Ils peuvent être :

* soit compilés en un site web local
* soit consultés directement via les fichiers source

### Consultation directe

Ouvrir les fichiers suivants :

* `modele.qmd`
* `methodes.qmd`
* `analyse.qmd`

### Génération du site web

Pour générer le site, installer le gestionnaire de paquets `uv` :
https://docs.astral.sh/uv/getting-started/

Puis exécuter la ligne de commande suivante :

```
uv run quarto render
```

Le site sera disponible dans le dossier `site/`.
Ouvrir `site/modele.html` dans un navigateur.
