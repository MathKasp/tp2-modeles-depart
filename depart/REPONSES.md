# TP 2 · Réponses

Binôme :

## Question 1
1. Que se passe-t-il si l'on modifie models.py sans lancer migrate ?

Si l'on modifie `models.py` sans lancer `migrate`, les changements ne seront pas appliqués à la base de données. Django ne saura pas que des modifications ont été apportées aux modèles, et les tables de la base de données resteront inchangées.

## Question 2
2. Vous avez empêché la suppression d'une catégorie utilisée. Que se serait-il passé avec CASCADE ?

Si l'on avait utilisé `CASCADE` pour la suppression d'une catégorie utilisée, la suppression de cette catégorie aurait entraîné la suppression automatique de tous les objets liés à cette catégorie dans la base de données.

## Question 3
3. Quelles vues avez-vous dû modifier pour passer à la base de données ? Pourquoi si peu ?

j'ai dû modifier principalement les vues qui interagissent directement avec les modèles pour récupérer ou manipuler les données, que les parties qui nécessitent un accès direct à la base de données ont besoin d'être ajustées.

## Question 4
4. Retirezselect_related de filtrer et relancez les tests de la partie B. Combien de requêtes l'API exécute-t-elle pour 9 matériels ? Expliquez ce nombre.

pour 9 matériels, l'API exécute 10 requêtes : une requête pour récupérer les matériels et 9 requêtes supplémentaires pour récupérer les catégories associées à chaque matériel. django effectue une requête séparée pour chaque relation étrangère, ce qui entraîne un nombre de requêtes proportionnel au nombre d'objets récupérés.

## Question 5
5. À quel moment la requête de filtrer() part-elle vers la base ?

La requête de filtrer() part vers la base de données au moment où elle est évaluée, cad lorsque les résultats sont effectivement nécessaires

## Question 6
6. La contrainte de C.2 est dans la base. Pourquoi ne pas se contenter de vérifier dans la vue ?

Afin de garantir l'intégrité des données, cela permet d'éviter les incohérences et les erreurs si d'autres parties du code ou des utilisateurs interagissent directement avec la base de données sans passer par la vue.

## Question 7
7. Pourquoi une contrainte de ce type ne peut-elle pas interdire deux réservations qui se chevauchent ?

car une contrainte de base de données ne peut pas vérifier les conditions complexes comme le chevauchement des plages horaires

## Question 8


## Question 9


## Question 10


## Question 11
