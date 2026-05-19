import numpy as np
import statistics as stats

#creating 1-d (dimensional) array
print("First array sets".center(100,"*"))
arr = np.array([1,2,3,4,5,6])
print(arr)
print(type(arr))

#creatimg 2-d array
arr2 = np.array([[1,2,3],[4,5,6],[8,9,0],[0,3,4]])
print(arr2)
print(type(arr2))

print()
print("Slicing in 1-d arrays".center(50,"*"))
print(arr[0])
print(arr[1])
print(arr[2])
print(arr[1:5])
print(arr[4:])
print(arr[:4])
print(arr[::-1])
print(arr[::2])
print(arr[1:5:3])
print()

print("Slicing in 2-d arrays".center(50,"*"))
print(arr2[0])
print(arr2[1])
print(arr2[0][2])
print(arr2[2][1])
print(arr2[1][1])
print(arr2[0:1][1:2])
print(arr2[0:2][0:2])

print()
print("Array Attributes".center(50,"*"))
#shape tells ki usmei kitne (columns h - 1d array) (rows , columns h - 2d array) in form of tuples
print(np.shape(arr))
print(np.shape(arr2))
#size gives number of elements present in a 1-d array / 2-d array
print(np.size(arr))
print(np.size(arr2))
#ndim gives no. of dimensions an array has
print(np.ndim(arr))
print(np.ndim(arr2))
#dtype tells what kind of homogenous data is stored in arrays
print(arr.dtype)
print(arr2.dtype)

print()
print("Inspecting the array".center(50,"*"))
#oneDarray.shape gives (columns ,)
print(arr.shape)
#twoDarray.shape gives (rows , columns)
print(arr2.shape)
#len gives size of array
#columns for 1-d array
print(len(arr))
#rows for 2-d array
print(len(arr2))
#ndim tells dimension
print(arr.ndim)
print(arr2.ndim)
#size gives number of total elements in array
#1-d array - columns
print(arr.size)
#2-d array - no. of rows * no. of columns i.e. 4*3 kind of
print(arr2.size)
#tells data type of elements stored in an array
print(arr.dtype)
print(arr2.dtype)
#type() toh humne bht hi pda h () ke abdr string likhenge toh <class 'str'> aega array denge toh <class 'numpy.ndarray'> dega and so on
print(type(arr))
print(type(arr2))
# astype() data type change kr dega elements ka jo ki array ke andar honge
#astype(float) - datatype int64 change to float , so does their value from 1 to 1. , 2 to 2.
print(arr.astype(float))
#astype(str) - datatype of each element in array changed from int64 to string , so does their value from 1 to '1' , 2 to '2' and so on
print(arr2.astype(str))

print()
#creating another sets of arrays
a1 = np.array([[1,2] , [3,4]])
a2 = np.array([[5,3] , [9,1]])
a3 = np.array([3])
a4 = np.array([49 , 36 , 121 , 0 , 144])
print("Second array sets".center(100,"*"))
print(a1)
print(a2)
print(a3)
print(a4)

print()
print("Mathematical operations ans functions".center(50,"*"))
print(np.add(a1 , 2))
#Above line - Each element in array a1 incremented by 2
print(a1+a2)
#Adds both matrix
print(np.subtract(a1 , a2))
#Subtracts a2 from a1
print(a1-10)
#Each element of array a1 decremented by 10
print(np.multiply(a1 , 3))
#Each element multiplied by 3
print(a1*a2)
# Each element in a1 multiplied with element at similar position in a2
print(np.divide(a1 , 10))
#Each element divides by 10
print(a1/a2)
#Each element in a1 divided by corresponding position's element in a2
print(np.power(a1 , a3))
#Each element raised to power 3
print(a2**a3)
#Each element raised to power 3
print(np.sqrt(a4))
#square root of every element in a4

print()
print("Update a3,a4 array sets".center(100,"*"))
a3 = np.array([1,2 , 3,4])
a4 = np.array([99 , 876])
print(a3)
print()
print(a4)

print()
print("Combining arrays (Concatenating".center(50,"*"))
print(np.concatenate([a3,a4]))
#pehle a3 ke elements , fir a4 ke elements continued in 1 single array
print(np.concatenate([a1,a2]))
#a1 , a2 are2-d arrays - concatenation is by default vertical
print(np.concatenate([a1,a2],axis=0)) #concatenate vertically
print(np.vstack([a1,a2])) #concatenate vertically
#to change default/vertical concatenation to horizontal -
print(np.concatenate([a1,a2] , axis=1)) #concatenate horizontally
print(np.hstack([a1,a2])) #concatenate horizontally

print()
print("Updated a ".center(100,"*"))
a = np.array([20,30,40,40,30,20])
print(a)

print()
print("Splitting 1-d arrays".center(50,"*"))
print(np.array_split(a,2))
#above line splits array a into 2 parts
print(np.array_split(a,3))
#above line splits array a into 3 parts
print(np.array_split(a,4))
#above line splits array a into 4 parts

