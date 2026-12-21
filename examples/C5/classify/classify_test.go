package classify

import (
	"fmt"
	"math"
	"sort"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

const dir = "../data"

// check fails unless got, rounded to the number of decimals of want, prints as want.
func check(t *testing.T, name string, got float64, want string) {
	t.Helper()
	dec := 0
	if i := strings.IndexByte(want, '.'); i >= 0 {
		dec = len(want) - i - 1
	}
	if s := fmt.Sprintf("%.*f", dec, got); s != want {
		t.Errorf("%s = %s (%v), want %s", name, s, got, want)
	}
}

func checkInt(t *testing.T, name string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", name, got, want)
	}
}

// checkSci checks got against the mantissa and exponent of want, as 1.1e-13.
func checkSci(t *testing.T, name string, got float64, want string) {
	t.Helper()
	dec := 0
	if i, j := strings.IndexByte(want, '.'), strings.IndexByte(want, 'e'); i >= 0 {
		dec = j - i - 1
	}
	if s := fmt.Sprintf("%.*e", dec, got); s != want {
		t.Errorf("%s = %s (%v), want %s", name, s, got, want)
	}
}

func phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

func tumours(t *testing.T, all, scale bool) *Split {
	t.Helper()
	s, err := Tumours(dir, all, scale)
	if err != nil {
		t.Fatal(err)
	}
	return s
}

func count(y []int, k int) int {
	c := 0
	for _, v := range y {
		if v == k {
			c++
		}
	}
	return c
}

// Plan test: 212 malignant and 357 benign tumours; the split of Section 5.1 and the ranges of the raw area.
func TestData(t *testing.T) {
	s := tumours(t, false, false)
	checkInt(t, "test", len(s.Test), 169)
	checkInt(t, "test malignant", count(s.YTest, 1), 59)
	checkInt(t, "train", len(s.Train), 400)
	checkInt(t, "train malignant", count(s.YTrain, 1), 153)
	checkInt(t, "malignant", count(s.YTest, 1)+count(s.YTrain, 1), 212)
	checkInt(t, "benign", count(s.YTest, 0)+count(s.YTrain, 0), 357)
	lo, hi := math.Inf(1), math.Inf(-1)
	slo, shi := math.Inf(1), math.Inf(-1)
	for _, x := range append(append([][]float64{}, s.Train...), s.Test...) {
		lo, hi = math.Min(lo, x[3]), math.Max(hi, x[3])
		slo, shi = math.Min(slo, x[4]), math.Max(shi, x[4])
	}
	check(t, "area min", lo, "143.5")
	check(t, "area max", hi, "2501")
	check(t, "smoothness min", slo, "0.05")
	check(t, "smoothness max", shi, "0.16")
	_, y, err := Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	checkInt(t, "penguins", len(y), 342)
	checkInt(t, "Adelie", count(y, 0), 151)
	checkInt(t, "Chinstrap", count(y, 1), 68)
	checkInt(t, "Gentoo", count(y, 2), 123)
}

// Section 5.1: the best threshold on one mean measurement is concave points > 0.04846, with 37 training errors and
// 13 test errors (3 false negatives, 10 false positives).
func TestOpening(t *testing.T) {
	s := tumours(t, false, false)
	bestE, bestJ, bestC, bestSign := len(s.Train)+1, -1, 0.0, 0.0
	for j := 0; j < 10; j++ {
		for _, x := range s.Train {
			for _, sg := range []float64{1, -1} {
				e := 0
				for i, z := range s.Train {
					p := 0
					if sg*(z[j]-x[j]) > 0 {
						p = 1
					}
					if p != s.YTrain[i] {
						e++
					}
				}
				if e < bestE {
					bestE, bestJ, bestC, bestSign = e, j, x[j], sg
				}
			}
		}
	}
	checkInt(t, "training errors", bestE, 37)
	if s.Names[bestJ] != "concave_points_mean" || bestSign != 1 {
		t.Errorf("best rule on %s with sign %v", s.Names[bestJ], bestSign)
	}
	check(t, "threshold", bestC, "0.04846")
	pred := make([]int, len(s.Test))
	for i, z := range s.Test {
		if z[bestJ] > bestC {
			pred[i] = 1
		}
	}
	C := Confusion(pred, s.YTest, 2)
	checkInt(t, "test errors", Errors(pred, s.YTest), 13)
	checkInt(t, "malignant called malignant", C[1][1], 56)
	checkInt(t, "false negatives", C[1][0], 3)
	checkInt(t, "false positives", C[0][1], 10)
	checkInt(t, "benign called benign", C[0][0], 100)
	check(t, "training accuracy", float64(400-bestE)/400, "0.9075")
	check(t, "test accuracy", float64(169-13)/169, "0.923")
	check(t, "always benign rate", 59.0/169, "0.349")
	check(t, "sensitivity", 56.0/59, "0.949")
	check(t, "specificity", 100.0/110, "0.909")
	check(t, "error rate", 13.0/169, "0.077")
}

