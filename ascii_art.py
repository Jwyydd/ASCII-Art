# ASCII Art

choice = input("Which art piece would you like to see? (1 or 2): ")

if choice == "1":
    art1 = """
    (\\_/)
    ( •_•)
    />🍪   Bunny with cookie
    """
    print(art1)

elif choice == "2":
    art2 = """
    ╔═══╗ ♪
    ║███║ ♫
    ║ (●) ♫  Music Speaker
    ╚═══╝♪
    """
    print(art2)

else:
    print("Invalid choice. Please enter 1 or 2.")
