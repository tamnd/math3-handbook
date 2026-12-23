package decomposition

import (
	"math"
	"math/big"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestCatGridFive(t *testing.T) {
	m, w := CatGrid(5)
	part, size := Components(m, w)
	sum := 0
	for _, s := range size {
		sum += s
	}
	sorted := slices.Sorted(slices.Values(size))
	if sum != 25 || !slices.Equal(sorted, []int{1, 2, 2, 10, 10}) || Order(5) != 10 {
		t.Errorf("sizes %v, order %d", size, Order(5))
	}
	for x, p := range part {
		if part[m[x]] != p {
			t.Errorf("the part of %d is not invariant", x)
		}
	}
	// The cycle of (1, 2), and the fixed point.
	if m[5*1+2] != 5*4+3 || m[5*4+3] != 5*1+2 || m[0] != 0 {
		t.Error("the cycle of (1, 2) is wrong")
	}
}

// TestAverages compares averages in time with averages over a part, as
// fractions. The function is f(x) = x^2 on the numbers of the points.
func TestAverages(t *testing.T) {
	m, w := CatGrid(5)
	part, size := Components(m, w)
	for x := range m {
		over := new(big.Rat)
		for y, p := range part {
			if p == part[x] {
				over.Add(over, big.NewRat(int64(y*y), int64(size[p])))
			}
		}
		n := Order(5)
		in := new(big.Rat)
		for y, i := x, 0; i < n; y, i = m[y], i+1 {
			in.Add(in, big.NewRat(int64(y*y), int64(n)))
		}
		if over.Cmp(in) != 0 {
			t.Errorf("point %d: %v over the part, %v in time", x, over, in)
		}
	}
}

// TestNotOnto has a map that is not a permutation. The points of weight 0
// belong to no part.
func TestNotOnto(t *testing.T) {
	part, size := Components([]int{1, 0, 3, 4, 2, 0}, []float64{0.2, 0.2, 0.2, 0.2, 0.2, 0})
	if !slices.Equal(part, []int{0, 0, 1, 1, 1, -1}) || !slices.Equal(size, []int{2, 3}) {
		t.Errorf("part %v, size %v", part, size)
	}
}

// TestFullLength counts the points on cycles of full length for N <= 60.
func TestFullLength(t *testing.T) {
	least, at, primes := 2.0, 0, []int{}
	for n := 1; n <= 60; n++ {
		m, w := CatGrid(n)
		_, size := Components(m, w)
		order, full := Order(n), 0
		for _, s := range size {
			if order%s != 0 {
				t.Errorf("N = %d: a cycle of length %d, order %d", n, s, order)
			}
			if s == order {
				full += s
			}
		}
		if share := float64(full) / float64(n*n); share < least {
			least, at = share, n
		}
		if n > 1 && full == n*n-1 {
			primes = append(primes, n)
		}
		switch n {
		case 2, 5, 10, 11, 30, 59, 60:
			t.Logf("N = %d: %d cycles, order %d, %d points on full cycles", n, len(size), order, full)
		}
	}
	near(t, "least share", least, 480.0/900, 1e-12)
	if at != 30 || !slices.Equal(primes, []int{2, 3, 4, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59}) {
		t.Errorf("least share at %d, all but one point for %v", at, primes)
	}
	if Order(10) != 30 || Order(11) != 5 || Order(50) != 150 || Order(59) != 29 || Order(60) != 60 {
		t.Error("an order is wrong")
	}
}

// TestOpening: the points are uniform on the torus, as for the map of the
// opening. The seed is 1 and there are 10^5 points and ten strips; these
// numbers were fixed before the first run.
func TestOpening(t *testing.T) {
	count, d := Histogram(Points(100000, 1, true), 10, 2)
	worst := 0.0
	for s := range count {
		worst = max(worst, math.Abs(d[s][0]/2-0.5))
	}
	t.Logf("largest error %.4f", worst)
	near(t, "share of the lower half", worst, 0, 0.02)
}

// TestDensity: the density x + y with the seed 1, 10^5 points, ten strips and
// ten cells, fixed before the first run.
func TestDensity(t *testing.T) {
	count, d := Histogram(Points(100000, 1, false), 10, 10)
	worst, chi := 0.0, 0.0
	for s, n := range count {
		x := (float64(s) + 0.5) / 10
		near(t, "share of the strip", float64(n)/1e5, (x+0.5)/10, 0.004)
		for c, got := range d[s] {
			y := (float64(c) + 0.5) / 10
			want := (x + y) / (x + 0.5)
			worst = max(worst, math.Abs(got-want))
			p := want / 10
			chi = max(chi, math.Abs(got-want)/10/math.Sqrt(p*(1-p)/float64(n)))
		}
	}
	t.Logf("counts %v, largest error of the density %.3f, in units of the noise %.2f", count, worst, chi)
	if chi > 4.5 {
		t.Errorf("an error of %.2f standard deviations", chi)
	}
	// Two exact numbers of the text: the share of y < 1/2 on the lines
	// x = 0.05 and x = 0.95.
	low := func(x float64) float64 { return (x/2 + 0.125) / (x + 0.5) }
	near(t, "share on x = 0.05", low(0.05), 0.2727, 5e-5)
	near(t, "share on x = 0.95", low(0.95), 0.4138, 5e-5)
	near(t, "first strip", share(d[0]), low(0.05), 0.02)
	near(t, "last strip", share(d[9]), low(0.95), 0.02)
	t.Logf("shares %.4f and %.4f", share(d[0]), share(d[9]))
}

func share(d []float64) float64 {
	return (d[0] + d[1] + d[2] + d[3] + d[4]) / 10
}

// TestMixture: the numbers of the two coins and of the Markov shift.
func TestMixture(t *testing.T) {
	near(t, "one head", (0.3+0.6)/2, 0.45, 1e-12)
	near(t, "two heads", (0.09+0.36)/2, 0.225, 1e-12)
	h := func(p float64) float64 { return -p*math.Log2(p) - (1-p)*math.Log2(1-p) }
	near(t, "entropy", (h(0.3)+h(0.6))/2, 0.9261, 5e-5)
	near(t, "x0 = x1", 5.0/6*0.9+1.0/6*0.5, 5.0/6, 1e-12)
}
