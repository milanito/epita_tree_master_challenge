from tree_utils import BinTree, display_tree, Queue

### EXERCICE 7 : get_kinship
'''
CONSIGNE : Distance entre x et y s'ils sont sur la même branche, sinon -1.
'''

def get_kinship(B, x, y):
    # Ton code ici
    pass

if __name__ == '__main__':
    # Arbre de test inspiré du partiel 2023
    t = BinTree(5, BinTree(2, BinTree(-1, BinTree(4)), BinTree(0, None, BinTree(11))), BinTree(12, None, BinTree(1, BinTree(-2, None, BinTree(15)))))
    print('--- VISUALISATION ---')
    display_tree(t)
    print('Résultat test:', get_kinship(t, 12, 15))
