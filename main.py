print("Hi,I am catbot,Your assistant")
print("Let's know your name")
name=input("Enter your name: " )
age=int(input("Enter your age: "))
interest=input("What do you enjoy: (coding/mathes/science/drawing/games/robotic/anime/literature): ")
print(f"\nLet's find you some courses based on age {age},{name}")
if interest.lower()=="coding":
    if age<=10:
        print("Scratch programming for kids")
        print("Basic Python for kids")
    else:
        print("Python for beginners")
        print("Basic Python with games")
elif interest.lower()=="maths":
    print("Fun with mental maths")
    print("Brain booster Puzzle course")
elif interest.lower()=="science":
    print("Amazing science Experiments")
    print("Space and solar system adventures")
elif interest.lower()=="drawing":
    print("Skeching for kids")
    print("Cartoon and anime drawing")
elif interest.lower()=="games":
    print("Game development with scratch")
    print("Beginner Game development in Java")
elif interest.lower()=="robotics":
    print("Building sensors")
    print("Booster Humanoid")
elif interest.lower()=="riterature":
    print("Writing stories")
    print("Jolly Phonics")
elif interest.lower()=="anime":
    print("Comic skeching")
    print("Cartoon and anime drawing")
else:
    print("General knowledge booster")
    print("Creativity and thinking skills")

print("Hope you have a wonderful day")