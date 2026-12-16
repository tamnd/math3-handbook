package sturm

import (
	"math"
	"testing"
)

func one(float64) float64  { return 1 }
func zero(float64) float64 { return 0 }

// The string -y" = lambda y on [0, 1] with y(0) = y(1) = 0 has the
// eigenvalues (k pi)^2.
func TestDirichlet(t *testing.T) {
	pr := Problem{P: one, Q: zero, W: one, A: 0, B: 1, Alpha: 0, Beta: math.Pi}
	for k := 1; k <= 5; k++ {
		lam, err := pr.Eigenvalue(k, 2000, 1e-12)
		want := math.Pow(float64(k)*math.Pi, 2)
		if err != nil || math.Abs(lam-want) > 1e-6*want {
			t.Errorf("k=%d: got %v, want %v (%v)", k, lam, want, err)
		}
	}
}

// With y'(0) = y'(1) = 0 the eigenvalues are ((k-1) pi)^2, starting at 0.
func TestNeumann(t *testing.T) {
	pr := Problem{P: one, Q: zero, W: one, A: 0, B: 1, Alpha: math.Pi / 2, Beta: math.Pi / 2}
	for k := 1; k <= 4; k++ {
		lam, err := pr.Eigenvalue(k, 2000, 1e-12)
		want := math.Pow(float64(k-1)*math.Pi, 2)
		if err != nil || math.Abs(lam-want) > 1e-6*math.Max(1, want) {
			t.Errorf("k=%d: got %v, want %v (%v)", k, lam, want, err)
		}
	}
}

// The string with the density 1/(1+t)^2 has the eigenvalues
// 1/4 + (k pi / ln 2)^2, from the solutions sqrt(1+t) sin(mu ln(1+t)).
// The k-th eigenfunction has k-1 zeros inside the interval.
func TestEuler(t *testing.T) {
	w := func(t float64) float64 { return 1 / ((1 + t) * (1 + t)) }
	pr := Problem{P: one, Q: zero, W: w, A: 0, B: 1, Alpha: 0, Beta: math.Pi}
	for k := 1; k <= 5; k++ {
		lam, err := pr.Eigenvalue(k, 4000, 1e-12)
		want := 0.25 + math.Pow(float64(k)*math.Pi/math.Ln2, 2)
		if err != nil || math.Abs(lam-want) > 1e-6*want {
			t.Errorf("k=%d: got %v, want %v (%v)", k, lam, want, err)
		}
		_, ys := pr.Eigenfunction(lam, 4000)
		if z := Zeros(ys); z != k-1 {
			t.Errorf("k=%d: %d zeros, want %d", k, z, k-1)
		}
		if math.Abs(ys[len(ys)-1]) > 1e-5 {
			t.Errorf("k=%d: y(1) = %v", k, ys[len(ys)-1])
		}
	}
}

// The eigenvalues increase, and theta(b, lambda) increases with lambda.
func TestMonotone(t *testing.T) {
	p := func(t float64) float64 { return 1 + t }
	pr := Problem{P: p, Q: func(t float64) float64 { return t }, W: one, A: 0, B: 1,
		Alpha: 0, Beta: math.Pi - math.Atan(0.5)}
	prev := math.Inf(-1)
	for lam := -20.0; lam <= 300; lam += 10 {
		th := pr.Theta(lam, 2000)
		if th <= prev {
			t.Fatalf("theta not increasing at lambda=%v", lam)
		}
		prev = th
	}
	prevLam := math.Inf(-1)
	for k := 1; k <= 5; k++ {
		lam, err := pr.Eigenvalue(k, 4000, 1e-12)
		if err != nil || lam <= prevLam {
			t.Fatalf("k=%d: %v (%v)", k, lam, err)
		}
		prevLam = lam
	}
}
