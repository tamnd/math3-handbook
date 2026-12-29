package hyperbolic

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

func ints(v ...int64) []*big.Rat {
	r := make([]*big.Rat, len(v))
	for i, x := range v {
		r[i] = rat(x)
	}
	return r
}

func ones(n int) []*big.Rat {
	r := make([]*big.Rat, n)
	for i := range r {
		r[i] = rat(1)
	}
	return r
}

func randInts(rng *rand.Rand, n int, m int64) []*big.Rat {
	r := make([]*big.Rat, n)
	for i := range r {
		r[i] = rat(rng.Int63n(2*m+1) - m)
	}
	return r
}

func equal(p, q Poly) bool {
	p, q = p.trim(), q.trim()
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i].Cmp(q[i]) != 0 {
			return false
		}
	}
	return true
}

// The two polynomials of part 1 of exr:hpbl-sturm.
func TestSturmByHand(t *testing.T) {
	f := NewPoly(-1, 0, 0, 0, 1)
	seq := Sturm(f)
	if len(seq) != 3 || !equal(seq[2], NewPoly(1)) {
		t.Errorf("Sturm sequence of t^4 - 1: %v", seq)
	}
	if n := CountDistinct(f); n != 2 {
		t.Errorf("t^4 - 1 has %d real roots, want 2", n)
	}
	g := Elementary(3, 2).Restrict(ints(1, 2, 3), ones(3))
	if !equal(g, NewPoly(11, -12, 3)) {
		t.Errorf("e_2((1,2,3) - t 1) = %v", g)
	}
	if n := CountDistinct(g); n != 2 {
		t.Errorf("3t^2 - 12t + 11 has %d real roots, want 2", n)
	}
}

// Part 3 of exr:hpbl-sturm: q = x3^4 - x1^4 - x2^4 at x = (1, 0, 0), e = (0, 0, 1).
func TestQuartic(t *testing.T) {
	q := MPoly{N: 3, Terms: []Term{{rat(1), []int{0, 0, 4}}, {rat(-1), []int{4, 0, 0}}, {rat(-1), []int{0, 4, 0}}}}
	f := q.Restrict(ints(1, 0, 0), ints(0, 0, 1))
	if !equal(f, NewPoly(-1, 0, 0, 0, 1)) {
		t.Errorf("q(x - t e) = %v, want t^4 - 1", f)
	}
	if n := CountReal(f); n != 2 {
		t.Errorf("%d real roots, want 2", n)
	}
	if IsHyperbolicAt(q, ints(1, 0, 0), ints(0, 0, 1)) {
		t.Error("q is hyperbolic at (1, 0, 0)")
	}
}

// Part 2 of exr:hpbl-sturm: e_3(x - t 1) has three real roots for 1000 random x in Z^5.
func TestElementaryRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	p := Elementary(5, 3)
	for range 1000 {
		x := randInts(rng, 5, 10)
		f := p.Restrict(x, ones(5))
		if f.Deg() != 3 || CountReal(f) != 3 {
			t.Fatalf("x = %v: %v has %d real roots", x, f, CountReal(f))
		}
	}
}

// e_k is hyperbolic in the direction 1 for n <= 6 (cor:hpbl-elementary).
func TestElementaryHyperbolic(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for n := 1; n <= 6; n++ {
		for k := 1; k <= n; k++ {
			p := Elementary(n, k)
			if c := p.Eval(ones(n)); c.Cmp(rat(binom(n, k))) != 0 {
				t.Errorf("e_%d(1) = %v in %d variables", k, c, n)
			}
			for range 50 {
				x := randInts(rng, n, 6)
				if !IsHyperbolicAt(p, x, ones(n)) {
					t.Errorf("e_%d in %d variables fails at %v", k, n, x)
				}
			}
			if !IsHyperbolicAt(p, ints(make([]int64, n)...), ones(n)) {
				t.Errorf("e_%d in %d variables fails at 0", k, n)
			}
		}
	}
}

func binom(n, k int) int64 {
	r := int64(1)
	for i := 1; i <= k; i++ {
		r = r * int64(n-k+i) / int64(i)
	}
	return r
}

