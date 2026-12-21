package shrink

import (
	"math"
	"slices"
	"testing"
)

func load(t *testing.T) *Wines {
	t.Helper()
	w, err := LoadWines("../data")
	if err != nil {
		t.Fatal(err)
	}
	return w
}

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", what, got, want)
	}
}

func index(w *Wines, name string) int { return slices.Index(w.Names, name) }

func TestSoft(t *testing.T) {
	for _, c := range [][3]float64{{3, 1, 2}, {-0.5, 1, 0}, {1, 1, 0}, {-3, 1, -2}} {
		near(t, "Soft", Soft(c[0], c[1]), c[2], 0)
	}
	// exr:rgl-lambda-max: two orthogonal columns with ||x_j||^2 = n = 4.
	q := NewProblem([][]float64{{1, 1}, {1, -1}, {-1, 1}, {-1, -1}}, []float64{3, 1, -1, -3})
	near(t, "lam_max of the exercise", q.LamMax(), 2, 0)
	b := make([]float64, 2)
	q.CD(b, 0.5, 1e-14, 100, nil)
	near(t, "lasso b_1 of the exercise", b[0], 1.5, 1e-14)
	near(t, "lasso b_2 of the exercise", b[1], 0.5, 1e-14)
}

func TestSplit(t *testing.T) {
	w := load(t)
	if len(w.Train) != 1199 || len(w.Test) != 400 {
		t.Fatalf("sizes %d, %d", len(w.Train), len(w.Test))
	}
	if !slices.Equal(w.Test[:5], []int{8, 17, 19, 21, 23}) {
		t.Errorf("first test rows %v", w.Test[:5])
	}
	near(t, "training mean of the quality", w.Ybar, 5.641, 5e-4)
	for j, c := range w.Fit.Cols {
		near(t, "squared length / n", w.Fit.Sq[j], 1, 1e-12)
		near(t, "column mean", sum(c)/float64(len(c)), 0, 1e-12)
	}
}

func sum(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s
}

// TestOpening checks the least squares fit of the first section: coefficients, standard errors, variance inflation
// factors and test errors.
func TestOpening(t *testing.T) {
	w := load(t)
	r, err := NewRidge(w.Fit)
	if err != nil {
		t.Fatal(err)
	}
	b := r.Coef(0)
	res := w.Fit.Residual(b)
	n := float64(w.Fit.N)
	s2 := dot(res, res) / (n - 12)
	inv := make([]float64, w.Fit.P) // the diagonal of (Z^T Z)^{-1}
	for j := range inv {
		for k, d := range r.D {
			inv[j] += r.V.At(j, k) * r.V.At(j, k) / (d * d)
		}
	}
	se := func(j int) float64 { return math.Sqrt(s2 * inv[j]) }
	for _, c := range []struct {
		name     string
		coef, se float64
	}{{"alcohol", 0.317, 0.033}, {"volatile_acidity", -0.196, 0.025}, {"sulphates", 0.167, 0.022},
		{"fixed_acidity", 0.026, 0.052}, {"density", -0.011, 0.047}, {"citric_acid", -0.053, 0.033}} {
		j := index(w, c.name)
		near(t, c.name, b[j], c.coef, 5e-4)
		near(t, c.name+" se", se(j), c.se, 5e-4)
	}
	near(t, "VIF fixed acidity", n*inv[index(w, "fixed_acidity")], 7.78, 5e-3)
	near(t, "VIF density", n*inv[index(w, "density")], 6.24, 5e-3)
	near(t, "sigma", math.Sqrt(s2), 0.645, 5e-4)
	near(t, "LS test error", w.TestError(b), 0.436, 5e-4)
	near(t, "mean test error", w.TestError(make([]float64, 11)), 0.635, 5e-4)
	var cross []string // the measurements whose intervals contain 0; the best lasso of TestPath drops them
	for j := range b {
		if math.Abs(b[j]) < 2*se(j) {
			cross = append(cross, w.Names[j])
		}
	}
	if !slices.Equal(cross, []string{"fixed_acidity", "citric_acid", "residual_sugar", "free_sulfur_dioxide",
		"density"}) {
		t.Errorf("intervals that contain 0: %v", cross)
	}
	fa, de, ca := w.Fit.Cols[index(w, "fixed_acidity")], w.Fit.Cols[index(w, "density")], w.Fit.Cols[index(w, "citric_acid")]
	near(t, "corr(fixed acidity, density)", dot(fa, de)/n, 0.663, 5e-4)
	near(t, "corr(fixed acidity, citric acid)", dot(fa, ca)/n, 0.675, 5e-4)
}

