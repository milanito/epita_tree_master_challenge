from tree_utils import BinTree, display_tree, Queue

### EXERCICE 5 : get_node
'''
CONSIGNE : Retourne la clé du n-ième nœud au niveau lvl (base 0).
'''

def get_node(B, lvl, n):
    # Ton code ici
    pass

if __name__ == '__main__':
    # Arbre de test inspiré du partiel 2023
    t = BinTree(5, BinTree(2, BinTree(-1, BinTree(4)), BinTree(0, None, BinTree(11))), BinTree(12, None, BinTree(1, BinTree(-2, None, BinTree(15)))))
    print('--- VISUALISATION ---')
    display_tree(t)
    print('Résultat test:', get_node(t, 2, 2))
