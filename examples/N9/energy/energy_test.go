package energy

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N9/heat"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g within %g", name, got, want, tol)
	}
}

// block is the start 1 on 0.3 <= j/n <= 0.7 and 0 elsewhere.
func block(n int) []float64 {
	u := make([]float64, n+1)
	for j := range u {
		if 10*j >= 3*n && 10*j <= 7*n {
			u[j] = 1
		}
	}
	return u
}

func sine(n, m int) []float64 {
	u := make([]float64, n+1)
	for j := 1; j < n; j++ {
		u[j] = math.Sin(math.Pi * float64(m*j) / float64(n))
	}
	return u
}

func bounds(u []float64) (lo, hi float64) {
	lo, hi = u[0], u[0]
	for _, v := range u {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
	}
	return lo, hi
}

func TestNormNeverGrows(t *testing.T) {
	const n = 50
	for _, mu := range []float64{0.1, 0.5, 1, 2, 10, 100, 1000} {
		u := block(n)
		norm := Norm(u, 1.0/n)
		for k := 0; k < 200; k++ {
			u = CrankNicolson(u, mu, 1)
			next := Norm(u, 1.0/n)
			if next >= norm {
				t.Fatalf("mu = %g, step %d: norm %g after %g", mu, k, next, norm)
			}
			norm = next
		}
	}
}

func TestCrankFactors(t *testing.T) {
	const n = 20
	for _, mu := range []float64{0.5, 2, 1000} {
		for m := 1; m < n; m++ {
			s := math.Pow(math.Sin(math.Pi*float64(m)/(2*n)), 2)
			want := (1 - 2*mu*s) / (1 + 2*mu*s)
			start := sine(n, m)
			for j, v := range CrankNicolson(start, mu, 1) {
				near(t, "factor", v, want*start[j], 1e-11)
			}
		}
	}
}

func TestCrankMaximum(t *testing.T) {
	lo, hi := bounds(CrankNicolson(block(20), 1, 3))
	if lo < 0 || hi > 1 {
		t.Errorf("mu = 1: values from %g to %g", lo, hi)
	}
	lo, hi = bounds(CrankNicolson(block(20), 10, 1))
	t.Logf("Crank-Nicolson, mu = 10, 1 step: %.4f to %.4f", lo, hi)
	for _, mu := range []float64{2, 2.5, 4, 5} {
		for k := 1; k < 5; k++ {
			a, b := bounds(CrankNicolson(block(20), mu, k))
			c, d := bounds(heat.Explicit(block(20), mu, k))
			t.Logf("mu = %g, k = %d: %.4f to %.4f, explicit %.1f to %.1f", mu, k, a, b, c, d)
		}
	}
}

func TestDecayRate(t *testing.T) {
	const n = 100
	mu := 10.0
	tau := mu / (n * n)
	u := CrankNicolson(block(n), mu, 200)
	v := CrankNicolson(u, mu, 100)
	rate := math.Log(Norm(u, 1.0/n)/Norm(v, 1.0/n)) / (100 * tau)
	t.Logf("rate %.4f", rate)
	near(t, "rate", rate, math.Pi*math.Pi, 0.01*math.Pi*math.Pi)
}

func TestCrankOrder(t *testing.T) {
	// g = sin(pi x), tau = delta, time 0.2.
	for _, n := range []int{10, 20, 40, 80} {
		u := CrankNicolson(sine(n, 1), float64(n), n/5)
		worst := 0.0
		for j, v := range sine(n, 1) {
			worst = math.Max(worst, math.Abs(u[j]-v*math.Exp(-0.2*math.Pi*math.Pi)))
		}
		t.Logf("n = %d: %.3e", n, worst)
	}
}

func TestLeapfrogEnergy(t *testing.T) {
	const n, lambda = 100, 0.9
	delta := 1.0 / n
	tau := lambda * delta
	// The plucked string with the corner (1/4, 1), from rest.
	g := make([]float64, n+1)
	for j := range g {
		x := float64(j) * delta
		g[j] = math.Min(4*x, 4*(1-x)/3)
	}
	g[n] = 0
	next := append([]float64(nil), g...)
	for j := 1; j < n; j++ {
		next[j] += lambda * lambda / 2 * (g[j+1] - 2*g[j] + g[j-1])
	}
	lo, hi := Energies(g, next, 1, delta, tau, 100000)
	t.Logf("energy from %.15f to %.15f, difference %.2e", lo, hi, hi-lo)
	near(t, "energy", hi, lo, 1e-10*lo)
	near(t, "energy", lo, 8.0/3, 0.05)
	// With a Courant number above 1 the energy is constant, but not positive.
	saw := make([]float64, 21)
	for j := 1; j < 20; j++ {
		saw[j] = 1 - 2*float64(j%2)
	}
	lo, _ = Energies(make([]float64, 21), saw, 1, 0.05, 0.06, 1)
	t.Logf("first energy, lambda = 1.2: %.3f", lo)
	minus := append([]float64(nil), saw...)
	for j := range minus {
		minus[j] = -minus[j]
	}
	lo, _ = Energies(minus, saw, 1, 0.05, 0.06, 1)
	t.Logf("sawtooth energy, lambda = 1.2: %.3f", lo)
	if lo >= 0 {
		t.Errorf("sawtooth energy %g is not negative", lo)
	}
}