// TestRidge checks that the effective degrees of freedom fall from 11 to 0, and the numbers of the ridge section.
func TestRidge(t *testing.T) {
	w := load(t)
	r, err := NewRidge(w.Fit)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "df(0)", r.DF(0), 11, 1e-12)
	prev := r.DF(0)
	for k := -60; k <= 200; k++ {
		df := r.DF(math.Pow(10, float64(k)/20))
		if df >= prev {
			t.Fatalf("df does not fall at k = %d", k)
		}
		prev = df
	}
	if prev > 1e-5 {
		t.Errorf("df(1e10) = %g", prev)
	}
	near(t, "d_1^2", r.D[0]*r.D[0], 3707.4, 0.05)
	near(t, "d_11^2", r.D[10]*r.D[10], 71.9, 0.05)
	near(t, "condition number", r.D[0]/r.D[10], 7.18, 5e-3)
	best, err0 := 0, math.Inf(1)
	for k := -40; k <= 120; k++ {
		if e := w.TestError(r.Coef(math.Pow(10, float64(k)/20))); e < err0 {
			best, err0 = k, e
		}
	}
	if best != 47 {
		t.Errorf("best ridge weight 10^(%d/20)", best)
	}
	lam := math.Pow(10, 2.35)
	b := r.Coef(lam)
	near(t, "ridge test error", err0, 0.430, 5e-4)
	near(t, "df at the best weight", r.DF(lam), 8.07, 5e-3)
	near(t, "ridge alcohol", b[index(w, "alcohol")], 0.247, 5e-4)
	near(t, "ridge density", b[index(w, "density")], -0.058, 5e-4)
	near(t, "ridge fixed acidity", b[index(w, "fixed_acidity")], 0.049, 5e-4)
	f := r.Shrink(lam)
	near(t, "factor 1", f[0], 0.943, 5e-4)
	near(t, "factor 11", f[10], 0.243, 5e-4)
	near(t, "factor 11 at 1000", r.Shrink(1000)[10], 0.067, 5e-4)
	near(t, "factor 11 at 100", r.Shrink(100)[10], 0.418, 5e-4)
	near(t, "df(100)", r.DF(100), 9.24, 5e-3)
	near(t, "df(1000)", r.DF(1000), 4.99, 5e-3)
}

// TestLarsAndCD checks that coordinate descent and least angle regression give the same coefficients at the knots,
// to 1e-8, and the order of entry of the text.
func TestLarsAndCD(t *testing.T) {
	w := load(t)
	q := w.Fit
	ks, err := q.Lars()
	if err != nil {
		t.Fatal(err)
	}
	near(t, "lam_max", q.LamMax(), 0.394, 5e-4)
	near(t, "first knot", ks[0].Lam, q.LamMax(), 1e-15)
	want := []struct {
		name  string
		enter bool
		lam   float64
	}{{"alcohol", true, 0.394}, {"volatile_acidity", true, 0.298}, {"sulphates", true, 0.1492},
		{"total_sulfur_dioxide", true, 0.0745}, {"chlorides", true, 0.0717}, {"fixed_acidity", true, 0.0624},
		{"pH", true, 0.0571}, {"fixed_acidity", false, 0.0418}, {"free_sulfur_dioxide", true, 0.01435},
		{"citric_acid", true, 0.0113}, {"residual_sugar", true, 0.00859}, {"fixed_acidity", true, 0.00675},
		{"density", true, 0.00148}}
	if len(ks) != len(want)+1 || ks[len(ks)-1].Lam != 0 {
		t.Fatalf("%d knots", len(ks))
	}
	for i, c := range want {
		if ks[i].Var != index(w, c.name) || ks[i].Enter != c.enter {
			t.Errorf("knot %d: variable %d, enter %v", i, ks[i].Var, ks[i].Enter)
		}
		near(t, "knot "+c.name, ks[i].Lam, c.lam, 0.5e-4*math.Max(1, c.lam/0.01))
	}
	r, _ := NewRidge(q)
	ls := r.Coef(0)
	b := make([]float64, q.P)
	for i, k := range ks {
		if i == len(ks)-1 {
			b = ls
		} else {
			q.CD(b, k.Lam, 1e-14, 100000, nil)
		}
		for j := range b {
			near(t, "CD - LARS at a knot", b[j], k.B[j], 1e-8)
		}
	}
}

