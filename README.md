# 🌳 EPITA : Master des Arbres Binaires (SUP S2)

Ce labo d'entraînement est conçu pour te préparer aux partiels en respectant les contraintes réelles des sujets.

## 📜 Règles d'Or (Annexes de Partiels)
* **Classe BinTree** : Utilise uniquement `B.key`, `B.left`, et `B.right`.
* **Arbre Vide** : Toujours représenté par `None`.
* **Files (Queue)** : Pour les parcours largeur, utilise `enqueue(e)`, `dequeue()` et `isempty()`.
* **Manipulation des Listes** : Seules `append()`, `len()` et `range()` sont autorisées.
* **⚠️ INTERDIT** : Aucun opérateur (`+`, `*`, `==`) n'est autorisé sur les listes.

## 💡 Tips & Hints
* **DFS (Profondeur)** : Utilise la récursion. Cas de base : `if B is None: return ...`.
* **BFS (Largeur)** : Utilise la classe `Queue`. Idéal pour les calculs par niveau.
* **Optimisation** : Ne parcours pas l'arbre deux fois si tu peux le faire en une seule !

## 🛠 Commandes
* **Lancer un exercice** : `python3 ex1.py`
* **Vérifier ta progression** : `python3 check.py`
