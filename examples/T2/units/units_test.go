package units

import (
	"math"
	"math/big"
	"testing"
)

// near reports whether x has the printed truncated value v with the given
// number of decimals.
func near(x, v float64, digits int) bool {
	s := math.Pow(10, float64(digits))
	return math.Trunc(x*s) == math.Round(v*s)
}

func TestRegulators(t *testing.T) {
	seven := []int64{-1, -2, 1, 1}
	cases := []struct {
		name  string
		f     []int64
		units [][]int64
		want  float64
	}{
		{"sqrt 2", []int64{-2, 0, 1}, [][]int64{{1, 1}}, 0.881},
		{"sqrt 3", []int64{-3, 0, 1}, [][]int64{{2, 1}}, 1.316},
		{"sqrt 10", []int64{-10, 0, 1}, [][]int64{{3, 1}}, 1.818},
		{"cube root 2", []int64{-2, 0, 0, 1}, [][]int64{{1, 1, 1}}, 1.347},
		{"cube root 7", []int64{-7, 0, 0, 1}, [][]int64{{4, 2, 1}}, 2.441},
		{"cube root 5", []int64{-5, 0, 0, 1}, [][]int64{{41, 24, 14}}, 4.811},
		{"disc -23", []int64{-1, -1, 0, 1}, [][]int64{{0, 1}}, 0.281},
		{"disc 49", seven, [][]int64{{0, 1}, {1, 1}}, 0.525},
		{"disc 49, second system", seven, [][]int64{{0, 1}, {0, 1, 1}}, 0.525},
		{"zeta 5", []int64{1, 1, 1, 1, 1}, [][]int64{{1, 1}}, 0.962},
		{"zeta 12", []int64{1, 0, -1, 0, 1}, [][]int64{{1, -1}}, 1.316},
		{"zeta 8", []int64{1, 0, 0, 0, 1}, [][]int64{{1, 1, 0, -1}}, 1.762},
	}
	for _, c := range cases {
		if got := Regulator(c.f, c.units...); !near(got, c.want, 3) {
			t.Errorf("%s: %v, want %v", c.name, got, c.want)
		}
	}
	if got := Regulator([]int64{1, 0, 1}); got != 1 {
		t.Errorf("rank 0: %v", got)
	}
	if got := Regulator(seven, []int64{0, 1}, []int64{0, 0, 1}); got > 1e-9 {
		t.Errorf("dependent units: %v", got)
	}
}

func TestLogs(t *testing.T) {
	seven := []int64{-1, -2, 1, 1}
	want := [][]float64{{0.220, -0.809, 0.588}, {0.809, -0.588, -0.220}}
	for i, u := range [][]int64{{0, 1}, {1, 1}} {
		for j, x := range Log(seven, u) {
			if !near(x, want[i][j], 3) {
				t.Errorf("unit %d, place %d: %v", i, j, x)
			}
		}
	}
	n := 0.0
	for _, x := range Log(seven, []int64{0, 1}) {
		n += x * x
	}
	s := math.Sqrt(0.526 / 2)
	b := 64 * math.Pow(math.Sinh(s), 2) * math.Pow(math.Cosh(s), 4)
	if !near(n, 1.050, 3) || !near(s, 0.512, 3) || !near(b, 30.4, 1) {
		t.Error(n, s, b)
	}
}

// The table of the fundamental units for m <= 30.
var table = []struct {
	m    int64
	e    Elem
	log  float64
	once bool // the unit is at most the square of Artin's bound
}{
	{2, Elem{1, 1, 1, 1}, 1.347, true},
	{3, Elem{4, 3, 2, 1}, 2.524, true},
	{4, Elem{2, 2, 1, 2}, 1.347, true},
	{5, Elem{41, 24, 14, 1}, 4.811, false},
	{6, Elem{109, 60, 33, 1}, 5.789, false},
	{7, Elem{4, 2, 1, 1}, 2.441, true},
	{9, Elem{12, 6, 3, 3}, 2.524, true},
	{10, Elem{23, 11, 5, 3}, 3.148, false},
	{11, Elem{89, 40, 18, 1}, 5.587, false},
	{12, Elem{110, 48, 21, 2}, 5.105, false},
	{13, Elem{94, 40, 17, 1}, 5.642, false},
	{14, Elem{29, 12, 5, 1}, 4.465, true},
	{15, Elem{5401, 2190, 888, 1}, 9.692, false},
	{17, Elem{972, 378, 147, 3}, 6.879, false},
	{18, Elem{165, 63, 24, 3}, 5.105, false},
	{19, Elem{14, 5, 2, 3}, 2.629, true},
	{20, Elem{22, 8, 3, 2}, 3.493, true},
	{21, Elem{1705, 618, 224, 1}, 8.539, false},
	{22, Elem{793, 283, 101, 1}, 7.774, false},
	{23, Elem{2166673601, 761875860, 267901370, 1}, 22.595, false},
	{25, Elem{205, 70, 24, 5}, 4.811, false},
	{26, Elem{27, 9, 3, 3}, 3.283, true},
	{28, Elem{10, 4, 1, 6}, 1.654, true},
	{29, Elem{102866541757601689, 33481749309704842, 10897883001448120, 1}, 40.270, false},
	{30, Elem{811, 261, 84, 1}, 7.796, false},
}

