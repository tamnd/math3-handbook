package entropy

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", name, got, want, tol)
	}
}

func fair(seed uint64) func() int {
	rng := rand.New(rand.NewPCG(seed, 1))
	return func() int { return rng.IntN(2) }
}

var table = Table{{0.3, 0.1, 0.1}, {0.05, 0.25, 0.2}}

func TestLaws(t *testing.T) {
	horses := []float64{1. / 2, 1. / 4, 1. / 8, 1. / 16, 1. / 64, 1. / 64, 1. / 64, 1. / 64}
	near(t, "eight horses", H(horses), 2, 1e-12)
	dice := make([]float64, 11)
	for a := range 6 {
		for b := range 6 {
			dice[a+b] += 1. / 36
		}
	}
	near(t, "two dice", H(dice), 3.274, 5e-4)
	near(t, "log 11", math.Log2(11), 3.459, 5e-4)
	near(t, "h(0.1)", Binary(0.1), 0.469, 5e-4)
	near(t, "h(0.2)", Binary(0.2), 0.722, 5e-4)
	near(t, "h(0.01)", Binary(0.01), 0.081, 5e-4)
	near(t, "h(1/2)", Binary(0.5), 1, 1e-15)
	near(t, "h(0)", Binary(0), 0, 0)
	near(t, "loaded die", H([]float64{0.5, 0.1, 0.1, 0.1, 0.1, 0.1}), 2.161, 5e-4)
	near(t, "heads in three tosses", H([]float64{1. / 8, 3. / 8, 3. / 8, 1. / 8}), 1.811, 5e-4)
	near(t, "a square", H([]float64{0.2, 0.4, 0.4}), 1.522, 5e-4)
	near(t, "Shannon's example", H([]float64{1. / 2, 1. / 3, 1. / 6}), 1+Binary(1./3)/2, 1e-12)
	near(t, "Shannon's example", H([]float64{1. / 2, 1. / 3, 1. / 6}), 1.459, 5e-4)
	first := make([]float64, 60)
	for k := range first {
		first[k] = math.Exp2(-float64(k + 1))
	}
	near(t, "first success", H(first), 2, 1e-12)
}

func TestTable(t *testing.T) {
	near(t, "H(X, Y)", table.Joint(), 2.366, 5e-4)
	near(t, "H(X)", H(table.Rows()), 1, 1e-12)
	near(t, "H(Y)", H(table.Columns()), 1.581, 5e-4)
	near(t, "H(Y | X)", table.Joint()-H(table.Rows()), 1.366, 5e-4)
	near(t, "H(X | Y)", table.GivenColumns(), 0.785, 5e-4)
	near(t, "the chain rule", H(table.Columns())+table.GivenColumns(), table.Joint(), 1e-12)
	for y, want := range []float64{0.592, 0.863, 0.918} {
		near(t, "H(X | Y = y)", table.GivenColumn(y), want, 5e-4)
	}
	lamp := Table{{0.8, 0.1}, {0, 0.1}}
	near(t, "fault", H(lamp.Rows()), 0.469, 5e-4)
	near(t, "fault, lamp off", lamp.GivenColumn(0), 0, 0)
	near(t, "fault, lamp on", lamp.GivenColumn(1), 1, 1e-12)
	near(t, "fault given lamp", lamp.GivenColumns(), 0.2, 1e-12)
}

// Shuffles: log 52!, and the entropy of one random transposition.
func TestShuffles(t *testing.T) {
	bits := 0.0
	for k := 2; k <= 52; k++ {
		bits += math.Log2(float64(k))
	}
	near(t, "log 52!", bits, 225.58, 5e-3)
	near(t, "log 1326", math.Log2(1326), 10.373, 5e-4)
	near(t, "transpositions", (bits-2)/math.Log2(1326), 21.55, 5e-3)
	near(t, "21 transpositions", 21*math.Log2(1326), 217.83, 5e-3)
}

func TestMixture(t *testing.T) {
	near(t, "mixture", H([]float64{0.4, 0.15, 0.45}), 1.458, 5e-4)
	near(t, "chord", (Binary(0.2)+Binary(0.1))/2, 0.595, 5e-4)
}

func TestFlips(t *testing.T) {
	cases := []struct {
		w    []int
		mean float64
	}{
		{[]int{1, 2}, 2},
		{[]int{1, 1, 1, 1, 1, 1}, 11. / 3},
		{[]int{1, 1, 1, 1, 1}, 3.6},
		{[]int{4, 2, 1, 1}, 1.75},
		{[]int{1, 1023}, 2 - 1./512},
		{[]int{5}, 0},
	}
	for _, c := range cases {
		near(t, "mean flips", MeanFlips(c.w), c.mean, 1e-12)
		p, total := make([]float64, len(c.w)), 0
		for _, w := range c.w {
			total += w
		}
		for x, w := range c.w {
			p[x] = float64(w) / float64(total)
		}
		if h := H(p); MeanFlips(c.w) < h-1e-12 || MeanFlips(c.w) >= h+2 {
			t.Errorf("%v: %g flips, entropy %g", c.w, MeanFlips(c.w), h)
		}
		const n = 200_000
		flip, sum, freq := fair(7), 0, make([]float64, len(c.w))
		for range n {
			x, k := Walk(c.w, flip)
			freq[x] += 1. / n
			sum += k
		}
		near(t, "flips of Walk", float64(sum)/n, c.mean, 0.02)
		for x := range freq {
			near(t, "chance of Walk", freq[x], p[x], 0.006)
		}
	}
}

