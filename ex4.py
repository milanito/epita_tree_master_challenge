from tree_utils import BinTree, display_tree, Queue

### EXERCICE 4 : is_increasing
'''
CONSIGNE : Vérifie si chaque niveau a strictement plus de nœuds que le précédent.
'''

def is_increasing(B):
    # Ton code ici
    pass

if __name__ == '__main__':
    # Arbre de test inspiré du partiel 2023
    t = BinTree(5, BinTree(2, BinTree(-1, BinTree(4)), BinTree(0, None, BinTree(11))), BinTree(12, None, BinTree(1, BinTree(-2, None, BinTree(15)))))
    print('--- VISUALISATION ---')
    display_tree(t)
    print('Résultat test:', is_increasing(t))
