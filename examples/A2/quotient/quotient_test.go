package quotient

import (
	"fmt"
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/field"
)

func rats(xs ...int64) []*big.Rat {
	v := make([]*big.Rat, len(xs))
	for i, x := range xs {
		v[i] = big.NewRat(x, 1)
	}
	return v
}

// The line W spanned by (1, 1, 1) in Q^3: the normal form of (2, 3, 5) is
// (0, 1, 3), and (2, 3, 5) and (5, 6, 8) lie in the same coset.
func TestNormalFormQ(t *testing.T) {
	var q field.Q
	w := Span[*big.Rat](q, 3, [][]*big.Rat{rats(1, 1, 1)})
	nf := w.NormalForm(rats(2, 3, 5))
	if fmt.Sprint(nf) != fmt.Sprint(rats(0, 1, 3)) {
		t.Fatalf("normal form %v", nf)
	}
	if !w.SameCoset(rats(2, 3, 5), rats(5, 6, 8)) || w.SameCoset(rats(2, 3, 5), rats(2, 3, 4)) {
		t.Fatal("cosets of the line")
	}
	if w.Codim() != 2 || fmt.Sprint(w.Coords(rats(2, 3, 5))) != fmt.Sprint(rats(1, 3)) {
		t.Fatal("coordinates in Q^3 / W")
	}
}

// The plane x + y + z = 0 in Q^3, spanned by (1, -1, 0) and (0, 1, -1):
// the cosets are the planes x + y + z = c, and the normal form keeps only c.
func TestPlaneQ(t *testing.T) {
	var q field.Q
	w := Span[*big.Rat](q, 3, [][]*big.Rat{rats(1, -1, 0), rats(0, 1, -1)})
	if fmt.Sprint(w.NormalForm(rats(4, -2, 7))) != fmt.Sprint(rats(0, 0, 9)) {
		t.Fatalf("normal form %v", w.NormalForm(rats(4, -2, 7)))
	}
}

// The Hamming code of A1 is a subspace of dimension 4 of F_2^7. Its
// quotient has dimension 3 and 8 cosets of 16 vectors each, two vectors lie
// in one coset exactly when they have the same syndrome, and each coset
// holds exactly one vector with at most one entry 1.
func TestHammingQuotient(t *testing.T) {
	f2, _ := field.NewFp(2)
	vec := func(code int) []int64 {
		v := make([]int64, 7)
		for j := range v {
			v[j] = int64(code >> j & 1)
		}
		return v
	}
	syndrome := func(v []int64) int { // H has the binary digits of j + 1 in column j
		s := 0
		for j, x := range v {
			if x == 1 {
				s ^= j + 1
			}
		}
		return s
	}
	var gens [][]int64
	for c := 0; c < 128; c++ {
		if syndrome(vec(c)) == 0 {
			gens = append(gens, vec(c))
		}
	}
	w := Span[int64](f2, 7, gens)
	if len(gens) != 16 || w.Dim() != 4 || w.Codim() != 3 {
		t.Fatalf("code: %d words, dim %d", len(gens), w.Dim())
	}
	size := map[string]int{}
	light := map[string]int{}
	for c := 0; c < 128; c++ {
		v := vec(c)
		key := fmt.Sprint(w.NormalForm(v))
		size[key]++
		weight := 0
		for _, x := range v {
			weight += int(x)
		}
		if weight <= 1 {
			light[key]++
		}
		if w.SameCoset(v, vec(0)) != (syndrome(v) == 0) || w.SameCoset(v, vec(1)) != (syndrome(v) == 1) {
			t.Fatalf("coset of %v", v)
		}
	}
	if len(size) != 8 {
		t.Fatalf("%d cosets", len(size))
	}
	for k, n := range size {
		if n != 16 || light[k] != 1 {
			t.Fatalf("coset %s: %d vectors, %d light", k, n, light[k])
		}
	}
}

