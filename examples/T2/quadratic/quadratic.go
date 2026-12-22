// Package quadratic computes class groups and units of quadratic fields with
// binary quadratic forms, for Chapter 8 of T2. The numbers must be small
// enough for int64: discriminants below about 10^9 in absolute value are safe.
package quadratic

// Form is the form a x^2 + b x y + c y^2.
type Form struct{ A, B, C int64 }

// Disc returns the discriminant b^2 - 4ac.
func (f Form) Disc() int64 { return f.B*f.B - 4*f.A*f.C }

// At returns the value of the form at (x, y).
func (f Form) At(x, y int64) int64 { return f.A*x*x + f.B*x*y + f.C*y*y }

func abs(n int64) int64 { return max(n, -n) }

// mod returns the remainder of n modulo m > 0, with 0 <= r < m.
func mod(n, m int64) int64 { return (n%m + m) % m }

// isqrt returns the integer part of the square root of n >= 0.
func isqrt(n int64) int64 {
	r := int64(0)
	for s := int64(1) << 31; s > 0; s >>= 1 {
		if t := r + s; t <= 3037000499 && t*t <= n {
			r = t
		}
	}
	return r
}

func squarefree(n int64) bool {
	for p := int64(2); p*p <= n; p++ {
		if n%(p*p) == 0 {
			return false
		}
	}
	return n > 0
}

// Fundamental reports whether d is the discriminant of a quadratic field.
func Fundamental(d int64) bool {
	switch mod(d, 4) {
	case 1:
		return d != 1 && squarefree(abs(d))
	case 0:
		return mod(d/4, 4) >= 2 && squarefree(abs(d/4))
	}
	return false
}

// PrimeDiscriminants returns the prime discriminants whose product is the
// fundamental discriminant d, the one for the prime 2 last.
func PrimeDiscriminants(d int64) []int64 {
	var ds []int64
	rest := d
	for n, p := abs(d), int64(2); n > 1; p++ {
		if n%p != 0 {
			continue
		}
		for n%p == 0 {
			n /= p
		}
		if p > 2 {
			if p%4 == 3 {
				p = -p
			}
			ds = append(ds, p)
			rest /= p
			p = abs(p)
		}
	}
	if rest != 1 {
		ds = append(ds, rest)
	}
	return ds
}

// jacobi returns the Jacobi symbol (a/n) for odd n > 0.
func jacobi(a, n int64) int {
	a = mod(a, n)
	s := 1
	for a != 0 {
		for a%2 == 0 {
			a /= 2
			if n%8 == 3 || n%8 == 5 {
				s = -s
			}
		}
		a, n = n, a
		if a%4 == 3 && n%4 == 3 {
			s = -s
		}
		a %= n
	}
	if n == 1 {
		return s
	}
	return 0
}

// Chi returns the value at n > 0 of the character of the quadratic field with
// discriminant d, as the product of the characters of its prime discriminants.
func Chi(d, n int64) int {
	v := 1
	for _, e := range PrimeDiscriminants(d) {
		switch {
		case e%2 != 0:
			v *= jacobi(n, abs(e))
		case n%2 == 0:
			return 0
		default:
			v *= jacobi(e, n)
		}
	}
	return v
}

// region classnumber

// Reduce returns the reduced form that is properly equivalent to the positive
// definite form f.
func Reduce(f Form) Form {
	a, b, c := f.A, f.B, f.C
	for {
		k := floorDiv(a-b, 2*a) // now -a < b + 2ak <= a
		b, c = b+2*a*k, c+k*b+a*k*k
		if a <= c {
			break
		}
		a, b, c = c, -b, a
	}
	if a == c {
		b = abs(b)
	}
	return Form{a, b, c}
}

// Reduced returns the reduced forms of the fundamental discriminant d < 0.
// Their number is the class number.
func Reduced(d int64) []Form {
	var fs []Form
	for a := int64(1); 3*a*a <= -d; a++ {
		for b := -a + 1; b <= a; b++ {
			if (b*b-d)%(4*a) != 0 {
				continue
			}
			c := (b*b - d) / (4 * a)
			if a < c || a == c && b >= 0 {
				fs = append(fs, Form{a, b, c})
			}
		}
	}
	return fs
}

// endregion

func floorDiv(a, b int64) int64 {
	q := a / b
	if a%b != 0 && (a < 0) != (b < 0) {
		q--
	}
	return q
}

// region cycles