func TestSquareFree(t *testing.T) {
	// (t - 1)^3 (t + 2)^2 (t^2 + 1)
	f := NewPoly(1)
	for range 3 {
		f = Mul(f, NewPoly(-1, 1))
	}
	for range 2 {
		f = Mul(f, NewPoly(2, 1))
	}
	f = Mul(f, NewPoly(1, 0, 1))
	want := []Factor{{NewPoly(1, 0, 1), 1}, {NewPoly(2, 1), 2}, {NewPoly(-1, 1), 3}}
	got := SquareFree(f)
	if len(got) != len(want) {
		t.Fatalf("SquareFree = %v", got)
	}
	for i := range want {
		if got[i].Mult != want[i].Mult || !equal(got[i].Part, want[i].Part) {
			t.Errorf("factor %d: %v^%d, want %v^%d", i, got[i].Part, got[i].Mult, want[i].Part, want[i].Mult)
		}
	}
	if CountReal(f) != 5 || CountDistinct(f) != 2 {
		t.Errorf("CountReal %d, CountDistinct %d", CountReal(f), CountDistinct(f))
	}
	// e_3(-t 1) = -10 t^3 in five variables: a triple root at 0.
	g := Elementary(5, 3).Restrict(ints(0, 0, 0, 0, 0), ones(5))
	if CountReal(g) != 3 || CountDistinct(g) != 1 {
		t.Errorf("%v: CountReal %d, CountDistinct %d", g, CountReal(g), CountDistinct(g))
	}
}

func TestEigenvalues(t *testing.T) {
	tol := big.NewRat(1, 1e12)
	lam, ok := Eigenvalues(Elementary(4, 4), ints(3, -1, 3, 2), ones(4), tol)
	want := []float64{3, 3, 2, -1}
	if !ok || len(lam) != 4 {
		t.Fatalf("eigenvalues of x1 x2 x3 x4: %v, %v", lam, ok)
	}
	for i := range want {
		if math.Abs(lam[i]-want[i]) > 1e-11 {
			t.Errorf("lambda_%d = %v, want %v", i+1, lam[i], want[i])
		}
	}
	lam, ok = Eigenvalues(Elementary(3, 2), ints(1, 2, 3), ones(3), tol)
	r := 1 / math.Sqrt(3)
	if !ok || len(lam) != 2 || math.Abs(lam[0]-2-r) > 1e-11 || math.Abs(lam[1]-2+r) > 1e-11 {
		t.Errorf("eigenvalues of (1, 2, 3) for e_2: %v, want 2 +- 1/sqrt 3", lam)
	}
	q := MPoly{N: 3, Terms: []Term{{rat(1), []int{0, 0, 4}}, {rat(-1), []int{4, 0, 0}}, {rat(-1), []int{0, 4, 0}}}}
	lam, ok = Eigenvalues(q, ints(1, 0, 0), ints(0, 0, 1), tol)
	if ok || len(lam) != 2 || math.Abs(lam[0]-1) > 1e-11 || math.Abs(lam[1]+1) > 1e-11 {
		t.Errorf("roots of t^4 - 1: %v, %v", lam, ok)
	}
}

// D_1 e_k = (n - k + 1) e_{k-1}.
func TestDerivative(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for n := 1; n <= 6; n++ {
		for k := 1; k <= n; k++ {
			d := Elementary(n, k).Derivative(ones(n))
			e := Elementary(n, k-1)
			for range 10 {
				x := randInts(rng, n, 9)
				lhs := d.Eval(x)
				rhs := new(big.Rat).Mul(rat(int64(n-k+1)), e.Eval(x))
				if lhs.Cmp(rhs) != 0 {
					t.Errorf("n = %d, k = %d, x = %v: %v != %v", n, k, x, lhs, rhs)
				}
			}
		}
	}
}

func det(a [][]*big.Rat) *big.Rat {
	n := len(a)
	m := make([][]*big.Rat, n)
	for i := range a {
		m[i] = make([]*big.Rat, n)
		for j := range a[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	d := rat(1)
	t := new(big.Rat)
	for c := range n {
		r := c
		for r < n && m[r][c].Sign() == 0 {
			r++
		}
		if r == n {
			return new(big.Rat)
		}
		if r != c {
			m[r], m[c] = m[c], m[r]
			d.Neg(d)
		}
		d.Mul(d, m[c][c])
		for i := c + 1; i < n; i++ {
			f := new(big.Rat).Quo(m[i][c], m[c][c])
			for j := c; j < n; j++ {
				m[i][j].Sub(m[i][j], t.Mul(f, m[c][j]))
			}
		}
	}
	return d
}

// e_{n-1}(x) = det(diag(x_1, ..., x_{n-1}) + x_n J) (prop:hpbl-elementary-determinant).
func TestElementaryDeterminant(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for n := 2; n <= 7; n++ {
		p := Elementary(n, n-1)
		for range 20 {
			x := make([]*big.Rat, n)
			for i := range x {
				x[i] = big.NewRat(rng.Int63n(41)-20, rng.Int63n(9)+1)
			}
			a := make([][]*big.Rat, n-1)
			for i := range a {
				a[i] = make([]*big.Rat, n-1)
				for j := range a[i] {
					a[i][j] = new(big.Rat).Set(x[n-1])
				}
				a[i][i].Add(a[i][i], x[i])
			}
			if d, e := det(a), p.Eval(x); d.Cmp(e) != 0 {
				t.Errorf("n = %d, x = %v: det %v, e_{n-1} %v", n, x, d, e)
			}
		}
	}
}
