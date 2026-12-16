package regress

import (
	"math"
	"math/rand/v2"
	"testing"
)

// randomDesign draws n rows (1, x, x^2, z) with x uniform on [0, 2] and z
// standard normal, and the response 1 + 2x - x^2 + 0.5z + noise.
func randomDesign(n int, seed uint64) ([][]float64, []float64) {
	r := rand.New(rand.NewPCG(seed, 10))
	X := make([][]float64, n)
	y := make([]float64, n)
	for i := range X {
		x := 2 * r.Float64()
		z := r.NormFloat64()
		X[i] = []float64{1, x, x * x, z}
		y[i] = 1 + 2*x - x*x + 0.5*z + 0.3*r.NormFloat64()
	}
	return X, y
}

func maxDiff(a, b []float64) float64 {
	d := 0.0
	for i := range a {
		d = math.Max(d, math.Abs(a[i]-b[i]))
	}
	return d
}

func TestQRMatchesNormalEquations(t *testing.T) {
	X, y := randomDesign(50, 1)
	m, err := Fit(X, y)
	if err != nil {
		t.Fatal(err)
	}
	b, err := NormalEquations(X, y)
	if err != nil {
		t.Fatal(err)
	}
	if d := maxDiff(m.Coef, b); d > 1e-10 {
		t.Errorf("QR and normal equations differ by %.3g", d)
	}
	// The residuals are orthogonal to every column of X.
	for j := 0; j < m.P; j++ {
		s := 0.0
		for i := range X {
			s += X[i][j] * m.Resid[i]
		}
		if math.Abs(s) > 1e-10 {
			t.Errorf("column %d: X^T e = %.3g", j, s)
		}
	}
}

func TestHatValues(t *testing.T) {
	X, y := randomDesign(40, 2)
	m, _ := Fit(X, y)
	sum := 0.0
	for i, h := range m.Hat {
		sum += h
		if h < 1.0/float64(m.N)-1e-12 || h > 1+1e-12 {
			t.Errorf("h_%d = %g lies outside [1/n, 1]", i, h)
		}
		// h_ii = x_i^T (X^T X)^{-1} x_i.
		if q := dot(X[i], matVec(m.XtXInv, X[i])); math.Abs(q-h) > 1e-12 {
			t.Errorf("h_%d = %g, x^T (X^T X)^-1 x = %g", i, h, q)
		}
	}
	if math.Abs(sum-float64(m.P)) > 1e-10 {
		t.Errorf("trace of H = %g, want %d", sum, m.P)
	}
}

func TestLOOCVShortcut(t *testing.T) {
	for seed := uint64(1); seed <= 5; seed++ {
		X, y := randomDesign(30, seed)
		m, _ := Fit(X, y)
		brute, err := BruteLOOCV(X, y)
		if err != nil {
			t.Fatal(err)
		}
		if d := math.Abs(m.LOOCV() - brute); d > 1e-10*brute {
			t.Errorf("seed %d: shortcut %.12g, brute force %.12g", seed, m.LOOCV(), brute)
		}
	}
}

func TestCooksDistanceByDeletion(t *testing.T) {
	// D_i = (b - b_(i))^T X^T X (b - b_(i)) / (p s^2).
	X, y := randomDesign(25, 3)
	m, _ := Fit(X, y)
	D := m.CooksDistance()
	for i := range X {
		Xi := append(append([][]float64(nil), X[:i]...), X[i+1:]...)
		yi := append(append([]float64(nil), y[:i]...), y[i+1:]...)
		mi, _ := Fit(Xi, yi)
		d := make([]float64, m.P)
		for j := range d {
			d[j] = m.Coef[j] - mi.Coef[j]
		}
		Xd := matVec(X, d)
		want := dot(Xd, Xd) / (float64(m.P) * m.S2)
		if math.Abs(D[i]-want) > 1e-9*math.Max(1, want) {
			t.Errorf("D_%d = %.10g, by deletion %.10g", i, D[i], want)
		}
	}
}

func TestAnscombeSameLine(t *testing.T) {
	for k := 1; k <= 4; k++ {
		x, y := Anscombe(k)
		m, err := Fit(Line(x), y)
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(m.Coef[0]-3) > 0.005 || math.Abs(m.Coef[1]-0.5) > 0.005 {
			t.Errorf("set %d: line %.4f + %.4f x, want 3.00 + 0.50 x", k, m.Coef[0], m.Coef[1])
		}
		if math.Abs(m.R2()-0.67) > 0.005 {
			t.Errorf("set %d: R^2 = %.4f, want 0.67", k, m.R2())
		}
		t.Logf("set %d: b = %.4f %.4f, se = %.4f %.4f, t = %.3f, s = %.4f, R2 = %.4f, max h = %.4f, max D = %.3f",
			k, m.Coef[0], m.Coef[1], m.SE[0], m.SE[1], m.T[1], math.Sqrt(m.S2), m.R2(),
			maxOf(m.Hat), maxOf(m.CooksDistance()))
	}
}

func maxOf(a []float64) float64 {
	v := math.Inf(-1)
	for _, x := range a {
		v = math.Max(v, x)
	}
	return v
}