// Section 5.2: the Bayes classifier of two Gaussian classes, with costs, and the 200 simulated pairs.
func TestBayes(t *testing.T) {
	b := 1 + 0.5*math.Log(7.0/3)
	check(t, "boundary", b, "1.4236")
	r0, r1 := 0.7*(1-phi(b)), 0.3*phi(b-2)
	check(t, "class 0 part", r0, "0.0541")
	check(t, "class 1 part", r1, "0.0847")
	check(t, "Bayes error", r0+r1, "0.1387")
	check(t, "p(0)", 0.3*math.Exp(-2)/(0.7+0.3*math.Exp(-2)), "0.0548")
	check(t, "cost threshold", 1.0/11, "0.091")
	c := 1 + 0.5*math.Log(7.0/30)
	check(t, "cost boundary", c, "0.2724")
	check(t, "missed class 1", 0.3*phi(c-2), "0.0126")
	check(t, "false alarm", 0.7*(1-phi(c)), "0.2749")
	r := cluster.NewRng(BayesSeed)
	ones, errs := 0, 0
	for i := 0; i < 200; i++ {
		y := 0
		if r.Float() < 0.3 {
			y = 1
		}
		x := r.Normal() + 2*float64(y)
		ones += y
		if (x > b) != (y == 1) {
			errs++
		}
	}
	checkInt(t, "class 1", ones, 42)
	checkInt(t, "class 0", 200-ones, 158)
	checkInt(t, "Bayes errors", errs, 22)
}

func conic(seed uint64, n int) ([][]float64, []int) {
	return Gaussians(seed, [][]float64{{0, 0}, {2, 1}},
		[][][]float64{{{1, 0}, {0, 1}}, {{1.6, 0}, {1.2, 0.6}}}, []int{n, n})
}

func fitErrors(t *testing.T, X [][]float64, y []int, Q [][]float64, yq []int, pooled bool) (int, int) {
	t.Helper()
	g, err := FitGaussian(X, y, 2, pooled)
	if err != nil {
		t.Fatal(err)
	}
	return Errors(g.Predict(X), y), Errors(g.Predict(Q), yq)
}

