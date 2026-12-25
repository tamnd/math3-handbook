package auxiliary

import (
	"math"
	"math/big"
	"slices"
	"testing"
)

var cbrt2 = math.Cbrt(2)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", name, got, want)
	}
}

// TestKernelSix checks the system of Section 5.3: det(AA^T), D, the lengths
// of the basis and that it is a basis (Gram determinant = det(AA^T)).
func TestKernelSix(t *testing.T) {
	a := [][]int64{{3, -7, 2, 9, -4, 1}, {5, 1, -8, 2, 6, -3}}
	g, d := CovolumeSquared(a)
	if g != 21951 || d != 1 {
		t.Fatalf("det(AA^T), D = %d, %d", g, d)
	}
	b := Kernel(a)
	var norms []int64
	for _, v := range b {
		if dot(a[0], v) != 0 || dot(a[1], v) != 0 {
			t.Fatalf("%v is no solution", v)
		}
		norms = append(norms, dot(v, v))
	}
	if !slices.Equal(norms, []int64{3, 15, 21, 25}) {
		t.Errorf("squared lengths %v", norms)
	}
	if Det(Gram(b)) != 21951 {
		t.Errorf("Gram determinant %d", Det(Gram(b)))
	}
	near(t, "product of lengths", math.Sqrt(3*15*21*25), 153.704, 1e-3)
	near(t, "bound", 32/(math.Pi*math.Pi)*math.Sqrt(21951), 480.371, 1e-3)
	var sup int64 = 1
	for _, v := range b {
		sup *= Height(v)
	}
	if sup != 18 {
		t.Errorf("product of sup norms %d", sup)
	}
}

// TestSmallKernels checks the planes of Section 7.2, its check and exercise 2.
func TestSmallKernels(t *testing.T) {
	for _, c := range []struct {
		a    [][]int64
		g, d int64
	}{
		{[][]int64{{1, 2, 3}}, 14, 1},
		{[][]int64{{2, 4, 6}}, 56, 2},
		{[][]int64{{6, 10, 15}}, 361, 1},
		{[][]int64{{6, 10}}, 136, 2},
		{[][]int64{{3, 5, 7}}, 83, 1},
	} {
		g, d := CovolumeSquared(c.a)
		b := Kernel(c.a)
		if g != c.g || d != c.d || Det(Gram(b))*d*d != g {
			t.Errorf("%v: %d %d %d", c.a, g, d, Det(Gram(b)))
		}
	}
}

// TestSystem checks the matrix of the figure for the cube root of 2, m = 2.
func TestSystem(t *testing.T) {
	want := [][]int64{
		{1, 0, 0, 2, 0, 0, -2, 0},
		{0, 1, 0, 0, -1, 0, 0, -2},
		{0, 0, 1, 0, 0, -1, 0, 0},
		{0, 1, 0, 0, 0, 0, 0, -6},
		{0, 0, 2, 0, 0, -1, 0, 0},
		{0, 0, 0, 3, 0, 0, -2, 0},
	}
	got := System([]int64{-2, 0, 0, 1}, 2, 3)
	for i := range want {
		if !slices.Equal(got[i], want[i]) {
			t.Errorf("row %d: %v", i, got[i])
		}
	}
	if len(Kernel(got)) != 2 {
		t.Errorf("dimension of the solutions")
	}
}

// TestTable checks the table of Section 7.4 and the zeros of the polynomials.
func TestTable(t *testing.T) {
	f := []int64{-2, 0, 0, 1}
	heights := []int64{1, 3, 4, 24, 70, 672}
	for m := 1; m <= 6; m++ {
		k := 3 * m / 2
		p0, p1 := Thue(f, m, k)
		if h := Height(p0, p1); h != heights[m-1] {
			t.Errorf("m = %d: height %d", m, h)
		}
		w := Wronskian(FromInts(p0...), FromInts(p1...))
		if len(w) == 0 || w.Multiplicity(FromInts(f...)) < m-1 {
			t.Errorf("m = %d: W = %v", m, w)
		}
	}
	p0, p1 := Thue(f, 3, 4)
	if p0[4] < 0 {
		p0, p1 = addMul(make([]int64, 5), -1, p0), addMul(make([]int64, 5), -1, p1)
	}
	if !slices.Equal(p0, []int64{0, 4, 0, 0, 1}) || !slices.Equal(p1, []int64{2, 0, 0, 2, 0}) {
		t.Errorf("m = 3: %v %v", p0, p1)
	}
}

// eval returns the value of an integer polynomial at a fraction.
func eval(p []int64, x *big.Rat) *big.Rat {
	r := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		r.Mul(r, x).Add(r, big.NewRat(p[i], 1))
	}
	return r
}