func TestSimpleRegressionFormulas(t *testing.T) {
	x, y := Anscombe(1)
	m, _ := Fit(Line(x), y)
	n := float64(len(x))
	xbar, ybar := 0.0, 0.0
	for i := range x {
		xbar += x[i] / n
		ybar += y[i] / n
	}
	sxx, sxy := 0.0, 0.0
	for i := range x {
		sxx += (x[i] - xbar) * (x[i] - xbar)
		sxy += (x[i] - xbar) * (y[i] - ybar)
	}
	s := math.Sqrt(m.S2)
	b1 := sxy / sxx
	checks := []struct {
		name      string
		got, want float64
	}{
		{"slope", m.Coef[1], b1},
		{"intercept", m.Coef[0], ybar - b1*xbar},
		{"se slope", m.SE[1], s / math.Sqrt(sxx)},
		{"se intercept", m.SE[0], s * math.Sqrt(1/n+xbar*xbar/sxx)},
		{"h_1", m.Hat[0], 1/n + (x[0]-xbar)*(x[0]-xbar)/sxx},
	}
	for _, c := range checks {
		if math.Abs(c.got-c.want) > 1e-12*math.Max(1, math.Abs(c.want)) {
			t.Errorf("%s = %.15g, want %.15g", c.name, c.got, c.want)
		}
	}
	lo, hi := m.CoefInterval(1, 0.05)
	yhat, seMean, sePred := m.Predict([]float64{1, 10})
	t.Logf("slope interval [%.4f, %.4f], at x=10: %.4f, se mean %.4f, se pred %.4f, p-values %.4g",
		lo, hi, yhat, seMean, sePred, m.PValues())
}

// The design of the compute exercise: the columns 1, x, ..., x^4 at 30
// points of [10, 11]. Its condition number is about 3 * 10^10, and that of
// X^T X is about 3 * 10^19, beyond 1/u = 9 * 10^15.
func illDesign() ([][]float64, []float64, []float64) {
	x := make([]float64, 30)
	for i := range x {
		x[i] = 10 + float64(i)/29
	}
	X := Poly(x, 4)
	beta := []float64{1, 1, 1, 1, 1}
	return X, matVec(X, beta), beta
}

func relErr(b, beta []float64) float64 {
	num, den := 0.0, 0.0
	for i := range b {
		num += (b[i] - beta[i]) * (b[i] - beta[i])
		den += beta[i] * beta[i]
	}
	return math.Sqrt(num / den)
}

func TestIllConditioned(t *testing.T) {
	X, y, beta := illDesign()
	f, err := HouseholderQR(X)
	if err != nil {
		t.Fatal(err)
	}
	eQR := relErr(f.Solve(y), beta)
	b, err := NormalEquations(X, y)
	eNE := math.Inf(1)
	if err == nil {
		eNE = relErr(b, beta)
	}
	t.Logf("relative error: QR %.3g, normal equations %.3g (err %v)", eQR, eNE, err)
	if !(eQR < 1e-5 && eNE > 1) {
		t.Errorf("QR error %.3g, normal equations error %.3g", eQR, eNE)
	}
}

func TestRidge(t *testing.T) {
	X, y := randomDesign(40, 4)
	m, _ := Fit(X, y)
	b0, _ := Ridge(X, y, 0)
	if d := maxDiff(b0, m.Coef); d > 1e-10 {
		t.Errorf("ridge at lambda 0 differs from least squares by %.3g", d)
	}
	prev := math.Inf(1)
	for _, lam := range []float64{0.1, 1, 10, 100} {
		b, _ := Ridge(X, y, lam)
		if nrm := math.Sqrt(dot(b, b)); nrm >= prev {
			t.Errorf("lambda %g: the length %g does not shrink", lam, nrm)
		} else {
			prev = nrm
		}
		// The ridge estimate solves (X^T X + lambda I) b = X^T y.
		for j := 0; j < m.P; j++ {
			s := lam * b[j]
			for i := range X {
				s += X[i][j] * (dot(X[i], b) - y[i])
			}
			if math.Abs(s) > 1e-8 {
				t.Errorf("lambda %g: equation %d is off by %.3g", lam, j, s)
			}
		}
	}
}

func TestVIFAndRank(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 10))
	X := make([][]float64, 60)
	for i := range X {
		a := r.NormFloat64()
		X[i] = []float64{1, a, a + 0.1*r.NormFloat64(), r.NormFloat64()}
	}
	v, err := VIF(X)
	if err != nil {
		t.Fatal(err)
	}
	if v[1] < 20 || v[2] < 20 || v[3] > 2 {
		t.Errorf("VIF = %v", v)
	}
	t.Logf("VIF = %.2f", v[1:])
	for i := range X {
		X[i][3] = X[i][1] + X[i][2] // a dependent column
	}
	if _, err := HouseholderQR(X); err != ErrRank {
		t.Errorf("dependent columns: err = %v, want ErrRank", err)
	}
}

func TestAnscombeFourthSet(t *testing.T) {
	// The point at x = 19 alone fixes the slope: h = 1 and the line passes
	// through it, so its Cook's distance is not defined.
	x, y := Anscombe(4)
	m, _ := Fit(Line(x), y)
	if m.Hat[7] != 1 || math.Abs(m.Resid[7]) > 1e-12 || !math.IsNaN(m.CooksDistance()[7]) {
		t.Errorf("h = %g, e = %g, D = %g", m.Hat[7], m.Resid[7], m.CooksDistance()[7])
	}
	if math.Abs(m.Hat[0]-0.1) > 1e-12 {
		t.Errorf("h_1 = %g, want 0.1", m.Hat[0])
	}
}
