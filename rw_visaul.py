import matplotlib.pyplot as plt
from random_walk import RandomWalk

while True:
    rw = RandomWalk(50000)
    rw.fill_walk()
    point_numbers = list(range(rw.num_points))
    plt.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues,
                edgecolor='none', s=1 )
    plt.scatter(rw.x_values[-1], rw.y_values[-1], c='red')
    plt.show()

    user_input = input("Do you want to continue creating loops? y/n")
    if user_input == "y":
        continue
    elif user_input == "n":
        break
    else:
        print("Enter either y or n. Please try again")
