# Library for INT_MAX
import sys


class Graph():
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0 for column in range(vertices)]
                      for row in range(vertices)]

    # A utility function to print 
    # the constructed MST stored in parent[]
    def printMST(self, parent):
        print("Edge \tWeight")
        for i in range(1, self.V):
            print(parent[i], "-", i, "\t", self.graph[parent[i]][i])

    # A utility function to find the vertex with
    # minimum distance value, from the set of vertices
    # not yet included in shortest path tree
    def minKey(self, key, mstSet):

        # Initialize min value
        min = sys.maxsize

        for v in range(self.V):
            if key[v] < min and mstSet[v] == False:
                min = key[v]
                min_index = v

        return min_index

    # Function to construct and print MST for a graph
    # represented using adjacency matrix representation
    def primMST(self):

        # Key values used to pick minimum weight edge in cut
        key = [sys.maxsize] * self.V
        
        parent = [None] * self.V  # Array to store constructed MST
        
        # Make key 0 so that this vertex is picked as first vertex
        key[0] = 0
        
        mstSet = [False] * self.V

        parent[0] = -1  # First node is always the root of
        for cout in range(self.V):
            # Pick the minimum distance vertex from
            # the set of vertices not yet processed.
            # u is always equal to src in first iteration
            u = self.minKey(key, mstSet)

            # Put the minimum distance vertex in
            # the shortest path tree
            mstSet[u] = True

            # Update dist value of the adjacent vertices
            # of the picked vertex only if the current
            # distance is greater than new distance and
            # the vertex in not in the shortest path tree
            for v in range(self.V):

                # graph[u][v] is non zero only for adjacent vertices of m
                # mstSet[v] is false for vertices not yet included in MST
                # Update the key only if graph[u][v] is smaller than key[v]
                if self.graph[u][v] > 0 and mstSet[v] == False \
                and key[v] > self.graph[u][v]:
                    key[v] = self.graph[u][v]
                    parent[v] = u

        self.printMST(parent)