// Section 5.3: LDA and QDA on the simulated classes and on the tumours; Fisher on the tumours and the penguins.
func TestLDA(t *testing.T) {
	X, y := conic(ConicSeed, 100)
	Q, yq := conic(20260602, 1000)
	tr, te := fitErrors(t, X, y, Q, yq, true)
	checkInt(t, "LDA conic train", tr, 38)
	checkInt(t, "LDA conic test", te, 420)
	tr, te = fitErrors(t, X, y, Q, yq, false)
	checkInt(t, "QDA conic train", tr, 31)
	checkInt(t, "QDA conic test", te, 360)

	s := tumours(t, false, true)
	tr, te = fitErrors(t, s.Train, s.YTrain, s.Test, s.YTest, true)
	checkInt(t, "LDA train", tr, 29)
	checkInt(t, "LDA test", te, 9)
	tr, te = fitErrors(t, s.Train, s.YTrain, s.Test, s.YTest, false)
	checkInt(t, "QDA train", tr, 24)
	checkInt(t, "QDA test", te, 10)
	s30 := tumours(t, true, true)
	_, te = fitErrors(t, s30.Train, s30.YTrain, s30.Test, s30.YTest, true)
	checkInt(t, "LDA 30 test", te, 7)
	_, te = fitErrors(t, s30.Train, s30.YTrain, s30.Test, s30.YTest, false)
	checkInt(t, "QDA 30 test", te, 8)

	g, _ := FitGaussian(s.Train, s.YTrain, 2, true)
	w, _ := g.LDANormal()
	_, dirs, err := Fisher(s.Train, s.YTrain, 2)
	if err != nil {
		t.Fatal(err)
	}
	cos := math.Abs(dot(w, dirs[0])) / (norm(w) * norm(dirs[0]))
	if 1-cos > 1e-14 {
		t.Errorf("Fisher and LDA directions: cos = %v", cos)
	}

	P, py, _ := Penguins(dir)
	vals, ws, err := Fisher(P, py, 3)
	if err != nil {
		t.Fatal(err)
	}
	check(t, "lambda1", vals[0], "15.02")
	check(t, "lambda2", vals[1], "2.32")
	if math.Abs(vals[2]) > 1e-12 || math.Abs(vals[3]) > 1e-12 {
		t.Errorf("zero eigenvalues: %v", vals[2:])
	}
	for j, want := range []string{"-0.48", "2.05", "-1.21", "-1.04"} {
		check(t, fmt.Sprintf("w1[%d]", j), ws[0][j], want)
	}
	for j, want := range []string{"2.28", "0.04", "-0.19", "-1.37"} {
		check(t, fmt.Sprintf("w2[%d]", j), ws[1][j], want)
	}
	pg, _ := FitGaussian(P, py, 3, true)
	C := Confusion(pg.Predict(P), py, 3)
	checkInt(t, "penguin errors", Errors(pg.Predict(P), py), 4)
	checkInt(t, "Adelie called Chinstrap", C[0][1], 1)
	checkInt(t, "Chinstrap called Adelie", C[1][0], 3)
}

// Section 5.4: the separated simulated classes and the logistic fit of the 10 mean measurements.
func TestLogistic(t *testing.T) {
	X, y := Gaussians(SepSeed, [][]float64{{0, 0}, {2, 2}},
		[][][]float64{{{0.5, 0}, {0, 0.5}}, {{0.5, 0}, {0, 0.5}}}, []int{20, 20})
	mx, mn := math.Inf(-1), math.Inf(1)
	for i, x := range X {
		v := x[0] + x[1] - 2
		if y[i] == 0 {
			mx = math.Max(mx, v)
		} else {
			mn = math.Min(mn, v)
		}
	}
	check(t, "class 0 max", mx, "-0.46")
	check(t, "class 1 min", mn, "0.93")
	for _, c := range []struct {
		t    float64
		want string
	}{{0, "-27.73"}, {1, "-6.40"}, {2, "-1.86"}, {4, "-0.31"}, {8, "-0.028"}} {
		l, _ := LogLik(X, y, []float64{-2 * c.t, c.t, c.t}, 0)
		check(t, fmt.Sprintf("l(%v b)", c.t), l, c.want)
	}

	s := tumours(t, false, true)
	f, err := IRLS(s.Train, s.YTrain, 0, 1e-10, 50)
	if err != nil {
		t.Fatal(err)
	}
	b := f.Beta
	check(t, "intercept", b[0], "0.96")
	check(t, "radius", b[1], "-11.76")
	check(t, "texture", b[2], "1.61")
	check(t, "perimeter", b[3], "5.36")
	check(t, "area", b[4], "12.95")
	check(t, "concave points", b[8], "2.03")
	check(t, "odds factor of texture", math.Exp(b[2]), "5.0")
	pred := Threshold(Probabilities(s.Test, b), 0.5)
	C := Confusion(pred, s.YTest, 2)
	checkInt(t, "logistic test errors", Errors(pred, s.YTest), 12)
	checkInt(t, "benign called malignant", C[0][1], 9)
	checkInt(t, "malignant called benign", C[1][0], 3)
	far := 0
	for i, x := range s.Test {
		if b[0]+dot(b[1:], x) > 15 {
			far++
			if s.YTest[i] != 1 {
				t.Errorf("test tumour %d beyond eta = 15 is benign", i)
			}
		}
	}
	checkInt(t, "malignant beyond eta = 15", far, 14)
	checkInt(t, "logistic train errors", Errors(Threshold(Probabilities(s.Train, b), 0.5), s.YTrain), 24)
	checkInt(t, "train benign", count(s.YTrain, 0), 247)
}

