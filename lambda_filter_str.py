def main() :
    Data = list()
    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = input()
        Data.append(no)

    print("The list of strings is :", Data)

    FData = list(filter(lambda text : len(text) >= 5, Data))
    print("String with length greater than or equal to 5 are :", FData)

if __name__ == '__main__' :
    main()
