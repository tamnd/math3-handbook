package selection

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/linmodel"
	"github.com/tamnd/math3-handbook/examples/C5/shrink"
)

const data = "../data"

// rounds checks that got rounded to d decimals is want.
func rounds(t *testing.T, what string, got float64, d int, want float64) {
	t.Helper()
	s := math.Pow(10, float64(d))
	if math.Round(got*s) != math.Round(want*s) {
		t.Errorf("%s = %.8g, want %.*f", what, got, d, want)
	}
}

func cars(t *testing.T) *Cars {
	t.Helper()
	c, err := LoadCars(data)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func argmin(x []float64) int {
	k := 0
	for i, v := range x {
		if v < x[k] {
			k = i
		}
	}
	return k
}

func TestOpening(t *testing.T) {
	c := cars(t)
	if len(c.Train) != 50 || len(c.Test) != 342 {
		t.Fatalf("split %d + %d", len(c.Train), len(c.Test))
	}
	var tr, te []float64
	for d := 1; d <= 12; d++ {
		a, b := c.Errors(d)
		tr, te = append(tr, a), append(te, b)
	}
	for d := 1; d < 12; d++ {
		if tr[d] >= tr[d-1] {
			t.Errorf("training error rises at degree %d", d+1)
		}
		if d >= 2 && te[d] <= te[d-1] {
			t.Errorf("test error falls at degree %d", d+1)
		}
	}
	rounds(t, "training error, degree 1", tr[0], 1, 25.4)
	rounds(t, "training error, degree 12", tr[11], 1, 17.2)
	rounds(t, "test error, degree 1", te[0], 1, 24.5)
	rounds(t, "test error, degree 2", te[1], 1, 19.1)
	rounds(t, "test error, degree 3", te[2], 1, 19.5)
	rounds(t, "test error, degree 8", te[7], 0, 5268)
	rounds(t, "test error, degree 12 / 1e8", te[11]/1e8, 1, 6.6)
	if argmin(te) != 1 {
		t.Errorf("least test error at degree %d", argmin(te)+1)
	}
	hi, over := 0.0, 0
	for _, i := range c.Train {
		hi = math.Max(hi, c.HP[i])
	}
	for _, i := range c.Test {
		if c.HP[i] > 200 {
			over++
		}
	}
	if hi != 200 || over != 10 {
		t.Errorf("largest training horsepower %g, test cars above 200: %d", hi, over)
	}
	at := func(d int, hp float64) float64 {
		b := c.Poly(c.Train, d)
		return linmodel.Powers([]float64{(2*hp - 276) / 184}, d).MulVec(b)[0]
	}
	rounds(t, "degree 12 at 195 hp", at(12, 195), 0, 433)
	rounds(t, "degree 12 at 200 hp", at(12, 200), 1, 10.0)
	rounds(t, "degree 12 at 230 hp", at(12, 230), 0, -357781)
	rounds(t, "degree 1 at 200 hp", at(1, 200), 1, 6.8)
	rounds(t, "degree 3 at 200 hp", at(3, 200), 1, 11.3)
}

func TestBiasVariance(t *testing.T) {
	var tot []float64
	for d := 0; d <= 12; d++ {
		b, v := PolyBiasVar(d)
		tot = append(tot, b+v)
		switch d {
		case 0:
			rounds(t, "squared bias, degree 0", b, 2, 1.02)
			rounds(t, "variance, degree 0", v, 3, 0.005)
		case 5:
			rounds(t, "squared bias, degree 5", b, 4, 0.0019)
			rounds(t, "variance, degree 5", v, 3, 0.038)
			rounds(t, "sum, degree 5", b+v, 3, 0.040)
		case 12:
			rounds(t, "variance, degree 12", v, 3, 0.399)
		}
	}
	if argmin(tot) != 5 {
		t.Errorf("least sum at degree %d", argmin(tot))
	}
	// At lambda 0 ridge on the powers is the fit of degree 12.
	r0, rv0 := RidgeBiasVar(12, 0)
	b12, v12 := PolyBiasVar(12)
	if math.Abs(r0-b12) > 1e-6 || math.Abs(rv0-v12) > 1e-6 {
		t.Errorf("ridge at lambda 0: %g, %g; degree 12: %g, %g", r0, rv0, b12, v12)
	}
	var rtot []float64
	for k := -40; k <= 12; k++ {
		b, v := RidgeBiasVar(12, math.Pow(10, float64(k)/4))
		rtot = append(rtot, b+v)
	}
	if argmin(rtot) != 32 {
		t.Errorf("least ridge sum at lambda 10^(%d/4)", argmin(rtot)-40)
	}
	rb, rv := RidgeBiasVar(12, 0.01)
	rounds(t, "ridge squared bias, lambda 0.01", rb, 4, 0.0053)
	rounds(t, "ridge variance, lambda 0.01", rv, 3, 0.051)
	rounds(t, "ridge sum, lambda 0.01", rb+rv, 3, 0.057)
	rb, rv = RidgeBiasVar(12, 1)
	rounds(t, "ridge squared bias, lambda 1", rb, 2, 0.17)
	rounds(t, "ridge variance, lambda 1", rv, 3, 0.022)
	b0, _ := PolyBiasVar(0)
	var ktot []float64
	for k := 1; k <= 50; k++ {
		b, v := KNNBiasVar(k)
		ktot = append(ktot, b+v)
		if k == 50 && math.Abs(b-b0) > 1e-12 {
			t.Errorf("50-NN bias %g, mean fit %g", b, b0)
		}
	}
	if argmin(ktot) != 8 {
		t.Errorf("least k-NN sum at k = %d", argmin(ktot)+1)
	}
	rounds(t, "k-NN sum, k = 9", ktot[8], 3, 0.049)
	rounds(t, "k-NN sum, k = 1", ktot[0], 2, 0.26)
}

// The plan's test: Cp and the test error agree within the simulation error.
func TestCpSimulation(t *testing.T) {
	cp, test, se := CpSimulation(5, 2000, 5)
	if math.Abs(cp-test) > 3*se {
		t.Errorf("mean Cp %g, mean test error %g, standard error %g", cp, test, se)
	}
	rounds(t, "mean Cp", cp, 3, 0.279)
	rounds(t, "mean test error", test, 3, 0.281)
	rounds(t, "standard error of the difference", se, 4, 0.0017)
}

func TestRidgeWines(t *testing.T) {
	w, err := shrink.LoadWines(data)
	if err != nil {
		t.Fatal(err)
	}
	s2, rows, err := RidgeWines(w)
	if err != nil {
		t.Fatal(err)
	}
	rounds(t, "sigma^2", s2, 3, 0.416)
	var cp, te []float64
	for _, r := range rows {
		cp, te = append(cp, r.Cp), append(te, r.Test)
	}
	i, j := argmin(cp), argmin(te)
	rounds(t, "Cp weight", rows[i].Lam, 1, 35.5)
	rounds(t, "Cp df", rows[i].DF, 1, 10.2)
	rounds(t, "least Cp", rows[i].Cp, 3, 0.420)
	rounds(t, "training error at the Cp weight", rows[i].Train, 3, 0.412)
	rounds(t, "test error at the Cp weight", rows[i].Test, 3, 0.433)
	rounds(t, "least test error", rows[j].Test, 3, 0.430)
	rounds(t, "df of the least test error", rows[j].DF, 2, 8.07)
	last := rows[len(rows)-1]
	rounds(t, "training error at 10^6", last.Train, 3, 0.656)
	rounds(t, "test error at 10^6", last.Test, 3, 0.634)
	rounds(t, "test error at 10^-2", rows[0].Test, 3, 0.436)
	rounds(t, "optimism at 10^-2", rows[0].Test-rows[0].Train, 3, 0.024)
}

func TestCriteria(t *testing.T) {
	c := cars(t)
	all := make([]int, len(c.Y))
	for i := range all {
		all[i] = i
	}
	var aic, bic []float64
	for d := 1; d <= 10; d++ {
		b := c.Poly(all, d)
		rss := c.MSE(b, all) * float64(len(all))
		a, s := Criteria(rss, len(all), d+2)
		aic, bic = append(aic, a), append(bic, s)
		switch d {
		case 1:
			rounds(t, "RSS, degree 1", rss, 1, 9385.9)
			rounds(t, "AIC, degree 1", a, 1, 2363.3)
			rounds(t, "BIC, degree 1", s, 1, 2375.2)
		case 2:
			rounds(t, "RSS, degree 2", rss, 1, 7442.0)
			rounds(t, "AIC, degree 2", a, 1, 2274.4)
		case 6:
			rounds(t, "RSS, degree 6", rss, 1, 7150.3)
		case 7:
			rounds(t, "RSS, degree 7", rss, 1, 7086.6)
		case 8:
			rounds(t, "RSS, degree 8", rss, 1, 7081.9)
		case 10:
			rounds(t, "BIC, degree 10", s, 1, 2317.3)
		}
	}
	if argmin(aic) != 6 || argmin(bic) != 1 {
		t.Errorf("AIC picks %d, BIC picks %d", argmin(aic)+1, argmin(bic)+1)
	}
	rounds(t, "least AIC", aic[6], 1, 2265.2)
	rounds(t, "least BIC", bic[1], 1, 2290.2)
}

func TestCarsCV(t *testing.T) {
	c := cars(t)
	f := Folds(NTrain, KFolds, FoldSeed)
	var first []int
	size := make([]int, KFolds)
	for i, j := range f {
		size[j]++
		if j == 0 {
			first = append(first, i+1)
		}
	}
	for _, s := range size {
		if s != 5 {
			t.Fatalf("fold sizes %v", size)
		}
	}
	if len(first) != 5 || first[0] != 2 || first[1] != 6 || first[2] != 17 || first[3] != 30 || first[4] != 48 {
		t.Errorf("fold 1 holds %v", first)
	}
	var cv, loo, gcv []float64
	for d := 1; d <= 12; d++ {
		cv = append(cv, c.CV(d, KFolds, FoldSeed))
		l, g := c.LOOGCV(d)
		loo, gcv = append(loo, l), append(gcv, g)
	}
	if argmin(cv) != 1 || argmin(loo) != 1 || argmin(gcv) != 1 {
		t.Errorf("CV, LOO, GCV pick %d, %d, %d", argmin(cv)+1, argmin(loo)+1, argmin(gcv)+1)
	}
	rounds(t, "10-fold CV, degree 2", cv[1], 1, 26.6)
	rounds(t, "LOO, degree 2", loo[1], 1, 26.4)
	rounds(t, "GCV, degree 2", gcv[1], 1, 25.8)
	rounds(t, "10-fold CV, degree 1", cv[0], 1, 28.0)
	rounds(t, "10-fold CV, degree 12 / 1e7", cv[11]/1e7, 1, 5.5)
	// exr:msel-cars-folds: the fold seeds 1 to 10.
	for s := uint64(1); s <= 10; s++ {
		var e []float64
		for d := 1; d <= 12; d++ {
			e = append(e, c.CV(d, KFolds, s))
		}
		want := 2
		if s == 7 {
			want = 1
		}
		if argmin(e)+1 != want {
			t.Errorf("fold seed %d picks degree %d", s, argmin(e)+1)
		}
	}
}

// The plan's test: the leave-one-out shortcut for ridge equals the explicit refits on the cars to 1e-9.
func TestLOOShortcut(t *testing.T) {
	c := cars(t)
	X := linmodel.Powers(c.T, 10)
	omega := make([]float64, 11)
	for j := 1; j <= 10; j++ {
		omega[j] = 1
	}
	f, err := FitPenalized(X, c.Y, 1, omega)
	if err != nil {
		t.Fatal(err)
	}
	r, _ := LOOShortcut(c.Y, f.Fitted, f.Diag)
	worst := 0.0
	for i := range c.Y {
		keep := make([]int, 0, len(c.Y)-1)
		for k := range c.Y {
			if k != i {
				keep = append(keep, k)
			}
		}
		Xi := mat.New(len(keep), 11)
		yi := make([]float64, len(keep))
		for k, j := range keep {
			copy(Xi.Row(k), X.Row(j))
			yi[k] = c.Y[j]
		}
		g, err := FitPenalized(Xi, yi, 1, omega)
		if err != nil {
			t.Fatal(err)
		}
		worst = math.Max(worst, math.Abs(c.Y[i]-mat.Dot(X.Row(i), g.Beta)-r[i]))
	}
	if worst > 1e-9 {
		t.Errorf("shortcut and refits differ by %g", worst)
	}
	// exr:msel-knn-shortcut: for k-NN at the rows, the shortcut gives the residual of the mean of the k - 1
	// nearest other rows, not of the k nearest.
	x := Simulated()
	rng := cluster.NewRng(3)
	y := make([]float64, len(x))
	for i := range y {
		y[i] = Truth(x[i]) + SimSigma*rng.Normal()
	}
	near := func(i int) []int { // the other rows by distance from x_i
		var o []int
		for k := range x {
			if k != i {
				o = append(o, k)
			}
		}
		for a := 1; a < len(o); a++ {
			for b := a; b > 0 && math.Abs(x[o[b]]-x[i]) < math.Abs(x[o[b-1]]-x[i]); b-- {
				o[b], o[b-1] = o[b-1], o[b]
			}
		}
		return o
	}
	k := 5
	for i := range x {
		o := near(i)
		fit := y[i] / float64(k)
		m := 0.0
		for _, j := range o[:k-1] {
			fit += y[j] / float64(k)
			m += y[j] / float64(k-1)
		}
		short := (y[i] - fit) / (1 - 1/float64(k))
		if math.Abs(short-(y[i]-m)) > 1e-12 {
			t.Errorf("row %d: shortcut %g, (k-1)-NN residual %g", i, short, y[i]-m)
		}
	}
}

func TestLassoCV(t *testing.T) {
	w, err := shrink.LoadWines(data)
	if err != nil {
		t.Fatal(err)
	}
	grid := shrink.Grid(w.Fit.LamMax(), 1e-3, 100)
	rounds(t, "lam_max", grid[0], 2, 0.39)
	cv, se, err := LassoCV(data, grid, KFolds, FoldSeed, 1e-12)
	if err != nil {
		t.Fatal(err)
	}
	best, one := OneSE(cv, se)
	if best != 65 || one != 31 {
		t.Errorf("lam_min at %d, one SE at %d", best, one)
	}
	rounds(t, "lam_min", grid[best], 5, 0.00422)
	rounds(t, "least CV error", cv[best], 3, 0.422)
	rounds(t, "its standard error", se[best], 3, 0.013)
	rounds(t, "one SE weight", grid[one], 4, 0.0453)
	rounds(t, "CV error at lam_max", cv[0], 2, 0.66)
	path, _ := w.Fit.Path(grid, 1e-12)
	nz := func(b []float64) int {
		k := 0
		for _, v := range b {
			if v != 0 {
				k++
			}
		}
		return k
	}
	if nz(path[best]) != 10 || nz(path[one]) != 7 {
		t.Errorf("nonzero coefficients %d and %d", nz(path[best]), nz(path[one]))
	}
	rounds(t, "test error at lam_min", w.TestError(path[best]), 3, 0.435)
	rounds(t, "test error at the one SE weight", w.TestError(path[one]), 3, 0.434)
}

func TestPitfall(t *testing.T) {
	ms := []int{1, 2, 5, 10, 20, 50, 100}
	sets := make([]*Noise, NoiseSets)
	for r := range sets {
		sets[r] = NewNoise(uint64(r + 1))
	}
	for k, m := range ms {
		out, in := 0.0, 0.0
		for _, s := range sets {
			o, i := s.CV(m)
			out += o / NoiseSets
			in += i / NoiseSets
		}
		if in < 0.47 || in > 0.52 {
			t.Errorf("m = %d: inside %g", m, in)
		}
		switch k {
		case 0:
			rounds(t, "outside, m = 1", out, 3, 0.307)
		case 6:
			rounds(t, "outside, m = 100", out, 3, 0.010)
		}
	}
}

// The plan's test: the mean fraction of distinct rows over 1000 bootstrap samples with n = 1000 is within 0.01 of
// 0.632.
func TestBootstrap(t *testing.T) {
	r := cluster.NewRng(1)
	n, mean := 1000, 0.0
	for range 1000 {
		seen := make([]bool, n)
		k := 0
		for range n {
			i := r.Intn(n)
			if !seen[i] {
				seen[i] = true
				k++
			}
		}
		mean += float64(k) / float64(n) / 1000
	}
	if math.Abs(mean-0.632) > 0.01 {
		t.Errorf("mean fraction %g", mean)
	}
	for _, c := range [][2]float64{{1, 1}, {2, 0.75}, {5, 0.672}, {10, 0.651}, {100, 0.634}, {1000, 0.632}} {
		rounds(t, "1 - (1 - 1/n)^n", 1-math.Pow(1-1/c[0], c[0]), 3, c[1])
	}
	w, err := shrink.LoadWines(data)
	if err != nil {
		t.Fatal(err)
	}
	b := Bootstrap(w.Fit, 200, 9)
	rounds(t, "training error", b.Err, 3, 0.412)
	rounds(t, "bootstrap estimate", b.Boot, 3, 0.417)
	rounds(t, "leave-one-out bootstrap", b.LOO, 3, 0.427)
	rounds(t, ".632 estimate", b.E632, 3, 0.422)
	loo, _, err := RidgeCV(w.Fit, 0)
	if err != nil {
		t.Fatal(err)
	}
	cv, err := RidgeFoldCV(data, []float64{0}, KFolds, FoldSeed)
	if err != nil {
		t.Fatal(err)
	}
	rounds(t, "10-fold CV of least squares", cv[0], 3, 0.423)
	rounds(t, "LOO of least squares", loo, 3, 0.422)
	rd, err := shrink.NewRidge(w.Fit)
	if err != nil {
		t.Fatal(err)
	}
	rounds(t, "test error of least squares", w.TestError(rd.Coef(0)), 3, 0.436)
}

// exr:msel-ridge-cv: the three cross-validated errors of ridge regression on the grid 10^(k/20).
func TestRidgeCV(t *testing.T) {
	w, err := shrink.LoadWines(data)
	if err != nil {
		t.Fatal(err)
	}
	rd, err := shrink.NewRidge(w.Fit)
	if err != nil {
		t.Fatal(err)
	}
	var loo, gcv, lams []float64
	for k := -40; k <= 120; k++ {
		lam := math.Pow(10, float64(k)/20)
		b, c, err := RidgeCV(w.Fit, lam)
		if err != nil {
			t.Fatal(err)
		}
		loo, gcv, lams = append(loo, b), append(gcv, c), append(lams, lam)
	}
	cv, err := RidgeFoldCV(data, lams, KFolds, FoldSeed)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct {
		name     string
		e        []float64
		k        int
		lam, df  float64
		err      float64
		testErr  float64
		lamDigit int
	}{
		{"10-fold", cv, 32, 39.8, 10.12, 0.4225, 0.433, 1},
		{"LOO", loo, 33, 44.7, 10.03, 0.4215, 0.433, 1},
		{"GCV", gcv, 31, 35.5, 10.20, 0.4199, 0.433, 1},
	} {
		i := argmin(c.e)
		if i-40 != c.k {
			t.Errorf("%s picks k = %d", c.name, i-40)
			continue
		}
		rounds(t, c.name+" weight", lams[i], c.lamDigit, c.lam)
		rounds(t, c.name+" df", rd.DF(lams[i]), 2, c.df)
		rounds(t, c.name+" error", c.e[i], 4, c.err)
		rounds(t, c.name+" test error", w.TestError(rd.Coef(lams[i])), 3, c.testErr)
	}
	// The 10-fold choice is the same when the folds use the scaling of all 1199 wines.
	X := design(w.Fit)
	omega := make([]float64, X.Cols)
	for j := 1; j < X.Cols; j++ {
		omega[j] = 1
	}
	var glob []float64
	for _, lam := range lams {
		e, _ := KFold(Folds(w.Fit.N, KFolds, FoldSeed), KFolds, func(train []int) func(int) float64 {
			Xt := mat.New(len(train), X.Cols)
			yt := make([]float64, len(train))
			for r, i := range train {
				copy(Xt.Row(r), X.Row(i))
				yt[r] = w.Fit.Y[i]
			}
			g, err := FitPenalized(Xt, yt, lam, omega)
			if err != nil {
				t.Fatal(err)
			}
			return func(i int) float64 {
				r := w.Fit.Y[i] - mat.Dot(X.Row(i), g.Beta)
				return r * r
			}
		})
		glob = append(glob, e)
	}
	if argmin(glob) != argmin(cv) {
		t.Errorf("10-fold with one scaling picks k = %d, per fold k = %d", argmin(glob)-40, argmin(cv)-40)
	}
}

// Numbers that the text and the solutions quote besides those above.
func TestQuoted(t *testing.T) {
	c := cars(t)
	lo := math.Inf(1)
	for _, i := range c.Train {
		lo = math.Min(lo, c.HP[i])
	}
	if lo != 46 {
		t.Errorf("smallest training horsepower %g", lo)
	}
	tr2, _ := c.Errors(2)
	rounds(t, "training error, degree 2", tr2, 1, 22.8)
	var inside []int
	for _, i := range c.Test {
		if c.HP[i] <= 200 {
			inside = append(inside, i)
		}
	}
	if len(inside) != 332 {
		t.Errorf("%d test cars up to 200 hp", len(inside))
	}
	rounds(t, "test error up to 200 hp, degree 2", c.MSE(c.Poly(c.Train, 2), inside), 1, 19.6)
	rounds(t, "test error up to 200 hp, degree 12", c.MSE(c.Poly(c.Train, 12), inside), 0, 1786)
	all := make([]int, len(c.Y))
	for i := range all {
		all[i] = i
	}
	rss := func(d int) float64 { return c.MSE(c.Poly(all, d), all) * float64(len(all)) }
	rounds(t, "RSS drop from degree 2 to 7, percent", 100*(rss(2)-rss(7))/rss(2), 1, 4.8)
	rounds(t, "P(chi^2_1 > 2)", math.Erfc(1), 3, 0.157)
	rounds(t, "log 100", math.Log(100), 2, 4.61)
	rounds(t, "2 sigma^2 12 / 1199", 2*0.416*12/1199, 3, 0.008)
	rounds(t, "2 sigma^2 / 1199", 2*0.416/1199, 5, 0.00069)
	left := math.Pow(1-1.0/50, 50)
	rounds(t, "(1 - 1/50)^50", left, 3, 0.364)
	rounds(t, "cars left out", 50*left, 1, 18.2)
	rounds(t, "distinct cars", 50*(1-left), 1, 31.8)
	// Over the design points the mean variance of degree d is sigma^2 (d + 1) / n.
	x := Simulated()
	for d := 0; d <= 12; d++ {
		X := linmodel.Powers(x, d)
		h := linmodel.FitQR(X, make([]float64, len(x))).Hat
		s := 0.0
		for _, v := range h {
			s += v
		}
		if math.Abs(s-float64(d+1)) > 1e-8 {
			t.Errorf("degree %d: trace of the hat matrix %g", d, s)
		}
	}
	w, err := shrink.LoadWines(data)
	if err != nil {
		t.Fatal(err)
	}
	f := Folds(w.Fit.N, KFolds, FoldSeed)
	size := make([]int, KFolds)
	for _, j := range f {
		size[j]++
	}
	if w.Fit.N != 1199 || size[0] != 120 {
		t.Errorf("%d training wines, first fold %d", w.Fit.N, size[0])
	}
}