// Plan test: IRLS on the 10 mean measurements reaches a gradient below 1e-10 in fewer than 15 steps, with
// quadratic convergence; gradient ascent is far slower.
func TestIRLS(t *testing.T) {
	t.Parallel()
	s := tumours(t, false, true)
	f, err := IRLS(s.Train, s.YTrain, 0, 1e-10, 50)
	if err != nil {
		t.Fatal(err)
	}
	if f.Steps >= 15 || f.Grad[f.Steps] >= 1e-10 {
		t.Errorf("IRLS: %d steps, gradient %v", f.Steps, f.Grad[f.Steps])
	}
	checkInt(t, "IRLS steps", f.Steps, 10)
	check(t, "l(0)", f.LogLik[0], "-277.26")
	check(t, "400 log 2", -400*math.Log(2), "-277.26")
	lstar := f.LogLik[f.Steps]
	check(t, "l(beta hat)", lstar, "-54.0822")
	if g := f.Grad[10]; g < 3e-14 || g > 3e-13 {
		t.Errorf("final gradient = %v, want about 1e-13", g)
	}
	check(t, "gradient 6", f.Grad[6], "0.414")
	checkSci(t, "gradient 7", f.Grad[7], "2.13e-02")
	checkSci(t, "gradient 8", f.Grad[8], "6.27e-05")
	checkSci(t, "gradient 9", f.Grad[9], "5.17e-10")
	for k := 6; k < 9; k++ {
		if r := f.Grad[k+1] / (f.Grad[k] * f.Grad[k]); math.Abs(r-0.13) > 0.01 {
			t.Errorf("ratio %d = %v, want about 0.13", k, r)
		}
	}
	check(t, "IRLS gap 0", lstar-f.LogLik[0], "223")
	if g7, g8 := lstar-f.LogLik[7], lstar-f.LogLik[8]; g7 < 1e-9 || g8 >= 1e-9 {
		t.Errorf("IRLS gaps at steps 7 and 8 = %v, %v", g7, g8)
	}
	a := Ascent(s.Train, s.YTrain, 100000)
	check(t, "ascent gap 10", lstar-a.LogLik[10], "23.0")
	check(t, "ascent gap 100", lstar-a.LogLik[100], "5.81")
	check(t, "ascent gap 100000", lstar-a.LogLik[100000], "0.090")
}

// Plan test: on all 30 measurements the log-likelihood tends to 0 and the coefficients grow without bound; a
// ridge penalty gives a finite fit with 2 test errors.
// Section 5.5, the first step: prop:clf-first-step on the tumours.
func TestFirstStep(t *testing.T) {
	s := tumours(t, false, true)
	f, err := IRLS(s.Train, s.YTrain, 0, 0, 1)
	if err != nil {
		t.Fatal(err)
	}
	check(t, "l after one step", f.LogLik[1], "-117.40")
	g, _ := FitGaussian(s.Train, s.YTrain, 2, true)
	w, _ := g.LDANormal()
	b := f.Beta[1:]
	if cos := dot(w, b) / (norm(w) * norm(b)); 1-cos > 1e-12 {
		t.Errorf("first step and LDA: cos = %v", cos)
	}
	same := 0
	for _, X := range [][][]float64{s.Train, s.Test} {
		a, l := Threshold(Probabilities(X, f.Beta), 0.5), g.Predict(X)
		for i := range a {
			if a[i] == l[i] {
				same++
			}
		}
	}
	checkInt(t, "same calls as LDA", same, 569)
	checkInt(t, "first step train", Errors(Threshold(Probabilities(s.Train, f.Beta), 0.5), s.YTrain), 29)
	checkInt(t, "first step test", Errors(Threshold(Probabilities(s.Test, f.Beta), 0.5), s.YTest), 9)
}

