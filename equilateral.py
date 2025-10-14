def is_equilateral(a, b, c):
    return a == b == c

def main():
    try:
        a = float(input('Enter the length of side a: '))
        b = float(input('Enter the length of side b: '))
        c = float(input('Enter the length of side c: '))

        if a <= 0 or b <= 0 or c <= 0:
            print('Side lengths must be positive numbers.')
            return

        if a + b > c and a + c > b and b + c > a:
            if is_equilateral(a, b, c):
                print('The triangle is equilateral.')
            else:
                print('The triangle is not equilateral.')
        else:
                print('The given side lengths do not form a valid triangle.')
    except ValueError:
                print('Please enter valid numeric values for the side lengths.')

if __name__ == '__main__':
    main()
