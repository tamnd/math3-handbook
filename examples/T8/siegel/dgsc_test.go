package siegel

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

var example = [][]int64{{3, -7, 2, 9, -4, 1}, {5, 1, -8, 2, 6, -3}}

// box calls f for all vectors with n coordinates from lo to hi.
func box(n int, lo, hi int64, f func(x []int64)) {
	x := slices.Repeat([]int64{lo}, n)
	for {
		f(x)
		i := 0
		for i < n && x[i] == hi {
			x[i] = lo
			i++
		}
		if i == n {
			return
		}
		x[i]++
	}
}

func solves(a [][]int64, x []int64) bool {
	return !slices.ContainsFunc(a, func(row []int64) bool { return dot(row, x) != 0 })
}

// TestExample checks the worked example: the solution, that there are only two
// of size 1, and the counts of the pigeonhole argument.
func TestExample(t *testing.T) {
	x := Smallest(example)
	if x[0] > 0 {
		x = addMul(make([]int64, 6), -1, x)
	}
	if !slices.Equal(x, []int64{-1, -1, 0, 0, 1, 0}) {
		t.Errorf("solution %v", x)
	}
	count := 0
	box(6, -1, 1, func(x []int64) {
		if size(x) > 0 && solves(example, x) {
			count++
		}
	})
	points := 0
	images := map[[2]int64]bool{}
	box(6, 0, 7, func(x []int64) {
		points++
		images[[2]int64{dot(example[0], x), dot(example[1], x)}] = true
	})
	if count != 2 || points != 262144 || len(images) > 32208 {
		t.Errorf("%d solutions, %d points, %d images", count, points, len(images))
	}
	if 26*7+1 != 183 || 25*7+1 != 176 || 183*176 != 32208 {
		t.Error("the counts of the values are wrong")
	}
}

// TestSmallest compares the search with all vectors of a box, and with the
// bound of Siegel's lemma.
func TestSmallest(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 8))
	for range 300 {
		m := 1 + r.IntN(2)
		n := m + 1 + r.IntN(3)
		a := make([][]int64, m)
		top := int64(1)
		for i := range a {
			for range n {
				a[i] = append(a[i], r.Int64N(13)-6)
			}
			top = max(top, size(a[i]))
		}
		x := Smallest(a)
		s := size(x)
		if s == 0 || !solves(a, x) {
			t.Fatalf("%v: %v is not a solution", a, x)
		}
		if b := math.Pow(float64(n)*float64(top), float64(m)/float64(n-m)); float64(s) > b+1e-9 {
			t.Errorf("%v: size %d is more than %g", a, s, b)
		}
		if s > 9 || s > 5 && n > 4 {
			continue
		}
		box(n, 1-s, s-1, func(y []int64) {
			if size(y) > 0 && solves(a, y) {
				t.Errorf("%v: %v is smaller than %v", a, y, x)
			}
		})
	}
	// The equations Ax - (A-1)y = 0 of the exercise.
	for a := int64(2); a < 40; a++ {
		if s := size(Smallest([][]int64{{a, 1 - a}})); s != a {
			t.Errorf("A = %d: size %d", a, s)
		}
	}
}

// TestKernel checks that the basis has the right length and gives each small
// solution with integer coefficients c_i, not only with rational ones.
func TestKernel(t *testing.T) {
	basis := kernel(example)
	shorten(basis)
	if len(basis) != 4 {
		t.Fatalf("%d vectors", len(basis))
	}
	var limit int64
	for _, w := range widths(basis) {
		limit = max(limit, floor(new(big.Rat).Mul(w, big.NewRat(3, 1))))
	}
	found := map[[6]int64]bool{}
	box(4, -limit, limit, func(c []int64) {
		x := make([]int64, 6)
		for i, b := range basis {
			x = addMul(x, c[i], b)
		}
		if size(x) <= 3 {
			found[[6]int64(x)] = true
		}
	})
	count := 0
	box(6, -3, 3, func(x []int64) {
		if solves(example, x) {
			count++
			if !found[[6]int64(x)] {
				t.Errorf("%v is not in the lattice of the basis", x)
			}
		}
	})
	if count != len(found) {
		t.Errorf("%d solutions, %d combinations", count, len(found))
	}
}

// TestTable checks the numbers (9N)^(M/(N-M)) of the figure.
func TestTable(t *testing.T) {
	for _, c := range []struct {
		n, m int
		want string
	}{{2, 1, "18.0000"}, {6, 2, "7.3485"}, {4, 3, "46656.0000"}, {20, 10, "180.0000"}, {100, 1, "1.0711"}} {
		v := math.Pow(9*float64(c.n), float64(c.m)/float64(c.n-c.m))
		if s := fmt.Sprintf("%.4f", v); s != c.want {
			t.Errorf("N = %d, M = %d: %s", c.n, c.m, s)
		}
	}
}

