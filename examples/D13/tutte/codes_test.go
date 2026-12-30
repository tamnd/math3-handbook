package tutte

import (
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
	"github.com/tamnd/math3-handbook/examples/D13/minors"
)

// randomCode returns a generator matrix of a random code over F_p of length n: the rows of a random matrix, reduced
// to a basis of their span. Some columns may be zero.
func randomCode(rng *rand.Rand, p, n int) [][]int {
	rows := rng.IntN(n + 1)
	g := make([][]int, rows)
	for i := range g {
		g[i] = make([]int, n)
		for j := range g[i] {
			if rng.IntN(3) > 0 {
				g[i][j] = rng.IntN(p)
			}
		}
	}
	return Dual(p, n, Dual(p, n, g))
}

// fanoCode is the code over F_2 whose generator matrix has the seven nonzero vectors of F_2^3 as its columns.
func fanoCode() [][]int {
	g := make([][]int, 3)
	for i := range g {
		g[i] = make([]int, 7)
		for j, v := range fanoVectors {
			g[i][j] = v[i]
		}
	}
	return g
}

// Greene's theorem (thm:ttp-greene) and the MacWilliams identity, for random codes over F_2, F_3 and F_5, for the zero
// code and for codes with a zero column; and the matroid of the dual code is the dual matroid.
func TestGreene(t *testing.T) {
	rng := rand.New(rand.NewPCG(21, 22))
	for _, p := range []int{2, 3, 5} {
		for range 60 {
			n := 1 + rng.IntN(6)
			if p == 5 {
				n = 1 + rng.IntN(4)
			}
			g := randomCode(rng, p, n)
			r := len(g)
			m := Columns(p, n, g)
			if m.Rank() != r || Rank(p, n, g) != r {
				t.Fatal("rank of the code")
			}
			w := Weights(p, n, g)
			if !slices.Equal(Greene(BySubsets(m), p, n, r), w) {
				t.Fatalf("Greene fails for %v over F_%d", g, p)
			}
			h := Dual(p, n, g)
			if !slices.Equal(MacWilliams(w, p, r), Weights(p, n, h)) {
				t.Fatalf("MacWilliams fails for %v over F_%d", g, p)
			}
			if !minors.Equal(Columns(p, n, h), minors.Dual(m)) {
				t.Fatalf("the dual code does not give the dual matroid: %v over F_%d", g, p)
			}
		}
	}
	zero := Weights(2, 4, nil)
	if !slices.Equal(zero, []int64{1, 0, 0, 0, 0}) || !slices.Equal(Greene(BySubsets(Columns(2, 4, nil)), 2, 4, 0), zero) {
		t.Fatal("the zero code")
	}
	f := fanoCode()
	if !slices.Equal(Weights(2, 7, f), []int64{1, 0, 0, 0, 7, 0, 0, 0}) {
		t.Fatal("the Fano code")
	}
	if !slices.Equal(Weights(2, 7, Dual(2, 7, f)), []int64{1, 0, 0, 7, 7, 0, 0, 1}) {
		t.Fatal("the Hamming code")
	}
}

// exr:ttp-bicycle: T(M; -1, -1) = (-1)^n (-2)^d for a binary code of length n with d = dim(C ∩ C⊥).
func TestBicycle(t *testing.T) {
	rng := rand.New(rand.NewPCG(23, 24))
	for range 400 {
		n := 1 + rng.IntN(9)
		g := randomCode(rng, 2, n)
		d := Hull(2, n, g)
		want := pow(-1, n) * pow(-2, d)
		if got := BySubsets(Columns(2, n, g)).Eval(-1, -1); got != want {
			t.Fatalf("T(-1, -1) = %d, want %d for %v", got, want, g)
		}
	}
}

// TestNumbers prints the numbers that the text of Chapter 11 uses. Run it with go test -v -run Numbers.
func TestNumbers(t *testing.T) {
	k4 := minors.Complete(4)
	t.Log("K_4:", BySubsets(matroid.Graphic(4, k4)))
	t.Log("Fano:", BySubsets(fano()), " non-Fano:", BySubsets(nonFano()))
	t.Log("K_4 - e:", BySubsets(matroid.Graphic(4, k4[:5])), "edges", k4[:5])
	k23 := minors.Bipartite(2, 3)
	t.Log("K_{2,3}:", BySubsets(matroid.Graphic(5, k23)), "trees", BySubsets(matroid.Graphic(5, k23)).Eval(1, 1))
	for n := 1; n <= 5; n++ {
		for r := 0; r <= n; r++ {
			t.Logf("U_{%d,%d}: %v", r, n, BySubsets(matroid.Uniform(r, n)))
		}
	}
	for n := 1; n <= 6; n++ {
		var cyc [][2]int
		for i := range n {
			cyc = append(cyc, [2]int{i, (i + 1) % n})
		}
		t.Logf("C_%d: %v", n, BySubsets(matroid.Graphic(n, cyc)))
	}
	m := matroid.Graphic(4, k4)
	pos := Identity(6)
	t.Log("edges of K_4 in order:", k4)
	for _, b := range m.Bases() {
		in, ex := Activity(m, pos, b)
		lo, hi := Interval(m, pos, b)
		t.Logf("tree %06b: internal %d external %d interval [%06b, %06b]", b, in, ex, lo, hi)
	}
	t.Log("Hamming weights:", Weights(2, 7, Dual(2, 7, fanoCode())), "Fano code weights:", Weights(2, 7, fanoCode()))
	t.Log("K_4 reliability (coefficients of p^k):", Reliability(4, k4))
	t.Log("K_4 flows Z_3:", Flows(4, k4, []int{3}), "Z_4:", Flows(4, k4, []int{4}), "Z_5:", Flows(4, k4, []int{5}))
	t.Log("K_4 totally cyclic:", TotallyCyclic(4, k4), "acyclic:", AcyclicOrientations(4, k4))
	for k := 0; k <= 4; k++ {
		t.Logf("P(K_4, %d) = %d", k, Colorings(4, k4, k))
	}
}
