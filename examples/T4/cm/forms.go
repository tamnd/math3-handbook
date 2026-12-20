// Package cm computes with complex multiplication for T4, Chapter 10:
// reduced binary quadratic forms and class numbers, the j-invariant by its
// q-expansion in big floats, and Hilbert class polynomials.
package cm

import (
	"errors"
	"fmt"
)

// Form is the binary quadratic form ax^2 + bxy + cy^2, written [a, b, c].
type Form struct {
	A, B, C int64
}

func (f Form) String() string { return fmt.Sprintf("[%d, %d, %d]", f.A, f.B, f.C) }

// Disc returns the discriminant b^2 - 4ac.
func (f Form) Disc() int64 { return f.B*f.B - 4*f.A*f.C }

// ErrDisc reports a discriminant that is not negative and 0 or 1 modulo 4.
var ErrDisc = errors.New("cm: the discriminant must be negative and 0 or 1 mod 4")

func checkDisc(d int64) error {
	if d >= 0 || (d%4+4)%4 > 1 {
		return ErrDisc
	}
	return nil
}

func gcd(a, b int64) int64 {
	if a < 0 {
		a = -a
	}
	if b < 0 {
		b = -b
	}
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func floorDiv(x, y int64) int64 {
	q := x / y
	if (x%y != 0) && ((x < 0) != (y < 0)) {
		q--
	}
	return q
}

// region reduce
// Reduce returns the reduced form equivalent to a positive definite form f.
func Reduce(f Form) Form {
	a, b, c := f.A, f.B, f.C
	for {
		k := floorDiv(a-b, 2*a) // b + 2ak lies in (-a, a]
		b, c = b+2*a*k, c+b*k+a*k*k
		if a > c {
			a, b, c = c, -b, a
			continue
		}
		if a == c && b < 0 {
			b = -b
		}
		return Form{a, b, c}
	}
}

// endregion

// ReducedForms returns the primitive reduced forms of discriminant d < 0.
// A reduced form has |b| <= a <= c, so 3a^2 <= |d|.
func ReducedForms(d int64) ([]Form, error) {
	if err := checkDisc(d); err != nil {
		return nil, err
	}
	var out []Form
	for a := int64(1); 3*a*a <= -d; a++ {
		for b := -a + 1; b <= a; b++ {
			if (b*b-d)%(4*a) != 0 {
				continue
			}
			c := (b*b - d) / (4 * a)
			if c < a || (b < 0 && a == c) || gcd(gcd(a, b), c) != 1 {
				continue
			}
			out = append(out, Form{a, b, c})
		}
	}
	return out, nil
}

// ClassNumber returns h(d), the number of primitive reduced forms of
// discriminant d.
func ClassNumber(d int64) (int, error) {
	fs, err := ReducedForms(d)
	return len(fs), err
}
