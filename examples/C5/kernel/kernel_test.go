package kernel

import (
	"fmt"
	"math"
	"strings"
	"testing"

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

func split(X [][]float64, y []float64, idx []int) ([][]float64, []float64) {
	var A [][]float64
	var b []float64
	for _, i := range idx {
		A = append(A, X[i])
		b = append(b, y[i])
	}
	return A, b
}

// The lifted coordinate x1^2 + x2^2 separates the rings: at most 1.75 inside, at least 7.31 outside.
func TestOpening(t *testing.T) {
	X, y := RingData(RingSeed)
	in, out := 0.0, math.Inf(1)
	for i, x := range X {
		z := x[0]*x[0] + x[1]*x[1]
		if y[i] > 0 {
			in = math.Max(in, z)
		} else {
			out = math.Min(out, z)
		}
	}
	check(t, "inner max", in, "1.75")
	check(t, "outer min", out, "7.31")
}

// Plan test: the Gaussian Gram matrix of the tumours has no eigenvalue below -1e-10. The matrix K + 1e-10 I has a
// Cholesky factor exactly when every eigenvalue of K is above -1e-10, and the factor costs far less than all the
// eigenvalues.
func TestTumourGramPSD(t *testing.T) {
	d, err := LoadTumours(dir)
	if err != nil {
		t.Fatal(err)
	}
	X := append(append([][]float64(nil), d.Train...), d.Test...)
	K := GaussianGram(X, 2)
	for i := range K {
		K[i][i] += 1e-10
	}
	if _, err := describe.Cholesky(K); err != nil {
		t.Errorf("an eigenvalue below -1e-10: %v", err)
	}
}

func TestRidgeCars(t *testing.T) {
	hp, mpg, err := Cars(dir)
	if err != nil {
		t.Fatal(err)
	}
	checkInt(t, "cars", len(hp), 392)
	idx := Shuffle(CarsSeed, len(hp))
	te, tr := idx[:98], idx[98:]
	col := func(v []float64) [][]float64 {
		X := make([][]float64, len(v))
		for i, a := range v {
			X[i] = []float64{a}
		}
		return X
	}
	X := col(hp)
	Xtr, ytr := split(X, mpg, tr)
	Xte, yte := split(X, mpg, te)
	for _, c := range []struct {
		s         float64
		rss, test string
	}{{2, "6013.3", "23.82"}, {20, "7057.8", "20.67"}, {100, "7568.3", "22.23"}} {
		k := GaussianFunc(c.s)
		a, m, err := Ridge(Cross(X, X, k), mpg, 1)
		if err != nil {
			t.Fatal(err)
		}
		rss := 0.0
		for i, f := range Predict(Cross(X, X, k), a, m) {
			rss += (mpg[i] - f) * (mpg[i] - f)
		}
		check(t, fmt.Sprintf("rss s=%g", c.s), rss, c.rss)
		a, m, err = Ridge(Cross(Xtr, Xtr, k), ytr, 1)
		if err != nil {
			t.Fatal(err)
		}
		mse := 0.0
		for i, f := range Predict(Cross(Xte, Xtr, k), a, m) {
			mse += (yte[i] - f) * (yte[i] - f) / float64(len(yte))
		}
		check(t, fmt.Sprintf("test mse s=%g", c.s), mse, c.test)
	}
}

// Plan test: the SMO solution satisfies the KKT conditions to 1e-6. Also the numbers of the rings.
func TestSVMRings(t *testing.T) {
	X, y := RingData(RingSeed)
	Xt, yt := RingData(RingTestSeed)
	K := GaussianGram(X, 1)
	s := SMO(K, y, 10, 1e-9, 1e6)
	if g := KKTGap(K, y, s.Lambda, 10); g > 1e-6 {
		t.Errorf("KKT gap %v", g)
	}
	sv, atC := s.Support(10)
	checkInt(t, "support vectors", sv, 23)
	checkInt(t, "at C", atC, 0)
	checkInt(t, "test errors", Errors(s.Decision(Cross(Xt, X, GaussianFunc(1)), y), yt), 0)
	L := Cross(X, X, Linear)
	s = SMO(L, y, 10, 1e-9, 1e6)
	checkInt(t, "linear test errors", Errors(s.Decision(Cross(Xt, X, Linear), y), yt), 104)
}

func TestSVMBlobs(t *testing.T) {
	X, y := BlobData()
	K := Cross(X, X, Linear)
	s := SMO(K, y, 1, 1e-10, 1e6)
	w := []float64{0, 0}
	for k, l := range s.Lambda {
		w[0] += l * y[k] * X[k][0]
		w[1] += l * y[k] * X[k][1]
	}
	check(t, "w1", w[0], "1.1726")
	check(t, "w2", w[1], "0.8966")
	check(t, "beta", s.Beta, "-2.9080")
	check(t, "width", 2/math.Hypot(w[0], w[1]), "1.355")
	sv, atC := s.Support(1)
	checkInt(t, "support vectors", sv, 8)
	checkInt(t, "at C", atC, 5)
	checkInt(t, "wrong side", Errors(s.Decision(K, y), y), 1)
}

func TestSVMTumours(t *testing.T) {
	d, err := LoadTumours(dir)
	if err != nil {
		t.Fatal(err)
	}
	checkInt(t, "test malignant", count(d.YTest), 59)
	widths := []float64{0.5, 1, 2, 4, 8}
	penalties := []float64{0.1, 1, 10, 100, 1000}
	want := [][]int{{59, 19, 19, 19, 19}, {9, 9, 11, 11, 11}, {11, 5, 7, 8, 10}, {11, 8, 7, 6, 7}, {13, 8, 9, 8, 6}}
	for a, w := range widths {
		K := GaussianGram(d.Train, w)
		Kt := Cross(d.Test, d.Train, GaussianFunc(w))
		for b, C := range penalties {
			s := SMO(K, d.YTrain, C, 1e-6, 1e6)
			checkInt(t, fmt.Sprintf("errors s=%g C=%g", w, C), Errors(s.Decision(Kt, d.YTrain), d.YTest), want[a][b])
			if w == 2 && C == 1 {
				sv, atC := s.Support(C)
				checkInt(t, "support vectors", sv, 118)
				checkInt(t, "at C", atC, 69)
				f := s.Decision(Kt, d.YTrain)
				missed, false_ := 0, 0
				for i := range f {
					if f[i] < 0 && d.YTest[i] > 0 {
						missed++
					}
					if f[i] >= 0 && d.YTest[i] < 0 {
						false_++
					}
				}
				checkInt(t, "malignant called benign", missed, 3)
				checkInt(t, "benign called malignant", false_, 2)
				if g := KKTGap(K, d.YTrain, s.Lambda, C); g > 1e-6 {
					t.Errorf("KKT gap %v", g)
				}
			}
		}
	}
	s := SMO(Cross(d.Train, d.Train, Linear), d.YTrain, 1, 1e-6, 1e6)
	checkInt(t, "linear errors", Errors(s.Decision(Cross(d.Test, d.Train, Linear), d.YTrain), d.YTest), 11)
}

func count(y []float64) int {
	m := 0
	for _, v := range y {
		if v > 0 {
			m++
		}
	}
	return m
}

func TestKPCARings(t *testing.T) {
	X, y := RingData(RingSeed)
	mu, total, S := KPCA(GaussianGram(X, 1), 3)
	for j, w := range []string{"41.64", "34.55", "28.66"} {
		check(t, fmt.Sprintf("mu%d", j+1), mu[j], w)
	}
	check(t, "share1", mu[0]/total, "0.167")
	lo := map[bool]float64{true: math.Inf(1), false: math.Inf(1)}
	hi := map[bool]float64{true: math.Inf(-1), false: math.Inf(-1)}
	for i, s := range S {
		in := y[i] > 0
		lo[in] = math.Min(lo[in], s[0])
		hi[in] = math.Max(hi[in], s[0])
	}
	check(t, "inner low", lo[true], "0.036")
	check(t, "inner high", hi[true], "0.588")
	check(t, "outer low", lo[false], "-0.441")
	check(t, "outer high", hi[false], "-0.279")
}

// Plan test: with 10000 features the largest entry of the error is below 0.05. Also the other numbers of D.
func TestRFF(t *testing.T) {
	X, _ := RingData(RingSeed)
	K := GaussianGram(X, 1)
	for _, c := range []struct {
		D    int
		want string
	}{{10, "0.916"}, {100, "0.327"}, {1000, "0.095"}, {10000, "0.034"}} {
		Z := NewRFF(RFFSeed, c.D, 2, 1).Features(X)
		e := 0.0
		for i := range X {
			for j := range X {
				e = math.Max(e, math.Abs(Linear(Z[i], Z[j])-K[i][j]))
			}
		}
		check(t, fmt.Sprintf("max error D=%d", c.D), e, c.want)
		if c.D == 10000 && e >= 0.05 {
			t.Errorf("error %v with 10000 features", e)
		}
	}
}
