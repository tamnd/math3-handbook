package gauss

import (
	"math"
	"math/big"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %g", name, got, want, tol)
	}
}

func piDigits(n int) []int64 { return Digits(PiFraction(n), Pow10(n)) }

func TestPi(t *testing.T) {
	want := []int64{7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, 1, 2, 2, 2, 2, 1}
	a := piDigits(1100)
	if !slices.Equal(a[:20], want) {
		t.Errorf("digits of pi: %v", a[:20])
	}
	a = a[:1000]
	shares := []float64{0.413, 0.178, 0.082, 0.065, 0.040, 0.029, 0.027, 0.017, 0.009, 0.012}
	for i, s := range shares {
		near(t, "share", Share(a, func(k int64) bool { return k == int64(i+1) }), s, 1e-9)
	}
	near(t, "share >= 10", Share(a, func(k int64) bool { return k >= 10 }), 0.140, 1e-9)
	near(t, "share even", Share(a, func(k int64) bool { return k%2 == 0 }), 0.362, 1e-9)
	s := Measure(a)
	near(t, "geometric mean", s.Geometric, 2.663, 5e-4)
	near(t, "harmonic mean", s.Harmonic, 1.7460, 5e-5)
	near(t, "arithmetic mean", s.Arithmetic, 28.106, 5e-4)
	near(t, "log q / n", s.LogQ, 1.1778, 5e-5)
	if s.Max != 20776 || s.Place != 431 {
		t.Errorf("largest digit %d at %d", s.Max, s.Place)
	}
	// the records
	var rec []int64
	top := int64(0)
	for i, k := range a {
		if k > top {
			top = k
			rec = append(rec, int64(i+1), k)
		}
	}
	if !slices.Equal(rec, []int64{1, 7, 2, 15, 4, 292, 307, 436, 431, 20776}) {
		t.Errorf("records %v", rec)
	}
}

func TestOrbitOfPi(t *testing.T) {
	x := math.Pi - 3
	for i, w := range []float64{0.141593, 0.062513, 0.996594, 0.003417, 0.634591} {
		near(t, "orbit", x, w, 5e-7)
		if k := math.Floor(1 / x); k != []float64{7, 15, 1, 292, 1}[i] {
			t.Errorf("digit %d is %g", i+1, k)
		}
		x = 1/x - math.Floor(1/x)
	}
}

func TestDecimals(t *testing.T) {
	for _, c := range [][2]int{{5, 1}, {10, 6}, {20, 18}, {50, 42}, {100, 96}, {1000, 968}} {
		if got := len(piDigits(c[0])); got != c[1] {
			t.Errorf("%d decimals fix %d digits, want %d", c[0], got, c[1])
		}
	}
	// [1/3, 2/3]: the points have the first digits 1 and 2
	if got := Digits(big.NewInt(1), big.NewInt(3)); len(got) != 0 {
		t.Errorf("digits of [1/3, 2/3]: %v", got)
	}
	// [0.14, 0.15]: the digits 7 and 6; [0.25, 0.26]: 3; [0.33, 0.34]: 3 and 2
	if got := Digits(big.NewInt(25), big.NewInt(100)); !slices.Equal(got, []int64{3, 1}) {
		t.Errorf("digits of [0.25, 0.26]: %v", got)
	}
}

func TestLaw(t *testing.T) {
	for i, w := range []float64{0.4150, 0.1699, 0.0931, 0.0589, 0.0406} {
		near(t, "frequency", Freq(i+1), w, 5e-5)
	}
	rest, even, harm := 1.0, 0.0, 0.0
	for k := 1; k < 10; k++ {
		rest -= Freq(k)
	}
	for k := 2000000; k > 0; k-- {
		if k%2 == 0 {
			even += Freq(k)
		}
		harm += Freq(k) / float64(k)
	}
	near(t, "digits >= 10", rest, 0.1375, 5e-5)
	near(t, "pair (1,1)", math.Log2(10.0/9), 0.1520, 5e-5)
	near(t, "square", Freq(1)*Freq(1), 0.1723, 5e-5)
	near(t, "even digits", even, 0.3485, 5e-5)
	near(t, "harmonic mean", 1/harm, 1.7454, 5e-5)
	near(t, "Khinchin", Khinchin(1000000), 2.685452, 1e-6)
	levy := math.Pi * math.Pi / 12 / math.Ln2
	near(t, "Levy", levy, 1.18657, 5e-6)
	near(t, "entropy", 2*levy, 2.3731, 5e-5)
	near(t, "Lochs", math.Ln10/2/levy, 0.9703, 5e-5)
	near(t, "density", 1/math.Ln2, 1.4427, 5e-5)
	near(t, "half density", 0.5/math.Ln2, 0.7213, 5e-5)
	near(t, "unit", 431/math.Ln2, 622, 0.5)
	near(t, "ratio", 20776*math.Ln2/431, 33, 0.5)
	near(t, "tail", 1-math.Exp(-431/math.Ln2/20776), 0.03, 0.005)
}

func gaussMeasure(a, b float64) float64 { return math.Log2((1 + b) / (1 + a)) }