func TestSeparation(t *testing.T) {
	s := tumours(t, true, true)
	f, err := IRLS(s.Train, s.YTrain, 0, 1e-10, 50)
	if err != nil {
		t.Fatal(err)
	}
	check(t, "l at 10", f.LogLik[10], "-0.64")
	checkSci(t, "l at 20", f.LogLik[20], "-3.0e-05")
	checkSci(t, "l at 30", f.LogLik[30], "-1.3e-09")
	for k := 20; k < 30; k++ {
		check(t, fmt.Sprintf("l ratio %d", k), f.LogLik[k+1]/f.LogLik[k], "0.4")
	}
	check(t, "e^-1", math.Exp(-1), "0.37")
	for k := 1; k < len(f.LogLik); k++ {
		if f.LogLik[k] <= f.LogLik[k-1] {
			t.Errorf("l does not rise at step %d", k)
		}
	}
	checkInt(t, "steps", f.Steps, 32)
	check(t, "|beta|", norm(f.Beta), "7378")
	checkInt(t, "training errors", Errors(Threshold(Probabilities(s.Train, f.Beta), 0.5), s.YTrain), 0)
	for _, c := range []struct {
		lambda float64
		steps  int
	}{{0.1, 11}, {1, 9}, {10, 8}} {
		r, err := IRLS(s.Train, s.YTrain, c.lambda, 1e-10, 50)
		if err != nil {
			t.Fatal(err)
		}
		checkInt(t, fmt.Sprintf("ridge %v steps", c.lambda), r.Steps, c.steps)
		checkInt(t, fmt.Sprintf("ridge %v test errors", c.lambda),
			Errors(Threshold(Probabilities(s.Test, r.Beta), 0.5), s.YTest), 2)
		if c.lambda == 1 {
			check(t, "ridge 1 |beta|", norm(r.Beta), "3.63")
		}
	}
}

// Section 5.5: the multinomial logistic model on the digits.
func TestSoftmax(t *testing.T) {
	t.Parallel()
	d, err := Digits(dir)
	if err != nil {
		t.Fatal(err)
	}
	checkInt(t, "test digits", len(d.Test), 597)
	checkInt(t, "training digits", len(d.Train), 1200)
	m, err := FitSoftmax(d.Train, d.YTrain, 10, 0.1, 1e-8, 30)
	if err != nil {
		t.Fatal(err)
	}
	checkInt(t, "Newton steps", len(m.Grad)-1, 8)
	check(t, "l(0)", m.LogLik[0], "-2763.10")
	check(t, "1200 log 10", -1200*math.Log(10), "-2763.10")
	check(t, "final penalized l", m.LogLik[8], "-85.07")
	pen := 0.0
	for _, b := range m.B {
		pen += dot(b, b)
	}
	check(t, "final l without the penalty", m.LogLik[8]+0.1/2*pen, "-37.81")
	checkSci(t, "final gradient", m.Grad[8], "3.1e-09")
	pred := m.Predict(d.Test)
	C := Confusion(pred, d.YTest, 10)
	checkInt(t, "test errors", Errors(pred, d.YTest), 23)
	checkInt(t, "training errors", Errors(m.Predict(d.Train), d.YTrain), 3)
	diag := 0
	for k := range C {
		diag += C[k][k]
	}
	checkInt(t, "diagonal", diag, 574)
	checkInt(t, "fives called nine", C[5][9], 4)
	checkInt(t, "eights called one", C[8][1], 3)
	for a := range C {
		for b := range C {
			if a != b && C[a][b] > 4 || a != b && C[a][b] == 4 && (a != 5 || b != 9) ||
				a != b && C[a][b] == 3 && (a != 8 || b != 1) {
				t.Errorf("C[%d][%d] = %d", a, b, C[a][b])
			}
		}
	}
	m2, err := FitSoftmax(d.Train, d.YTrain, 10, 0.01, 1e-8, 30)
	if err != nil {
		t.Fatal(err)
	}
	checkInt(t, "training errors at 0.01", Errors(m2.Predict(d.Train), d.YTrain), 0)
}

func knnSim(seed uint64, n int) ([][]float64, []int) {
	return Gaussians(seed, [][]float64{{0, 0}, {1.5, 1.5}},
		[][][]float64{{{1, 0}, {0, 1}}, {{1, 0}, {0, 1}}}, []int{n, n})
}

