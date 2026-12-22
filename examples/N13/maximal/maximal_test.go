package maximal

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func random(r *rand.Rand, n int) []float64 {
	a := make([]float64, n)
	for j := range a {
		if r.Intn(3) == 0 {
			a[j] = r.ExpFloat64() * 4
		}
	}
	return a
}

// The dyadic maximal function by its definition.
func dyadicSlow(a []float64) []float64 {
	b := make([]float64, len(a))
	for size := 1; size <= len(a); size *= 2 {
		for q := 0; q < len(a); q += size {
			sum := 0.0
			for _, v := range a[q : q+size] {
				sum += v
			}
			for j := q; j < q+size; j++ {
				b[j] = math.Max(b[j], sum/float64(size))
			}
		}
	}
	return b
}

func TestDyadic(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 50; i++ {
		a := random(r, 256)
		got, want := Dyadic(a), dyadicSlow(a)
		for j := range a {
			near(t, "M_d", got[j], want[j], 1e-12)
		}
	}
	// The table of Section 1.9.
	want := []float64{1.25, 1.25, 2.5, 4, 1, 1, 3, 1.5}
	for j, v := range Dyadic([]float64{0, 0, 1, 4, 0, 0, 3, 0}) {
		near(t, "table", v, want[j], 0)
	}
}

func TestDyadicWeakBound(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for i := 0; i < 200; i++ {
		a := random(r, 256)
		m := Dyadic(a)
		for _, alpha := range []float64{0.5, 1, 2, 4} {
			length, sum := 0.0, 0.0
			for j := range a {
				if m[j] > alpha {
					length++
					sum += a[j]
				}
			}
			if alpha*length > sum*(1+1e-12) {
				t.Errorf("weak bound fails at height %v", alpha)
			}
		}
	}
}

func TestRisingSun(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for i := 0; i < 50; i++ {
		a := random(r, 256)
		for _, alpha := range []float64{0.3, 1, 2, 5} {
			set, length, integral := RisingSun(a, alpha)
			near(t, "equality", alpha*length/(1+integral), integral/(1+integral), 1e-12)
			// Points inside and outside the set, against the definition.
			s := partialSums(a)
			for k := 0; k < 20; k++ {
				x := r.Float64()*300 - 40
				plus := 0.0
				if x > 0 && x < 256 {
					plus = a[int(x)]
				}
				for j := range s {
					if h := float64(j) - x; h > 0 {
						plus = math.Max(plus, (s[j]-primitive(a, s, x))/h)
					}
				}
				in := false
				for _, c := range set {
					in = in || (c.A < x && x < c.B)
				}
				if in != (plus > alpha) && math.Abs(plus-alpha) > 1e-9 {
					t.Errorf("x = %v: in set %v, M_+f = %v", x, in, plus)
				}
			}
		}
	}
	// The table of Section 1.9 at the height 2.
	set, length, integral := RisingSun([]float64{0, 0, 1, 4, 0, 0, 3, 0}, 2)
	if len(set) != 2 || set[0] != (Interval{5.5, 7}) || set[1] != (Interval{1.5, 4}) {
		t.Errorf("set = %v", set)
	}
	near(t, "length", length, 4, 0)
	near(t, "integral", integral, 8, 0)
}

// The two lengths of Section 1.1 at the height 1/4, and the function values.
func TestOpening(t *testing.T) {
	one := []float64{1}
	near(t, "uncentred", UncenteredLength(one, 0.25), 7, 1e-12)
	for _, x := range []float64{1.5, 2, 7} {
		near(t, "centred value", Centered(one, x), 1/(2*x), 1e-15)
		near(t, "uncentred value", Uncentered(one, x), 1/x, 1e-15)
	}
	const m = 1000
	count := 0
	for i := 0; i < 20*m; i++ {
		if Centered(one, -10+(float64(i)+0.5)/m) > 0.25 {
			count++
		}
	}
	near(t, "centred", float64(count)/m, 3, 1e-12)
}

// The values 3/5 and 4/5 of exr:hmx-two-blocks.
func TestTwoBlocks(t *testing.T) {
	a := []float64{1, 0, 1}
	near(t, "centred", Centered(a, 1.75), 0.6, 1e-15)
	near(t, "uncentred", Uncentered(a, 1.75), 0.8, 1e-15)
}

// The numbers of exr:hmx-compute.
func TestWeakConstants(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	var heights []float64
	for h := 8.0; h > 1e-3; h /= 1.1 {
		heights = append(heights, h)
	}
	cen, unc := 0.0, 0.0
	for i := 0; i < 200; i++ {
		a := make([]float64, 16)
		for j := range a {
			a[j] = r.Float64()
		}
		cen = math.Max(cen, WeakCentered(a, 60, 10))
		u := WeakUncentered(a, heights)
		if u > 2 {
			t.Errorf("uncentred constant %v above 2", u)
		}
		unc = math.Max(unc, u)
	}
	near(t, "uniform, centred", cen, 1, 0.005)
	near(t, "uniform, uncentred", unc, 2, 0.005)
	sparse := 0.0
	for i := 0; i < 200; i++ {
		a := make([]float64, 64)
		for j := range a {
			if r.Intn(8) == 0 {
				a[j] = r.Float64()
			}
		}
		a[r.Intn(64)] = 1
		sparse = math.Max(sparse, WeakCentered(a, 60, 10))
	}
	near(t, "sparse, centred", sparse, 1.19, 0.005)
	// Masses at 0, 1, ..., n-1 have the constant 3/2 - 1/(2n) at least.
	for n, want := range map[int]float64{2: 1.24, 5: 1.39, 10: 1.44, 20: 1.46, 40: 1.47} {
		near(t, "comb, centred", WeakCentered(Comb(n, 100), 100, 4), want, 0.005)
	}
}

func TestCircle(t *testing.T) {
	for n := 1; n < 200; n++ {
		u, c := CircleWeak(n)
		if u < float64(n)/2 || c > 3 {
			t.Errorf("n = %d: %v, %v", n, u, c)
		}
		// The masses in a disc of radius slightly above 1 around a point.
		inside := 1
		for j := 0; j < n; j++ {
			if 2*math.Sin(math.Pi*float64(j)/float64(n)) < 1+1e-9 {
				inside++
			}
		}
		if n > 1 && inside != 2+2*(n/6) {
			t.Errorf("n = %d: %d masses", n, inside)
		}
	}
	u, c := CircleWeak(12)
	near(t, "uncentred", u, 6.5, 0)
	near(t, "centred", c, 13.0/6, 1e-15)
}
