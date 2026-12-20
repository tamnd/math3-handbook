package linmodel

import (
	"math"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

const dir = "../data"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g within %g", name, got, want, tol)
	}
}

func cars(t *testing.T) *Cars {
	t.Helper()
	c, err := LoadCars(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(c.MPG) != 392 {
		t.Fatalf("%d complete cars, want 392", len(c.MPG))
	}
	return c
}

func r2(f *Fit, y []float64) float64 {
	m := 0.0
	for _, v := range y {
		m += v
	}
	m /= float64(len(y))
	tss := 0.0
	for _, v := range y {
		tss += (v - m) * (v - m)
	}
	return 1 - f.RSS/tss
}

// The opening fit: mpg on weight in thousands of pounds.
func TestOpening(t *testing.T) {
	c := cars(t)
	f := FitQR(Design(Scale(c.Weight, 1e-3)), c.MPG)
	near(t, "intercept", f.Beta[0], 46.2165, 5e-4)
	near(t, "slope", f.Beta[1], -7.64734, 5e-5)
	near(t, "RSS", f.RSS, 7321.23, 5e-3)
	near(t, "R2", r2(f, c.MPG), 0.69263, 5e-6)
	g := FitQR(Design(c.HP), c.MPG)
	near(t, "hp slope", g.Beta[1], -0.157845, 5e-7)
	near(t, "hp R2", r2(g, c.MPG), 0.60595, 5e-6)
	h := FitQR(Design(Scale(c.Weight, 1e-3), c.HP), c.MPG)
	near(t, "both R2", r2(h, c.MPG), 0.70638, 5e-6)
	t.Logf("mpg ~ w: %.6g; mpg ~ hp: %.6g; mpg ~ w + hp: %.6g", f.Beta, g.Beta, h.Beta)
}

// The QR fit and the normal equations agree on the cars to 1e-9, in the raw units.
func TestQRNormalAgree(t *testing.T) {
	c := cars(t)
	X := Design(c.Weight, c.HP)
	bq := FitQR(X, c.MPG).Beta
	bn, err := FitNormal(X, c.MPG)
	if err != nil {
		t.Fatal(err)
	}
	worst := 0.0
	for j := range bq {
		worst = math.Max(worst, math.Abs(bq[j]-bn[j])/math.Max(1, math.Abs(bq[j])))
	}
	if worst > 1e-9 {
		t.Errorf("QR and normal equations differ by %g", worst)
	}
	k, err := Cond(X)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "cond [1 w hp]", k, 11474.2, 0.5)
	near(t, "relative difference quoted", worst, 6.6e-16, 0.05e-16)
	t.Logf("relative difference %.3g, cond %.6g, cond squared %.6g", worst, k, k*k)
}

// The formula of thm:linm-centring against the singular values.
func TestCentring(t *testing.T) {
	c := cars(t)
	k, err := Cond(Design(c.Weight))
	if err != nil {
		t.Fatal(err)
	}
	near(t, "formula", CondLine(c.Weight)/k, 1, 1e-9)
	near(t, "cond [1 w]", k, 11299.59, 0.01)
	m := 0.0
	for _, v := range c.Weight {
		m += v
	}
	m /= float64(len(c.Weight))
	cw := make([]float64, len(c.Weight))
	for i, v := range c.Weight {
		cw[i] = v - m
	}
	kc, _ := Cond(Design(cw))
	near(t, "centred", kc, 848.318, 5e-3)
	near(t, "centred formula", CondLine(cw), kc, 1e-6*kc)
	for _, s := range []float64{-500, 0, 500} { // centring gives the least condition number among the shifts
		sh := make([]float64, len(cw))
		for i, v := range cw {
			sh[i] = v + s
		}
		if CondLine(sh) < kc*(1-1e-12) {
			t.Errorf("shift %g gives %g below %g", s, CondLine(sh), kc)
		}
	}
	sd := 0.0
	for _, v := range cw {
		sd += v * v
	}
	sd = math.Sqrt(sd / float64(len(cw)))
	z := Scale(cw, 1/sd)
	kz, _ := Cond(Design(z))
	near(t, "standardized", kz, 1, 1e-9)
}

