package tvdual

import (
	"math"
	"math/rand"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The opening: b = (0, 0, 3, 3) and λ = 1 give u = (1/2, 1/2, 5/2, 5/2) and p = (1/2, 1, 1/2), with the value 5/2 on
// both sides, and the dual path (0, 1/2, 1, 7/2, 6).
func TestOpening(t *testing.T) {
	b := []float64{0, 0, 3, 3}
	p := []float64{0.5, 1, 0.5}
	u := FromDual(b, p)
	want := []float64{0.5, 0.5, 2.5, 2.5}
	for i := range u {
		if u[i] != want[i] {
			t.Fatalf("u = %v", u)
		}
	}
	if Primal(b, u, 1) != 2.5 || Dual(b, p) != 2.5 {
		t.Fatalf("values %v %v", Primal(b, u, 1), Dual(b, p))
	}
	s := Path(b, p)
	for j, w := range []float64{0, 0.5, 1, 3.5, 6} {
		if s[j] != w {
			t.Fatalf("path %v", s)
		}
	}
	r, err := Denoise(b, 1, 1e-10, 100000)
	if err != nil {
		t.Fatal(err)
	}
	for i := range want {
		if !near(r.U[i], want[i], 1e-4) {
			t.Fatalf("Denoise gives %v", r.U)
		}
	}
	for i, w := range p {
		if !near(r.P[i], w, 1e-4) {
			t.Fatalf("Denoise gives p = %v", r.P)
		}
	}
}

// The step of height 3 in the middle of four points: the result is constant exactly when λ ≥ 3.
func TestStepConstant(t *testing.T) {
	b := []float64{0, 0, 3, 3}
	for _, c := range []struct {
		lambda float64
		flat   bool
	}{{2.9, false}, {3, true}, {3.5, true}} {
		r, err := Denoise(b, c.lambda, 1e-12, 1000000)
		if err != nil {
			t.Fatal(err)
		}
		flat := near(r.U[0], r.U[3], 1e-5)
		if flat != c.flat {
			t.Fatalf("lambda %v: u = %v", c.lambda, r.U)
		}
	}
}

// Weak duality on random data: Dual(p) ≤ Primal(u) for every u and every p in the box, and Denoise brings the two
// values together.
func TestRandomEqualValues(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for trial := 0; trial < 200; trial++ {
		n := 2 + rng.Intn(30)
		lambda := rng.Float64() * 2
		b := make([]float64, n)
		for i := range b {
			b[i] = rng.NormFloat64() * 3
		}
		u := make([]float64, n)
		for i := range u {
			u[i] = rng.NormFloat64() * 3
		}
		p := make([]float64, n-1)
		for i := range p {
			p[i] = (2*rng.Float64() - 1) * lambda
		}
		if Dual(b, p) > Primal(b, u, lambda)+1e-12 {
			t.Fatalf("weak duality fails")
		}
		r, err := Denoise(b, lambda, 1e-8, 2000000)
		if err != nil {
			t.Fatalf("trial %d: %v, gap %v", trial, err, r.Gap)
		}
		if !near(Primal(b, r.U, lambda), Dual(b, r.P), 1e-8) {
			t.Fatalf("values differ")
		}
		for _, q := range r.P {
			if math.Abs(q) > lambda {
				t.Fatalf("p leaves the box")
			}
		}
	}
}

func TestInput(t *testing.T) {
	if _, err := Denoise([]float64{1}, 1, 0, 10); err != ErrInput {
		t.Fatal("one entry accepted")
	}
	if _, err := Denoise([]float64{1, 2}, -1, 0, 10); err != ErrInput {
		t.Fatal("negative lambda accepted")
	}
	if _, err := Denoise([]float64{0, 0, 3, 3}, 1, 1e-12, 0); err != ErrSteps {
		t.Fatal("no ErrSteps")
	}
}
