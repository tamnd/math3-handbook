package witt

import (
	"math/big"
	"math/rand"
	"reflect"
	"testing"
)

func structure(t *testing.T, p, size int, phi func(x, y Poly) Poly) []Poly {
	t.Helper()
	f, err := Structure(p, size, phi)
	if err != nil {
		t.Fatal(err)
	}
	return f
}

// lin is the sum of the products c * X^a * Y^b with a, b given for X_0, X_1, Y_0, Y_1.
func lin(terms ...[5]int) Poly {
	f := Poly{}
	for _, e := range terms {
		f[Mono{0: uint16(e[1]), 1: uint16(e[2]), Size: uint16(e[3]), Size + 1: uint16(e[4])}] = big.NewInt(int64(e[0]))
	}
	return f
}

func TestSmallPolynomials(t *testing.T) {
	want := map[int]Poly{
		2: lin([5]int{1, 0, 1, 0, 0}, [5]int{1, 0, 0, 0, 1}, [5]int{-1, 1, 0, 1, 0}),
		3: lin([5]int{1, 0, 1, 0, 0}, [5]int{1, 0, 0, 0, 1}, [5]int{-1, 2, 0, 1, 0}, [5]int{-1, 1, 0, 2, 0}),
	}
	for p, f := range want {
		if got := structure(t, p, 2, Sum)[1]; !reflect.DeepEqual(got, f) {
			t.Errorf("S_1 for p = %d is %v", p, got)
		}
	}
	for _, p := range []int{2, 3, 5, 7} {
		f := lin([5]int{1, p, 0, 0, 1}, [5]int{1, 0, 1, p, 0}, [5]int{p, 0, 1, 0, 1})
		if got := structure(t, p, 2, Product)[1]; !reflect.DeepEqual(got, f) {
			t.Errorf("P_1 for p = %d is %v", p, got)
		}
	}
	neg := structure(t, 2, 2, Negative)
	if !reflect.DeepEqual(neg[1], lin([5]int{-1, 0, 1, 0, 0}, [5]int{-1, 2, 0, 0, 0})) {
		t.Errorf("I_1 for p = 2 is %v", neg[1])
	}
	for n, f := range structure(t, 3, 3, Negative) {
		want := Poly{}
		want.AddTo(X(n), big.NewInt(-1))
		if !reflect.DeepEqual(f, want) {
			t.Errorf("I_%d for p = 3 is %v", n, f)
		}
	}
}

func TestGrowth(t *testing.T) {
	want := map[int][]int{2: {2, 3, 8, 40, 454}, 3: {2, 4, 24, 640}, 5: {2, 6, 134}}
	for p, terms := range want {
		for n, f := range structure(t, p, len(terms), Sum) {
			if len(f) != terms[n] {
				t.Errorf("S_%d for p = %d has %d terms, want %d", n, p, len(f), terms[n])
			}
		}
	}
}

func vectors(r *Ring) []Vec {
	q := pow(r.P, r.F)
	var all []Vec
	for c := 0; c < pow(q, r.N); c++ {
		x, d := make(Vec, r.N), c
		for i := range x {
			x[i] = make([]int, r.F)
			for j := range x[i] {
				x[i][j], d = d%r.P, d/r.P
			}
		}
		all = append(all, x)
	}
	return all
}

// byGhosts finds the components s_i in F_p from the congruences
// w_i(s) = phi(w_i(x), w_i(y)) modulo p^(i+1) for whole numbers x_i, y_i, s_i.
func byGhosts(p int, x, y Vec, phi func(a, b int) int) Vec {
	power := func(a, m int) int { // a^p modulo m
		b := 1
		for i := 0; i < p; i++ {
			b = b * a % m
		}
		return b
	}
	ghost := func(z Vec, i, m int) int {
		w := 0
		for j := 0; j <= i && j < len(z); j++ {
			a := z[j][0]
			for k := j; k < i; k++ {
				a = power(a, m)
			}
			w += pow(p, j) * a
		}
		return w % m
	}
	var s Vec
	for i := range x {
		m := pow(p, i+1)
		d := phi(ghost(x, i, m), ghost(y, i, m)) - ghost(s, i, m)
		s = append(s, []int{(d%m + m) % m / pow(p, i)})
	}
	return s
}

// values returns all vectors and a function for their classes in Z/p^n.
func values(r *Ring) ([]Vec, func(x Vec) int) {
	all := vectors(r)
	class := make([]int, len(all))
	index := func(x Vec) (c int) {
		for i := range x {
			c += pow(r.P, i) * x[i][0]
		}
		return c
	}
	for _, x := range all {
		class[index(x)] = r.Value(x)[0]
	}
	return all, func(x Vec) int { return class[index(x)] }
}