// The table of polynomial fits of mpg on horsepower: residual sum of squares, the condition number of the raw
// powers (exact Gram matrix) and of the powers of horsepower mapped onto [-1, 1].
func TestPolynomial(t *testing.T) {
	c := cars(t)
	u := ToUnit(c.HP)
	prev := math.Inf(1)
	wantRSS := []float64{9385.9, 7442.0, 7426.4, 7399.5, 7223.4, 7150.3, 7086.6, 7081.9, 7066.6, 7059.7}
	wantR2 := []float64{0.6059, 0.6876, 0.6882, 0.6893, 0.6967, 0.6998, 0.7025, 0.7027, 0.7033, 0.7036}
	wantRaw := []float64{3.22e2, 1.29e5, 5.53e7, 2.73e10, 1.32e13, 6.86e15, 3.88e18, 2.30e21, 1.26e24, 7.01e26}
	wantUnit := []float64{2.77, 5.60, 10.9, 27.4, 56.7, 140, 311, 783, 1660, 4098}
	for d := 1; d <= 10; d++ {
		f := FitQR(Powers(u, d), c.MPG)
		if f.RSS > prev*(1+1e-12) {
			t.Errorf("degree %d: RSS %g above %g", d, f.RSS, prev)
		}
		prev = f.RSS
		ku, err := Cond(Powers(u, d))
		if err != nil {
			t.Fatal(err)
		}
		kr := CondPowersExact(c.HP, d, 512)
		if kr < math.Pow(46, float64(d)) {
			t.Errorf("degree %d: raw cond %g below 46^d", d, kr)
		}
		if ku < math.Pow(2, float64(d-1)) {
			t.Errorf("degree %d: scaled cond %g below 2^(d-1)", d, ku)
		}
		near(t, "RSS", f.RSS, wantRSS[d-1], 0.05)
		near(t, "R2", r2(f, c.MPG), wantR2[d-1], 5e-5)
		near(t, "raw cond", kr/wantRaw[d-1], 1, 0.005/(wantRaw[d-1]/math.Pow(10, math.Floor(math.Log10(wantRaw[d-1])))))
		near(t, "mapped cond", ku/wantUnit[d-1], 1, 0.0051)
		t.Logf("degree %2d  RSS %10.4f  R2 %.5f  cond raw %.4g  cond scaled %.4g", d, f.RSS, r2(f, c.MPG), kr, ku)
	}
	k1, _ := Cond(Powers(c.HP, 1))
	near(t, "exact cond degree 1", CondPowersExact(c.HP, 1, 512)/k1, 1, 1e-9)
	k3, _ := Cond(Powers(c.HP, 3))
	near(t, "exact cond degree 3", CondPowersExact(c.HP, 3, 512)/k3, 1, 1e-6)
}

func hpKnots(c *Cars) []float64 {
	return []float64{Quantile(c.HP, 0.25), Quantile(c.HP, 0.5), Quantile(c.HP, 0.75)}
}

// B-splines add up to 1, and the B-spline and truncated power bases give the same fitted values.
func TestBSpline(t *testing.T) {
	c := cars(t)
	knots := hpKnots(c)
	tk := Knots(46, 230, knots, 3)
	for x := 46.0; x <= 230; x += 0.5 {
		s := 0.0
		for _, b := range BSplines(tk, 3, x) {
			if b < -1e-15 {
				t.Fatalf("negative B-spline at %g", x)
			}
			s += b
		}
		near(t, "sum of B-splines", s, 1, 1e-12)
	}
	B := BSplineDesign(c.HP, 46, 230, knots, 3)
	if B.Cols != 7 {
		t.Fatalf("%d B-splines, want 7", B.Cols)
	}
	fb := FitQR(B, c.MPG)
	fp := FitQR(PowerBasisDesign(ToUnit(c.HP), ToUnit(append(knots, 46, 230))[:3], 3), c.MPG)
	worst := 0.0
	for i := range fb.Fitted {
		worst = math.Max(worst, math.Abs(fb.Fitted[i]-fp.Fitted[i]))
	}
	if worst > 1e-8 {
		t.Errorf("the two bases differ by %g", worst)
	}
	kb, _ := Cond(B)
	kp, _ := Cond(PowerBasisDesign(c.HP, knots, 3))
	near(t, "knot 1", knots[0], 75, 0)
	near(t, "knot 2", knots[1], 93, 0)
	near(t, "knot 3", knots[2], 125, 0)
	near(t, "spline RSS", fb.RSS, 7096.9, 0.05)
	near(t, "spline R2", r2(fb, c.MPG), 0.702, 5e-4)
	near(t, "cond B-spline", kb, 9.16, 0.005)
	near(t, "cond power basis", kp/1e9, 1.0, 0.05)
	near(t, "difference of the two fits (Householder QR)", worst, 3.5e-13, 0.05e-13)
	t.Logf("knots %v; spline RSS %.4f R2 %.5f; cond B-spline %.4g, cond power basis %.4g; difference %.3g",
		knots, fb.RSS, r2(fb, c.MPG), kb, kp, worst)
	t.Logf("spline coefficients %.5g", fb.Beta)
}

