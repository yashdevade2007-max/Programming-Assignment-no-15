def CountEven(Data):
    EvenList = list(filter(lambda no: (no % 2 == 0), Data))
    return len(EvenList)

def main():
    Data = []
    size = int(input("Enter number of elements : "))

    for i in range(size):
        value = int(input("Enter element : "))
        Data.append(value)

    ans = CountEven(Data)
    print("Count of even numbers :", ans)

if __name__ == "__main__":
    main()