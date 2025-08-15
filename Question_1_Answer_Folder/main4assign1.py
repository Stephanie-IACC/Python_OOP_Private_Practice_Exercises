from . import Rectangle, Check
# . means "current folder as package"
print("Welcome to the shape calculator")


def main():

    while True:
        try:
            length = float(input("Enter the length: "))
            width = float(input("Enter the width: "))
            if length <= 0 or width <= 0:
                raise ValueError("Length or width must be non-negative numbers")
            else:
                four_sided_shape = Rectangle(length,width)
                print(f"The area of the four-sided shape is: {four_sided_shape.area()}cm\u00b2")
                print(f"The perimeter of the four-sided shape is: {four_sided_shape.perimeter()}cm")
                # To check the type of the shape 
                checking_shape = Check(length,width)
                print(f"{checking_shape.is_square}, {checking_shape.shape_description()}")
                break

        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("Goodbye User!!!")

            break


    
main()