// The full interaction model gives the separate fit of each region.
func TestInteraction(t *testing.T) {
	c := cars(t)
	n := len(c.MPG)
	w := Scale(c.Weight, 1e-3)
	d2, d3 := make([]float64, n), make([]float64, n)
	for i, o := range c.Origin {
		if o == 2 {
			d2[i] = 1
		}
		if o == 3 {
			d3[i] = 1
		}
	}
	wd2, wd3 := make([]float64, n), make([]float64, n)
	for i := range w {
		wd2[i], wd3[i] = w[i]*d2[i], w[i]*d3[i]
	}
	full := FitQR(Design(d2, d3, w, wd2, wd3), c.MPG)
	add := FitQR(Design(d2, d3, w), c.MPG)
	rss := 0.0
	wantLine := [][]float64{{43.148, -6.854}, {44.273, -6.850}, {54.260, -10.719}}
	wantN := []int{245, 68, 79}
	for o := 1; o <= 3; o++ {
		var x, y []float64
		var idx []int
		for i := range w {
			if c.Origin[i] == o {
				x, y, idx = append(x, w[i]), append(y, c.MPG[i]), append(idx, i)
			}
		}
		f := FitQR(Design(x), y)
		rss += f.RSS
		for k, i := range idx {
			near(t, "fitted", full.Fitted[i], f.Fitted[k], 1e-9)
		}
		if len(x) != wantN[o-1] {
			t.Errorf("origin %d: %d cars, want %d", o, len(x), wantN[o-1])
		}
		near(t, "region intercept", f.Beta[0], wantLine[o-1][0], 5e-4)
		near(t, "region slope", f.Beta[1], wantLine[o-1][1], 5e-4)
		t.Logf("origin %d: n %d, line %.5g", o, len(x), f.Beta)
	}
	near(t, "RSS", full.RSS, rss, 1e-6)
	for j, v := range []float64{43.148, 1.125, 11.112, -6.854, 0.004, -3.865} {
		near(t, "full model", full.Beta[j], v, 5e-4)
	}
	for j, v := range []float64{43.732, 0.971, 2.327, -7.027} {
		near(t, "additive model", add.Beta[j], v, 5e-4)
	}
	near(t, "full RSS", full.RSS, 6982.8, 0.05)
	near(t, "additive RSS", add.RSS, 7097.1, 0.05)
	near(t, "F", ((add.RSS-full.RSS)/2)/(full.RSS/386), 3.16, 0.005)
	t.Logf("full model %.5g RSS %.4f; additive model %.5g RSS %.4f", full.Beta, full.RSS, add.Beta, add.RSS)
	// Without the main effects of region, the three lines meet at weight 0, and moving the origin of weight
	// changes the fit. With them, the shift changes only the coefficients.
	ws := make([]float64, n)
	for i := range w {
		ws[i] = w[i] - 3
	}
	wsd2, wsd3 := make([]float64, n), make([]float64, n)
	for i := range ws {
		wsd2[i], wsd3[i] = ws[i]*d2[i], ws[i]*d3[i]
	}
	noMain := FitQR(Design(w, wd2, wd3), c.MPG)
	noMainShift := FitQR(Design(ws, wsd2, wsd3), c.MPG)
	if math.Abs(noMain.RSS-noMainShift.RSS) < 1 {
		t.Errorf("dropping the main effects should make the fit depend on the origin: %g, %g", noMain.RSS, noMainShift.RSS)
	}
	fullShift := FitQR(Design(d2, d3, ws, wsd2, wsd3), c.MPG)
	near(t, "full model after the shift", fullShift.RSS, full.RSS, 1e-6)
	near(t, "no main effects", noMain.RSS, 7157.6, 0.05)
	near(t, "no main effects, shifted", noMainShift.RSS, 7019.6, 0.05)
	t.Logf("without the main effects of region: RSS %.4f, after a shift by 3000 lb %.4f", noMain.RSS, noMainShift.RSS)
}