// The normal form is linear: NF(au + v) = a NF(u) + NF(v), and it is zero
// exactly on W. Random tests over F_5.
func TestLinearF5(t *testing.T) {
	f5, _ := field.NewFp(5)
	rng := rand.New(rand.NewSource(1))
	rnd := func(n int) []int64 {
		v := make([]int64, n)
		for j := range v {
			v[j] = rng.Int63n(5)
		}
		return v
	}
	for trial := 0; trial < 200; trial++ {
		w := Span[int64](f5, 6, [][]int64{rnd(6), rnd(6), rnd(6)})
		u, v, a := rnd(6), rnd(6), rng.Int63n(5)
		lhs := make([]int64, 6)
		for j := range lhs {
			lhs[j] = f5.Add(f5.Mul(a, u[j]), v[j])
		}
		nu, nv, nl := w.NormalForm(u), w.NormalForm(v), w.NormalForm(lhs)
		for j := range nl {
			if nl[j] != f5.Add(f5.Mul(a, nu[j]), nv[j]) {
				t.Fatal("normal form is not linear")
			}
		}
		for _, b := range w.Basis {
			if !w.Contains(b) {
				t.Fatal("basis vector outside W")
			}
		}
	}
}

// F[x] modulo the multiples of p. In the polynomials of degree below 6 over
// F_5, with the coefficients listed from x^5 down to 1, the multiples of
// p = x^2 + 2x + 3 form a subspace of codimension 2, and the normal form of
// each polynomial is its remainder after division by p.
func TestPolynomialsModP(t *testing.T) {
	f5, _ := field.NewFp(5)
	const n = 6
	p := []int64{3, 2, 1} // 3 + 2x + x^2, from the constant term up
	rev := func(a []int64) []int64 {
		b := make([]int64, len(a))
		for i := range a {
			b[len(a)-1-i] = a[i]
		}
		return b
	}
	var gens [][]int64
	for k := 0; k+len(p) <= n; k++ { // x^k p
		g := make([]int64, n)
		copy(g[k:], p)
		gens = append(gens, rev(g))
	}
	w := Span[int64](f5, n, gens)
	if w.Codim() != 2 {
		t.Fatalf("codimension %d", w.Codim())
	}
	a := make([]int64, n)
	for code := 0; code < 15625; code++ {
		c := code
		for i := range a {
			a[i] = int64(c % 5)
			c /= 5
		}
		nf := rev(w.NormalForm(rev(a)))
		r := PolyRem[int64](f5, a, p)
		if fmt.Sprint(nf[:2]) != fmt.Sprint(r) || fmt.Sprint(nf[2:]) != fmt.Sprint(make([]int64, n-2)) {
			t.Fatalf("%v: normal form %v, remainder %v", a, nf, r)
		}
	}
}

// The compute exercise of Chapter 2: W spanned by (1, 2, 3, 4) and (0, 1, 1, 1) in F_5^4. The 625 vectors fall
// into 25 cosets of 25 vectors, and every normal form is zero in the pivot columns 1 and 2.
func TestCountCosetsF5(t *testing.T) {
	f5, _ := field.NewFp(5)
	w := Span[int64](f5, 4, [][]int64{{1, 2, 3, 4}, {0, 1, 1, 1}})
	if w.Dim() != 2 || w.Pivots[0] != 0 || w.Pivots[1] != 1 {
		t.Fatalf("dim %d, pivots %v", w.Dim(), w.Pivots)
	}
	count := map[string]int{}
	for n := 0; n < 625; n++ {
		v := []int64{int64(n % 5), int64(n / 5 % 5), int64(n / 25 % 5), int64(n / 125)}
		u := w.NormalForm(v)
		if u[0] != 0 || u[1] != 0 {
			t.Fatalf("normal form %v of %v is not zero in the pivot columns", u, v)
		}
		count[fmt.Sprint(u)]++
	}
	if len(count) != 25 {
		t.Fatalf("%d cosets, want 25", len(count))
	}
	for k, c := range count {
		if c != 25 {
			t.Fatalf("coset %s has %d vectors, want 25", k, c)
		}
	}
}
