package spectralmeasure

import (
	"math"
	"testing"
)

// The moments of delta_0 for -Delta on l^2(Z) are the central binomial
// numbers C(2k, k), as exact integers.
func TestMomentsCentralBinomial(t *testing.T) {
	m := Moments(30)
	want := []int64{1, 2, 6, 20, 70, 252, 924, 3432}
	for k, w := range want {
		if m[k] != w {
			t.Fatalf("m_%d = %d, want %d", k, m[k], w)
		}
	}
	for k := 0; k <= 30; k++ {
		if m[k] != CentralBinomial(k) {
			t.Errorf("m_%d = %d, want C(%d, %d) = %d", k, m[k], 2*k, k, CentralBinomial(k))
		}
	}
	if CentralBinomial(20) != 137846528820 {
		t.Errorf("C(40, 20) = %d", CentralBinomial(20))
	}
}

// centralBinomialFloat returns C(2k, k) in floating point, for k past the
// range of int64.
func centralBinomialFloat(k int) float64 {
	c := 1.0
	for j := 1; j <= k; j++ {
		c = c * float64(2*(2*j-1)) / float64(j)
	}
	return c
}

// The arcsine density has total mass 1 and the moments C(2k, k). With
// l = 2 - 2 cos(theta) the integral is the mean over theta in [0, pi], which
// the midpoint rule computes exactly for trigonometric polynomials of low
// degree.
func TestArcsineDensityMoments(t *testing.T) {
	n := 4000
	for k := 0; k <= 6; k++ {
		s := 0.0
		for j := 0; j < n; j++ {
			th := math.Pi * (float64(j) + 0.5) / float64(n)
			s += math.Pow(2-2*math.Cos(th), float64(k))
		}
		s /= float64(n)
		if math.Abs(s-float64(CentralBinomial(k))) > 1e-9*float64(CentralBinomial(k)) {
			t.Errorf("moment %d of the arcsine law: %g", k, s)
		}
	}
	// the density integrates to 1: substitute l = 4 sin^2(u/2)
	s := 0.0
	for j := 0; j < n; j++ {
		u := math.Pi * (float64(j) + 0.5) / float64(n)
		l := 4 * math.Pow(math.Sin(u/2), 2)
		s += ArcsineDensity(l) * 2 * math.Sin(u) * math.Pi / float64(n)
	}
	if math.Abs(s-1) > 1e-9 {
		t.Errorf("mass of the arcsine density: %g", s)
	}
}

// The Lanczos process for -Delta and delta_0 gives the Jacobi matrix with
// alpha_j = 2, beta_1 = sqrt 2 and beta_j = 1 for j >= 2.
func TestLanczosLaplacian(t *testing.T) {
	n := 20
	a, size := MinusLaplacian(n + 2)
	x := make([]float64, size)
	x[n+2] = 1
	alpha, beta, err := Lanczos(a, size, x, n)
	if err != nil {
		t.Fatal(err)
	}
	for j, v := range alpha {
		if math.Abs(v-2) > 1e-13 {
			t.Errorf("alpha_%d = %g, want 2", j+1, v)
		}
	}
	for j, v := range beta {
		w := 1.0
		if j == 0 {
			w = math.Sqrt2
		}
		if math.Abs(v-w) > 1e-13 {
			t.Errorf("beta_%d = %g, want %g", j+1, v, w)
		}
	}
}

// The Gauss rule with N nodes for the arcsine law is the Gauss-Chebyshev rule:
// the nodes 2 - 2 cos((2k - 1) pi / 2N) with the weights 1/N. It integrates
// l^k exactly for k < 2N, so it gives C(2k, k) to rounding error.
func TestGaussRuleExact(t *testing.T) {
	for _, n := range []int{5, 10, 20} {
		a, size := MinusLaplacian(n + 2)
		x := make([]float64, size)
		x[n+2] = 1
		alpha, beta, err := Lanczos(a, size, x, n)
		if err != nil {
			t.Fatal(err)
		}
		nodes, weights := GaussRule(alpha, beta)
		for k := 0; k < n; k++ {
			want := 2 - 2*math.Cos(float64(2*k+1)*math.Pi/float64(2*n))
			if math.Abs(nodes[k]-want) > 1e-12 {
				t.Errorf("N = %d: node %d = %.15g, want %.15g", n, k, nodes[k], want)
			}
			if math.Abs(weights[k]-1/float64(n)) > 1e-12 {
				t.Errorf("N = %d: weight %d = %.15g, want %g", n, k, weights[k], 1/float64(n))
			}
		}
		for k := 0; k < 2*n; k++ {
			s := 0.0
			for i := range nodes {
				s += weights[i] * math.Pow(nodes[i], float64(k))
			}
			want := centralBinomialFloat(k)
			if math.Abs(s-want) > 1e-12*want {
				t.Errorf("N = %d: the rule gives %.15g for k = %d, want %g", n, s, k, want)
			}
		}
	}
}

// For a symmetric matrix and a vector whose Krylov space is the whole space,
// the Gauss rule with N = size nodes is the spectral measure itself: the
// eigenvalues with the weights |<v_k, x>|^2. The matrix has the eigenvalues
// 1, 2, 3, 4 with the eigenvectors of the 4 x 4 Hadamard matrix.
func TestGaussRuleMatrix(t *testing.T) {
	h := [4][4]float64{{1, 1, 1, 1}, {1, -1, 1, -1}, {1, 1, -1, -1}, {1, -1, -1, 1}}
	var m [4][4]float64
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			for k := 0; k < 4; k++ {
				m[i][j] += h[k][i] * float64(k+1) * h[k][j] / 4
			}
		}
	}
	op := func(x, y []float64) {
		for i := 0; i < 4; i++ {
			y[i] = 0
			for j := 0; j < 4; j++ {
				y[i] += m[i][j] * x[j]
			}
		}
	}
	x := []float64{1, 0.5, 0.25, 0}
	alpha, beta, err := Lanczos(op, 4, x, 4)
	if err != nil {
		t.Fatal(err)
	}
	nodes, weights := GaussRule(alpha, beta)
	nx := 1 + 0.25 + 0.0625
	for k := 0; k < 4; k++ {
		c := 0.0
		for i := 0; i < 4; i++ {
			c += h[k][i] * x[i] / 2
		}
		if math.Abs(nodes[k]-float64(k+1)) > 1e-12 || math.Abs(weights[k]-c*c/nx) > 1e-12 {
			t.Errorf("atom %d: (%g, %g), want (%d, %g)", k, nodes[k], weights[k], k+1, c*c/nx)
		}
	}
	// the Krylov space has dimension 4, so a fifth step breaks down
	if _, _, err := Lanczos(op, 4, x, 5); err != ErrBreakdown {
		t.Errorf("five steps on a 4 x 4 matrix: err = %v, want ErrBreakdown", err)
	}
}

// The Fourier coefficients of the Cantor measure are the same at n and 3n,
// so they do not tend to 0 along the powers of 3.
func TestCantorCoefficient(t *testing.T) {
	c1 := CantorCoefficient(1)
	if math.Abs(c1-0.3714) > 5e-4 {
		t.Errorf("|c(1)| = %g", c1)
	}
	for _, n := range []int{1, 2, 5, 7} {
		for p := 3; p <= 3*3*3*3*3*3; p *= 3 {
			if d := math.Abs(CantorCoefficient(n*p) - CantorCoefficient(n)); d > 1e-12 {
				t.Errorf("|c(%d)| - |c(%d)| = %g", n*p, n, d)
			}
		}
	}
}