// Moving one response by t moves the least squares coefficients by t times a fixed vector.
func TestBreakdown(t *testing.T) {
	c := cars(t)
	X := Design(Scale(c.Weight, 1e-3))
	b0 := FitQR(X, c.MPG).Beta
	y := append([]float64(nil), c.MPG...)
	var step []float64
	for _, tt := range []float64{1e2, 1e4, 1e6} {
		y[0] = c.MPG[0] + tt
		b := FitQR(X, y).Beta
		s := []float64{(b[0] - b0[0]) / tt, (b[1] - b0[1]) / tt}
		if step == nil {
			step = s
		}
		near(t, "step 0", s[0], step[0], 1e-9)
		near(t, "step 1", s[1], step[1], 1e-9)
	}
	near(t, "slope per mile per gallon", step[1], 0.001866, 5e-7)
	near(t, "slope change for 162", 162*step[1], 0.30, 0.005)
	t.Logf("car 0 (%s) moves the slope by %.4g per mile per gallon", c.Name[0], step[1])
}

// Hat values and Cook's distance of mpg on weight.
func TestDiagnostics(t *testing.T) {
	c := cars(t)
	f := FitQR(Design(Scale(c.Weight, 1e-3)), c.MPG)
	sum := 0.0
	for _, h := range f.Hat {
		sum += h
	}
	near(t, "trace of H", sum, 2, 1e-10)
	d := f.Cook()
	idx := make([]int, len(d))
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(a, b int) bool { return d[idx[a]] > d[idx[b]] })
	wantCook := []struct {
		name                 string
		d, h, r, weight, mpg float64
	}{
		{"mazda glc", 0.0383, 0.0052, 16.52, 2110, 46.6},
		{"honda civic 1500 gl", 0.0299, 0.0071, 12.53, 1850, 44.6},
		{"vw rabbit c (diesel)", 0.0285, 0.0054, 14.03, 2085, 44.3},
		{"vw pickup", 0.0272, 0.0051, 14.07, 2130, 44.0},
		{"vw dasher (diesel)", 0.0244, 0.0040, 15.04, 2335, 43.4},
	}
	for k, i := range idx[:5] {
		w := wantCook[k]
		if c.Name[i] != w.name {
			t.Errorf("Cook rank %d: %s, want %s", k+1, c.Name[i], w.name)
		}
		near(t, "Cook", d[i], w.d, 5e-5)
		near(t, "hat", f.Hat[i], w.h, 5e-5)
		near(t, "residual", f.Resid[i], w.r, 5e-3)
		near(t, "weight", c.Weight[i], w.weight, 0)
		near(t, "mpg", c.MPG[i], w.mpg, 1e-9)
		t.Logf("Cook %.4f hat %.4f resid %.3f %s weight %.0f mpg %.1f", d[i], f.Hat[i], f.Resid[i], c.Name[i], c.Weight[i], c.MPG[i])
	}
	hi := 0
	for i := range f.Hat {
		if f.Hat[i] > f.Hat[hi] {
			hi = i
		}
	}
	lo := 0
	high, lightest := 0, math.Inf(1)
	for i := range f.Hat {
		if f.Hat[i] < f.Hat[lo] {
			lo = i
		}
		if f.Hat[i] > 4.0/392 {
			high++
			lightest = math.Min(lightest, c.Weight[i])
		}
	}
	near(t, "largest hat", f.Hat[hi], 0.0191, 5e-5)
	near(t, "smallest hat", f.Hat[lo], 0.0026, 5e-5)
	near(t, "heaviest car", c.Weight[hi], 5140, 0)
	if high != 23 || lightest != 4456 {
		t.Errorf("%d cars above 2p/n, the lightest %g pounds; want 23 and 4456", high, lightest)
	}
	t.Logf("largest hat value %.4f at %s weight %.0f; 2p/n = %.4f", f.Hat[hi], c.Name[hi], c.Weight[hi], 4.0/392)
	g := FitQR(Design(c.HP), c.MPG)
	low, mid, hiR := 0.0, 0.0, 0.0
	var nl, nm, nh int
	for i, v := range c.HP {
		switch {
		case v < 75:
			low += g.Resid[i]
			nl++
		case v < 150:
			mid += g.Resid[i]
			nm++
		default:
			hiR += g.Resid[i]
			nh++
		}
	}
	near(t, "mean residual hp < 75", low/float64(nl), 2.82, 0.005)
	near(t, "mean residual 75 to 149", mid/float64(nm), -1.33, 0.005)
	near(t, "mean residual from 150", hiR/float64(nh), 1.17, 0.006)
	if nl != 85 || nm != 240 || nh != 67 {
		t.Errorf("groups %d, %d, %d; want 85, 240, 67", nl, nm, nh)
	}
	t.Logf("mean residual of mpg ~ hp: hp<75 %.3f (%d), 75-150 %.3f (%d), >=150 %.3f (%d)",
		low/float64(nl), nl, mid/float64(nm), nm, hiR/float64(nh), nh)
}