// Section 5.6: k-NN on the simulated classes, the tumours and the digits.
func TestKNN(t *testing.T) {
	t.Parallel()
	X, y := knnSim(KnnSeed, 100)
	Q, yq := knnSim(20260604, 1000)
	for _, c := range []struct{ k, train, test int }{{1, 0, 407}, {5, 21, 326}, {25, 24, 304}} {
		p, _ := KNN(X, y, 2, X, c.k)
		checkInt(t, fmt.Sprintf("sim %d-NN train", c.k), Errors(p, y), c.train)
		p, _ = KNN(X, y, 2, Q, c.k)
		checkInt(t, fmt.Sprintf("sim %d-NN test", c.k), Errors(p, yq), c.test)
	}
	rs := phi(-1.5 / math.Sqrt2)
	check(t, "1.5/sqrt2", 1.5/math.Sqrt2, "1.0607")
	check(t, "Bayes error", rs, "0.1444")
	check(t, "Bayes errors in 2000", 2000*rs, "289")
	check(t, "1-NN rate", 407.0/2000, "0.2035")
	check(t, "Cover-Hart bound", 2*rs*(1-rs), "0.2471")
	check(t, "bound at 0.05", 2*0.05*0.95, "0.095")

	s := tumours(t, false, true)
	for _, c := range []struct{ k, errs int }{{1, 14}, {3, 13}, {5, 12}, {9, 10}, {15, 10}, {25, 9}, {51, 7}} {
		p, _ := KNN(s.Train, s.YTrain, 2, s.Test, c.k)
		checkInt(t, fmt.Sprintf("tumour %d-NN", c.k), Errors(p, s.YTest), c.errs)
	}
	raw := tumours(t, false, false)
	for _, c := range []struct{ k, errs int }{{1, 26}, {5, 17}, {15, 17}} {
		p, _ := KNN(raw.Train, raw.YTrain, 2, raw.Test, c.k)
		checkInt(t, fmt.Sprintf("raw %d-NN", c.k), Errors(p, raw.YTest), c.errs)
	}

	d, err := Digits(dir)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct{ k, errs int }{{1, 7}, {3, 9}, {5, 9}} {
		p, _ := KNN(d.Train, d.YTrain, 10, d.Test, c.k)
		checkInt(t, fmt.Sprintf("digits %d-NN", c.k), Errors(p, d.YTest), c.errs)
		if c.k == 1 {
			checkInt(t, "eights called one", Confusion(p, d.YTest, 10)[8][1], 3)
		}
	}
}

func medianRatio(X [][]float64) float64 {
	r := make([]float64, len(X))
	others := make([][]float64, 0, len(X)-1)
	for i := range X {
		others = append(append(others[:0], X[:i]...), X[i+1:]...)
		r[i] = describe.DistanceRatio(others, X[i])
	}
	sort.Float64s(r)
	return (r[len(r)/2-1] + r[len(r)/2]) / 2
}

// Section 5.6 recalls from Section 1.6 the median ratio 4.12 of the largest to the smallest distance from a digit
// to the other 1796, against about 1.61 for 1797 points with 64 independent uniform coordinates (here seed 20260506).
func TestDistanceRatio(t *testing.T) {
	t.Parallel()
	d, err := Digits(dir)
	if err != nil {
		t.Fatal(err)
	}
	check(t, "digits", medianRatio(append(append([][]float64{}, d.Train...), d.Test...)), "4.12")
	r := cluster.NewRng(20260506)
	U := make([][]float64, 1797)
	for i := range U {
		U[i] = make([]float64, 64)
		for j := range U[i] {
			U[i][j] = r.Float()
		}
	}
	check(t, "uniform", medianRatio(U), "1.61")
}

