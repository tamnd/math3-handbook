package subspace

import (
	"fmt"
	"math"
	"math/rand"
	"slices"
	"testing"
)

// trunc writes x with d decimals, cut toward 0, as the text does for "...".
func trunc(x float64, d int) string {
	p := math.Pow(10, float64(d))
	return fmt.Sprintf("%.*f", d, math.Trunc(x*p)/p)
}

func near(t *testing.T, name string, got, want float64) {
	t.Helper()
	if math.Abs(got-want) > 1e-9*max(1, math.Abs(want)) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func same(t *testing.T, name, got, want string) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %s, want %s", name, got, want)
	}
}

// The points of the figure in Section 9.1 and the planes that hold them.
func TestPlanes(t *testing.T) {
	s := SmallPoints(60)
	if len(s) != 24 {
		t.Fatalf("%d points", len(s))
	}
	var off [][3]int64
	for _, u := range s {
		if !OnCoordinatePlane(u) {
			off = append(off, u)
		}
	}
	want := [][3]int64{{-1, -35, 28}, {-1, 35, -28}, {1, -35, 28}, {1, 35, -28}}
	if !slices.Equal(off, want) {
		t.Errorf("points off the planes %v", off)
	}
	planes := map[int]int{}
	for _, u := range s {
		for i := 0; i < 3; i++ {
			if u[i] == 0 {
				planes[i]++
			}
		}
	}
	t.Logf("points on x = 0, y = 0, z = 0: %v", planes)
}

// The table of Example 9.1, the determinant and the numbers of the checks.
func TestProducts(t *testing.T) {
	rows := []struct {
		u    [3]int64
		p, s string
	}{
		{[3]int64{3, -2, 0}, "0.17157", "0.51471"},
		{[3]int64{17, -12, 0}, "0.029437", "0.50043"},
		{[3]int64{2, 0, 1}, "0.26794", "0.53589"},
		{[3]int64{0, 11, -9}, "-0.032108", "-0.35318"},
	}
	for _, r := range rows {
		p := Product(r.u)
		d := len(r.p) - 2
		if p < 0 {
			d--
		}
		same(t, fmt.Sprint(r.u), trunc(p, d), r.p)
		same(t, fmt.Sprint(r.u, " times |u|"), trunc(float64(Size(r.u))*p, 5), r.s)
	}
	// The determinant of the three forms is -4√6.
	l := [3][3]float64{Forms([3]int64{1, 0, 0}), Forms([3]int64{0, 1, 0}), Forms([3]int64{0, 0, 1})}
	det := l[0][0]*(l[1][1]*l[2][2]-l[1][2]*l[2][1]) - l[1][0]*(l[0][1]*l[2][2]-l[0][2]*l[2][1]) + l[2][0]*(l[0][1]*l[1][2]-l[0][2]*l[1][1])
	near(t, "determinant", det, -4*math.Sqrt(6))
	// Check 1 of Section 9.1: the point (577, -408, 0).
	same(t, "(577, -408, 0)", fmt.Sprintf("%.6f", Product([3]int64{577, -408, 0})), "0.000867")
	same(t, "577 + 408√2", trunc(577+408*math.Sqrt2, 3), "1153.999")
	// The point (7, 0, 4) of the solutions.
	p := Product([3]int64{7, 0, 4})
	same(t, "(7, 0, 4)", trunc(p, 6), "0.071796")
	same(t, "7 times", trunc(7*p, 5), "0.50257")
	near(t, "7 - 4√3", p, 7-4*sqrt3)
}

// The list of Example 9.2 and the numbers of the exercise on q = 41, 10864.
func TestSimultaneous(t *testing.T) {
	got := Simultaneous(2000000, 0.5)
	want := []int64{1, 2, 3, 4, 5, 7, 11, 12, 15, 19, 29, 41, 56, 70, 82, 239, 362, 780, 985, 10864}
	if !slices.Equal(got, want) {
		t.Errorf("q = %v", got)
	}
	same(t, "41√2", trunc(41*math.Sqrt2, 5), "57.98275")
	same(t, "41√3", trunc(41*sqrt3, 5), "71.01408")
	same(t, "distance 41√2", fmt.Sprintf("%.6f", Distance(41*math.Sqrt2)), "0.017244")
	same(t, "distance 41√3", fmt.Sprintf("%.6f", Distance(41*sqrt3)), "0.014083")
	same(t, "value 41", trunc(SimultaneousValue(41, 0.5), 4), "0.0637")
	same(t, "distance 10864√2", trunc(Distance(10864*math.Sqrt2), 6), "0.016141")
	same(t, "distance 10864√3", trunc(Distance(10864*sqrt3), 8), "0.00002657")
	same(t, "value 10864", trunc(SimultaneousValue(10864, 0.5), 4), "0.4856")
}

