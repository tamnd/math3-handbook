package exterior

import (
	"math"
	"math/rand"
	"testing"
)

func near(a, b []float64, tol float64) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if math.Abs(a[i]-b[i]) > tol {
			return false
		}
	}
	return true
}

func randVec(n int, r *rand.Rand) []float64 {
	v := make([]float64, n)
	for i := range v {
		v[i] = r.NormFloat64()
	}
	return v
}

func TestSubsetsCount(t *testing.T) {
	for n := 0; n <= 7; n++ {
		for k := 0; k <= n; k++ {
			got := len(Subsets(n, k))
			want := 1
			for i := 0; i < k; i++ {
				want = want * (n - i) / (i + 1)
			}
			if got != want {
				t.Fatalf("n=%d k=%d: %d subsets, want %d", n, k, got, want)
			}
		}
	}
}

// The example of Section 12.2: (1,2,0) ∧ (0,1,3) in R^3.
func TestWedgeExample(t *testing.T) {
	p, err := WedgeVectors([]float64{1, 2, 0}, []float64{0, 1, 3})
	if err != nil {
		t.Fatal(err)
	}
	// Order 12, 13, 23.
	want := []float64{1, 3, 6}
	if !near(p.C, want, 0) {
		t.Fatalf("got %v, want %v", p.C, want)
	}
}

func TestWedgeAnticommutes(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	u, v := FromVector(randVec(5, r)), FromVector(randVec(5, r))
	uv, _ := Wedge(u, v)
	vu, _ := Wedge(v, u)
	for i := range uv.C {
		if math.Abs(uv.C[i]+vu.C[i]) > 1e-12 {
			t.Fatalf("u∧v + v∧u has coefficient %g", uv.C[i]+vu.C[i])
		}
	}
	uu, _ := Wedge(u, u)
	if Norm(uu) > 1e-12 {
		t.Fatalf("u∧u has norm %g", Norm(uu))
	}
}

func TestWedgeAssociative(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	a, _ := WedgeVectors(randVec(6, r), randVec(6, r))
	b := FromVector(randVec(6, r))
	c, _ := WedgeVectors(randVec(6, r), randVec(6, r))
	ab, _ := Wedge(a, b)
	abc1, _ := Wedge(ab, c)
	bc, _ := Wedge(b, c)
	abc2, _ := Wedge(a, bc)
	if !near(abc1.C, abc2.C, 1e-10) {
		t.Fatalf("(a∧b)∧c = %v, a∧(b∧c) = %v", abc1.C, abc2.C)
	}
	// Degrees 2 and 2: a∧c = c∧a.
	ac, _ := Wedge(a, c)
	ca, _ := Wedge(c, a)
	if !near(ac.C, ca.C, 1e-10) {
		t.Fatal("2-vectors do not commute")
	}
}

func TestTopIsDeterminant(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for n := 1; n <= 6; n++ {
		vs := make([][]float64, n)
		a := make([][]float64, n)
		for j := range vs {
			vs[j] = randVec(n, r)
		}
		for i := range a {
			a[i] = make([]float64, n)
			for j := range vs {
				a[i][j] = vs[j][i]
			}
		}
		p, _ := WedgeVectors(vs...)
		if math.Abs(p.C[0]-Det(a)) > 1e-9 {
			t.Fatalf("n=%d: top coefficient %g, det %g", n, p.C[0], Det(a))
		}
	}
}

func TestPluckerMatchesWedge(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	vs := [][]float64{randVec(5, r), randVec(5, r), randVec(5, r)}
	p, _ := WedgeVectors(vs...)
	q, _ := Plucker(vs...)
	if !near(p.C, q, 1e-10) {
		t.Fatalf("wedge %v, minors %v", p.C, q)
	}
}

func TestPluckerRelation(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	p, _ := Plucker(randVec(4, r), randVec(4, r))
	if math.Abs(PluckerRelation(p)) > 1e-12 {
		t.Fatalf("relation %g on a decomposable 2-vector", PluckerRelation(p))
	}
	// e1∧e2 + e3∧e4 is not decomposable.
	if got := PluckerRelation([]float64{1, 0, 0, 0, 0, 1}); got != 1 {
		t.Fatalf("relation %g, want 1", got)
	}
}

func TestGramVolume(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for k := 1; k <= 4; k++ {
		vs := make([][]float64, k)
		for i := range vs {
			vs[i] = randVec(6, r)
		}
		p, _ := WedgeVectors(vs...)
		if math.Abs(Norm(p)-GramVolume(vs...)) > 1e-9 {
			t.Fatalf("k=%d: norm %g, Gram volume %g", k, Norm(p), GramVolume(vs...))
		}
	}
}

func TestHodge(t *testing.T) {
	// In R^3 the star of u∧v is the cross product u×v.
	u, v := []float64{1, 2, 3}, []float64{4, 5, 6}
	p, _ := WedgeVectors(u, v)
	got := Hodge(p).C
	want := []float64{2*6 - 3*5, 3*4 - 1*6, 1*5 - 2*4}
	if !near(got, want, 1e-12) {
		t.Fatalf("star(u∧v) = %v, want u×v = %v", got, want)
	}
	// α ∧ ⋆β = <α, β> vol, and ⋆⋆ = (-1)^{k(n-k)}.
	r := rand.New(rand.NewSource(7))
	n := 5
	a, _ := WedgeVectors(randVec(n, r), randVec(n, r))
	b, _ := WedgeVectors(randVec(n, r), randVec(n, r))
	ab, _ := Wedge(a, Hodge(b))
	dot := 0.0
	for i := range a.C {
		dot += a.C[i] * b.C[i]
	}
	if math.Abs(ab.C[0]-dot) > 1e-10 {
		t.Fatalf("a∧⋆b = %g, <a,b> = %g", ab.C[0], dot)
	}
	ss := Hodge(Hodge(a))
	if !near(ss.C, a.C, 1e-12) { // k(n-k) = 6 is even
		t.Fatal("⋆⋆ is not the identity on 2-vectors of R^5")
	}
}