// Plan test and Section 5.7: the AUC by pairs equals the area by the trapezoid rule; the four classifiers.
func TestROC(t *testing.T) {
	s := tumours(t, false, true)
	lda, _ := FitGaussian(s.Train, s.YTrain, 2, true)
	qda, _ := FitGaussian(s.Train, s.YTrain, 2, false)
	f, _ := IRLS(s.Train, s.YTrain, 0, 1e-10, 50)
	knnPred, knnFrac := KNN(s.Train, s.YTrain, 2, s.Test, 15)
	post := func(g *Gaussian) ([]float64, []int) {
		sc := make([]float64, len(s.Test))
		for i, x := range s.Test {
			sc[i] = g.Posterior(x)[1]
		}
		return sc, g.Predict(s.Test)
	}
	type row struct {
		name            string
		score           []float64
		pred            []int
		errs            int
		sens, spec, auc string
		all, top        int
	}
	ls, lp := post(lda)
	qs, qp := post(qda)
	lg := Probabilities(s.Test, f.Beta)
	rows := []row{
		{"LDA", ls, lp, 9, "0.898", "0.973", "0.9844", 31, 56},
		{"QDA", qs, qp, 10, "0.915", "0.955", "0.9895", 28, 56},
		{"logistic", lg, Threshold(lg, 0.5), 12, "0.949", "0.918", "0.9881", 31, 55},
		{"15-NN", knnFrac, knnPred, 10, "0.949", "0.936", "0.9865", 48, 53},
	}
	for _, r := range rows {
		C := Confusion(r.pred, s.YTest, 2)
		checkInt(t, r.name+" errors", Errors(r.pred, s.YTest), r.errs)
		check(t, r.name+" sensitivity", float64(C[1][1])/59, r.sens)
		check(t, r.name+" specificity", float64(C[0][0])/110, r.spec)
		x, y := ROC(r.score, s.YTest)
		a, p := Trapezoid(x, y), AUCPairs(r.score, s.YTest)
		if math.Abs(a-p) > 1e-12 {
			t.Errorf("%s: trapezoid %v, pairs %v", r.name, a, p)
		}
		check(t, r.name+" AUC", p, r.auc)
		// Benign tumours flagged to catch all 59 malignant ones, and malignant ones caught with at most 5 benign.
		all, top := -1, 0
		for j := range x {
			if all < 0 && y[j] > 1-1e-12 {
				all = int(math.Round(x[j] * 110))
			}
			if c := int(math.Round(y[j] * 59)); x[j] < 5.5/110 && c > top {
				top = c
			}
		}
		checkInt(t, r.name+" benign flagged to catch all", all, r.all)
		checkInt(t, r.name+" malignant caught with 5 benign", top, r.top)
	}
	vals := map[float64]bool{}
	for _, v := range knnFrac {
		vals[v] = true
	}
	if len(vals) > 16 {
		t.Errorf("15-NN scores take %d values", len(vals))
	}
	check(t, "standard error", math.Sqrt(0.06*0.94/169), "0.018")

	// Exercise exr:clf-auc-small.
	sc := []float64{0.9, 0.8, 0.6, 0.6, 0.3, 0.7, 0.6, 0.2, 0.1}
	lab := []int{1, 1, 1, 1, 1, 0, 0, 0, 0}
	x, y := ROC(sc, lab)
	check(t, "small AUC trapezoid", Trapezoid(x, y), "0.75")
	check(t, "small AUC pairs", AUCPairs(sc, lab), "0.75")
}

// The answers of the checks and exercises that quote numbers not tested above.
func TestAnswers(t *testing.T) {
	check(t, "odds", 0.8/0.2, "4")
	check(t, "log odds", math.Log(4), "1.386")
	check(t, "logit 0.1", math.Log(0.1/0.9), "-2.197")
	check(t, "logit 0.99", math.Log(0.99/0.01), "4.595")
	check(t, "Sigmoid(-1) + Sigmoid(1)", Sigmoid(-1)+Sigmoid(1), "1.000000000000")
	ws := []float64{}
	for _, p := range []float64{0.5} {
		ws = append(ws, (1-p)/(p*(1-p)))
	}
	check(t, "working response", ws[0], "2")
	ps, err := dataset.Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	n := map[string]int{}
	for _, p := range ps {
		if p.Complete() {
			n[p.Species]++
		}
	}
	keys := []string{}
	for k := range n {
		keys = append(keys, k)
	}
	sort.Strings(keys)
	checkInt(t, "species", len(keys), 3)
	checkInt(t, "Adelie with bills", n["Adelie"], 151)
	checkInt(t, "Chinstrap with bills", n["Chinstrap"], 68)
}
