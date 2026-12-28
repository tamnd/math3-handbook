package frobenius

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A NearField is a near-field with the elements 0, ..., n-1, given by its two
// tables. The element 0 is the zero and 1 is the identity.
type NearField struct {
	Add, Mul [][]int
}

// Size is the number of elements.
func (k *NearField) Size() int { return len(k.Add) }

// Neg returns -a.
func (k *NearField) Neg(a int) int {
	for b := range k.Add {
		if k.Add[a][b] == 0 {
			return b
		}
	}
	return -1
}

// Order returns the order of a != 0 in the multiplicative group.
func (k *NearField) Order(a int) int {
	n := 1
	for x := a; x != 1; x = k.Mul[x][a] {
		n++
	}
	return n
}

// Check tests the rules of def:frbg-near-field for the tables.
func (k *NearField) Check() error {
	n := k.Size()
	for a := 0; a < n; a++ {
		if k.Add[a][0] != a || k.Neg(a) < 0 {
			return fmt.Errorf("the sum fails at %d", a)
		}
		if k.Mul[a][0] != 0 || k.Mul[a][1] != a || k.Mul[1][a] != a {
			return fmt.Errorf("0 or 1 fails at %d", a)
		}
		inverse := a == 0
		for b := 0; b < n; b++ {
			if k.Add[a][b] != k.Add[b][a] || a*b != 0 && k.Mul[a][b] == 0 {
				return fmt.Errorf("the pair %d, %d fails", a, b)
			}
			inverse = inverse || k.Mul[a][b] == 1
			for c := 0; c < n; c++ {
				if k.Add[k.Add[a][b]][c] != k.Add[a][k.Add[b][c]] ||
					k.Mul[k.Mul[a][b]][c] != k.Mul[a][k.Mul[b][c]] {
					return fmt.Errorf("an associative law fails at %d, %d, %d", a, b, c)
				}
				if k.Mul[k.Add[a][b]][c] != k.Add[k.Mul[a][c]][k.Mul[b][c]] {
					return fmt.Errorf("the right distributive law fails at %d, %d, %d", a, b, c)
				}
			}
		}
		if !inverse {
			return fmt.Errorf("%d has no inverse", a)
		}
	}
	return nil
}

// LeftFailures counts the triples with a(b+c) != ab + ac.
func (k *NearField) LeftFailures() int {
	bad := 0
	for a := range k.Mul {
		for b := range k.Mul {
			for c := range k.Mul {
				if k.Mul[a][k.Add[b][c]] != k.Add[k.Mul[a][b]][k.Mul[a][c]] {
					bad++
				}
			}
		}
	}
	return bad
}

// Field returns the field with p^e elements for a prime p. The digits of an
// element in base p are the coefficients of a polynomial in x. The program
// tries the polynomials of degree e until x has the order p^e - 1.
func Field(p, e int) *NearField {
	n := 1
	for i := 0; i < e; i++ {
		n *= p
	}
	add := func(a, b int) int {
		s, w := 0, 1
		for ; a+b > 0; a, b, w = a/p, b/p, w*p {
			s += (a%p + b%p) % p * w
		}
		return s
	}
	for f := 1; f < n; f++ { // x^e is replaced by the polynomial f
		pow, a := []int{1}, 0
		for a = times(1, f, p, n, add); a > 1 && len(pow) < n; a = times(a, f, p, n, add) {
			pow = append(pow, a)
		}
		if a != 1 || len(pow) != n-1 {
			continue
		}
		k := &NearField{table(n), table(n)}
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				k.Add[a][b] = add(a, b)
			}
		}
		for i, a := range pow {
			for j, b := range pow {
				k.Mul[a][b] = pow[(i+j)%(n-1)]
			}
		}
		return k
	}
	return nil
}

// times returns a times x modulo x^e - f.
func times(a, f, p, n int, add func(int, int) int) int {
	top := a / (n / p)
	a = a % (n / p) * p
	for ; top > 0; top-- {
		a = add(a, f)
	}
	return a
}

func table(n int) [][]int {
	t := make([][]int, n)
	for i := range t {
		t[i] = make([]int, n)
	}
	return t
}

// Dickson returns the near-field with p^2 elements of ex:frbg-dickson for an
// odd prime p.
func Dickson(p int) *NearField {
	f := Field(p, 2)
	n := f.Size()
	square, frob := make([]bool, n), make([]int, n)
	for a := range frob {
		square[f.Mul[a][a]] = true
		frob[a] = 1
		for i := 0; i < p; i++ {
			frob[a] = f.Mul[frob[a]][a]
		}
	}
	// region dickson
	k := &NearField{Add: f.Add, Mul: table(n)}
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			if square[b] {
				k.Mul[a][b] = f.Mul[a][b]
			} else {
				k.Mul[a][b] = f.Mul[frob[a]][b]
			}
		}
	}
	return k
	// endregion
}

// Affine returns the maps x -> xa + b with a in the list and all b.
func (k *NearField) Affine(as ...int) []perm.Perm {
	var gens []perm.Perm
	for b := 1; b < k.Size(); b++ {
		gens = append(gens, k.Map(1, b))
	}
	for _, a := range as {
		gens = append(gens, k.Map(a, 0))
	}
	return gens
}

// Map returns the permutation x -> xa + b.
func (k *NearField) Map(a, b int) perm.Perm {
	g := make(perm.Perm, k.Size())
	for x := range g {
		g[x] = k.Add[k.Mul[x][a]][b]
	}
	return g
}

// Linear returns the permutations of Z/m[0] x Z/m[1] x ... that are given by
// the unit vectors as translations and by the matrices.
func Linear(m []int, matrices ...[][]int) []perm.Perm {
	n := 1
	for _, k := range m {
		n *= k
	}
	vector := func(x int) []int {
		v := make([]int, len(m))
		for i, k := range m {
			v[i], x = x%k, x/k
		}
		return v
	}
	number := func(v []int) int {
		x := 0
		for i := len(m) - 1; i >= 0; i-- {
			x = x*m[i] + (v[i]%m[i]+m[i])%m[i]
		}
		return x
	}
	fill := func(f func(v []int) []int) perm.Perm {
		g := make(perm.Perm, n)
		for x := range g {
			g[x] = number(f(vector(x)))
		}
		return g
	}
	var gens []perm.Perm
	for i := range m {
		gens = append(gens, fill(func(v []int) []int { v[i]++; return v }))
	}
	for _, a := range matrices {
		gens = append(gens, fill(func(v []int) []int {
			w := make([]int, len(m))
			for i := range w {
				for j := range v {
					w[i] += a[i][j] * v[j]
				}
			}
			return w
		}))
	}
	return gens
}
