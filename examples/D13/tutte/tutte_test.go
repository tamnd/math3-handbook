package tutte

import (
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
	"github.com/tamnd/math3-handbook/examples/D13/minors"
)

// graph is a multigraph with the vertices 0, ..., nv - 1.
type graph struct {
	nv    int
	edges [][2]int
}

// randomGraphs returns count multigraphs with 1 to 6 vertices and 0 to 9 edges, with loops and parallel edges.
func randomGraphs(count int, seed uint64) []graph {
	rng := rand.New(rand.NewPCG(seed, 7))
	out := make([]graph, count)
	for k := range out {
		nv := 1 + rng.IntN(6)
		m := rng.IntN(10)
		g := graph{nv: nv}
		for range m {
			g.edges = append(g.edges, [2]int{rng.IntN(nv), rng.IntN(nv)})
		}
		out[k] = g
	}
	return out
}

// named returns K_4, K_5, the Fano matroid, the non-Fano matroid, the Vámos matroid and U_{2,4}.
func named() []*matroid.Matroid {
	return []*matroid.Matroid{
		matroid.Graphic(4, minors.Complete(4)), matroid.Graphic(5, minors.Complete(5)), fano(), nonFano(),
		matroid.Vamos(), matroid.Uniform(2, 4),
	}
}

// fanoVectors are the points 1, ..., 7 of @prop:mdm-fano, the columns of the generator matrix of the Fano code.
var fanoVectors = [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 0}, {1, 0, 1}, {0, 1, 1}, {1, 1, 1}}

func fano() *matroid.Matroid    { return flats.Vectors(2, fanoVectors) }
func nonFano() *matroid.Matroid { return flats.Vectors(3, fanoVectors) }

// small returns all matroids with at most five elements up to isomorphism, the named matroids, and the cycle
// matroids of 200 random multigraphs.
func small() []*matroid.Matroid {
	var out []*matroid.Matroid
	for n := range 6 {
		out = append(out, flats.Classes(n)...)
	}
	out = append(out, named()...)
	for _, g := range randomGraphs(200, 1) {
		out = append(out, matroid.Graphic(g.nv, g.edges))
	}
	return out
}

func randomOrder(rng *rand.Rand, n int) []int {
	return Places(rng.Perm(n))
}

// The three ways to compute T agree, for the least element and for random choices in the recursion, and for the
// natural order and a random order of the activities.
func TestThreeWays(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 3))
	for _, m := range small() {
		a := BySubsets(m)
		b := ByRecursion(m, nil)
		c := ByRecursion(m, func(rest Set) int {
			var es []int
			for e := range m.N {
				if rest.Has(e) {
					es = append(es, e)
				}
			}
			return es[rng.IntN(len(es))]
		})
		d := ByActivities(m, Identity(m.N))
		e := ByActivities(m, randomOrder(rng, m.N))
		if !a.Equal(b) || !a.Equal(c) || !a.Equal(d) || !a.Equal(e) {
			t.Fatalf("the three ways disagree: %v, %v, %v, %v, %v", a, b, c, d, e)
		}
	}
}

// The numbers of K_4: 16 spanning trees, 38 forests, 24 acyclic orientations, 6 flows with 4 values.
func TestK4(t *testing.T) {
	k4 := minors.Complete(4)
	m := matroid.Graphic(4, k4)
	tk := BySubsets(m)
	if tk.String() != "x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3" {
		t.Fatal(tk)
	}
	if tk.Eval(1, 1) != 16 || tk.Eval(2, 1) != 38 || tk.Eval(2, 0) != 24 || AcyclicOrientations(4, k4) != 24 {
		t.Fatal("counts of K_4")
	}
	if Flows(4, k4, []int{4}) != 6 || Flows(4, k4, []int{2, 2}) != 6 || -tk.Eval(0, -3) != 6 {
		t.Fatal("flows of K_4")
	}
}

// prop:ttp-duality and the product rule for direct sums.
func TestDualityAndSums(t *testing.T) {
	ms := small()
	for k, m := range ms {
		a, b := BySubsets(m), BySubsets(minors.Dual(m))
		for i := range a {
			for j := range a[i] {
				if a[i][j] != b.Coeff(j, i) {
					t.Fatalf("duality fails for %v", a)
				}
			}
		}
		n := ms[(k*7+3)%len(ms)]
		if m.N+n.N > 12 {
			continue
		}
		s := BySubsets(minors.Sum(m, n))
		for x := int64(-2); x <= 3; x++ {
			for y := int64(-2); y <= 3; y++ {
				if s.Eval(x, y) != a.Eval(x, y)*BySubsets(n).Eval(x, y) {
					t.Fatal("product rule fails")
				}
			}
		}
	}
}