func TestMeasure(t *testing.T) {
	near(t, "E", gaussMeasure(0.4, 0.7), 0.2801, 5e-5)
	sum := 0.0
	for k := 1.0; k < 1e6; k++ {
		v := gaussMeasure(1/(k+0.7), 1/(k+0.4))
		if k <= 3 {
			near(t, "preimage", v, []float64{0.1102, 0.0479, 0.0268}[int(k)-1], 5e-5)
		}
		sum += v
	}
	near(t, "sum", sum, gaussMeasure(0.4, 0.7), 1e-6)
	s := 0.0
	for k := 1.0; k < 1e6; k++ {
		s += 1 / ((k + 1) * (2*k + 1))
	}
	near(t, "length of the preimage", s, 0.386, 5e-4)
	near(t, "interval (1,2)", gaussMeasure(2.0/3, 3.0/4), 0.0704, 5e-5)
}

func TestE(t *testing.T) {
	a := EDigits(1000)
	if !slices.Equal(a[:12], []int64{1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, 1}) {
		t.Errorf("digits of e: %v", a[:12])
	}
	for i, n := range []int{10, 100, 1000} {
		near(t, "geometric mean of e", Measure(a[:n]).Geometric, []float64{1.473, 2.943, 6.270}[i], 5e-4)
		near(t, "log q / n of e", Measure(a[:n]).LogQ, []float64{0.691, 1.329, 2.070}[i], 5e-4)
	}
	// the first digits from the decimals of e
	e, _ := new(big.Int).SetString("71828182845904523536", 10)
	if got := Digits(e, Pow10(20)); !slices.Equal(got, a[:len(got)]) || len(got) < 15 {
		t.Errorf("digits from decimals: %v", got)
	}
}

func TestCubeRoot(t *testing.T) {
	a := Digits(CubeRootFraction(10000), Pow10(10000))
	if len(a) != 9782 || !slices.Equal(a[:10], []int64{3, 1, 5, 1, 1, 4, 1, 1, 8, 1}) {
		t.Errorf("%d digits, first %v", len(a), a[:10])
	}
	for i, w := range []float64{0.4173, 0.1676, 0.0951, 0.0636, 0.0420} {
		near(t, "share", Share(a, func(k int64) bool { return k == int64(i+1) }), w, 5e-5)
	}
	s := Measure(a)
	near(t, "geometric mean", s.Geometric, 2.6534, 5e-5)
	near(t, "harmonic mean", s.Harmonic, 1.7377, 5e-5)
	near(t, "arithmetic mean", s.Arithmetic, 13.16, 5e-3)
	near(t, "log q / n", s.LogQ, 1.1767, 5e-5)
	if s.Max != 12737 || s.Place != 1990 {
		t.Errorf("largest digit %d at %d", s.Max, s.Place)
	}
}

func TestGaussErrors(t *testing.T) {
	e := GaussErrors(200, 8)
	for n, w := range []float64{0.0861, 0.0305, 0.0087, 0.0027, 0.0008, 0.0002} {
		near(t, "error", e[n], w, 5e-5)
	}
	theta := 2*1.2020569031595942 - math.Pi*math.Pi/6
	near(t, "theta", theta, 0.7592, 5e-5)
	for n := range e {
		if e[n] > math.Pow(theta, float64(n))*math.Ln2 {
			t.Errorf("error %d above the bound", n)
		}
	}
	near(t, "error 6", e[6], 7.5e-5, 5e-7)
	near(t, "error 7", e[7], 2.3e-5, 5e-7)
	near(t, "error 8", e[8], 6.9e-6, 5e-8)
	for n := 3; n < 8; n++ {
		near(t, "ratio", e[n+1]/e[n], 0.3037, 5e-3)
	}
	t.Log(e)
	// finer grid
	for n, v := range GaussErrors(400, 8) {
		near(t, "grid", v, e[n], 1e-7+5e-5*v)
	}
	near(t, "steps", math.Ceil(math.Log(1000*math.Ln2)/-math.Log(theta)), 24, 0)
}

// TestSolutions checks the numbers of the solutions that no other test has.
func TestSolutions(t *testing.T) {
	near(t, "interval (1,1,1)", gaussMeasure(3.0/5, 2.0/3), 0.0589, 5e-5)
	near(t, "1 after 1", gaussMeasure(0.5, 2.0/3)/Freq(1), 0.3662, 5e-5)
	near(t, "digits 1 and 2", Freq(1)+Freq(2), 0.585, 5e-4)
	near(t, "decimals for 1000 digits", 1000*math.Pi*math.Pi/6/math.Ln2/math.Ln10, 1031, 0.5)
	near(t, "lower bound", 1.0/86940, 1.15e-5, 5e-8)
	golden := (1 + math.Sqrt(5)) / 2
	near(t, "fixed point", golden-1, 0.6180, 5e-5)
	near(t, "log of the golden ratio", math.Log(golden), 0.4812, 5e-5)
	near(t, "zeta(2) - 1", math.Pi*math.Pi/6-1, 0.6449, 5e-5)
	theta := 2*1.2020569031595942 - math.Pi*math.Pi/6
	near(t, "steps", math.Log(1000*math.Ln2)/-math.Log(theta), 23.7, 0.05)
	near(t, "1/H", 1/1.7454, 0.5729, 5e-5)
	q0, q1 := 0, 1
	for i, w := range []int{5, 26, 135} {
		if q0, q1 = q1, 5*q1+q0; q1 != w {
			t.Errorf("denominator %d is %d", i+1, q1)
		}
	}
	if q1*(q1+q0) != 21735 {
		t.Errorf("length 1/%d", q1*(q1+q0))
	}
}