if __name__ == '__main__':
    g = Graph(30)
    g.graph = [[0, 459, 0, 46, 0, 0, 144, 420, 0, 0, 589, 0, 0, 185, 0, 127, 0, 0, 0, 0, 0, 0, 758, 0, 158, 569, 0, 0, 0, 0], [459, 0, 48, 496, 543, 753, 0, 0, 0, 183, 339, 0, 0, 0, 0, 573, 0, 595, 0, 0, 0, 0, 0, 0, 0, 445, 0, 0, 278, 887], [0, 48, 0, 643, 399, 0, 0, 0, 0, 0, 317, 0, 0, 0, 0, 0, 0, 0, 402, 632, 759, 0, 0, 0, 0, 748, 234, 0, 0, 507], [46, 496, 643, 0, 885, 0, 308, 0, 779, 531, 0, 0, 0, 468, 0, 0, 0, 0, 0, 511, 0, 0, 0, 0, 0, 0, 0, 0, 33, 409], [0, 543, 399, 885, 0, 791, 321, 0, 0, 0, 0, 401, 0, 889, 0, 0, 0, 0, 328, 0, 764, 11, 0, 28, 0, 0, 540, 0, 865, 213], [0, 753, 0, 0, 791, 0, 654, 834, 0, 323, 0, 0, 0, 0, 0, 0, 489, 0, 0, 0, 0, 801, 0, 0, 0, 843, 0, 0, 0, 0], [144, 0, 0, 308, 321, 654, 0, 279, 0, 0, 559, 446, 0, 106, 642, 0, 0, 0, 0, 0, 248, 0, 702, 661, 0, 0, 0, 0, 0, 119], [420, 0, 0, 0, 0, 834, 279, 0, 52, 0, 0, 0, 166, 0, 0, 684, 0, 0, 246, 0, 0, 0, 683, 0, 0, 847, 0, 0, 551, 0], [0, 0, 0, 779, 0, 0, 0, 52, 0, 533, 741, 782, 712, 0, 772, 0, 0, 770, 47, 793, 284, 0, 0, 0, 0, 0, 0, 469, 0, 0], [0, 183, 0, 531, 0, 323, 0, 0, 533, 0, 126, 560, 0, 594, 0, 303, 0, 746, 0, 0, 274, 0, 84, 0, 0, 0, 0, 230, 0, 832], [589, 339, 317, 0, 0, 0, 559, 0, 741, 126, 0, 156, 627, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 118, 0, 0], [0, 0, 0, 0, 401, 0, 446, 0, 782, 560, 156, 0, 458, 0, 0, 0, 0, 0, 0, 0, 0, 350, 0, 0, 0, 0, 0, 650, 151, 0], [0, 0, 0, 0, 0, 0, 0, 166, 712, 0, 627, 458, 0, 839, 0, 390, 0, 0, 0, 0, 0, 75, 0, 0, 0, 0, 417, 41, 0, 655], [185, 0, 0, 468, 889, 0, 106, 0, 0, 594, 0, 0, 839, 0, 434, 617, 0, 0, 0, 802, 603, 0, 0, 501, 0, 591, 0, 0, 299, 689], [0, 0, 0, 0, 0, 0, 642, 0, 772, 0, 0, 0, 0, 434, 0, 406, 0, 0, 0, 0, 0, 0, 0, 0, 0, 349, 347, 0, 377, 0], [127, 573, 0, 0, 0, 0, 0, 684, 0, 303, 0, 0, 390, 617, 406, 0, 848, 700, 0, 0, 0, 667, 827, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 489, 0, 0, 0, 0, 0, 0, 0, 0, 0, 848, 0, 96, 0, 275, 600, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 595, 0, 0, 0, 0, 0, 0, 770, 746, 0, 0, 0, 0, 0, 700, 96, 0, 792, 0, 0, 0, 0, 735, 171, 0, 0, 0, 174, 0], [0, 0, 402, 0, 328, 0, 0, 246, 47, 0, 0, 0, 0, 0, 0, 0, 0, 792, 0, 675, 137, 0, 0, 87, 0, 0, 0, 0, 0, 0], [0, 0, 632, 511, 0, 0, 0, 0, 793, 0, 0, 0, 0, 802, 0, 0, 275, 0, 675, 0, 717, 0, 0, 0, 0, 42, 67, 0, 0, 0], [0, 0, 759, 0, 764, 0, 248, 0, 284, 274, 0, 0, 0, 603, 0, 0, 600, 0, 137, 717, 0, 200, 0, 0, 241, 0, 0, 0, 0, 0], [0, 0, 0, 0, 11, 801, 0, 0, 0, 0, 0, 350, 75, 0, 0, 667, 0, 0, 0, 0, 200, 0, 636, 0, 0, 0, 546, 0, 0, 0], [758, 0, 0, 0, 0, 0, 702, 683, 0, 84, 0, 0, 0, 0, 0, 827, 0, 0, 0, 0, 0, 636, 0, 586, 0, 740, 548, 0, 0, 705], [0, 0, 0, 0, 28, 0, 661, 0, 0, 0, 0, 0, 0, 501, 0, 0, 0, 735, 87, 0, 0, 0, 586, 0, 692, 0, 561, 0, 0, 0], [158, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 171, 0, 0, 241, 0, 0, 692, 0, 295, 886, 0, 0, 0], [569, 445, 748, 0, 0, 843, 0, 847, 0, 0, 0, 0, 0, 591, 349, 0, 0, 0, 0, 42, 0, 0, 740, 0, 295, 0, 611, 0, 0, 0], [0, 0, 234, 0, 540, 0, 0, 0, 0, 0, 0, 0, 417, 0, 347, 0, 0, 0, 0, 67, 0, 546, 548, 561, 886, 611, 0, 547, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 469, 230, 118, 650, 41, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 547, 0, 557, 99], [0, 278, 0, 33, 865, 0, 0, 551, 0, 0, 0, 151, 0, 299, 377, 0, 0, 174, 0, 0, 0, 0, 0, 0, 0, 0, 0, 557, 0, 386], [0, 887, 507, 409, 213, 0, 119, 0, 0, 832, 0, 0, 655, 689, 0, 0, 0, 0, 0, 0, 0, 0, 705, 0, 0, 0, 0, 99, 386, 0]]
    g.primMST()