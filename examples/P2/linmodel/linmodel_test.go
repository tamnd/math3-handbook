package linmodel

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
	"github.com/tamnd/math3-handbook/examples/P2/regress"
)

func approx(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol*math.Max(1, math.Abs(want)) {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// The spring of P2 Chapter 10: loads 1 to 5 kg, stretches 2, 3, 5, 4, 6 cm.
func spring() (X0, X [][]float64, y []float64) {
	x := []float64{1, 2, 3, 4, 5}
	y = []float64{2, 3, 5, 4, 6}
	X = regress.Line(x)
	for _, v := range x {
		X0 = append(X0, []float64{v})
	}
	return X0, X, y
}

func TestSpringHooke(t *testing.T) {
	X0, X, y := spring()
	res, err := FTest(X0, X, y)
	if err != nil {
		t.Fatal(err)
	}
	approx(t, "RSS", res.RSS, 1.9, 1e-12)
	approx(t, "RSS0", res.RSS0, 90-69.0*69/55, 1e-12)
	approx(t, "F", res.F, (90-69.0*69/55-1.9)/(1.9/3), 1e-12)
	m, _ := regress.Fit(X, y)
	approx(t, "t^2", m.T[0]*m.T[0], res.F, 1e-10) // the t test is the F test with q = 1
	w, err := WaldF(m, [][]float64{{1, 0}})
	if err != nil {
		t.Fatal(err)
	}
	approx(t, "Wald F", w.F, res.F, 1e-10)
	approx(t, "Wald RSS0", w.RSS0, res.RSS0, 1e-10)
}

func randomGroups(sizes []int, seed uint64) ([][]float64, []float64) {
	r := rand.New(rand.NewPCG(seed, 1))
	var groups [][]float64
	var y []float64
	for g, ng := range sizes {
		var vals []float64
		for t := 0; t < ng; t++ {
			v := float64(g) + r.NormFloat64()
			vals = append(vals, v)
			y = append(y, v)
		}
		groups = append(groups, vals)
	}
	return groups, y
}

func TestOneWayIsFTest(t *testing.T) {
	sizes := []int{4, 5, 6, 3}
	groups, y := randomGroups(sizes, 7)
	X0, X := OneWay(sizes)
	res, err := FTest(X0, X, y)
	if err != nil {
		t.Fatal(err)
	}
	approx(t, "F", res.F, OneWayF(groups), 1e-10)
	if res.Q != 3 || res.DF != 14 {
		t.Errorf("degrees of freedom %d, %d, want 3, 14", res.Q, res.DF)
	}
}

func TestWaldMatchesNested(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	n := 30
	X := make([][]float64, n)
	X0 := make([][]float64, n)
	y := make([]float64, n)
	for i := range X {
		x1, x2, x3 := r.NormFloat64(), r.NormFloat64(), r.NormFloat64()
		X[i] = []float64{1, x1, x2, x3}
		X0[i] = []float64{1, x1}
		y[i] = 1 + 0.5*x1 + 0.3*x2 + r.NormFloat64()
	}
	res, err := FTest(X0, X, y)
	if err != nil {
		t.Fatal(err)
	}
	m, _ := regress.Fit(X, y)
	w, err := WaldF(m, [][]float64{{0, 0, 1, 0}, {0, 0, 0, 1}})
	if err != nil {
		t.Fatal(err)
	}
	approx(t, "F", w.F, res.F, 1e-9)
	approx(t, "p", w.P, res.P, 1e-9)
}

func TestSimulatedFUnderNull(t *testing.T) {
	sizes := []int{5, 5, 5}
	X0, X := OneWay(sizes)
	mean := make([]float64, 15)
	for i := range mean {
		mean[i] = 10
	}
	reps := 4000
	F, err := SimulateF(X0, X, mean, 2, reps, 12)
	if err != nil {
		t.Fatal(err)
	}
	d := KS(F, func(x float64) float64 { return dist.FCDF(x, 2, 12) })
	if d > 1.63/math.Sqrt(float64(reps)) {
		t.Errorf("KS distance %.4f from F(2, 12) is too large", d)
	}
	rej := 0
	for _, f := range F {
		if f > dist.UpperF(0.05, 2, 12) {
			rej++
		}
	}
	approx(t, "size", float64(rej)/float64(reps), 0.05, 0.25)
}

func TestPowerMatchesSimulation(t *testing.T) {
	sizes := []int{5, 5, 5}
	X0, X := OneWay(sizes)
	mean := make([]float64, 15)
	for i := range mean {
		mean[i] = float64(i/5) * 1.5 // group means 0, 1.5, 3
	}
	sigma := 2.0
	// lambda = sum_g n_g (mu_g - mu)^2 / sigma^2 = 5 (2.25 + 0 + 2.25) / 4
	lambda := 5 * 4.5 / 4
	pw := FPower(0.05, 2, 12, lambda)
	reps := 20000
	F, err := SimulateF(X0, X, mean, sigma, reps, 99)
	if err != nil {
		t.Fatal(err)
	}
	c := dist.UpperF(0.05, 2, 12)
	rej := 0
	for _, f := range F {
		if f > c {
			rej++
		}
	}
	sim := float64(rej) / float64(reps)
	if math.Abs(sim-pw) > 4*math.Sqrt(pw*(1-pw)/float64(reps)) {
		t.Errorf("power %.4f, simulated %.4f", pw, sim)
	}
}

func TestNoncentralLaws(t *testing.T) {
	for _, x := range []float64{0.5, 2, 5, 11} {
		approx(t, "chi^2 lambda 0", NoncentralChiSquaredCDF(x, 3, 0), dist.ChiSquaredCDF(x, 3), 1e-12)
		approx(t, "F lambda 0", NoncentralFSF(x, 3, 10, 0), dist.FSF(x, 3, 10), 1e-10)
	}
	// One degree of freedom: W = (Z + mu)^2, so P(W <= x) = Phi(sqrt x - mu) - Phi(-sqrt x - mu).
	mu := 1.7
	for _, x := range []float64{0.3, 1, 4, 9} {
		want := dist.NormalCDF(math.Sqrt(x)-mu) - dist.NormalCDF(-math.Sqrt(x)-mu)
		approx(t, "chi^2(1, mu^2)", NoncentralChiSquaredCDF(x, 1, mu*mu), want, 1e-10)
	}
	// The power grows with lambda and tends to 1.
	prev := 0.0
	for _, l := range []float64{0, 2, 5, 10, 40, 200} {
		p := FPower(0.05, 3, 20, l)
		if p <= prev {
			t.Errorf("power %.4f at lambda %g does not grow", p, l)
		}
		prev = p
	}
	approx(t, "size", FPower(0.05, 3, 20, 0), 0.05, 1e-8)
	if prev < 0.999 {
		t.Errorf("power at lambda 200 is %.4f", prev)
	}
}

func TestGLS(t *testing.T) {
	_, X, y := spring()
	// V = I gives least squares.
	I := [][]float64{{1, 0, 0, 0, 0}, {0, 1, 0, 0, 0}, {0, 0, 1, 0, 0}, {0, 0, 0, 1, 0}, {0, 0, 0, 0, 1}}
	g, err := GLS(X, y, I)
	if err != nil {
		t.Fatal(err)
	}
	approx(t, "b0", g.Coef[0], 1.3, 1e-12)
	approx(t, "b1", g.Coef[1], 0.9, 1e-12)
	// A diagonal V gives WLS with the weights 1/v_i.
	V := make([][]float64, 5)
	w := make([]float64, 5)
	for i := range V {
		V[i] = make([]float64, 5)
		V[i][i] = float64(i + 1)
		w[i] = 1 / float64(i+1)
	}
	g, _ = GLS(X, y, V)
	h, _ := WLS(X, y, w)
	for j := range g.Coef {
		approx(t, "GLS = WLS", g.Coef[j], h.Coef[j], 1e-12)
		approx(t, "GLS = WLS se", g.SE[j], h.SE[j], 1e-12)
	}
	// An AR(1) shape: compare with (X^T V^-1 X)^-1 X^T V^-1 y.
	rho := 0.6
	for i := range V {
		for j := range V[i] {
			V[i][j] = math.Pow(rho, math.Abs(float64(i-j)))
		}
	}
	g, err = GLS(X, y, V)
	if err != nil {
		t.Fatal(err)
	}
	Vinv := inverse(V)
	A := mul(transpose(X), Vinv) // X^T V^-1
	G := mul(A, X)
	c := make([]float64, 2)
	for j := range c {
		c[j] = dot(A[j], y)
	}
	Gi := inverse(G)
	for j := range c {
		approx(t, "AR(1) GLS", g.Coef[j], dot(Gi[j], c), 1e-10)
		approx(t, "AR(1) cov", g.XtXInv[j][j], Gi[j][j], 1e-10)
	}
	if _, err := GLS(X, y, [][]float64{{1}}); err != ErrShape {
		t.Errorf("want ErrShape, got %v", err)
	}
}

func TestEllipseAndScheffe(t *testing.T) {
	_, X, y := spring()
	m, _ := regress.Fit(X, y)
	pts := Ellipse(m, 0, 1, 0.05, 20000)
	S := [][]float64{{m.S2 * m.XtXInv[0][0], m.S2 * m.XtXInv[0][1]}, {m.S2 * m.XtXInv[1][0], m.S2 * m.XtXInv[1][1]}}
	Si := inverse(S)
	r2 := 2 * dist.UpperF(0.05, 2, 3)
	maxSlope := math.Inf(-1)
	for _, p := range pts {
		d := []float64{p[0] - m.Coef[0], p[1] - m.Coef[1]}
		approx(t, "boundary", d[0]*(Si[0][0]*d[0]+Si[0][1]*d[1])+d[1]*(Si[1][0]*d[0]+Si[1][1]*d[1]), r2, 1e-9)
		maxSlope = math.Max(maxSlope, p[1])
	}
	_, hi := Scheffe(m, []float64{0, 1}, 2, 0.05)
	approx(t, "shadow", maxSlope, hi, 1e-6) // the Scheffe interval is the shadow of the ellipse
	lo, hi := WorkingHotelling(m, 3, 0.05)
	h := math.Sqrt(2*dist.UpperF(0.05, 2, 3)) * math.Sqrt(m.S2/5)
	approx(t, "band at the mean", lo, 4-h, 1e-10)
	approx(t, "band at the mean", hi, 4+h, 1e-10)
}

func TestSandwich(t *testing.T) {
	// For the cell-means design of a one-way layout, the sandwich variance of
	// the mean of group g is sum_t e_gt^2 / n_g^2.
	sizes := []int{3, 4, 6}
	groups, y := randomGroups(sizes, 5)
	_, X := OneWay(sizes)
	m, err := regress.Fit(X, y)
	if err != nil {
		t.Fatal(err)
	}
	se := SandwichSE(m)
	for g, vals := range groups {
		mean := 0.0
		for _, v := range vals {
			mean += v
		}
		mean /= float64(len(vals))
		s := 0.0
		for _, v := range vals {
			s += (v - mean) * (v - mean)
		}
		approx(t, "sandwich", se[g]*se[g], s/float64(len(vals)*len(vals)), 1e-10)
	}
}

func transpose(A [][]float64) [][]float64 {
	T := make([][]float64, len(A[0]))
	for j := range T {
		T[j] = make([]float64, len(A))
		for i := range A {
			T[j][i] = A[i][j]
		}
	}
	return T
}

// inverse inverts a small positive definite matrix by Cholesky.
func inverse(A [][]float64) [][]float64 {
	L, err := Cholesky(A)
	if err != nil {
		panic(err)
	}
	n := len(A)
	Inv := make([][]float64, n)
	for i := range Inv {
		Inv[i] = make([]float64, n)
	}
	e := make([]float64, n)
	for j := 0; j < n; j++ {
		clear(e)
		e[j] = 1
		z := forward(L, e)
		x := make([]float64, n) // solve L^T x = z
		for i := n - 1; i >= 0; i-- {
			s := z[i]
			for k := i + 1; k < n; k++ {
				s -= L[k][i] * x[k]
			}
			x[i] = s / L[i][i]
		}
		for i := range x {
			Inv[i][j] = x[i]
		}
	}
	return Inv
}