// TestPath checks the optimality conditions at every weight of the grid, to 1e-8, and the test errors of the lasso.
func TestPath(t *testing.T) {
	w := load(t)
	q := w.Fit
	grid := Grid(q.LamMax(), 1e-3, 100)
	path, _ := q.Path(grid, 1e-12)
	best := 0
	for k, b := range path {
		if e := q.KKT(b, grid[k]); e > 1e-8 {
			t.Errorf("KKT at lam = %g: %g", grid[k], e)
		}
		if w.TestError(b) < w.TestError(path[best]) {
			best = k
		}
	}
	if best != 37 {
		t.Errorf("best lasso weight at %d", best)
	}
	near(t, "best lasso weight", grid[best], 0.0298, 5e-5)
	near(t, "lasso test error", w.TestError(path[best]), 0.432, 5e-4)
	var nz []string
	for j, v := range path[best] {
		if v != 0 {
			nz = append(nz, w.Names[j])
		}
	}
	if !slices.Equal(nz, []string{"volatile_acidity", "chlorides", "total_sulfur_dioxide", "pH", "sulphates",
		"alcohol"}) {
		t.Errorf("nonzero at the best weight: %v", nz)
	}
	zero := make([]float64, q.P)
	if e := q.KKT(zero, q.LamMax()); e > 1e-15 {
		t.Errorf("0 is not optimal at lam_max: %g", e)
	}
	if e := q.KKT(zero, 0.999*q.LamMax()); e <= 0 {
		t.Error("0 is optimal below lam_max")
	}
}

// TestCoordinate checks the gaps of the figure fig:rgl-coordinate.
func TestCoordinate(t *testing.T) {
	w := load(t)
	q := w.Fit
	gaps := func(lam float64, ista bool) []float64 {
		best := make([]float64, q.P)
		q.CD(best, lam, 1e-15, 100000, nil)
		fs := q.Objective(best, lam)
		b := make([]float64, q.P)
		g := []float64{q.Objective(b, lam) - fs}
		trace := func(b []float64) { g = append(g, q.Objective(b, lam)-fs) }
		if ista {
			q.Ista(b, lam, 3.0920956567105535, 40, trace)
		} else {
			q.CD(b, lam, 0, 40, trace)
		}
		return g
	}
	a, b, c := gaps(0.03, false), gaps(0.003, false), gaps(0.003, true)
	if !(a[13] >= 1e-11 && a[14] < 1e-11 && b[20] > 1e-6 && b[36] >= 1e-11 && b[37] < 1e-11 && c[40] > 1e-4) {
		t.Errorf("gaps %g %g %g %g %g %g", a[13], a[14], b[20], b[36], b[37], c[40])
	}
}

// TestRecovery checks the shares of the simulated problems in which the lasso finds the support, the share of the
// event lam >= 2 ||X^T e||_inf / n, and the bound 3 lam ||beta||_1 of the slow rate on that event.
func TestRecovery(t *testing.T) {
	share := map[[2]int]float64{}
	events, worst := 0, 0.0
	for _, k := range []int{5, 10} {
		beta := Sparse(200, k)
		for n := 20; n <= 300; n += 20 {
			ok := 0
			for trial := range 100 {
				o := Recover(n, trial, beta, 0.5)
				if o.Support {
					ok++
				}
				if o.Event {
					events++
					worst = math.Max(worst, o.PredErr/(3*SimLam(n, 200, 0.5)*float64(k)))
				}
			}
			share[[2]int{k, n}] = float64(ok) / 100
		}
	}
	for _, c := range []struct {
		k, n int
		s    float64
	}{{5, 20, 0}, {5, 60, 0.48}, {5, 100, 0.94}, {10, 60, 0}, {10, 100, 0.42}, {10, 200, 0.99}} {
		near(t, "share", share[[2]int{c.k, c.n}], c.s, 1e-12)
	}
	for n := 160; n <= 300; n += 20 {
		near(t, "share k = 5", share[[2]int{5, n}], 1, 1e-12)
	}
	near(t, "event share", float64(events)/3000, 0.78, 1e-12)
	if worst >= 0.29 {
		t.Errorf("error / bound up to %g", worst)
	}
}

// pairedSE returns the mean of the differences of the squared test errors of a and b, wine by wine, and its
// standard error.
func pairedSE(w *Wines, a, b []float64) (mean, se float64) {
	m := float64(len(w.YTest))
	d := make([]float64, len(w.YTest))
	for i, z := range w.ZTest {
		ea := w.YTest[i] - w.Ybar - dot(z, a)
		eb := w.YTest[i] - w.Ybar - dot(z, b)
		d[i] = ea*ea - eb*eb
		mean += d[i] / m
	}
	for _, v := range d {
		se += (v - mean) * (v - mean) / (m - 1)
	}
	return mean, math.Sqrt(se / m)
}