// TestGhosts compares W_n(F_p) with Z/p^n for all pairs, the primes p <= 13 and all p^n <= 243.
func TestGhosts(t *testing.T) {
	add, mul := func(a, b int) int { return a + b }, func(a, b int) int { return a * b }
	for p, last := range map[int]int{2: 7, 3: 5, 5: 3, 7: 2, 11: 2, 13: 2} {
		for n := 1; n <= last; n++ {
			r := New(p, n, 0)
			all, class := values(r)
			seen := map[int]bool{}
			for _, x := range all {
				seen[class(x)] = true
			}
			if len(seen) != r.M {
				t.Errorf("W_%d(F_%d) -> Z/%d is not a bijection", n, p, r.M)
			}
			for _, x := range all {
				for _, y := range all {
					a, b := class(x), class(y)
					s, m := byGhosts(p, x, y, add), byGhosts(p, x, y, mul)
					if class(s) != (a+b)%r.M || class(m) != a*b%r.M {
						t.Fatalf("p = %d: wrong sum or product of %v and %v", p, x, y)
					}
				}
			}
		}
	}
}

// TestPrimeField does the same with the polynomials S_i and P_i for small n.
func TestPrimeField(t *testing.T) {
	for _, c := range [][2]int{{2, 2}, {2, 3}, {2, 4}, {2, 5}, {3, 2}, {3, 3}, {5, 2}, {5, 3}, {7, 2}} {
		p, n := c[0], c[1]
		r := New(p, n, 0)
		s, m := reduced(t, r, Sum), reduced(t, r, Product)
		all, class := values(r)
		for _, x := range all {
			for _, y := range all {
				sum, prod := make(Vec, n), make(Vec, n)
				for i := range sum {
					sum[i], prod[i] = r.Eval(s[i], x, y), r.Eval(m[i], x, y)
				}
				a, b := class(x), class(y)
				if class(sum) != (a+b)%r.M || class(prod) != a*b%r.M {
					t.Fatalf("p = %d: wrong sum or product of %v and %v", p, x, y)
				}
			}
		}
	}
}

func reduced(t *testing.T, r *Ring, phi func(x, y Poly) Poly) []Poly {
	f := structure(t, r.P, r.N, phi)
	for i := range f {
		f[i] = r.Reduce(f[i])
	}
	return f
}

func random(r *Ring, g *rand.Rand) Vec {
	x := make(Vec, r.N)
	for i := range x {
		x[i] = make([]int, r.F)
		for j := range x[i] {
			x[i][j] = g.Intn(r.P)
		}
	}
	return x
}

// TestExtensionField compares the two ways to add for F_4, F_8 and F_9, and
// it checks the rules FV = VF = p and V(F(x)y) = xV(y).
func TestExtensionField(t *testing.T) {
	g := rand.New(rand.NewSource(9))
	for _, r := range []*Ring{New(2, 4, 1, 1), New(2, 3, 1, 1, 0), New(3, 3, 1, 0)} {
		s, m := reduced(t, r, Sum), reduced(t, r, Product)
		for k := 0; k < 60; k++ {
			x, y := random(r, g), random(r, g)
			sum, prod := make(Vec, r.N), make(Vec, r.N)
			for i := range sum {
				sum[i], prod[i] = r.Eval(s[i], x, y), r.Eval(m[i], x, y)
			}
			if got := r.Add(x, y); !reflect.DeepEqual(got, sum) {
				t.Fatalf("%v + %v = %v, by the polynomials %v", x, y, got, sum)
			}
			if got := r.Mul(x, y); !reflect.DeepEqual(got, prod) {
				t.Fatalf("%v * %v = %v, by the polynomials %v", x, y, got, prod)
			}
			px := x
			for i := 1; i < r.P; i++ {
				px = r.Add(px, x)
			}
			fv, vf := r.Frobenius(r.Verschiebung(x)), r.Verschiebung(r.Frobenius(x))
			if !reflect.DeepEqual(fv, px) || !reflect.DeepEqual(vf, px) {
				t.Fatalf("FV(%v) = %v, VF = %v, p times it is %v", x, fv, vf, px)
			}
			a, b := r.Verschiebung(r.Mul(r.Frobenius(x), y)), r.Mul(x, r.Verschiebung(y))
			if !reflect.DeepEqual(a, b) {
				t.Fatalf("V(F(x)y) = %v, xV(y) = %v", a, b)
			}
		}
	}
}

func TestExamples(t *testing.T) {
	two := New(5, 6, 0).Components([]int{2})
	if !reflect.DeepEqual(two, Vec{{2}, {4}, {3}, {0}, {4}, {2}}) {
		t.Errorf("components of 2 in Z_5: %v", two)
	}
	r := New(2, 5, 0)
	if x := r.Components([]int{2}); !reflect.DeepEqual(x, Vec{{0}, {1}, {0}, {0}, {0}}) {
		t.Errorf("components of 2 in Z_2: %v", x)
	}
	if x := r.Components([]int{31}); !reflect.DeepEqual(x, Vec{{1}, {1}, {1}, {1}, {1}}) {
		t.Errorf("components of -1 in Z_2: %v", x)
	}
}
