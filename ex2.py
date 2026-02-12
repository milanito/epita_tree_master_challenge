from tree_utils import BinTree, display_tree, Queue

### EXERCICE 2 : get_leaf_list
'''
CONSIGNE : Retourne la liste des clés des feuilles. Interdiction du '+' sur les listes.
'''

def get_leaf_list(B):
    # Ton code ici
    pass

if __name__ == '__main__':
    # Arbre de test inspiré du partiel 2023
    t = BinTree(5, BinTree(2, BinTree(-1, BinTree(4)), BinTree(0, None, BinTree(11))), BinTree(12, None, BinTree(1, BinTree(-2, None, BinTree(15)))))
    print('--- VISUALISATION ---')
    display_tree(t)
    print('Résultat test:', get_leaf_list(t))