// Next returns the right neighbor of the reduced form f of discriminant d > 0.
func Next(f Form, d int64) Form {
	s, m := isqrt(d), 2*abs(f.C)
	b := s - mod(s+f.B, m) // the largest b <= s with b = -f.B mod 2c
	return Form{f.C, b, (b*b - d) / (4 * f.C)}
}

// Cycles returns the cycles of the reduced forms of the fundamental
// discriminant d > 0. Their number is the narrow class number.
func Cycles(d int64) [][]Form {
	var cycles [][]Form
	seen := map[Form]bool{}
	for b := mod(d, 2); b*b < d; b += 2 {
		n := (d - b*b) / 4 // a and c have opposite signs, and |ac| = n
		for a := int64(1); a <= n; a++ {
			for _, f := range []Form{{a, b, -n / a}, {-a, b, n / a}} {
				if n%a != 0 || b <= abs(f.A+f.C) || seen[f] {
					continue
				}
				var cycle []Form
				for g := f; !seen[g]; g = Next(g, d) {
					seen[g] = true
					cycle = append(cycle, g)
				}
				cycles = append(cycles, cycle)
			}
		}
	}
	return cycles
}

// endregion

// Unit returns x, y and the norm s = 1 or -1 of the fundamental unit
// (x + y sqrt d)/2 of the real quadratic field with discriminant d.
// It tries y = 1, 2, 3, ..., so it is only for small d.
func Unit(d int64) (x, y, s int64) {
	for y = 1; ; y++ {
		for _, s = range []int64{-1, 1} {
			t := d*y*y + 4*s
			if x = isqrt(t); x > 0 && x*x == t {
				return x, y, s
			}
		}
	}
}

// NegativeUnit reports whether the real quadratic field with discriminant d has
// a unit of norm -1. It has one when a form with first coefficient -1 is in the
// cycle of a form with first coefficient 1.
func NegativeUnit(d int64) bool {
	for _, cycle := range Cycles(d) {
		var plus, minus bool
		for _, f := range cycle {
			plus = plus || f.A == 1
			minus = minus || f.A == -1
		}
		if plus {
			return minus
		}
	}
	return false
}

// ClassNumber returns the class number of the quadratic field with
// discriminant d.
func ClassNumber(d int64) int {
	if d < 0 {
		return len(Reduced(d))
	}
	h := len(Cycles(d))
	if !NegativeUnit(d) {
		h /= 2
	}
	return h
}

// gcdext returns g = gcd(a, b) >= 0 and u, v with g = ua + vb.
func gcdext(a, b int64) (g, u, v int64) {
	if b == 0 {
		if a < 0 {
			return -a, -1, 0
		}
		return a, 1, 0
	}
	g, u, v = gcdext(b, a%b)
	return g, v, u - a/b*v
}

// region compose

// Compose returns a form in the product of the classes of f and g, two forms
// of the same fundamental discriminant with positive first coefficients.
func Compose(f, g Form) Form {
	d, s := f.Disc(), (f.B+g.B)/2
	r, u, v := gcdext(f.A, g.A)
	e, t, w := gcdext(r, s) // e = tu a1 + tv a2 + w s
	a := f.A / e * (g.A / e)
	b := t*u*f.A*g.B + t*v*g.A*f.B + w*((f.B*g.B+d)/2)
	b = mod(b/e, 2*a)
	return Form{a, b, (b*b - d) / (4 * a)}
}

// endregion

// Genus returns the values of the characters of the prime discriminants of
// f.Disc() on the class of f, from a positive value of f that is prime to the
// discriminant.
func Genus(f Form) []int {
	d := f.Disc()
	for r := int64(1); ; r++ {
		for x := -r; x <= r; x++ {
			for y := int64(0); y <= r; y++ {
				n := f.At(x, y)
				if g, _, _ := gcdext(n, d); n <= 0 || g != 1 {
					continue
				}
				var v []int
				for _, e := range PrimeDiscriminants(d) {
					v = append(v, Chi(e, n))
				}
				return v
			}
		}
	}
}

// Represents reports whether the positive definite form f has the value n > 0.
func Represents(f Form, n int64) bool {
	d := -f.Disc()
	for y := int64(0); d*y*y <= 4*f.A*n; y++ {
		// (2ax + by)^2 = 4an - |d| y^2
		t := 4*f.A*n - d*y*y
		s := isqrt(t)
		if s*s != t {
			continue
		}
		if mod(s-f.B*y, 2*f.A) == 0 || mod(-s-f.B*y, 2*f.A) == 0 {
			return true
		}
	}
	return false
}