// The Huber objective decreases at each step of IRLS.
func TestIRLSDescent(t *testing.T) {
	x, y := Simulated()
	X := Design(x)
	ls := FitQR(X, y)
	s := MADScale(ls.Resid)
	c := 1.345 * s
	beta, obj := IRLS(X, y, c, 1e-12, 100)
	for k := 1; k < len(obj); k++ {
		if obj[k] > obj[k-1]*(1+1e-14) {
			t.Errorf("step %d: objective %g above %g", k, obj[k], obj[k-1])
		}
	}
	near(t, "simulated LS intercept", ls.Beta[0], 2.430, 5e-4)
	near(t, "simulated LS slope", ls.Beta[1], 0.283, 5e-4)
	near(t, "simulated scale", s, 1.051, 5e-4)
	near(t, "simulated c", c, 1.413, 5e-4)
	near(t, "simulated Huber intercept", beta[0], 1.900, 5e-4)
	near(t, "simulated Huber slope", beta[1], 0.470, 5e-4)
	if len(obj)-1 != 7 {
		t.Errorf("simulated: %d steps, want 7", len(obj)-1)
	}
	for k, v := range []float64{51.622, 43.303, 42.985, 42.983} {
		near(t, "simulated objective", obj[k], v, 5e-4)
	}
	fs := X.MulVec(beta)
	wlo, whi, ones := math.Inf(1), 0.0, 0
	for i := range y {
		w := math.Min(1, c/math.Abs(y[i]-fs[i]))
		if i >= 35 {
			wlo, whi = math.Min(wlo, w), math.Max(whi, w)
		} else if w == 1 {
			ones++
		}
	}
	if math.Round(100*wlo) != 21 || math.Round(100*whi) != 25 || ones != 35 {
		t.Errorf("simulated weights: outliers in [%g, %g], %d good points with weight 1", wlo, whi, ones)
	}
	t.Logf("simulated: LS %.5g, scale %.5g, c %.5g, Huber %.5g after %d steps, objective %.6g to %.6g",
		ls.Beta, s, c, beta, len(obj)-1, obj[0], obj[len(obj)-1])
	t.Logf("simulated objectives %.6g", obj)
	cr := cars(t)
	Xc := Design(Scale(cr.Weight, 1e-3))
	lc := FitQR(Xc, cr.MPG)
	sc := MADScale(lc.Resid)
	bc, oc := IRLS(Xc, cr.MPG, 1.345*sc, 1e-12, 100)
	for k := 1; k < len(oc); k++ {
		if oc[k] > oc[k-1]*(1+1e-14) {
			t.Errorf("cars step %d: objective %g above %g", k, oc[k], oc[k-1])
		}
	}
	near(t, "cars c", 1.345*sc, 4.908, 5e-4)
	near(t, "cars Huber intercept", bc[0], 45.016, 5e-4)
	near(t, "cars Huber slope", bc[1], -7.354, 5e-4)
	if len(oc)-1 != 9 {
		t.Errorf("cars: %d steps, want 9", len(oc)-1)
	}
	fc := Xc.MulVec(bc)
	below1, below05 := 0, 0
	wt := map[string]float64{}
	for i := range cr.MPG {
		w := math.Min(1, 1.345*sc/math.Abs(cr.MPG[i]-fc[i]))
		if w < 1 {
			below1++
		}
		if w < 0.5 {
			below05++
		}
		wt[cr.Name[i]] = w
	}
	if below1 != 88 || below05 != 12 {
		t.Errorf("cars: %d weights below 1 and %d below 0.5; want 88 and 12", below1, below05)
	}
	near(t, "weight of the Mazda GLC", wt["mazda glc"], 0.287, 5e-4)
	near(t, "weight of the VW Dasher diesel", wt["vw dasher (diesel)"], 0.316, 5e-4)
	t.Logf("cars: scale %.5g, Huber %.5g after %d steps", sc, bc, len(oc)-1)
}

