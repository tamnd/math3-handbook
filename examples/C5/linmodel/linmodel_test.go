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
		t.Logf("origin %d: n %d, line %.5g", o, len(x), f.Beta)
	}
	near(t, "RSS", full.RSS, rss, 1e-6)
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
	for _, i := range idx[:5] {
		t.Logf("Cook %.4f hat %.4f resid %.3f %s weight %.0f mpg %.1f", d[i], f.Hat[i], f.Resid[i], c.Name[i], c.Weight[i], c.MPG[i])
	}
	hi := 0
	for i := range f.Hat {
		if f.Hat[i] > f.Hat[hi] {
			hi = i
		}
	}
	t.Logf("largest hat value %.4f at %s weight %.0f; 2p/n = %.4f", f.Hat[hi], c.Name[hi], c.Weight[hi], 4.0/392)
	g := FitQR(Design(c.HP), c.MPG)
	lo, mid, hiR := 0.0, 0.0, 0.0
	var nl, nm, nh int
	for i, v := range c.HP {
		switch {
		case v < 75:
			lo += g.Resid[i]
			nl++
		case v < 150:
			mid += g.Resid[i]
			nm++
		default:
			hiR += g.Resid[i]
			nh++
		}
	}
	t.Logf("mean residual of mpg ~ hp: hp<75 %.3f (%d), 75-150 %.3f (%d), >=150 %.3f (%d)",
		lo/float64(nl), nl, mid/float64(nm), nm, hiR/float64(nh), nh)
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