// bestLasso returns the index of the least test error on the grid of 100 weights, and the path.
func bestLasso(w *Wines) (int, []float64, [][]float64) {
	grid := Grid(w.Fit.LamMax(), 1e-3, 100)
	path, _ := w.Fit.Path(grid, 1e-12)
	best := 0
	for k, b := range path {
		if w.TestError(b) < w.TestError(path[best]) {
			best = k
		}
	}
	return best, grid, path
}

// bestRidge returns the k in -40, ..., 120 of the least test error at the weight 10^(k/20).
func bestRidge(t *testing.T, w *Wines) (int, *Ridge) {
	r, err := NewRidge(w.Fit)
	if err != nil {
		t.Fatal(err)
	}
	best, e0 := 0, math.Inf(1)
	for k := -40; k <= 120; k++ {
		if e := w.TestError(r.Coef(math.Pow(10, float64(k)/20))); e < e0 {
			best, e0 = k, e
		}
	}
	return best, r
}

func nonzero(b []float64) int {
	c := 0
	for _, v := range b {
		if v != 0 {
			c++
		}
	}
	return c
}

// TestChoose checks the paired comparisons of the section rgl-choose and the answers of the computing exercises.
func TestChoose(t *testing.T) {
	w := load(t)
	_, r := bestRidge(t, w)
	ls := r.Coef(0)
	m, se := pairedSE(w, ls, r.Coef(math.Pow(10, 2.35)))
	near(t, "LS - ridge", m, 0.0062, 5e-5)
	near(t, "its standard error", se, 0.0060, 5e-5)
	best, _, path := bestLasso(w)
	m, se = pairedSE(w, ls, path[best])
	near(t, "LS - lasso", m, 0.0037, 5e-5)
	near(t, "its standard error", se, 0.0074, 5e-5)

	// exr:rgl-wine-df: the weight with df = 5.
	lo, hi := 1.0, 1e4
	for range 200 {
		mid := math.Sqrt(lo * hi)
		if r.DF(mid) > 5 {
			lo = mid
		} else {
			hi = mid
		}
	}
	near(t, "weight with df = 5", lo, 997, 0.5)
	near(t, "its test error", w.TestError(r.Coef(lo)), 0.447, 5e-4)

	// exr:rgl-wine-raw: the lasso on the centred columns in their own units.
	X := make([][]float64, w.Fit.N)
	for i := range X {
		X[i] = make([]float64, w.Fit.P)
		for j, c := range w.Fit.Cols {
			X[i][j] = c[i] * w.Scale[j]
		}
	}
	raw := NewProblem(X, w.Fit.Y)
	near(t, "raw lam_max", raw.LamMax(), 4.896, 5e-4)
	ks, err := raw.Lars()
	if err != nil {
		t.Fatal(err)
	}
	var order []string
	for _, k := range ks[:4] {
		order = append(order, w.Names[k.Var])
	}
	if !slices.Equal(order, []string{"total_sulfur_dioxide", "alcohol", "free_sulfur_dioxide", "fixed_acidity"}) {
		t.Errorf("raw order %v", order)
	}

	// exr:rgl-wine-seed: the split with the seed 5.
	v, err := LoadSplit("../data", 5)
	if err != nil {
		t.Fatal(err)
	}
	if !slices.Equal(v.Test[:5], []int{2, 3, 4, 11, 18}) {
		t.Errorf("first test rows %v", v.Test[:5])
	}
	best, grid, path := bestLasso(v)
	if best != 60 || nonzero(path[best]) != 10 || path[best][index(v, "density")] != 0 {
		t.Errorf("seed 5: best %d with %d nonzero", best, nonzero(path[best]))
	}
	near(t, "seed 5 lasso weight", grid[best], 0.00622, 5e-6)
	near(t, "seed 5 lasso test error", v.TestError(path[best]), 0.435, 5e-4)
	k, rv := bestRidge(t, v)
	if k != 49 {
		t.Errorf("seed 5 ridge at 10^(%d/20)", k)
	}
	near(t, "seed 5 ridge test error", v.TestError(rv.Coef(math.Pow(10, 2.45))), 0.430, 5e-4)
	ks, err = v.Fit.Lars()
	if err != nil {
		t.Fatal(err)
	}
	order = order[:0]
	for _, k := range ks[:4] {
		order = append(order, v.Names[k.Var])
	}
	if !slices.Equal(order, []string{"alcohol", "volatile_acidity", "sulphates", "total_sulfur_dioxide"}) {
		t.Errorf("seed 5 order %v", order)
	}
	near(t, "seed 5 LS test error", v.TestError(rv.Coef(0)), 0.437, 5e-4)
	near(t, "seed 5 mean test error", v.TestError(make([]float64, 11)), 0.617, 5e-4)
}