// The Huber cut-off 1.345 gives efficiency 0.95 at normal errors.
func TestHuberEfficiency(t *testing.T) {
	c := 1.345
	Phi := 0.5 * (1 + math.Erf(c/math.Sqrt2))
	phi := math.Exp(-c*c/2) / math.Sqrt(2*math.Pi)
	p := 2*Phi - 1
	epsi2 := p - 2*c*phi + 2*c*c*(1-Phi)
	near(t, "efficiency", p*p/epsi2, 0.9500, 5e-4)
	near(t, "rho at 3", Huber(3, 1.345), 1.345*3-1.345*1.345/2, 1e-15)
}

// The median line has at least two cars on it, its dual vector lies in [0, 1]^n with Xᵀa = (1 - tau) Xᵀ1, and no
// small move of the line lowers the objective.
func TestQuantile(t *testing.T) {
	c := cars(t)
	X := Design(Scale(c.Weight, 1e-3))
	want := map[float64]struct {
		b0, b1, value float64
		pivots, below int
		on            [2]string
	}{
		0.1: {35.951, -5.825, 244.273, 26, 38, [2]string{"ford pinto (sw)", "plymouth volare premier v8"}},
		0.5: {44.103, -7.105, 636.552, 23, 195, [2]string{"plymouth fury gran sedan", "subaru dl"}},
		0.9: {55.456, -8.858, 328.227, 19, 352, [2]string{"ford country", "peugeot 504"}},
	}
	for _, tau := range []float64{0.1, 0.5, 0.9} {
		q, err := QuantileFit(X, c.MPG, tau)
		if err != nil {
			t.Fatal(err)
		}
		if len(q.Zero) < 2 {
			t.Errorf("tau %g: %d points on the line, want at least 2", tau, len(q.Zero))
		}
		xa, x1 := X.MulTVec(q.Dual), X.MulTVec(make1(392))
		for j := range xa {
			near(t, "dual constraint", xa[j], (1-tau)*x1[j], 1e-7)
		}
		for _, a := range q.Dual {
			if a < -1e-9 || a > 1+1e-9 {
				t.Fatalf("tau %g: dual entry %g outside [0, 1]", tau, a)
			}
		}
		dualValue := 0.0
		for i, a := range q.Dual {
			dualValue += c.MPG[i] * (a - (1 - tau))
		}
		near(t, "duality", dualValue, q.Value, 1e-7)
		for _, d := range [][]float64{{1e-4, 0}, {-1e-4, 0}, {0, 1e-4}, {0, -1e-4}} {
			b := []float64{q.Beta[0] + d[0], q.Beta[1] + d[1]}
			if CheckObjective(X, c.MPG, b, tau) < q.Value-1e-10 {
				t.Errorf("tau %g: move %v lowers the objective", tau, d)
			}
		}
		f := X.MulVec(q.Beta)
		below := 0
		for i := range f {
			if c.MPG[i] < f[i]-1e-9 {
				below++
			}
		}
		names := []string{}
		for _, i := range q.Zero {
			names = append(names, c.Name[i])
		}
		w := want[tau]
		near(t, "quantile intercept", q.Beta[0], w.b0, 5e-4)
		near(t, "quantile slope", q.Beta[1], w.b1, 5e-4)
		near(t, "quantile objective", q.Value, w.value, 5e-4)
		if q.Pivots != w.pivots || below != w.below || len(names) != 2 || names[0] != w.on[0] || names[1] != w.on[1] {
			t.Errorf("tau %g: %d pivots, %d below, on the line %v; want %d, %d, %v", tau, q.Pivots, below, names, w.pivots, w.below, w.on)
		}
		t.Logf("tau %.1f: line %.6g, value %.6g, %d pivots, %d below, on the line %v", tau, q.Beta, q.Value, q.Pivots, below, names)
	}
}

