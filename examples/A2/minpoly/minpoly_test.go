package minpoly

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

func TestOpening(t *testing.T) {
	// A = [1 2; 3 4]: A^2 = 5A + 2I, so m = chi = x^2 - 5x - 2
	a := FromInts([][]int64{{1, 2}, {3, 4}})
	m := MinPoly(a)
	if !poly.Equal(m, poly.New(-2, -5, 1)) || !poly.Equal(CharPoly(a), m) {
		t.Fatalf("m = %v, chi = %v", m, CharPoly(a))
	}
	// A^3 = 27A + 10I
	a3 := Mul(a, Mul(a, a))
	if !Equal(a3, Eval(poly.New(10, 27), a)) {
		t.Fatalf("A^3 = %v", a3)
	}
}

func TestKrylovText(t *testing.T) {
	a := FromInts([][]int64{{2, 1, 0}, {0, 2, 0}, {0, 0, 3}})
	e2 := []*big.Rat{big.NewRat(0, 1), big.NewRat(1, 1), big.NewRat(0, 1)}
	if m := LocalMinPoly(a, e2); !poly.Equal(m, poly.New(4, -4, 1)) {
		t.Fatalf("m_e2 = %v", m)
	}
	want := poly.Mul(poly.New(4, -4, 1), poly.New(-3, 1))
	if m := MinPoly(a); !poly.Equal(m, want) || !poly.Equal(MinPolyByColumns(a), want) {
		t.Fatalf("m = %v", m)
	}
	d := FromInts([][]int64{{2, 0, 0}, {0, 2, 0}, {0, 0, 3}})
	if m := MinPoly(d); !poly.Equal(m, poly.New(6, -5, 1)) {
		t.Fatalf("m = %v", m)
	}
	if c := CharPoly(d); !poly.Equal(c, want) {
		t.Fatalf("chi = %v", c)
	}
}

func TestSpecial(t *testing.T) {
	// the shift on F^4 has m = x^4; a projection has m = x^2 - x
	n := FromInts([][]int64{{0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}, {0, 0, 0, 0}})
	if m := MinPoly(n); !poly.Equal(m, poly.New(0, 0, 0, 0, 1)) {
		t.Fatalf("m = %v", m)
	}
	p := FromInts([][]int64{{1, -2}, {0, 0}})
	if m := MinPoly(p); !poly.Equal(m, poly.New(0, -1, 1)) {
		t.Fatalf("m = %v", m)
	}
	// the rotation by a right angle: x^2 + 1
	r := FromInts([][]int64{{0, -1}, {1, 0}})
	if m := MinPoly(r); !poly.Equal(m, poly.New(1, 0, 1)) {
		t.Fatalf("m = %v", m)
	}
	// the companion matrix of x^3 - 2x + 5 has it as m and chi
	c := FromInts([][]int64{{0, 0, -5}, {1, 0, 2}, {0, 1, 0}})
	if m := MinPoly(c); !poly.Equal(m, poly.New(5, -2, 0, 1)) || !poly.Equal(CharPoly(c), m) {
		t.Fatalf("m = %v", m)
	}
}

func TestPrimaryText(t *testing.T) {
	// A = [4 -2; 1 1], chi = (x - 2)(x - 3); E_2 = 3I - A and E_3 = A - 2I
	a := FromInts([][]int64{{4, -2}, {1, 1}})
	es, err := PrimaryProjections(a, []poly.Poly{poly.New(-2, 1), poly.New(-3, 1)})
	if err != nil {
		t.Fatal(err)
	}
	if !Equal(es[0], FromInts([][]int64{{-1, 2}, {-1, 2}})) || !Equal(es[1], FromInts([][]int64{{2, -2}, {1, -1}})) {
		t.Fatalf("E = %v", es)
	}
	if _, err := PrimaryProjections(a, []poly.Poly{poly.New(-2, 1)}); err != ErrNotKilled {
		t.Fatalf("err = %v", err)
	}
}