// prop:ttp-counts.
func TestCounts(t *testing.T) {
	for _, m := range small() {
		tm := BySubsets(m)
		if tm.Eval(1, 1) != int64(len(m.Bases())) || tm.Eval(2, 1) != Independent(m) ||
			tm.Eval(1, 2) != Spanning(m) || tm.Eval(2, 2) != int64(1)<<uint(m.N) {
			t.Fatalf("counts fail for %v", tm)
		}
	}
}

// prop:ttp-characteristic and the chromatic polynomial: P(G, k) = (-1)^r k^c T(1 - k, 0); also T(2, 0) counts the
// acyclic orientations, and T(0, 2) the totally cyclic orientations.
func TestColorings(t *testing.T) {
	for _, g := range randomGraphs(200, 4) {
		if len(g.edges) > 8 {
			continue
		}
		m := matroid.Graphic(g.nv, g.edges)
		tm := BySubsets(m)
		c := Components(g.nv, g.edges, Full(len(g.edges)))
		r := m.Rank()
		for k := int64(0); k <= 4; k++ {
			want := tm.Eval(1-k, 0) * pow(k, c) * pow(-1, r)
			if Colorings(g.nv, g.edges, int(k)) != want {
				t.Fatalf("P(G, %d) for %v", k, g)
			}
		}
		if AcyclicOrientations(g.nv, g.edges) != tm.Eval(2, 0) || TotallyCyclic(g.nv, g.edges) != tm.Eval(0, 2) {
			t.Fatalf("orientations of %v", g)
		}
	}
}

func pow(a int64, k int) int64 {
	var p int64 = 1
	for range k {
		p *= a
	}
	return p
}

// thm:ttp-universal: an invariant with f(M) = a f(M \ e) + b f(M / e), f = y0 f(M \ e) at a loop, f = x0 f(M / e) at
// a coloop and f = 1 on the empty matroid is the sum over A of
// a^(|E \ A| - r(E) + r(A)) b^r(A) (x0 - b)^(r(E) - r(A)) (y0 - a)^(|A| - r(A)), also when a or b is 0.
func TestUniversal(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 6))
	for _, m := range small() {
		a, b, x0, y0 := int64(rng.IntN(5)-2), int64(rng.IntN(5)-2), int64(rng.IntN(5)-2), int64(rng.IntN(5)-2)
		var f func(q minor) int64
		f = func(q minor) int64 {
			s := q.rest()
			if s == 0 {
				return 1
			}
			e := least(s)
			bit := Set(1) << uint(e)
			del, con := minor{q.m, q.c, q.d | bit}, minor{q.m, q.c | bit, q.d}
			switch {
			case q.isLoop(e):
				return y0 * f(del)
			case q.isColoop(e):
				return x0 * f(con)
			}
			return a*f(del) + b*f(con)
		}
		var sum int64
		r := m.Rank()
		for s := range m.Rk {
			rs, size := m.Rk[s], Set(s).Len()
			sum += pow(a, m.N-size-r+rs) * pow(b, rs) * pow(x0-b, r-rs) * pow(y0-a, size-rs)
		}
		if f(minor{m, 0, 0}) != sum {
			t.Fatalf("universal formula fails with a=%d b=%d x0=%d y0=%d", a, b, x0, y0)
		}
	}
}

// prop:ttp-reliability for connected multigraphs, and the values 0 and 1 at p = 0 and p = 1.
func TestReliability(t *testing.T) {
	for _, g := range randomGraphs(300, 8) {
		if Components(g.nv, g.edges, Full(len(g.edges))) != 1 {
			continue
		}
		m := matroid.Graphic(g.nv, g.edges)
		a := Reliability(g.nv, g.edges)
		b := ReliabilityFromT(BySubsets(m), m.N, m.Rank())
		var at1 int64
		for k := range a {
			at1 += a[k]
			if a[k] != b[k] {
				t.Fatalf("reliability of %v: %v and %v", g, a, b)
			}
		}
		want0 := int64(0)
		if g.nv == 1 {
			want0 = 1
		}
		if at1 != 1 || a[0] != want0 {
			t.Fatalf("reliability of %v at 0 or 1", g)
		}
	}
}

