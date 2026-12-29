from functools import reduce

def ReduceAddition(Data):
    Result = reduce(lambda no1, no2: no1 + no2, Data)
    return Result

def main():
    Data = []
    size = int(input("Enter number of elements : "))

    for i in range(size):
        value = int(input("Enter element : "))
        Data.append(value)

    ans = ReduceAddition(Data)
    print("Addition is :", ans)

if __name__ == "__main__":
    main()