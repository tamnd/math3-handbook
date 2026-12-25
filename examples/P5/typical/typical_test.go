package typical

import (
	"math"
	"math/big"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

var coin = []float64{0.1, 0.9}

func TestBand(t *testing.T) {
	size, prob := Band(1000, 85, 115, 1, 10)
	near(t, "log of the band", size, 510.354, 5e-4)
	near(t, "probability of the band", prob, 0.898047, 5e-7)
	size, prob = Band(1000, 100, 100, 1, 10)
	near(t, "exactly 100 ones", prob, 0.0420, 5e-5)
	near(t, "log of the class", size, 464.4227, 5e-5)
	near(t, "Stirling", 1000*H2(0.1)-0.5*math.Log2(2*math.Pi*1000*0.09), size, 2e-3)
	near(t, "correction", 0.5*math.Log2(2*math.Pi*1000*0.09), 4.5717, 5e-5)
	_, prob = Band(1000, 0, 84, 1, 10)
	near(t, "at most 84 ones", prob, 0.0485, 5e-5)
	near(t, "nH", 1000*H2(0.1), 468.996, 5e-4)
	near(t, "V", Varentropy(coin), 0.904358, 5e-7)
	near(t, "root of nV", math.Sqrt(1000*Varentropy(coin)), 30.07, 5e-3)
	near(t, "Chebyshev", Varentropy(coin)/(1000*0.0025), 0.3617, 5e-5)
	near(t, "word of zeros", -1000*math.Log2(0.9), 152.0, 5e-3)
}

func TestTypicalSet(t *testing.T) {
	for _, c := range []struct {
		n, lo, hi int64
		prob, tol float64
	}{
		{100, 9, 11, 0.382, 5e-4},
		{500, 43, 57, 0.737, 5e-4},
		{1000, 85, 115, 0.898, 5e-4},
		{2000, 169, 231, 0.981, 5e-4},
		{5000, 422, 578, 0.99978, 5e-6},
	} {
		lo, hi := TypicalOnes(c.n, 0.1, 0.05)
		if lo != c.lo || hi != c.hi {
			t.Errorf("n = %d: %d to %d ones, want %d to %d", c.n, lo, hi, c.lo, c.hi)
		}
		_, prob := Band(c.n, lo, hi, 1, 10)
		near(t, "probability of the typical set", prob, c.prob, c.tol)
	}
}

func TestLeast(t *testing.T) {
	ns := []int64{100, 200, 500, 1000, 2000, 5000}
	for _, c := range []struct {
		da, db       int64
		exact, wrong []float64
	}{
		{1, 100, []float64{62.86, 118.49, 277.01, 531.54, 1029.19, 2493.00}, []float64{6.17, 6.60, 6.96, 7.42, 7.74, 8.41}},
		{1, 10, []float64{54.68, 105.49, 256.07, 501.11, 985.51, 2423.51}, []float64{4.41, 5.55, 5.68, 6.42, 6.99, 7.65}},
		{1, 2, []float64{42.95, 89.36, 229.40, 463.40, 931.89, 2338.22}, []float64{3.95, 4.44, 5.10, 5.60, 6.10, 6.76}},
	} {
		delta := float64(c.da) / float64(c.db)
		for i, n := range ns {
			got, _ := LogLeast(n, 1, 10, c.da, c.db)
			near(t, "least number of words", got, c.exact[i], 5.1e-3)
			near(t, "error of the second approximation", SecondOrder(n, coin, delta)-got, c.wrong[i], 5.1e-3)
			lo, hi := SourceCodingBounds(n, coin, delta)
			if got < lo || got > hi {
				t.Errorf("n = %d: %v is not in [%v, %v]", n, got, lo, hi)
			}
			if c.db == 2 {
				near(t, "error for 1/2", SecondOrder(n, coin, delta)-got-0.5*math.Log2(float64(n)), 0.62, 0.02)
			}
		}
	}
	got, last := LogLeast(1000, 1, 10, 1, 100)
	near(t, "0.01", got, 531.54, 5e-3)
	if last != 123 {
		t.Errorf("the last words have %d ones, want 123", last)
	}
	lo, hi := SourceCodingBounds(1000, coin, 0.01)
	near(t, "lower bound", lo, 425.24, 5e-3)
	near(t, "upper bound", hi, 769.72, 5e-3)
	got, _ = LogLeast(1000, 1, 10, 9, 10)
	near(t, "0.9", got, 424.33, 5e-3)
	near(t, "0.9, second approximation", SecondOrder(1000, coin, 0.9), 430.46, 5e-3)
}

// TestLeastSmall compares LogLeast with a list of all words.
func TestLeastSmall(t *testing.T) {
	const n = 10
	for _, d := range [][2]int64{{1, 100}, {1, 7}, {1, 2}, {9, 10}, {999, 1000}} {
		sum, words := 0.0, 0
		for k := 0; k <= n && sum < 1-float64(d[0])/float64(d[1]); k++ {
			c := new(big.Int).Binomial(n, int64(k)).Int64()
			for range c {
				if sum >= 1-float64(d[0])/float64(d[1]) {
					break
				}
				sum += math.Pow(0.3, float64(k)) * math.Pow(0.7, float64(n-k))
				words++
			}
		}
		got, _ := LogLeast(n, 3, 10, d[0], d[1])
		near(t, "small case", got, math.Log2(float64(words)), 1e-9)
	}
}

func TestSpeed(t *testing.T) {
	near(t, "Tail(0.01)", Tail(0.01), 2.326, 5e-4)
	near(t, "Tail(0.001)", Tail(0.001), 3.090, 5e-4)
	v := math.Sqrt(Varentropy(coin))
	near(t, "length of a block", math.Pow(Tail(0.001)*v/(0.05*H2(0.1)), 2), 15705, 1)
	near(t, "a million tosses", 1000*v*Tail(0.001), 2938.7, 0.05)
	letters := []float64{0.5, 0.25, 0.125, 0.125}
	near(t, "H of four letters", Entropy(letters), 1.75, 1e-12)
	near(t, "V of four letters", Varentropy(letters), 0.6875, 1e-12)
	near(t, "correction of four letters", math.Sqrt(1000*Varentropy(letters))*Tail(0.01), 61.0, 0.05)
	near(t, "V of three letters", Varentropy([]float64{0.5, 0.25, 0.25}), 0.25, 1e-12)
	best, at := 0.0, 0.0
	for i := 1; i < 5000; i++ {
		a := float64(i) / 10000
		if w := Varentropy([]float64{a, 1 - a}); w > best {
			best, at = w, a
		}
	}
	near(t, "largest V of a coin", best, 0.9142, 5e-5)
	near(t, "place of the largest V", at, 0.083, 5e-4)
}

func TestTypes(t *testing.T) {
	const n = 12
	types, low, words := 0, 0, int64(0)
	best, prob := [3]int64{}, 0.0
	for a := int64(0); a <= n; a++ {
		for b := int64(0); a+b <= n; b++ {
			c := n - a - b
			size := ClassSize(a, b, c).Int64()
			h := Entropy(TypeLaw(a, b, c))
			if up := math.Exp2(n * h); float64(size) > up*(1+1e-12) || float64(size) < up/(13*13*13) {
				t.Errorf("class %d %d %d has %d words, outside the bounds of the lemma", a, b, c, size)
			}
			types++
			if h <= 1.2 {
				low++
				words += size
			}
			q := float64(size) * math.Pow(0.5, float64(a)) * math.Pow(0.3, float64(b)) * math.Pow(0.2, float64(c))
			if q > prob {
				best, prob = [3]int64{a, b, c}, q
			}
		}
	}
	if types != 91 || low != 51 || words != 28521 {
		t.Errorf("%d types, %d with a low entropy with %d words", types, low, words)
	}
	if best != [3]int64{6, 4, 2} {
		t.Errorf("the most likely type is %v", best)
	}
	near(t, "its probability", prob, 0.0702, 5e-5)
	if s := ClassSize(6, 4, 2).Int64(); s != 13860 {
		t.Errorf("the class has %d words, want 13860", s)
	}
	near(t, "12 H", 12*Entropy(TypeLaw(6, 4, 2)), 17.51, 5e-3)
	near(t, "100 letters of four kinds", Log2(ClassSize(30, 30, 20, 20)), 187.19, 5e-3)
	near(t, "100 H", 100*Entropy(TypeLaw(30, 30, 20, 20)), 197.10, 5e-3)
}

func TestBall(t *testing.T) {
	near(t, "ball", LogBall(1000, 100), 464.59, 5e-3)
	for _, n := range []int64{20, 100, 1000} {
		for r := range n/2 + 1 {
			if a := float64(r) / float64(n); LogBall(n, r) > float64(n)*H2(a)+1e-9 {
				t.Errorf("n = %d, r = %d: the ball is larger than the bound", n, r)
			}
		}
	}
}

func TestOneListForAllCoins(t *testing.T) {
	lo, hi := 0.0, 0.5
	for range 60 {
		if mid := (lo + hi) / 2; H2(mid) < 0.6 {
			lo = mid
		} else {
			hi = mid
		}
	}
	near(t, "place where h = 0.6", lo, 0.146102, 5e-7)
	d := func(q float64) float64 { return lo*math.Log2(lo/q) + (1-lo)*math.Log2((1-lo)/(1-q)) }
	near(t, "exponent for 0.1", d(0.1), 0.0151368, 5e-8)
	near(t, "exponent for 0.05", d(0.05), 0.0946, 5e-5)
	near(t, "bound", 1001*math.Exp2(-1000*d(0.1)), 0.0278, 5e-5)
	r := int64(1000 * lo)
	_, out := Band(1000, r+1, 1000-r-1, 1, 10)
	near(t, "exact probability", out, 1.818e-6, 5e-10)
	near(t, "size of the list", LogBall(1000, r)+1, 596.2, 5e-2)
}

var (
	twoStates = [][]float64{{0.9, 0.1}, {0.4, 0.6}}
	clear     = [][]float64{{1, 0}, {0, 1}}
	noisy     = [][]float64{{0.9, 0.1}, {0.1, 0.9}}
	law       = []float64{0.8, 0.2}
)

func TestRate(t *testing.T) {
	near(t, "rate", 0.8*H2(0.1)+0.2*H2(0.4), 0.569387, 5e-7)
	upper, lower := WordEntropies(law, twoStates, clear, 12)
	near(t, "first letter", upper[0], 0.721928, 5e-7)
	want := map[int]float64{1: 0.7219, 2: 0.6457, 3: 0.6202, 5: 0.5999, 10: 0.5846}
	sum := 0.0
	for i, u := range upper {
		sum += u
		if i > 0 {
			near(t, "next letter", u, 0.569387, 5e-7)
			near(t, "next letter, start known", lower[i], 0.569387, 5e-7)
		}
		if w, ok := want[i+1]; ok {
			near(t, "mean", sum/float64(i+1), w, 5.1e-5)
		}
	}
	near(t, "mean for n = 20", (0.721928+19*0.569387)/20, 0.577, 5e-4)
}

func TestHidden(t *testing.T) {
	// The clear state decides the noise, so the first state of the chain of the
	// text is the pair of a state and an error. Its letter is then fixed.
	pair := make([][]float64, 4)
	mu := make([]float64, 4)
	see := make([][]float64, 4)
	for i := range 4 {
		x, e := i/2, i%2
		mu[i] = law[x] * noisy[0][e]
		see[i] = clear[x^e]
		pair[i] = make([]float64, 4)
		for j := range 4 {
			pair[i][j] = twoStates[x][j/2] * noisy[0][j%2]
		}
	}
	near(t, "H(X_1)", Entropy(mu), 1.1909, 5e-5)
	upper, lower := WordEntropies(mu, pair, see, 7)
	up := []float64{0.8267, 0.7789, 0.7750, 0.7748, 0.7748, 0.7748}
	lo := []float64{0, 0.7404, 0.7725, 0.7746, 0.7748, 0.7748}
	gap := []float64{0.8267, 0.0386, 0.0025, 0.00016, 1.15e-5, 7.56e-7}
	for i := range up {
		near(t, "upper bound", upper[i], up[i], 5.1e-5)
		near(t, "lower bound", lower[i], lo[i], 5.1e-5)
		tol := 5.1e-5
		if i > 2 {
			tol = 0.05 * gap[i]
		}
		near(t, "difference", upper[i]-lower[i], gap[i], tol)
		if upper[i]-lower[i] > Entropy(mu)/float64(i+1) || upper[i]-lower[i] > math.Pow(1-0.01/0.81, float64(i))*Entropy(mu) {
			t.Errorf("the difference for n = %d is larger than a bound", i+1)
		}
	}
	// The same letters, seen as noise on the two states.
	again, _ := WordEntropies(law, twoStates, noisy, 5)
	for i := range again {
		near(t, "two ways to compute", again[i], upper[i], 1e-12)
	}
}

func TestExercises(t *testing.T) {
	near(t, "four tosses, H", H2(0.25), 0.8113, 5e-5)
	_, prob := Band(4, 1, 1, 1, 4)
	near(t, "0.1", prob, 0.4219, 5e-5)
	_, prob = Band(4, 0, 2, 1, 4)
	near(t, "0.4", prob, 0.9492, 5e-5)
	best, at := 0.0, 0.0
	for i := 1; i < 10000; i++ {
		a := float64(i) / 10000
		if r := H2(a) / (1 + a); r > best {
			best, at = r, a
		}
	}
	near(t, "golden rate", best, math.Log2(math.Phi), 1e-7)
	near(t, "golden chance", at, 0.381966, 1e-4)
	for _, c := range [][3]float64{{1000, 0.362, 1.216}, {5000, 0.0723, 0.166}, {10000, 0.0362, 0.0138}} {
		near(t, "Chebyshev", Varentropy(coin)/(c[0]*0.0025), c[1], 5e-4)
		near(t, "Hoeffding", 2*math.Exp(-2*c[0]*0.0025/math.Pow(math.Log2(9), 2)), c[2], 5e-4)
	}
	near(t, "mixture", (H2(0.1)+1)/2, 0.7345, 5e-5)
}
