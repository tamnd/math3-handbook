package divergence

import (
	"math"
	"math/big"
	"math/bits"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func TestDivergence(t *testing.T) {
	near(t, "d(0.5, 0.9)", Coins(0.5, 0.9), 0.7370, 5e-5)
	near(t, "d(0.9, 0.5)", Coins(0.9, 0.5), 0.5310, 5e-5)
	near(t, "d(0.5, 0.7)", Coins(0.5, 0.7), 0.1258, 5e-5)
	near(t, "d(0.7, 0.9)", Coins(0.7, 0.9), 0.2217, 5e-5)
	if !math.IsInf(Coins(0.1, 0), 1) {
		t.Error("d(0.1, 0) is finite")
	}
	u := []float64{0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125}
	q := []float64{0.5, 0.25, 0.125, 0.0625, 1. / 64, 1. / 64, 1. / 64, 1. / 64}
	near(t, "uniform letters, wrong belief", D(u, q), 1.25, 1e-12)
	near(t, "other direction", D(q, u), 1, 1e-12)
	p := []float64{0.25, 0.25, 0.125, 0.125, 0.125, 0.125}
	r := []float64{0.5, 0.25, 0.125, 0.0625, 0.03125, 0.03125}
	near(t, "two dice", D(p, r), 0.375, 1e-12)
	near(t, "two dice, other direction", D(r, p), 0.3125, 1e-12)
	die := []float64{0.1, 0.1, 0.1, 0.1, 0.1, 0.5}
	fair := []float64{1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6}
	near(t, "loaded die", D(die, fair), 0.4240, 5e-5)
	near(t, "even faces", Coins(0.7, 0.5), 0.1187, 5e-5)
	near(t, "six or not", Coins(0.5, 1./6), D(die, fair), 1e-12)
	near(t, "Pinsker, 0.6", Coins(0.6, 0.5), 0.02905, 5e-6)
	near(t, "Pinsker bound", 2/math.Ln2*0.01, 0.02885, 5e-6)
}

func TestInformation(t *testing.T) {
	table := [][]float64{{0.3, 0.1, 0.1}, {0.05, 0.25, 0.2}}
	near(t, "table", Information(table), 0.2153, 5e-5)
	row, col := Marginals(table)
	near(t, "H(X)", Entropy(row), 1, 1e-12)
	near(t, "H(Y)", Entropy(col), 1.5813, 5e-5)
	near(t, "two bits and their sum", Information([][]float64{{0.25, 0.25, 0}, {0, 0.25, 0.25}}), 0.5, 1e-12)
	near(t, "noisy bit", H2(Star(0.1, 0.1))-H2(0.1), 0.2111, 5e-5)
	// Two noisy looks at one fair bit.
	two := make([][]float64, 2)
	for x := range two {
		two[x] = make([]float64, 4)
		for y := range 4 {
			w := 0.5
			for i := range 2 {
				if y>>i&1 == x {
					w *= 0.9
				} else {
					w *= 0.1
				}
			}
			two[x][y] = w
		}
	}
	near(t, "two looks", Information(two), 0.7421, 5e-5)
}

func TestTenCopies(t *testing.T) {
	want := []float64{1, 0.5310, 0.3199, 0.1984, 0.1247, 0.0789, 0.0502, 0.0320, 0.0204, 0.0130, 0.0083}
	a := 0.0
	bound := 1.0
	for k, w := range want {
		i := 1 - H2(a)
		near(t, "copy", i, w, 5e-5)
		if i > bound+1e-12 {
			t.Errorf("copy %d has %v, more than the bound %v", k, i, bound)
		}
		a = Star(a, 0.1)
		bound *= 0.64
	}
}

func TestNumberOfHeads(t *testing.T) {
	info := func(n int) (heads, all, most float64) {
		h := make([][]float64, 2)
		for i, u := range []float64{0.5, 0.9} {
			h[i] = make([]float64, n+1)
			for k := range n + 1 {
				c, _ := new(big.Float).SetInt(new(big.Int).Binomial(int64(n), int64(k))).Float64()
				h[i][k] = 0.5 * c * math.Pow(u, float64(k)) * math.Pow(1-u, float64(n-k))
			}
		}
		group := func(from int) float64 {
			g := [][]float64{{0, 0}, {0, 0}}
			for i := range 2 {
				for k, v := range h[i] {
					if k >= from {
						g[i][1] += v
					} else {
						g[i][0] += v
					}
				}
			}
			return Information(g)
		}
		return Information(h), group(n), group((n + 1) / 2)
	}
	heads, all, most := info(3)
	near(t, "number of heads", heads, 0.3691, 5e-5)
	near(t, "all three heads", all, 0.2913, 5e-5)
	near(t, "at least two heads", most, 0.2406, 5e-5)
	heads, _, _ = info(20)
	near(t, "20 tosses", heads, 0.9346, 5e-5)
}

func TestThreeBits(t *testing.T) {
	res := All(3, 0.1)
	best, second, majority := 0, 0.0, 0
	for _, v := range res {
		if v > 0.5310 {
			best++
		}
		if v < 0.5309 {
			second = max(second, v)
		}
		if math.Abs(v-0.45724) < 1e-5 {
			majority++
		}
		if v > 0.64 {
			t.Error("a function above the bound of the chapter")
		}
	}
	if best != 6 || majority != 8 {
		t.Errorf("%d functions with the best value and %d with the second, want 6 and 8", best, majority)
	}
	near(t, "second value", second, 0.4572, 5e-5)
	near(t, "coordinate", res[0b10101010], 1-H2(0.1), 1e-12)
	near(t, "product of two bits", res[0b10001000], 0.3975, 5e-5)
	near(t, "parity", res[0b10010110], 0.1984, 5e-5)
}

func TestFourBits(t *testing.T) {
	for _, p := range []float64{0.01, 0.05, 0.1, 0.25, 0.4} {
		res := All(4, p)
		top := 1 - H2(p)
		n, second := 0, 0.0
		var arg int
		for f, v := range res {
			switch {
			case v > top+1e-10:
				t.Errorf("p = %v: function %d has more than one bit keeps", p, f)
			case v > top-1e-10:
				n++
			case v > second:
				second, arg = v, f
			}
		}
		if n != 8 {
			t.Errorf("p = %v: %d best functions, want 8", p, n)
		}
		t.Logf("p = %v: best %.4f, second %.4f at %016b with %d ones", p, top, second, arg, bits.OnesCount(uint(arg)))
	}
}

func TestStein(t *testing.T) {
	p := []float64{0.5, 0.5}
	q := []float64{0.6, 0.4}
	near(t, "D", D(p, q), 0.02945, 5e-6)
	for _, c := range []struct {
		n             int
		eps           *big.Rat
		exact, lo, hi float64
	}{
		{100, big.NewRat(1, 10), 2.11, -6.3, 8.5},
		{1000, big.NewRat(1, 10), 22.50, 0.2, 44.4},
		{5000, big.NewRat(1, 10), 126.95, 81.8, 179.2},
		{100, big.NewRat(1, 2), 5.51, -1.2, 10.8},
		{1000, big.NewRat(1, 2), 33.47, 16.4, 49.9},
		{5000, big.NewRat(1, 2), 152.39, 118.0, 190.6},
	} {
		got := -Log2(LeastError(c.n, 3, 5, c.eps))
		eps, _ := c.eps.Float64()
		lo, hi := SteinBounds(p, q, c.n, eps)
		near(t, "least error", got, c.exact, 5.1e-3)
		near(t, "lower bound", lo, c.lo, 0.051)
		near(t, "upper bound", hi, c.hi, 0.051)
		if got < lo || got > hi {
			t.Errorf("n = %d: %v is not in [%v, %v]", c.n, got, lo, hi)
		}
	}
}

func TestSumOfErrors(t *testing.T) {
	n := 1
	for ; 1-Variation(n, 0.5, 0.6) > 0.1; n++ {
	}
	if n != 267 {
		t.Errorf("the sum of the errors is at most 0.1 from n = %d on, want 267", n)
	}
	if low := 2 / math.Ln2 * 0.81 / Coins(0.6, 0.5); math.Ceil(low) != 81 {
		t.Errorf("Pinsker's bound is %v", low)
	}
}

func TestDie(t *testing.T) {
	f := []float64{1, 2, 3, 4, 5, 6}
	p, lambda := LargestEntropy(f, 4.5)
	near(t, "lambda", lambda, 0.5353, 5e-5)
	near(t, "factor", math.Exp2(lambda), 1.449, 5e-4)
	for i, w := range []float64{0.054, 0.079, 0.114, 0.165, 0.240, 0.348} {
		near(t, "face", p[i], w, 6e-4)
	}
	near(t, "entropy", Entropy(p), 2.328, 5e-4)
	near(t, "4 and 5", D([]float64{0, 0, 0, 0.5, 0.5, 0}, p), Entropy(p)-1, 1e-9)
	near(t, "always six", D([]float64{0, 0, 0, 0, 0, 1}, p), 1.525, 5e-4)
	_, lambda = LargestEntropy(f, 2.5)
	near(t, "lambda for 2.5", lambda, -0.5353, 5e-5)
}
