package dual

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C4/kkt"
)

// The nearest point to (2, 1) in the triangle with the vertices (0, 0), (1, 0), (0, 1) is (1, 0), with the value
// ½ − 2 = −1.5 of ½‖x‖² − 2x − y. Dual ascent with the step 1/3, the inverse of the largest eigenvalue of AAᵀ,
// reaches this value from below, and x(λ) tends to the minimizer.
func TestDualAscentTriangle(t *testing.T) {
	p := kkt.QP{
		Q: [][]float64{{1, 0}, {0, 1}},
		C: []float64{-2, -1},
		A: [][]float64{{-1, 0}, {0, -1}, {1, 1}},
		B: []float64{0, 0, 1},
	}
	lam, x, q, err := DualAscent(p, 1.0/3, 200)
	if err != nil {
		t.Fatal(err)
	}
	if q > -1.5+1e-15 || q < -1.5-1e-8 {
		t.Errorf("q = %v, want -1.5 from below", q)
	}
	if math.Abs(x[0]-1) > 1e-6 || math.Abs(x[1]) > 1e-6 || math.Abs(lam[2]-1) > 1e-6 {
		t.Errorf("x = %v, lambda = %v", x, lam)
	}
	s, ok := kkt.ActiveSet(p, 1e-12)
	if !ok || math.Abs(s.Lambda[2]-lam[2]) > 1e-6 {
		t.Errorf("active set gives %v", s)
	}
}

// For (0, 0), (1, 0), (0, 1) with the label −1 and (2, 2), (3, 3) with the label +1, the hard margin has
// λ = (0, 2/9, 2/9, 4/9, 0), w = (2/3, 2/3) and β = −5/3.
func TestSVMFivePoints(t *testing.T) {
	a := [][]float64{{0, 0}, {1, 0}, {0, 1}, {2, 2}, {3, 3}}
	y := []float64{-1, -1, -1, 1, 1}
	lam, w, beta := SVM(a, y, math.Inf(1), 1e-14, 10000)
	want := []float64{0, 2.0 / 9, 2.0 / 9, 4.0 / 9, 0}
	for k := range want {
		if math.Abs(lam[k]-want[k]) > 1e-9 {
			t.Errorf("lambda = %v", lam)
		}
	}
	if math.Abs(w[0]-2.0/3) > 1e-9 || math.Abs(w[1]-2.0/3) > 1e-9 || math.Abs(beta+5.0/3) > 1e-9 {
		t.Errorf("w = %v, beta = %v", w, beta)
	}
}

// The 18 points of the figure of the support vector machine have three support vectors, w = (120, 50)/91,
// β = −449/91 and the margin width 2/‖w‖ = 1.4.
func TestSVMFigure(t *testing.T) {
	a := [][]float64{{0.5, 1.0}, {1.0, 2.2}, {1.5, 0.6}, {0.8, 3.0}, {2.0, 1.5}, {1.2, 1.4}, {0.3, 2.4}, {2.4, 0.5},
		{1.9, 2.6}, {3.5, 2.8}, {4.2, 1.8}, {3.8, 3.8}, {4.8, 3.0}, {3.2, 4.4}, {5.0, 2.0}, {4.4, 4.6}, {3.0, 3.6},
		{4.0, 1.2}}
	y := make([]float64, len(a))
	for k := range y {
		y[k] = 1
		if k < 9 {
			y[k] = -1
		}
	}
	lam, w, beta := SVM(a, y, math.Inf(1), 1e-14, 100000)
	if math.Abs(w[0]-120.0/91) > 1e-9 || math.Abs(w[1]-50.0/91) > 1e-9 || math.Abs(beta+449.0/91) > 1e-9 {
		t.Errorf("w = %v, beta = %v", w, beta)
	}
	if width := 2 / math.Sqrt(dot(w, w)); math.Abs(width-1.4) > 1e-9 {
		t.Errorf("width %v", width)
	}
	for k := range a {
		support := k == 8 || k == 16 || k == 17
		if (lam[k] > 1e-9) != support {
			t.Errorf("lambda[%d] = %v", k, lam[k])
		}
		if m := y[k] * (dot(w, a[k]) + beta); m < 1-1e-9 || support && m > 1+1e-9 {
			t.Errorf("margin of point %d is %v", k, m)
		}
	}
}

// A die with the mean 4.5 and the largest entropy has p_k proportional to r^k with r ≈ 1.44925, the root of
// Σ (k − 4.5) r^k = 0. Its entropy equals the dual value log Z(θ) − 4.5θ. The mean 3.5 gives the uniform die.
func TestMaxEntropyDie(t *testing.T) {
	f := [][]float64{{1}, {2}, {3}, {4}, {5}, {6}}
	theta, p, steps, err := MaxEntropy(f, []float64{4.5}, 1e-13)
	if err != nil || steps > 10 {
		t.Fatalf("err %v after %d steps", err, steps)
	}
	r := math.Exp(theta[0])
	if math.Abs(r-1.44925) > 1e-5 {
		t.Errorf("ratio %v", r)
	}
	s, mean := 0.0, 0.0
	for k := range p {
		s += (float64(k+1) - 4.5) * math.Pow(r, float64(k+1))
		mean += float64(k+1) * p[k]
	}
	if math.Abs(s) > 1e-10 || math.Abs(mean-4.5) > 1e-12 {
		t.Errorf("root residual %v, mean %v", s, mean)
	}
	z := 0.0
	for k := 1; k <= 6; k++ {
		z += math.Exp(theta[0] * float64(k))
	}
	if h, d := Entropy(p), math.Log(z)-4.5*theta[0]; math.Abs(h-d) > 1e-12 || math.Abs(h-1.61358) > 1e-5 {
		t.Errorf("entropy %v, dual value %v", h, d)
	}
	_, p, _, _ = MaxEntropy(f, []float64{3.5}, 1e-13)
	for _, v := range p {
		if math.Abs(v-1.0/6) > 1e-13 {
			t.Errorf("mean 3.5 gives %v", p)
		}
	}
}

// With the features k and k², the means 3.5 and 15 give the distribution of largest entropy in the family
// exp(θ₁k + θ₂k²): the two means hold, and the gradient of the dual is zero.
func TestMaxEntropyTwoMeans(t *testing.T) {
	var f [][]float64
	for k := 1; k <= 6; k++ {
		f = append(f, []float64{float64(k), float64(k * k)})
	}
	m := []float64{3.5, 15}
	theta, p, _, err := MaxEntropy(f, m, 1e-12)
	if err != nil {
		t.Fatal(err)
	}
	_, g, _ := entropyDual(f, m, theta)
	if math.Abs(g[0]) > 1e-11 || math.Abs(g[1]) > 1e-11 {
		t.Errorf("gradient %v at theta %v, p %v", g, theta, p)
	}
	if math.Abs(theta[0]+7*theta[1]) > 1e-9 {
		t.Errorf("theta %v is not symmetric about 3.5", theta)
	}
}

// With a small box every multiplier sits at C, and β comes from the bounds of the KKT conditions.
func TestSVMNoFreeMultiplier(t *testing.T) {
	a := [][]float64{{-1}, {1}}
	y := []float64{-1, 1}
	lam, w, beta := SVM(a, y, 0.1, 1e-14, 1000)
	if math.Abs(lam[0]-0.1) > 1e-12 || math.Abs(lam[1]-0.1) > 1e-12 {
		t.Errorf("lambda = %v", lam)
	}
	if math.Abs(w[0]-0.2) > 1e-12 || math.Abs(beta) > 1e-12 {
		t.Errorf("w = %v, beta = %v", w, beta)
	}
}