// The constants of Sections 9.3, 9.5, 9.6 and 9.7 and of the solutions.
func TestConstants(t *testing.T) {
	same(t, "C_3/8", trunc(Second(3)/8, 3), "9.923")
	same(t, "c(3)", trunc(Dual(3), 2), "10.94")
	same(t, "C_3 3!/8", trunc(DavenportConstant(3), 2), "59.54")
	near(t, "3 C_3/4", DavenportConstant(3), 0.75*Second(3))
	same(t, "C_2/4", trunc(Second(2)/4, 3), "2.546")
	near(t, "C_2", Second(2), 32/math.Pi)
	same(t, "sqrt 38", trunc(math.Sqrt(38), 3), "6.164")
	same(t, "sqrt 15", trunc(math.Sqrt(15), 2), "3.87")
	same(t, "3(√2 - 1)", trunc(3*(math.Sqrt2-1), 2), "1.24")
	if 59.6 < DavenportConstant(3) {
		t.Errorf("59.6 is below the constant")
	}
}

// The Thue-Morse number of Example 9.9.
func TestThueMorse(t *testing.T) {
	x, w := 0.0, 0.5
	word := ""
	for n := 0; n < 60; n++ {
		b := 0
		for m := n; m > 0; m >>= 1 {
			b ^= m & 1
		}
		if n < 16 {
			word += fmt.Sprint(b)
		}
		x += float64(b) * w
		w /= 2
	}
	same(t, "t", word, "0110100110010110")
	same(t, "xi", trunc(x, 5), "0.41245")
}

// The norm 1 solutions for the cube root of 2 in Section 9.9 and the solutions.
func TestNormForm(t *testing.T) {
	for _, u := range [][3]int64{{1, 1, 1}, {5, 4, 3}, {19, 15, 12}, {73, 58, 46}, {281, 223, 177}} {
		if NormCubeRoot2(u[0], u[1], u[2]) != 1 {
			t.Errorf("N%v = %d", u, NormCubeRoot2(u[0], u[1], u[2]))
		}
	}
	if 125+128+108-360 != NormCubeRoot2(5, 4, 3) {
		t.Errorf("N(5, 4, 3)")
	}
}

func vec(x []int64) string { return fmt.Sprint(x) }

// The bodies of the figure in Section 9.3 and the polar body of the solutions.
func TestBody(t *testing.T) {
	m := [][]float64{{1, 0}, {math.Sqrt2, -1}}
	c := []float64{1, -1}
	cases := []struct {
		q   float64
		lam float64
		x   string
	}{{3, 2.0 / 3, "[2 3]"}, {8, 5.0 / 8, "[5 7]"}, {20, 3.0 / 5, "[12 17]"}}
	for _, k := range cases {
		lam, v := Minima(Parametric(m, c, k.q))
		near(t, fmt.Sprint("lambda_1 at Q = ", k.q), lam[0], k.lam)
		same(t, fmt.Sprint("v_1 at Q = ", k.q), vec(v[0]), k.x)
	}
	lam, v := Minima(Parametric(m, c, 3))
	near(t, "lambda_2 at Q = 3", lam[1], 1)
	same(t, "v_2 at Q = 3", vec(v[1]), "[3 4]")
	// Points with |x_1| <= 1, other than 0, have a norm of at least 3(√2 - 1).
	g := Parametric(m, c, 3)
	low := math.Inf(1)
	for x1 := int64(-1); x1 <= 1; x1++ {
		for x2 := int64(-5); x2 <= 5; x2++ {
			if x1 != 0 || x2 != 0 {
				low = min(low, Norm(g, []int64{x1, x2}))
			}
		}
	}
	near(t, "norm for |x_1| <= 1", low, 3*(math.Sqrt2-1))
	// The dual forms y_1 + √2 y_2 and -y_2 with the exponents -c.
	mu, w := Minima(Parametric([][]float64{{1, math.Sqrt2}, {0, -1}}, []float64{-1, 1}, 3))
	near(t, "mu_1", mu[0], 2.0/3)
	near(t, "mu_2", mu[1], 1)
	same(t, "w_1", vec(w[0]), "[3 -2]")
	same(t, "w_2", vec(w[1]), "[4 -3]")
}

