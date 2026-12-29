from functools import reduce

def main() :
    Data = list()
    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    print("The list of numbers is :", Data)

    RData = reduce(lambda No1, No2 : No2 if No1 > No2 else No1, Data)
    print("Minimum number from the list is :", RData)

if __name__ == '__main__' :
    main()
