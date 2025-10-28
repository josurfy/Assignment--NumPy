'''
1. Import numpy as np and print the version number. (5 Points)
'''

import numpy as np
one = print(f'1.\nNumpy Version#:\n{np.__version__}\n') #set variable one as print version number of numpy

'''
2. Create a 1D array of numbers from 0 to 9. Desired output:
'''

two_array = np.arange(10) #set variable two_array using the numpy dot operator arange 
two = (print(f'2.\n1D array from 0 to 9:\n{two_array}\n')) #set variable two as print the variable two_array

'''
3. Import a dataset with numbers and texts keeping the text intact in python numpy. Use the iris dataset available from https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.dataLinks to an external site.. (20 Points)
'''

arr = np.genfromtxt('https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data', dtype=None, delimiter = ',') #import iris data as the variable arr using numpy dot operator genfromtxt and set dtype to None in order to import float and string data
three = print(f'3.\nIris Data:\n{arr}\n') #set variable three as print arr

'''
4. Find the position of the first occurrence of a value greater than 1.0 in petalwidth 4th column of iris dataset. Use the iris dataset available from https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.dataLinks to an external site.. (20 Points)
'''
arr = np.genfromtxt('https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data', dtype=None, delimiter = ',') #import iris data as the variable arr using numpy dot operator genfromtxt and set dtype to None in order to import float and string data
pw = np.argmax(arr['f3'] > 1.0) #set pw variable as the first value in column 4 greater than 1.0 using .argmax and a boolean mask
four = print(f'4.a\nThe first occurrence of a value greater than 1.0 is at index {pw} \n4.b\nThe tuple value for index {pw} is {arr[pw]}\n') #set four variable to print index and tuple values for pw

'''
5. From the array a, replace all values greater than 30 to 30 and less than 10 to 10.
Input:
np.random.seed(100)
a = np.random.uniform(1,50, 20)
(20 Points)
'''

np.random.seed(100)
a = np.random.uniform(1,50, 20)
a[np.where(a > 30)] = 30 #apply boolean mask to change all vaulues of a that are greater than 30 to 30
a[np.where(a < 10)] = 10 #apply boolean mask to change all values of a that are less than 10 to 10
five = print(f'5.\nArray with values >30 and <10 set to 30 and 10, respectively\n{a}\n') #set five variable to print array a with boolean masks applied

'''
Extra credit (0 points)
Change the imported iris data from a structured array to a numeric array and reshape from a 1D array to a 2D array with 150 rows and 5 columns
'''

#create lookup dictionary coding the string values for latin binomial to a numeric code
lookup_dict = {
    'Iris-setosa':100,
    'Iris-versicolor':200,
    'Iris-virginica':300}

#import iris data as a structured array
arr = np.genfromtxt('https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data', dtype=None, delimiter = ',')

#use the .get operator to change latin binomial values in column 5 to the numeric code. NOTE: numeric code values are still string type!
arr['f4'] = [lookup_dict.get(x, x) for x in arr['f4']]

#create an object called float_dtype with 5 fields that are all float type (aka. <f8)
float_dtype = [('f0','<f8'), ('f1', '<f8'), ('f2', '<f8'), ('f3', '<f8'), ('f4', '<f8')]

#cast the imported iris data to the object float_dtype
arr = np.array(arr, dtype = float_dtype)

#create new arrays for each column from the imported iris data
arr0 = arr['f0']
arr1 = arr['f1']
arr2 = arr['f2']
arr3 = arr['f3']
arr4 = arr['f4']

#create a numeric array called arr_numeric by combining individual columns arrays from imported iris data
arr_numeric = np.column_stack((arr0, arr1, arr2, arr3, arr4))

#reshape arr_numeric from a 1D array to a 2D array that is has 150 rows (i.e., len(arr_numeric)) and 5 columns
arr_numeric.reshape(len(arr_numeric),5)

#set extra_credit variable to print reshaped arr_numeric 2D array
extra_credit = print(f'Extra Credit:\n Iris Data processed as a numeric 2D array:\n{arr_numeric}')