// The first ten depths of all walks for (1/3, 2/3), one after the other.
func TestWalkExact(t *testing.T) {
	const depth = 10
	count := [2]int{}
	for word := range 1 << depth {
		i := 0
		x, k := Walk([]int{1, 2}, func() int {
			i++
			if i > depth {
				return 0
			}
			return word >> (depth - i) & 1
		})
		if k <= depth {
			count[x]++
		}
	}
	if count != [2]int{341, 682} {
		t.Errorf("leaves up to depth 10 weigh %v / 1024", count)
	}
}

// Twelve coins: the 24 cases give 24 different results of three weighings.
func TestTwelveCoins(t *testing.T) {
	left := [3][4]int{{1, 2, 3, 4}, {1, 9, 10, 11}, {4, 7, 11, 12}}
	right := [3][4]int{{5, 6, 7, 8}, {3, 4, 7, 8}, {2, 6, 8, 9}}
	seen := map[[3]int]bool{}
	for coin := 1; coin <= 12; coin++ {
		for _, sign := range []int{1, -1} {
			var result [3]int
			for w := range 3 {
				for i := range 4 {
					if left[w][i] == coin {
						result[w] += sign
					}
					if right[w][i] == coin {
						result[w] -= sign
					}
				}
			}
			if seen[result] || result == [3]int{} {
				t.Errorf("coin %d, sign %d: result %v is not new", coin, sign, result)
			}
			seen[result] = true
		}
	}
}

// Elias: the mean number of fair bits from a block of n tosses.
func TestElias(t *testing.T) {
	bits := func(n int, p float64) float64 {
		mean, c := 0.0, 1 // c is the binomial coefficient
		for k := 0; k <= n; k++ {
			q := math.Pow(p, float64(k)) * math.Pow(1-p, float64(n-k))
			for j := 0; c>>j > 0; j++ {
				if c>>j&1 == 1 {
					mean += float64(j) * math.Exp2(float64(j)) * q
				}
			}
			c = c * (n - k) / (k + 1)
		}
		return mean
	}
	for _, p := range []float64{0.1, 0.3, 0.5} {
		near(t, "von Neumann", bits(2, p), 2*p*(1-p), 1e-12)
		for _, n := range []int{2, 10, 50} {
			b, upper := bits(n, p), float64(n)*Binary(p)
			t.Logf("p = %.1f, n = %d: %.3f bits for each toss, h = %.3f", p, n, b/float64(n), Binary(p))
			if b > upper+1e-9 || b < upper-math.Log2(float64(n+1))-2 {
				t.Errorf("p = %g, n = %d: %g bits, upper bound %g", p, n, b, upper)
			}
		}
	}
}

func TestText(t *testing.T) {
	count, total := Letters(Address)
	p := make([]float64, 26)
	used := 0
	for x := range p {
		p[x] = float64(count[x]) / float64(total)
		if count[x] > 0 {
			used++
		}
	}
	t.Logf("%d letters, %d different, entropy %.4f", total, used, H(p))
	if total != 1149 || used != 23 {
		t.Errorf("%d letters, %d different", total, used)
	}
	near(t, "entropy of the text", H(p), 4.038, 5e-4)
	seen := 0
	want := []int{25, 100, 400}
	entropies := []float64{3.483, 3.936, 3.980}
	for i, c := range Address {
		_, l := Letters(string(c))
		seen += l
		if l == 1 && len(want) > 0 && seen == want[0] {
			pc, pt := Letters(Address[:i+1])
			f := make([]float64, 26)
			for x := range f {
				f[x] = float64(pc[x]) / float64(pt)
			}
			near(t, "first letters", H(f), entropies[0], 5e-4)
			want, entropies = want[1:], entropies[1:]
		}
	}
	rng := rand.New(rand.NewPCG(5, 1))
	last := 0.0
	errors := []float64{-0.63, -0.17, -0.04, -0.01}
	for i, n := range []int{25, 100, 400, 1600} {
		const runs = 4000
		sum, sq := 0.0, 0.0
		for range runs {
			h := Sampled(p, n, rng)
			sum += h
			sq += h * h
		}
		mean := sum / runs
		sd := math.Sqrt(sq/runs - mean*mean)
		t.Logf("n = %d: mean %.3f, error %.3f, sd %.3f, (m-1)/(2n ln 2) = %.3f", n, mean, mean-H(p), sd,
			float64(used-1)/(2*float64(n)*math.Ln2))
		near(t, "mean error", mean-H(p), errors[i], 0.012)
		if mean >= H(p) || mean <= last {
			t.Errorf("n = %d: mean %g, entropy %g", n, mean, H(p))
		}
		last = mean
	}
}
