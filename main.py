import numpy as np

#0 Dimension Array
array = np.array('A')

#1 Dimension Array
array1D = np.array(['A','B','C'])

#2 Dimension Array. Enclose our lists within another list
array2D = np.array([['A','B','C'],
                   ['D','E','F'],
                   ['G','H','I']])

#3 Dimension Array. Enclose our 2D list within another list.
# MUST have consistent number of elements in each list
array3D = np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                    [['J','K','L'],['M','N','O'],['P','Q','R']],
                    [['S','T','U'],['V','W','X'],['Y','Z', ' ']]])

# .shape: returns a tuple of integers. Shows depth, number of rows and columns
print(array3D.shape)

# Multidimensional indexing: faster than chain indexing [layer, row, column]
print(array3D[1,1,1])

word = array3D[0,0,1]+array3D[2,2,0]+array3D[0,1,1]
print(word)