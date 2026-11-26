# 2026A-PR02

## Description

Cette application permet à l'utilisateur de dessiner une lettre de l'aphabet dans une interfasce de canvas et il prédit laquelle des 26 lettres a été dessinée. Le modèle est entrainé avec un réseau de neurones MLP à partir d'un jeu de données qui contient des images de 30 x 30 pixels.

Les fonctions principales de l'application sont:

- Entrainer le modèle pour qu'il reconnaisse les alphabets
- Dessiner une lettre sur l'interface de Pygame
- Prédire ou éffacer le dessin
- Afficher la lettre prédit par le modèle
- Conserver et montrer une historique des lettres prédites
- Afficher une graphe qui contient les cinq prédictions les plus probables

## Fonctionnement du modèle

Le modèle est un "MLPClassifier", un perceptron multicouche, de scikit-learn. Les données sont réparties en deux ensemble: 80% pour l'entrainement du modele et 20% pour les tests. Les valeurs des données sont normalisées entre 0 et 1 avant l'entrainement. Il y a un "DummyClassifier" qui est d'abord entrainé pour la référence afin de le comparer au modèle principal. Il défiit le niveau de précision minimal que le modèle principal doit dépasser. Ensuite, le modèle "MLPClassifier" a deux couches cachées de 768 et 384 neurones. Il utilise la fonction d'activation de "tanh" et l'optimiseur "Adam". Le modèle est configuré pour un maximum de 500 itérations et il contient un arrêt précoce pour éviter le surapprentissage. Une fois le modèle est entrainé, les infomations sont stockés dans le fichier `trained_model.pkl` pour permettant par ensuite à l'interface de le charger pour effectuer des prédictions. Enfin, une matrice de confusion est générée avec Matplotlib pour visualiser quelles lettres le modèle a tendance à confondre. 

La prédiction se passe par les étapes suivantes:

1. Convertir la zone dessinée en niveaux de gris
2. Recadrer et transposer la matrice de dessin
3. Normaliser les valeurs de pixels
4. Centrer le dessin dans une matrice de 30 x 30
5. Le dessin est donné au modèle pour le faire prédire

## Installation

(À COMPLETER)

## Utilisation

Pour lancer le menu principal:

```powershell
python src/main.py
```

Trois options sont proposées:

1. **Entraîner l'IA** — entraîne le modèle MLPClassifier, affiche la matrice de confusion et sauvegarde le modèle.
2. **Ouvrir l'interface utilisateur** — ouvre l'application de dessin.
3. **Générer le graphe d'exploration** — crée un histogramme de la distribution des lettres.

OU, appuyez simplement sur Entrée à l'écran de sélection pour ouvrir directement l'interface utilisateur.

Dans l'interface, dessinez une lettre sur le canvas blanc, puis utilisez les boutons :

- **Prédire** pour prédire la lettre;
- **Effacer** pour effacer le canvas;
- **Quitter** pour fermer l'application.

Si aucun modèle entraîné n'est trouvé au démarrage de l'interface, l'application lance automatiquement l'entraînement.

## Fichers générés

Les résultats sont enregistrés dans le dossier `out/`:

- `trained_model.pkl` contient le modèle entraîné;
- `prediction_history.json` contient l'historique des lettres prédites;
- `exploration_graph.png` contient le graphique de distribution du jeu de données.

## Jeu de données

Le fichier "dataset.csv" contient 11960 lignes où chaque lettre d'alphabet a 460 lignes de donnée (460 x 26 = 11960). Chaque ligne contient 901 colonnes où les premiers 900 colonnes représentent une image de 30 x 30 pixels, suivies d'une étiquette qui corresponde à une lettre de l'alphabet.

Les étiquettes sont des valeurs de 1 à 26 qui représentent respectivement une lettre de A à Z.

## Auteurs

- Jialun Cao (Kaigyng)
- Junyi Zhang (Plastikup)

## Attributions

Le jeu de données *Letters of the Alphabet* est licensé sous la [Licence Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Elle est disponible sous [https://data.mendeley.com/datasets/cffdt26cw6/1](https://data.mendeley.com/datasets/cffdt26cw6/1).

