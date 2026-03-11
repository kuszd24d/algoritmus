import cmath


def solve_quadratic(a: float, b: float, c: float):
    """Return the roots of ax^2 + bx + c = 0.

    Handles real and complex solutions using the quadratic formula.
    """
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero for a quadratic equation.")
    discriminant = b * b - 4 * a * c
    root1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
    root2 = (-b - cmath.sqrt(discriminant)) / (2 * a)
    return root1, root2


if __name__ == "__main__":
    def format_num(z):
        # return string: integer if whole, fraction form if rational, otherwise decimal
        from fractions import Fraction

        if isinstance(z, complex):
            if abs(z.imag) < 1e-12:
                z = z.real
            else:
                # complex with non-zero imag; format both parts
                real_str = format_num(z.real)
                imag_str = format_num(z.imag)
                return f"{real_str}{'+' if z.imag>=0 else '-'}{imag_str}j"
        # now z is real number
        if isinstance(z, float):
            frac = Fraction(z).limit_denominator(1000000)
            if abs(frac - z) < 1e-12:
                if frac.denominator == 1:
                    return str(frac.numerator)
                else:
                    return f"{frac.numerator}/{frac.denominator}"
            else:
                s = f"{z:.6f}".rstrip('0').rstrip('.')
                return s
        return str(z)

    print("Másodfokú egyenlet megoldó (ax^2 + bx + c = 0)")
    try:
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        r1, r2 = solve_quadratic(a, b, c)
        if r1 == r2:
            print(f"Megoldás: x = {format_num(r1)}")
        else:
            print(f"A gyökök:\nx1 = {format_num(r1)}\nx2 = {format_num(r2)}")
    except ValueError as e:
        print("Hiba:", e)
    except Exception as e:
        print("Váratlan hiba:", e)
