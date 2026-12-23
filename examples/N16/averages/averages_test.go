package averages

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

const exponent = 0.12397559 // log 1.13198824

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func same(a uint64) uint64 { return a }

func point(a uint64) float64 { return float64(a) / float64(Q) }

func half(a uint64) float64 {
	if a >= Q/2+1 {
		return 1
	}
	return 0
}

// The shares of the digit 1 in Section 3.1.
func TestShares(t *testing.T) {
	const n = 10000
	root := new(big.Int).Lsh(big.NewInt(2), 2*n)
	root.Sqrt(root) // floor(2^n sqrt 2)
	digit := map[string]func(k int) bool{
		"1/3":   func(k int) bool { return k%2 == 0 },
		"1/7":   func(k int) bool { return k%3 == 0 },
		"root":  func(k int) bool { return root.Bit(n-k) == 1 },
		"block": func(k int) bool { return big.NewInt(int64(k)).BitLen()%2 == 1 },
	}
	want := map[string][4]float64{
		"1/3":   {0.5, 0.5, 0.5, 0.5},
		"1/7":   {0.3, 0.33, 0.333, 0.3333},
		"root":  {0.4, 0.53, 0.493, 0.5031},
		"block": {0.5, 0.58, 0.341, 0.5461},
	}
	for name, d := range digit {
		count, j := 0, 0
		for k, next := 1, 10; k <= n; k++ {
			if d(k) {
				count++
			}
			if name == "block" && k == 4095 {
				near(t, "block 4095", float64(count)/4095, 1./3, 1e-12)
			}
			if name == "block" && k == 8191 {
				near(t, "block 8191", float64(count)/8191, 2./3, 1e-4)
			}
			if k == next {
				near(t, name, float64(count)/float64(k), want[name][j], 1e-9)
				j, next = j+1, next*10
			}
		}
	}
}

// Khinchin's set for the golden rotation and A = [0, 0.3).
func TestLargeReturns(t *testing.T) {
	alpha := (math.Sqrt(5) - 1) / 2
	last, gap, count := 0, 0, 0
	const n1 = 1000000
	for n := 1; n <= n1; n++ {
		_, x := math.Modf(float64(n) * alpha)
		if max(0, 0.3-min(x, 1-x)) > 0.09-0.01 {
			gap, last, count = max(gap, n-last), n, count+1
		}
	}
	if gap != 3 {
		t.Errorf("gap %d", gap)
	}
	near(t, "density", float64(count)/n1, 0.44, 1e-4)
}

// Two ergodic parts: x goes to 2x mod 1/2 in both halves of [0, 1).
func TestTwoParts(t *testing.T) {
	left := func(a uint64) float64 { x := point(a) / 2; return x * x }
	right := func(a uint64) float64 { x := (1 + point(a)) / 2; return x * x }
	near(t, "left", Average(Double, left, Q/10, 1000000), 1./12, 1e-3)
	near(t, "right", Average(Double, right, Q/10, 1000000), 7./12, 1e-3)
}

// The logistic map with x = sin^2(pi u), where u follows the doubling map.
func TestLogistic(t *testing.T) {
	slope := func(a uint64) float64 {
		s := math.Sin(math.Pi * point(a))
		return math.Log(math.Abs(4 - 8*s*s))
	}
	for i := uint64(1); i <= 10; i++ {
		near(t, "logistic", Average(Double, slope, Q/11*i+i, 10000), math.Ln2, 0.01)
	}
	step := func(x float64) float64 { return 4 * x * (1 - x) }
	f := func(x float64) float64 { return math.Log(math.Abs(4 - 8*x)) }
	near(t, "0.3, 1000", Average(step, f, 0.3, 1000), math.Ln2, 0.01)
}

// The averages of 1/x under the doubling map grow without a bound.
func TestInfiniteMean(t *testing.T) {
	inv := func(a uint64) float64 { return 1 / point(a) }
	for n, want := range map[int]float64{100: 2.09, 10000: 6.31, 1000000: 260.65, 100000000: 20.01} {
		near(t, "1/x", Average(Double, inv, Q/10, n), want, 0.005)
	}
	least := 1.0
	for i, a := 0, Q/10; i < 1000000; i, a = i+1, Double(a) {
		least = min(least, point(a))
	}
	near(t, "least point", least, 8.3e-9, 5e-11)
}

func TestShareDoubling(t *testing.T) {
	near(t, "share", Average(Double, half, Q/10, 1000000), 0.5, 2e-3)
	near(t, "identity", Average(same, point, Q/4, 1000), 0.25, 1e-12)
}

