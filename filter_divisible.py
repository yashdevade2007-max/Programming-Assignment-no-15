def FilterDivisible(Data):
    Result = list(filter(lambda no: (no % 3 == 0) and (no % 5 == 0), Data))
    return Result

def main():
    Data = []
    size = int(input("Enter number of elements : "))

    for i in range(size):
        value = int(input("Enter element : "))
        Data.append(value)

    ans = FilterDivisible(Data)
    print("Divisible by 3 and 5 :", ans)

if __name__ == "__main__":
    main()