#accessing element/s after splitting the array
print(np.array_split(a,4)[2])
print(np.array_split(a,3)[0])
print(np.array_split(a,2)[-1])

print()
print("Splitting 2-d arrays".center(50,"*"))
b = np.array([[1,2,3],[2,5,7]])
print("2-d array b = \n" , b)
print()
print(np.array_split(b,2))
print(np.array_split(b,3))
print(np.array_split(b,4))
print(np.array_split(b,4)[2])
print(np.array_split(b,3)[0])
print(np.array_split(b  ,2)[-1])

print()
print("Adding and removing elements in 1-d array".center(50,"*"))
arr = np.array([1,2,3,4,5])
print("array arr = ")
print(arr)
print()
# to add element/s at last we use apped
print(np.append(arr,23))
print(np.append(arr,[78,99]))
#to add elements at specific position we use insert
print(np.insert(arr,2,98))
print(np.insert(arr,[2,5],[77,65]))
print(arr)
print(np.delete(arr,2)) #Element deleted at 2nd index i.e. 3

print("Adding and removing elements in 1-d array".center(50,"*"))
arr2 = np.array([[1,2,3],[4,5,6]])
print("array arr2 = ")
print(arr)
print()
print(np.append(arr2 , 55)) #2d converted to 1d by its own
print(np.append(arr2 , [88 , 73 , 10]))
print(np.insert(arr2,1,45))
print(np.insert(arr2,[1],[45,92]))
print(np.insert(arr2,1,[66,99],axis=1)) #inserted in 2d array
print(np.insert(arr2,1,[66],axis=1))
print(arr2)
print(np.delete(arr2,2)) #2d to 1d , delete index 2
print(np.delete(arr2,2 , axis=1)) #3rd column with index 2 deleted
print(np.delete(arr2,0,axis=0)) #1st row with index 0 is deleted

print()
print("Sort , filter and search techniques".center(50,"*"))
#1-d array
a = np.array([11,23,12,89,67])
print("1-d array a = " , a)
print()
print(np.sort(a)) #prints ascending order sorted array
print(np.where(a == 12)) #prints array of index of 12 (no 12 - empty array) (one 12 - its index in an array) (2 or more 12 - their indices in increasing order in an array)
print(np.where(a%3 == 0)) #print array of indices , where elements are divisible by 3
print()
#2-d array
a2 = np.array([[5,1,3],[6,2,4]])
print("2-d array a2 = \n" , a2)
print() #br br print() use kra h toh leave a line so that output mei smjh aye ki ek khtm ho rha h aur dusra start
print(np.sort(a2)) #sorts each row in ascending order
print()
print(np.where(a2==6)) ##tells index where element value is 6 in array format
print()

sortedarr = np.array([11,23,45,67,89,90])
print("Sorted array = \n" , sortedarr)
print(np.searchsorted(sortedarr,45)) #searching 45 in the sorted array
print()
arr=np.array([1,2,3,4,5,6])
print("Array arr = " , arr)
print()
print(arr[arr<4]) #prints array elements which are less than 3
print()
print(arr[arr%2==0]) #prints array elements which are divisible bye 2
print()
filtr = [True,False,True,False,True,False]
print(arr[filtr]) #jahan true h , us index ka element print krega from array

print()
print("Aggregating functions in arrays".center(50,"*"))
a = np.array([12,57,82,34,60])
print("Array a = " , a)
print()
print(np.sum(a)) #sum of all elements in the array
print(np.min(a)) #min value present in the array
print(np.max(a)) #max value present in the array
print(np.size(a)) #no. of elements in array
print(np.mean(a)) #mean of the array
print(np.cumsum(a)) #cumulative sum's array (0th index -> 0th element , 1st index -> 0th+1st element , 2nd index -> 0th+1st+2nd element till last)
print(np.cumprod(a)) #cumulative product ( + ki jgh * )

#can be used to calculate bills as follows
price=np.array([10,20,30,40])
quantity=np.array([5,3,4,2])
print("Total amount = " , np.cumprod([price , quantity] , axis=0)[1].sum()) #first price*quantity , then their sum

print()
print("Statistical Functions".center(50,"*"))
data = np.array([20,50,35,60,10,95,10])
print(np.mean(data)) #sum of values / total values
print(np.median(data)) #Central value
print(stats.mode(data)) #No mode in numpy library , so statistics library is imported , gives max occurring value
print(np.std(data)) #Standard deviation , if less -> data is not at distance from mean i.e. data is less spread
print(np.var(data)) #Variance = square of std , used for quality check
print()

price=np.array([10,20,30,40])
quantity=np.array([5,3,4,2])
print(np.corrcoef(price,quantity))
#Correlation coefficient value : -1=inversely proportional , +1=proportional , 0=neutral
#corrcoef used to check dependency between two factors