func TestPrimaryR4(t *testing.T) {
	// the matrix of the figure: m = (x^2 + 1)(x - 2)^2, in a basis that hides the blocks
	b := FromInts([][]int64{{0, -1, 0, 0}, {1, 0, 0, 0}, {0, 0, 2, 1}, {0, 0, 0, 2}})
	s := FromInts([][]int64{{1, 0, 1, 0}, {1, 1, 0, 0}, {0, 1, 1, 1}, {0, 0, 0, 1}})
	sinv := inverse(s)
	a := Mul(Mul(s, b), sinv)
	f1, f2 := poly.New(1, 0, 1), poly.New(4, -4, 1)
	if m := MinPoly(a); !poly.Equal(m, poly.Mul(f1, f2)) {
		t.Fatalf("m = %v", m)
	}
	es, err := PrimaryProjections(a, []poly.Poly{f1, f2})
	if err != nil {
		t.Fatal(err)
	}
	sum := AddScaled(es[0], big.NewRat(1, 1), es[1])
	if !Equal(sum, Identity(4)) || !Equal(Mul(es[0], es[0]), es[0]) || !IsZero(Mul(es[0], es[1])) {
		t.Fatal("not a pair of complementary projections")
	}
	if Rank(es[0]) != 2 || Rank(es[1]) != 2 || !Equal(Mul(a, es[0]), Mul(es[0], a)) {
		t.Fatal("ranks or commuting fail")
	}
	if !IsZero(Mul(Eval(f1, a), es[0])) || !IsZero(Mul(Eval(f2, a), es[1])) {
		t.Fatal("the images are not the kernels")
	}
}

func inverse(a Matrix) Matrix {
	n := len(a)
	w := make(Matrix, n)
	for i := range a {
		w[i] = make([]*big.Rat, 2*n)
		for j := 0; j < 2*n; j++ {
			w[i][j] = new(big.Rat)
		}
		for j := 0; j < n; j++ {
			w[i][j].Set(a[i][j])
		}
		w[i][n+i].SetInt64(1)
	}
	for c := 0; c < n; c++ {
		p := c
		for w[p][c].Sign() == 0 {
			p++
		}
		w[c], w[p] = w[p], w[c]
		f := new(big.Rat).Inv(w[c][c])
		for j := range w[c] {
			w[c][j].Mul(w[c][j], f)
		}
		for i := 0; i < n; i++ {
			if i != c && w[i][c].Sign() != 0 {
				g := new(big.Rat).Set(w[i][c])
				for j := range w[i] {
					w[i][j].Sub(w[i][j], new(big.Rat).Mul(g, w[c][j]))
				}
			}
		}
	}
	r := make(Matrix, n)
	for i := range r {
		r[i] = w[i][n:]
	}
	return r
}

func TestRandomCayleyHamilton(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 40; trial++ {
		n := 1 + rng.Intn(5)
		a := Zero(n)
		for i := range a {
			for j := range a[i] {
				a[i][j].SetInt64(int64(rng.Intn(5) - 2))
			}
		}
		chi, m := CharPoly(a), MinPoly(a)
		if !IsZero(Eval(chi, a)) || !IsZero(Eval(m, a)) {
			t.Fatal("chi(A) or m(A) is not zero")
		}
		if _, r := poly.DivMod(chi, m); !r.IsZero() {
			t.Fatalf("m = %v does not divide chi = %v", m, chi)
		}
		if !poly.Equal(m, MinPolyByColumns(a)) {
			t.Fatal("the two Krylov methods differ")
		}
	}
}

func TestNilpotentCount(t *testing.T) {
	// over F_2 there are 2^(n^2 - n) nilpotent n by n matrices: 4 for n = 2, 64 for n = 3
	for n, want := range map[int]int{2: 4, 3: 64} {
		count := 0
		for bits := 0; bits < 1<<(n*n); bits++ {
			a := make([][]int, n)
			for i := range a {
				a[i] = make([]int, n)
				for j := range a[i] {
					a[i][j] = bits >> (i*n + j) & 1
				}
			}
			p := a
			for k := 1; k < n; k++ {
				p = mulMod2(p, a)
			}
			zero := true
			for i := range p {
				for j := range p[i] {
					zero = zero && p[i][j] == 0
				}
			}
			if zero {
				count++
			}
		}
		if count != want {
			t.Fatalf("n = %d: %d nilpotent matrices, want %d", n, count, want)
		}
	}
}

func mulMod2(a, b [][]int) [][]int {
	n := len(a)
	c := make([][]int, n)
	for i := range c {
		c[i] = make([]int, n)
		for j := range c[i] {
			for l := 0; l < n; l++ {
				c[i][j] ^= a[i][l] & b[l][j]
			}
		}
	}
	return c
}