// TestFractions checks the exponents and the values at the fractions.
func TestFractions(t *testing.T) {
	near(t, "5/4", Exponent(cbrt2, 5, 4), 3.328, 1e-3)
	near(t, "63/50", Exponent(cbrt2, 63, 50), 2.415, 1e-3)
	near(t, "635/504", Exponent(cbrt2, 635, 504), 2.362, 1e-3)
	near(t, "29/23", Exponent(cbrt2, 29, 23), 2.220, 1e-3)
	x := big.NewRat(5, 4)
	// Newton's step and the polynomial of m = 3
	y := new(big.Rat).Quo(eval([]int64{2, 0, 0, 2}, x), eval([]int64{0, 0, 3}, x))
	if y.Cmp(big.NewRat(63, 50)) != 0 {
		t.Errorf("Newton gives %v", y)
	}
	y = new(big.Rat).Quo(eval([]int64{0, 4, 0, 0, 1}, x), eval([]int64{2, 0, 0, 2}, x))
	if y.Cmp(big.NewRat(635, 504)) != 0 {
		t.Errorf("m = 3 gives %v", y)
	}
	// d/dx P = 6x(x - y) at (5/4, 63/50)
	d := new(big.Rat).Mul(big.NewRat(30, 4), new(big.Rat).Sub(x, big.NewRat(63, 50)))
	if d.Cmp(big.NewRat(-3, 40)) != 0 {
		t.Errorf("derivative %v", d)
	}
	// the determinants of Section 7.5 and of its check
	w := Wronskian(FromInts(2, 0, 0, 2), FromInts(0, 0, 3))
	if len(w.Sub(FromInts(0, 12, 0, 0, -6))) != 0 {
		t.Errorf("W = %v", w)
	}
	w = Wronskian(FromInts(0, 4, 0, 0, 1), FromInts(2, 0, 0, 2))
	if len(w.Sub(FromInts(-8, 0, 0, 8, 0, 0, -2))) != 0 {
		t.Errorf("W = %v", w)
	}
	near(t, "c(alpha)", LiouvilleConstant(3, 2, cbrt2), 0.010878, 1e-6)
}

// TestExponents checks the five exponents of Section 7.1 and of the exercises.
func TestExponents(t *testing.T) {
	for _, c := range []struct {
		n    int
		want [5]float64
		s    int
	}{
		{3, [5]float64{3, 2.5, 2.5, 2.449, 2}, 1},
		{4, [5]float64{4, 3, 3, 2.828, 2}, 1},
		{7, [5]float64{7, 4.5, 4.333, 3.742, 2}, 2},
		{9, [5]float64{9, 5.5, 5, 4.243, 2}, 2},
	} {
		ex, s := Exponents(c.n)
		for i := range ex {
			near(t, "exponent", ex[i], c.want[i], 1e-3)
		}
		if s != c.s {
			t.Errorf("n = %d: s = %d", c.n, s)
		}
	}
	for n := 3; n <= 12; n++ {
		ex, _ := Exponents(n)
		if (n <= 6) != (math.Abs(ex[2]-ex[1]) < 1e-9) {
			t.Errorf("n = %d: Siegel %v, Thue %v", n, ex[2], ex[1])
		}
	}
}

// TestConstants checks the constants of the proof for the cube root of 2 and
// eps = 1/10, the exponent of the chain for all m from m_0 to 1000, and the
// count of the solutions.
func TestConstants(t *testing.T) {
	c := ThueConstants(3, 2, cbrt2, 0.1)
	near(t, "log c", c.LogC, 499.066, 1e-3)
	near(t, "log C", c.LogBigC, 506.156, 1e-3)
	near(t, "log Q0", c.LogQ0, 116094.64, 1e-2)
	near(t, "digits of Q0", c.LogQ0/math.Log(10), 50419.26, 1e-2)
	if c.M0 != 53 {
		t.Errorf("m0 = %d", c.M0)
	}
	near(t, "E at m0", c.WorstExponent(3, 53), -1.9686, 1e-3)
	for m := c.M0; m <= 1000; m++ {
		if e := c.WorstExponent(3, m); e >= c.Tau-0.05*float64(m) {
			t.Errorf("m = %d: E = %v", m, e)
		}
	}
	small, middle, large := c.CountParts(cbrt2)
	if small != 2 || middle != 28 || large != 10 {
		t.Errorf("count %d + %d + %d", small, middle, large)
	}
	if ThueConstants(4, 1, 1, 0.5).M0 != 15 {
		t.Errorf("m0 for n = 4")
	}
}

// TestSearch checks that 1/1, 2/1 and 5/4 are the only solutions with the
// exponent 2.6 (and 2.5) and q < 2000.
func TestSearch(t *testing.T) {
	for _, tau := range []float64{2.5, 2.6} {
		var found [][2]int64
		for q := int64(1); q < 2000; q++ {
			for p := int64(cbrt2*float64(q)) - 1; p <= int64(cbrt2*float64(q))+2; p++ {
				if gcd(p, q) == 1 && math.Abs(cbrt2-float64(p)/float64(q)) < math.Pow(float64(q), -tau) {
					found = append(found, [2]int64{p, q})
				}
			}
		}
		if !slices.Equal(found, [][2]int64{{1, 1}, {2, 1}, {5, 4}}) {
			t.Errorf("tau = %v: %v", tau, found)
		}
	}
}

// TestVolumes checks the counts of Section 7.8.
func TestVolumes(t *testing.T) {
	for m, want := range map[int]float64{1: 3, 2: 2.4495, 3: 2.3575, 4: 2.2959, 20: 2.1186} {
		near(t, "exponent", ManyVariables(3, m), want, 1e-4)
	}
	for m, want := range map[int]float64{2: 0.19, 3: 0.22275, 20: 0.5586} {
		fm := float64(m)
		near(t, "slice", SliceVolume(m, fm/2+fm/20)-SliceVolume(m, fm/2-fm/20), want, 1e-4)
	}
	// the triangle of Section 7.3
	n := 0
	for i := 0; i <= 10; i++ {
		for j := 0; j <= 6; j++ {
			if 6*i+10*j < 48 {
				n++
			}
		}
	}
	if n != 25 {
		t.Errorf("triangle %d", n)
	}
}