// noPower proves that the unit e > 1 is not an nth power for n >= 2. By Artin's
// bound only n <= log(e)/log(A) are possible. For each prime n it looks for a
// prime p = 1 mod n and a cube root t of m mod p such that the image of e in
// the integers mod p is not an nth power.
func noPower(e Elem, m int64) bool {
	last := int64(math.Log(e.Value(m)) / math.Log(Artin(Disc(m))))
	for n := int64(2); n <= last; n++ {
		if big.NewInt(n).ProbablyPrime(0) && !noNth(e, m, n) {
			return false
		}
	}
	return true
}

func noNth(e Elem, m, n int64) bool {
	for p := n + 1; p < 2000; p += n {
		if !big.NewInt(p).ProbablyPrime(0) || 3*m*e.D%p == 0 {
			continue
		}
		for t := int64(1); t < p; t++ {
			if (t*t%p*t-m)%p != 0 {
				continue
			}
			x := (e.X%p + e.Y%p*t + e.Z%p*(t*t%p)) % p
			q, r := big.NewInt(p), big.NewInt(e.D)
			r.ModInverse(r, q).Mul(r, big.NewInt(x))
			if r.Exp(r, big.NewInt((p-1)/n), q).Int64() != 1 {
				return true
			}
		}
	}
	return false
}

func TestTable(t *testing.T) {
	for _, c := range table {
		e := c.e
		if c.log < 15 { // the search is too slow for m = 23 and m = 29
			e = Fundamental(c.m)
		} else if !e.IsUnit(c.m) || !noPower(e, c.m) {
			t.Errorf("m = %d: %v is not fundamental", c.m, e)
		}
		v, a := e.Value(c.m), Artin(Disc(c.m))
		t.Logf("%d %v %.6f log %.6f A^2 %.4f", c.m, e, v, math.Log(v), a*a)
		if e != c.e {
			t.Errorf("m = %d: %v, want %v", c.m, e, c.e)
		}
		if !near(math.Log(v), c.log, 3) || (v <= a*a) != c.once {
			t.Errorf("m = %d: value %v, log %v, A^2 %v", c.m, v, math.Log(v), a*a)
		}
	}
}

func TestArtin(t *testing.T) {
	for _, c := range []struct{ m, d int64 }{{2, -108}, {7, -1323}, {5, -675}, {3, -243}} {
		if Disc(c.m) != c.d {
			t.Errorf("disc for %d: %d", c.m, Disc(c.m))
		}
	}
	a2, a7, a5 := Artin(-108), Artin(-1323), Artin(-675)
	if !near(a2, 2.758, 3) || !near(a2*a2, 7.61, 2) || !near(a7, 6.87, 2) ||
		!near(a7*a7, 47.24, 2) || !near(a5, 5.45, 2) || !near(a5*a5*a5, 162.75, 2) {
		t.Error(a2, a7, a5)
	}
	// the unit (t - 1)/(3 - t^2)^2 for the cube root of 5
	if !near(Elem{41, 24, 14, 1}.Value(5), 122.975, 3) || !(Elem{41, 24, 14, 1}).IsUnit(5) {
		t.Error("cube root of 5")
	}
}

func TestSUnitEquation(t *testing.T) {
	for _, c := range []struct {
		s    []int64
		want int
	}{{[]int64{2}, 3}, {[]int64{2, 3}, 21}} {
		n := 0
		for _, p := range Pairs(c.s, 1<<40) {
			if p[0] == p[1] {
				n += 3
			} else {
				n += 6
			}
		}
		if n != c.want {
			t.Errorf("S = %v: %d solutions", c.s, n)
		}
	}
}

// The solutions of x^2 - 2y^2 = 7 with |x| <= 3000 lie in two classes.
func TestNormEquation(t *testing.T) {
	type pt struct{ x, y int64 }
	class := map[pt]int{}
	for i, p := range []pt{{3, 1}, {3, -1}} {
		for _, s := range []int64{1, -1} {
			for q, k := p, 0; k < 6; k++ {
				class[pt{s * q.x, s * q.y}] = i + 1
				q = pt{3*q.x + 4*q.y, 2*q.x + 3*q.y}
			}
			for q, k := p, 0; k < 6; k++ {
				class[pt{s * q.x, s * q.y}] = i + 1
				q = pt{3*q.x - 4*q.y, -2*q.x + 3*q.y}
			}
		}
	}
	small := 0
	for x := int64(-3000); x <= 3000; x++ {
		for y := int64(-3000); y <= 3000; y++ {
			if x*x-2*y*y != 7 {
				continue
			}
			if class[pt{x, y}] == 0 {
				t.Errorf("(%d, %d) is in no class", x, y)
			}
			if x >= -14 && x <= 14 {
				small++
			}
		}
	}
	if small != 12 || class[pt{5, 3}] != 2 || class[pt{13, 9}] != 1 {
		t.Error(small, class[pt{5, 3}], class[pt{13, 9}])
	}
}
