
while True:
    print("\nMenu:")
    print("1.Word Occurrence")
    print("2.Character Frequency")
    print("3.Factors")
    print("4.exit")
    choice = input("Choose an option: ")

    if choice == '1':
        text = input("Enter a sentence: ").lower()
        word = input("Enter the word to count: ").lower()
        count = text.split().count(word)
        print("Occurrences:", count)

    elif choice == '2':
        text = input("Enter a sentence: ").lower()
        freq = {}
        for ch in text:
            if ch.isalpha():
                freq[ch] = freq.get(ch, 0) + 1
        for ch, count in freq.items():
            print(ch, count)

    elif choice == '3':
        n = int(input("Enter a number: "))
        print("Factors:", end=" ")
        for i in range(1, n+1):
            if n % i == 0:
                print(i, end=" ")
        print()

    elif choice == '4':
        break

    else:
        print("Invalid choice")