// The table of Example 9.3 and the bounds of the figure of the broken lines.
func TestMinimaTable(t *testing.T) {
	c := []float64{1, -0.5, -0.5}
	rows := []struct {
		q    float64
		lam  [3]string
		v    [3]string
		prod string
	}{
		{10, [3]string{"0.7", "0.7672", "0.9920"}, [3]string{"[7 10 12]", "[3 4 5]", "[8 11 14]"}, "0.5328"},
		{100, [3]string{"0.41", "0.9618", "1.1269"}, [3]string{"[41 58 71]", "[75 106 130]", "[22 31 38]"}, "0.4444"},
		{1000, [3]string{"0.5453", "0.8150", "1.142"}, [3]string{"[41 58 71]", "[280 396 485]", "[1142 1615 1978]"}, "0.5075"},
	}
	for _, r := range rows {
		lam, v := Minima(Parametric(TwoRoots(), c, r.q))
		for i := 0; i < 3; i++ {
			d := len(r.lam[i]) - 2
			got := trunc(lam[i]+1e-12, d)
			same(t, fmt.Sprint("lambda_", i+1, " at Q = ", r.q), got, r.lam[i])
			same(t, fmt.Sprint("v_", i+1, " at Q = ", r.q), vec(v[i]), r.v[i])
		}
		same(t, fmt.Sprint("product at Q = ", r.q), trunc(lam[0]*lam[1]*lam[2], 4), r.prod)
	}
	near(t, "lambda_1 at 10", func() float64 { l, _ := Minima(Parametric(TwoRoots(), c, 10)); return l[0] }(), 0.7)
	near(t, "lambda_1 at 100", func() float64 { l, _ := Minima(Parametric(TwoRoots(), c, 100)); return l[0] }(), 0.41)
	near(t, "lambda_3 at 1000", func() float64 { l, _ := Minima(Parametric(TwoRoots(), c, 1000)); return l[2] }(), 1.142)
	lo, hi := math.Inf(1), 0.0
	for k := 0; k <= 400; k++ {
		q := math.Pow(10, 4*float64(k)/400)
		lam, _ := Minima(Parametric(TwoRoots(), c, q))
		p := lam[0] * lam[1] * lam[2]
		lo, hi = min(lo, p), max(hi, p)
	}
	if lo < 1.0/6 || hi > Second(3)/8 {
		t.Errorf("products between %g and %g", lo, hi)
	}
	t.Logf("products between %.4f and %.4f", lo, hi)
}

// Davenport's lemma on random lattices for n = 3 (Section 9.7).
func TestDavenport(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	const trials = 1000
	worst := 1.0
	for trial := 0; trial < trials; trial++ {
		g := make([][]float64, 3)
		for i := range g {
			s := math.Exp(3 * (2*rng.Float64() - 1))
			g[i] = make([]float64, 3)
			for j := range g[i] {
				g[i][j] = s * rng.NormFloat64()
			}
		}
		lam, _ := Minima(g)
		top := lam[1] / lam[0]
		for _, r := range []float64{1, math.Pow(top, rng.Float64()), top} {
			l, nu := Davenport(g, r)
			near(t, "lambda", l[0], lam[0])
			if math.Abs(nu[0]-r*lam[0]) > 1e-9*nu[0] {
				t.Fatalf("trial %d: nu_1 = %g, R lambda_1 = %g", trial, nu[0], r*lam[0])
			}
			for j := 1; j < 3; j++ {
				q := nu[j] / lam[j]
				if q < 1-1e-9 || q > DavenportConstant(3) {
					t.Fatalf("trial %d: nu_%d / lambda_%d = %g", trial, j+1, j+1, q)
				}
				worst = max(worst, q)
			}
		}
	}
	same(t, "largest ratio", trunc(worst, 2), "1.68")
}
