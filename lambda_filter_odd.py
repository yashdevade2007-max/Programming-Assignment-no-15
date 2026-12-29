def Filterodd(Data):
    Result = list(filter(lambda no: (no % 2 != 0), Data))
    return Result

def main():
    Data = []
    size = int(input("Enter number of elements : "))

    for i in range(size):
        value = int(input("Enter element : "))
        Data.append(value)

    ans = Filterodd(Data)
    print("odd numbers :", ans)

if __name__ == "__main__":
    main()