func TestDeviation(t *testing.T) {
	alpha := (math.Sqrt(5) - 1) / 2
	for n, want := range map[int][2]float64{100: {0.6099, 1.5}, 10000: {0.6180, 2}, 1000000: {0.6180, 3}} {
		d := MaxDeviation(alpha, alpha, n)
		if d >= 1 {
			t.Errorf("deviation %v", d)
		}
		near(t, "length alpha", d, want[0], 5e-5)
		near(t, "length 1/2", MaxDeviation(alpha, 0.5, n), want[1], 1e-9)
	}
}

// Compensated and plain sums of 0.1.
func TestCompensation(t *testing.T) {
	one := func(x float64) float64 { return x }
	const n = 100000000
	plain := 0.0
	for i := 0; i < n; i++ {
		plain += 0.1
	}
	near(t, "plain", plain/n-0.1, -1.9e-10, 5e-12)
	near(t, "compensated", Average(one, one, 0.1, n), 0.1, 0)
}

func fibonacci(seed uint64) func() Matrix {
	r := rand.New(rand.NewPCG(seed, 16))
	return func() Matrix {
		if r.Uint64()&1 == 0 {
			return Matrix{1, 1, 1, 0}
		}
		return Matrix{1, -1, 1, 0}
	}
}

func TestTopExponent(t *testing.T) {
	near(t, "hyperbolic", TopExponent(func() Matrix { return Matrix{2, 0, 0, 0.5} }, 5000), math.Ln2, 1e-12)
	for n, want := range map[int][3]float64{
		100:     {0.14205, 0.14498, 0.11279},
		10000:   {0.12920, 0.12064, 0.12893},
		1000000: {0.12447, 0.12402, 0.12387},
	} {
		for i, w := range want {
			near(t, "table", TopExponent(fibonacci(uint64(i+1)), n), w, 5e-6)
		}
	}
	near(t, "fibonacci", TopExponent(fibonacci(1), 1000000), 0.124, 0.002)

	// 100 blocks of 10^5 steps: the seeds 1 and 2 of the text, and the seed 4 of the exercise.
	for seed, want := range map[uint64][2]float64{1: {0.12372, 0.000105}, 2: {0.12399, 0.000108}, 4: {0.12395, 0.000116}} {
		next, sum, squares := fibonacci(seed), 0.0, 0.0
		for b := 0; b < 100; b++ {
			l := TopExponent(next, 100000)
			sum, squares = sum+l, squares+l*l
		}
		mean := sum / 100
		dev := math.Sqrt((squares/100 - mean*mean) * 100 / 99)
		near(t, "blocks", mean, want[0], 5e-6)
		near(t, "standard error", dev/10, want[1], 5e-7)
		if seed == 1 {
			near(t, "distance", (exponent-mean)/(dev/10), 2.5, 0.05)
		}
	}

	// The product without a new scale leaves the range of floating point.
	next, p, n := fibonacci(1), Matrix{1, 0, 0, 1}, 0
	for !math.IsInf(Norm(p), 1) && !math.IsNaN(Norm(p)) {
		p, n = Mul(next(), p), n+1
	}
	if n != 5432 {
		t.Errorf("overflow at step %d", n)
	}
}

// The two matrices of the exercise with the exponent 0.
func TestZeroExponent(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 16))
	next := func() Matrix {
		if r.Uint64()&1 == 0 {
			return Matrix{2, 0, 0, 0.5}
		}
		return Matrix{0, 1, 1, 0}
	}
	near(t, "zero", TopExponent(next, 1000000), 0, 0.005)
}

// (1/n) E log |M_n ... M_1| in the Euclidean norm, over all 2^n products.
func TestMeanLogNorm(t *testing.T) {
	norm := func(m Matrix) float64 {
		s, d := 0.0, m[0]*m[3]-m[1]*m[2]
		for _, x := range m {
			s += x * x
		}
		return math.Sqrt((s + math.Sqrt(max(0, s*s-4*d*d))) / 2)
	}
	law := map[Matrix]float64{{1, 0, 0, 1}: 1}
	for n := 1; n <= 20; n++ {
		next := map[Matrix]float64{}
		for m, p := range law {
			next[Mul(Matrix{1, 1, 1, 0}, m)] += p / 2
			next[Mul(Matrix{1, -1, 1, 0}, m)] += p / 2
		}
		law = next
		mean := 0.0
		for m, p := range law {
			mean += p * math.Log(norm(m)) / float64(n)
		}
		switch n {
		case 1:
			near(t, "n = 1", mean, 0.4812, 5e-5)
		case 5:
			near(t, "n = 5", mean, 0.2380, 5e-5)
		case 10:
			near(t, "n = 10", mean, 0.1880, 5e-5)
		case 20:
			near(t, "n = 20", mean, 0.1587, 5e-5)
		}
		if mean < exponent {
			t.Errorf("n = %d: mean %v below the exponent", n, mean)
		}
	}
}
