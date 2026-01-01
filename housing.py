def read_houses():
    try:
        with open("housing.csv", "r") as file:
            print("--- Housing Records ---")
            i=0
            for line in file:
                # .strip() removes the extra newline at the end of each line
                print(line.strip())
                i=i+1
                if i==3:
                    break
    except FileNotFoundError:
        print("File not found! Please create 'houses.txt' first.")

read_houses()
