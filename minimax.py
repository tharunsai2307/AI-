
def minimax(depth, node, maximizing):
    if depth == 2:
        return tree[node]

    if maximizing:
        return max(minimax(depth+1, node*2, False),
                   minimax(depth+1, node*2+1, False))
    else:
        return min(minimax(depth+1, node*2, True),
                   minimax(depth+1, node*2+1, True))

tree = {3: 3, 4: 5, 5: 2, 6: 9}
print("Best Value:", minimax(0, 1, True))