func make1(n int) []float64 {
	o := make([]float64, n)
	for i := range o {
		o[i] = 1
	}
	return o
}

// With only the column of ones, the regression quantile is the sample quantile.
func TestQuantileConstant(t *testing.T) {
	c := cars(t)
	X := mat.New(392, 1)
	for i := 0; i < 392; i++ {
		X.Set(i, 0, 1)
	}
	for _, tau := range []float64{0.1, 0.25, 0.9} {
		q, err := QuantileFit(X, c.MPG, tau)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "objective", q.Value, CheckObjective(X, c.MPG, []float64{Quantile(c.MPG, tau)}, tau), 1e-9)
	}
}

// thirdsSD sorts the cars by the fitted value, cuts them at round(n/3)
// and round(2n/3), and returns the sample standard deviation of the
// residuals in each group, from the lowest fitted values to the highest.
func thirdsSD(f *Fit) ([3]float64, [3]int) {
	n := len(f.Fitted)
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return f.Fitted[idx[a]] < f.Fitted[idx[b]] })
	cuts := []int{0, int(math.Round(float64(n) / 3)), int(math.Round(2 * float64(n) / 3)), n}
	var sd [3]float64
	var size [3]int
	for g := 0; g < 3; g++ {
		part := idx[cuts[g]:cuts[g+1]]
		size[g] = len(part)
		m := 0.0
		for _, i := range part {
			m += f.Resid[i]
		}
		m /= float64(len(part))
		ss := 0.0
		for _, i := range part {
			ss += (f.Resid[i] - m) * (f.Resid[i] - m)
		}
		sd[g] = math.Sqrt(ss / float64(len(part)-1))
	}
	return sd, size
}

func TestThirds(t *testing.T) {
	c := cars(t)
	X := Design(Scale(c.Weight, 1e-3))
	logy, fuel := make([]float64, len(c.MPG)), make([]float64, len(c.MPG))
	for i, v := range c.MPG {
		logy[i], fuel[i] = math.Log(v), 100/v
	}
	want := []struct {
		name string
		y    []float64
		sd   [3]float64
		tol  float64
	}{
		{"y", c.MPG, [3]float64{2.67, 4.34, 5.35}, 0.005},
		{"log y", logy, [3]float64{0.141, 0.178, 0.172}, 5e-4},
		{"100/y", fuel, [3]float64{0.591, 0.777, 0.916}, 5e-4},
	}
	for _, w := range want {
		f := FitQR(X, w.y)
		sd, size := thirdsSD(f)
		if size != [3]int{131, 130, 131} {
			t.Errorf("%s: group sizes %v", w.name, size)
		}
		for g := range sd {
			near(t, w.name+" third", sd[g], w.sd[g], w.tol)
		}
		t.Logf("%s: line %.5g, thirds SD %.4g, sizes %v", w.name, f.Beta, sd, size)
	}
}