func TestFourPoints(t *testing.T) {
	want := []string{"0.21512", "0.00140461", "0.0000143146", "0.000000181042"}
	for i, w := range want {
		v := FourPoints(Frac(1, 1<<i))
		if v.Sign() != 1 || v.Digits(len(w)-2) != w {
			t.Errorf("z = 2^-%d: %s", i, v.Digits(20))
		}
	}
	if s := FourPoints(Frac(1, 4)).Quo(FourPoints(Frac(1, 8))).Digits(2); s != "79.06" {
		t.Errorf("last quotient %s", s)
	}
	// Two equal points give the determinant zero, and no sign.
	if s := FourPoints(Frac(0, 1)).Sign(); s != 0 {
		t.Errorf("sign %d for equal points", s)
	}
}

// TestDigits checks the decimals that the chapter prints.
func TestDigits(t *testing.T) {
	log2, log3, root := Log(2, 1), Log(3, 1), Sqrt(2)
	half := Frac(1, 2)
	tenth := Frac(0, 1).Sub(Pi().Mul(half))
	for _, c := range []struct {
		name string
		v    Interval
		want string
	}{
		{"2^sqrt2", Exp(root.Mul(log2)), "2.66514414"},
		{"sqrt2^sqrt2", Exp(root.Mul(log2).Mul(half)), "1.63252691"},
		{"e^pi", Exp(Pi()), "23.14069263"},
		{"i^i", Exp(tenth), "0.20787957"},
		{"e^(pi sqrt 163)", Exp(Pi().Mul(Sqrt(163))), "262537412640768743.99999999999925007259"},
		{"log2/log3", log2.Quo(log3), "0.63092975"},
		{"log3/log2", log3.Quo(log2), "1.58496250"},
		{"log_10 2", log2.Quo(log2.Add(log2).Add(log2).Add(Log(5, 4))), "0.30102999"},
		{"sqrt2/6", root.Quo(Frac(6, 1)), "0.23570"},
		{"e", Exp(root.Quo(root)), "2.71828"},
		{"small angle", Arctan(1, 3).Mul(Frac(2, 1)).Quo(Pi()), "0.204832764"},
		{"other angle", half.Sub(Arctan(1, 3).Mul(Frac(2, 1)).Quo(Pi())), "0.295167235"},
		{"zero of the derivative", Frac(2, 1).Quo(log2), "2.885"},
	} {
		n := len(c.want) - slices.Index([]byte(c.want), '.') - 1
		if s := c.v.Digits(n); s != c.want {
			t.Errorf("%s: %s, want %s", c.name, s, c.want)
		}
	}
	p := Frac(1, 1)
	for range 10 {
		p = p.Mul(root.Add(Frac(1, 1)))
	}
	if s := p.Digits(5); s != "6725.99985" {
		t.Errorf("(1 + sqrt 2)^10 = %s", s)
	}
	// x^x = 2 has the solution 1.55961...: compare x log x with log 2.
	for i, want := range []int{-1, 1} {
		x := int64(155961 + i)
		if s := Frac(x, 100000).Mul(Log(x, 100000)).Sub(log2).Sign(); s != want {
			t.Errorf("x = %d/100000: sign %d", x, s)
		}
	}
	// The negative zero of 2^x - x^2 is -0.76666...
	for i, want := range []int{1, -1} {
		x := Frac(int64(-76666-i), 100000)
		if s := Exp(x.Mul(log2)).Sub(x.Mul(x)).Sign(); s != want {
			t.Errorf("sign %d of 2^x - x^2", s)
		}
	}
}

// bounds returns the lower and the upper bound for log|D|/L in the example with
// a = 2, b = sqrt 2 and an algebraic integer of degree 4 and house at most 3.
func bounds(n float64) (lower, upper float64) {
	s, t0, t1, l := n*n, n*n*n, n, n*n*n*n
	r := s * (1 + math.Sqrt2)
	lower = -3 * (math.Log(l) + t0*math.Log(3*s) + 2*t1*s*math.Log(3))
	upper = -(l-1)/2 + math.Log(l) + t0*(1+math.Log(r)) + math.E*t1*r*math.Ln2
	return lower, upper
}

func TestBounds(t *testing.T) {
	for _, c := range []struct {
		n            float64
		lower, upper string
	}{
		{10, "-2.3731e+04", "6.0450e+03"},
		{50, "-4.1700e+06", "-1.3432e+06"},
		{100, "-3.7519e+07", "-3.4359e+07"},
		{108, "-4.7844e+07", "-4.8128e+07"},
		{200, "-3.3342e+08", "-6.6379e+08"},
	} {
		lower, upper := bounds(c.n)
		if l, u := fmt.Sprintf("%.4e", lower), fmt.Sprintf("%.4e", upper); l != c.lower || u != c.upper {
			t.Errorf("n = %g: %s and %s", c.n, l, u)
		}
	}
	for n := 1; n < 20000; n++ {
		if lower, upper := bounds(float64(n)); (upper < lower) != (n >= 108) {
			t.Fatalf("n = %d: %g and %g", n, lower, upper)
		}
	}
}
