// Package linear computes with the matrix groups of Chapter 8 of A15. It has
// the fields with few elements, matrices over them, the action of a matrix on
// the points of a projective space, the decompositions of a matrix into
// transvections and into B, a permutation and B, and searches in PSL_2(q).
package linear

// Field is a finite field with Q = P^E elements, as two tables. The element
// a_0 + a_1 t + a_2 t^2 + ... has the number a_0 + a_1 P + a_2 P^2 + ... Here t
// is a root of the first irreducible polynomial of degree E. In the field with
// nine elements this is t^2 + 1, so t is a square root of -1 there.
type Field struct {
	P, E, Q  int
	Add, Mul [][]int
	neg, inv []int
}

// NewField returns the field with p^e elements, for a prime p.
func NewField(p, e int) *Field {
	q := 1
	for range e {
		q *= p
	}
	f := &Field{P: p, E: e, Q: q, neg: make([]int, q), inv: make([]int, q)}
	digits := func(a int) []int {
		d := make([]int, e)
		for i := range d {
			d[i], a = a%p, a/p
		}
		return d
	}
	number := func(d []int) (a int) {
		for i := e - 1; i >= 0; i-- {
			a = a*p + d[i]
		}
		return a
	}
	table := func(op func(a, b []int) []int) [][]int {
		t := make([][]int, q)
		for a := range t {
			t[a] = make([]int, q)
			for b := range t[a] {
				t[a][b] = number(op(digits(a), digits(b)))
			}
		}
		return t
	}
	f.Add = table(func(a, b []int) []int {
		for i := range a {
			a[i] = (a[i] + b[i]) % p
		}
		return a
	})
	for low := range q { // the polynomial t^e + low
		m := digits(low)
		f.Mul = table(func(a, b []int) []int {
			c := make([]int, 2*e)
			for i := range a {
				for j := range b {
					c[i+j] += a[i] * b[j]
				}
			}
			for k := 2*e - 1; k >= e; k-- {
				for i := range m {
					c[k-e+i] += (p - m[i]) * (c[k] % p)
				}
			}
			for i := range a {
				a[i] = c[i] % p
			}
			return a
		})
		if f.setInverses() {
			return f
		}
	}
	return nil
}

// setInverses fills the tables of the negatives and the inverses. It reports
// whether each element other than 0 has an inverse.
func (f *Field) setInverses() bool {
	for a := range f.Q {
		found := a == 0
		for b := range f.Q {
			if f.Add[a][b] == 0 {
				f.neg[a] = b
			}
			if f.Mul[a][b] == 1 {
				f.inv[a], found = b, true
			}
		}
		if !found {
			return false
		}
	}
	return true
}

// Neg returns -a.
func (f *Field) Neg(a int) int { return f.neg[a] }

// Inv returns 1/a for a other than 0.
func (f *Field) Inv(a int) int { return f.inv[a] }

// Pow returns a^k for k >= 0.
func (f *Field) Pow(a, k int) int {
	x := 1
	for range k {
		x = f.Mul[x][a]
	}
	return x
}

// Frobenius returns a^p.
func (f *Field) Frobenius(a int) int { return f.Pow(a, f.P) }

// Generator returns the first element whose powers are all elements but 0.
func (f *Field) Generator() int {
	for a := 1; ; a++ {
		k := 1
		for x := a; x != 1; x = f.Mul[x][a] {
			k++
		}
		if k == f.Q-1 {
			return a
		}
	}
}

// IsSquare reports whether a = b*b for some b.
func (f *Field) IsSquare(a int) bool {
	for b := range f.Q {
		if f.Mul[b][b] == a {
			return true
		}
	}
	return false
}