// TestMore checks the remaining numbers of the text and of the solutions.
func TestMore(t *testing.T) {
	w := load(t)
	q := w.Fit
	g := q.Corr(q.Y)
	near(t, "covariance of volatile acidity", g[index(w, "volatile_acidity")], -0.318, 5e-4)
	r, err := NewRidge(q)
	if err != nil {
		t.Fatal(err)
	}
	n := float64(q.N)
	near(t, "largest eigenvalue of X^T X / n", r.D[0]*r.D[0]/n, 3.09, 5e-3)
	near(t, "smallest eigenvalue of X^T X / n", r.D[10]*r.D[10]/n, 0.060, 5e-4)

	// chk:rgl-path: the nonzero coefficients at lam = 0.05.
	b := make([]float64, q.P)
	q.CD(b, 0.05, 1e-13, 100000, nil)
	var nz []string
	for j, v := range b {
		if v != 0 {
			nz = append(nz, w.Names[j])
		}
	}
	if !slices.Equal(nz, []string{"fixed_acidity", "volatile_acidity", "chlorides", "total_sulfur_dioxide", "pH",
		"sulphates", "alcohol"}) {
		t.Errorf("nonzero at 0.05: %v", nz)
	}

	// exr:rgl-wine-df: least squares on the first five measurements of the lasso path.
	five := []string{"alcohol", "volatile_acidity", "sulphates", "total_sulfur_dioxide", "chlorides"}
	X := make([][]float64, q.N)
	for i := range X {
		for _, name := range five {
			X[i] = append(X[i], q.Cols[index(w, name)][i])
		}
	}
	r5, err := NewRidge(NewProblem(X, q.Y))
	if err != nil {
		t.Fatal(err)
	}
	c5 := r5.Coef(0)
	b5 := make([]float64, q.P)
	for k, name := range five {
		b5[index(w, name)] = c5[k]
	}
	near(t, "LS on five", w.TestError(b5), 0.435, 5e-4)

	// The criterion C_p of the section rgl-choose.
	ls := r.Coef(0)
	res := q.Residual(ls)
	s2 := dot(res, res) / (n - 12)
	near(t, "sigma^2", s2, 0.416, 5e-4)
	cp := func(b []float64, df float64) float64 {
		res := q.Residual(b)
		return dot(res, res)/n + 2*s2*df/n
	}
	grid := Grid(q.LamMax(), 1e-3, 100)
	path, total := q.Path(grid, 1e-12)
	best := 0
	for k, b := range path {
		if cp(b, float64(nonzero(b))) < cp(path[best], float64(nonzero(path[best]))) {
			best = k
		}
	}
	near(t, "C_p lasso weight", grid[best], 0.00148, 5e-6)
	if nonzero(path[best]) != 10 {
		t.Errorf("C_p lasso keeps %d", nonzero(path[best]))
	}
	near(t, "C_p lasso test error", w.TestError(path[best]), 0.436, 5e-4)
	kr := -40
	for k := -40; k <= 120; k++ {
		l, l0 := math.Pow(10, float64(k)/20), math.Pow(10, float64(kr)/20)
		if cp(r.Coef(l), r.DF(l)) < cp(r.Coef(l0), r.DF(l0)) {
			kr = k
		}
	}
	if kr != 31 {
		t.Errorf("C_p ridge at 10^(%d/20)", kr)
	}
	l := math.Pow(10, 1.55)
	near(t, "C_p ridge weight", l, 35.5, 0.05)
	near(t, "C_p ridge df", r.DF(l), 10.2, 5e-2)
	near(t, "C_p ridge test error", w.TestError(r.Coef(l)), 0.433, 5e-4)

	// exr:rgl-wine-path: the sweeps of the path.
	if total != 4938 {
		t.Errorf("total sweeps %d", total)
	}
	b = make([]float64, q.P)
	for k, lam := range grid {
		s := q.CD(b, lam, 1e-12, 100000, nil)
		if (k == 0 && s != 1) || (k >= 81 && (s < 130 || s > 150)) {
			t.Errorf("sweeps at weight %d: %d", k, s)
		}
	}
	if grid[80] < 0.00148 || grid[81] > 0.00148 || path[80][index(w, "density")] != 0 ||
		path[81][index(w, "density")] == 0 {
		t.Error("density does not enter between the weights 80 and 81")
	}

	// exr:rgl-soft-numbers.
	for k, z := range []float64{3, -0.5, 1.2} {
		near(t, "soft", Soft(z, 1), []float64{2, 0, 0.2}[k], 1e-15)
	}
}