// The intervals [B \ IA(B), B ∪ EA(B)] of thm:ttp-activities partition the subsets of E, for random orders.
func TestIntervals(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 10))
	for _, m := range small() {
		pos := randomOrder(rng, m.N)
		hits := make([]int, len(m.Rk))
		for _, b := range m.Bases() {
			lo, hi := Interval(m, pos, b)
			for s := range m.Rk {
				if Set(s)&lo == lo && Set(s)|hi == hi {
					hits[s]++
				}
			}
		}
		for s, h := range hits {
			if h != 1 {
				t.Fatalf("set %b lies in %d intervals", s, h)
			}
		}
	}
}

// cor:ttp-coefficients: the coefficients count bases by activities for every order; the coefficient of x equals the
// coefficient of y when |E| >= 2.
func TestCoefficients(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 12))
	for _, m := range small() {
		tm := BySubsets(m)
		for range 3 {
			pos := randomOrder(rng, m.N)
			var count int64
			for _, b := range m.Bases() {
				if in, ex := Activity(m, pos, b); in == 1 && ex == 0 {
					count++
				}
			}
			if count != tm.Coeff(1, 0) {
				t.Fatal("bases with one internally active element")
			}
		}
		if m.N >= 2 && tm.Coeff(1, 0) != tm.Coeff(0, 1) {
			t.Fatalf("coefficients of x and y differ: %v", tm)
		}
	}
}

// thm:ttp-flows: the number of nowhere-zero flows is (-1)^(|E| - r) T(0, 1 - k) for each group with k elements and
// each orientation.
func TestFlows(t *testing.T) {
	rng := rand.New(rand.NewPCG(13, 14))
	groups := [][]int{{1}, {2}, {3}, {4}, {2, 2}, {5}, {6}, {2, 3}}
	for _, g := range randomGraphs(120, 15) {
		if len(g.edges) > 7 {
			continue
		}
		tm := BySubsets(matroid.Graphic(g.nv, g.edges))
		r := matroid.Graphic(g.nv, g.edges).Rank()
		for _, grp := range groups {
			k := int64(1)
			for _, o := range grp {
				k *= int64(o)
			}
			d := orient(g.edges, Set(rng.Uint32())&Full(len(g.edges)))
			if Flows(g.nv, d, grp) != pow(-1, len(g.edges)-r)*tm.Eval(0, 1-k) {
				t.Fatalf("flows of %v in %v", g, grp)
			}
		}
	}
}

// cor:ttp-faces on plane graphs given with their duals: the proper colorings of G* number k times the nowhere-zero
// flows of G with k values.
func TestFaces(t *testing.T) {
	cases := []struct{ g, dual graph }{
		// K_4 with the outer triangle 012 and the center 3; the faces 013, 123, 023 and the outer face are 0, 1, 2, 3.
		{graph{4, [][2]int{{0, 1}, {0, 2}, {1, 2}, {0, 3}, {1, 3}, {2, 3}}},
			graph{4, [][2]int{{0, 3}, {2, 3}, {1, 3}, {0, 2}, {0, 1}, {1, 2}}}},
		// a triangle with a loop outside at vertex 0; faces: inside the triangle 0, inside the loop 1, outer 2.
		{graph{3, [][2]int{{0, 1}, {1, 2}, {2, 0}, {0, 0}}},
			graph{3, [][2]int{{0, 2}, {0, 2}, {0, 2}, {1, 2}}}},
		// the same with a bridge from vertex 2 to a new vertex 3, which gives a loop of the dual at the outer face.
		{graph{4, [][2]int{{0, 1}, {1, 2}, {2, 0}, {0, 0}, {2, 3}}},
			graph{3, [][2]int{{0, 2}, {0, 2}, {0, 2}, {1, 2}, {2, 2}}}},
	}
	for _, c := range cases {
		if !minors.Equal(minors.Dual(matroid.Graphic(c.g.nv, c.g.edges)), matroid.Graphic(c.dual.nv, c.dual.edges)) {
			t.Fatalf("the dual of %v is wrong", c.g)
		}
		for k := 1; k <= 5; k++ {
			if Colorings(c.dual.nv, c.dual.edges, k) != int64(k)*Flows(c.g.nv, c.g.edges, []int{k}) {
				t.Fatalf("faces of %v with %d colors", c.g, k)
			}
		}
	}
}
