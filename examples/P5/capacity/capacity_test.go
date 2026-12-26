package capacity

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func h(p float64) float64 {
	if p <= 0 || p >= 1 {
		return 0
	}
	return -p*math.Log2(p) - (1-p)*math.Log2(1-p)
}

func z(a float64) [][]float64       { return [][]float64{{1, 0}, {a, 1 - a}} }
func bsc(e float64) [][]float64     { return [][]float64{{1 - e, e}, {e, 1 - e}} }
func erasure(a float64) [][]float64 { return [][]float64{{1 - a, a, 0}, {0, a, 1 - a}} }

// typewriter returns the channel in which each of m keys prints itself or
// one of the next k-1 letters with equal chances.
func typewriter(m, k int) [][]float64 {
	w := make([][]float64, m)
	for x := range w {
		w[x] = make([]float64, m)
		for i := range k {
			w[x][(x+i)%m] += 1 / float64(k)
		}
	}
	return w
}

// sum returns the channel that lets the sender choose between v and w.
func sum(v, w [][]float64) [][]float64 {
	var s [][]float64
	for _, row := range v {
		s = append(s, append(slices.Clone(row), make([]float64, len(w[0]))...))
	}
	for _, row := range w {
		s = append(s, append(make([]float64, len(v[0])), row...))
	}
	return s
}

func check(t *testing.T, name string, w [][]float64, want, tol float64) []float64 {
	t.Helper()
	p, low, high, _ := Capacity(w, 1e-7)
	near(t, name+" low", low, want, tol)
	near(t, name+" high", high, want, tol)
	return p
}

func TestKnownCapacities(t *testing.T) {
	check(t, "BSC(0.1)", bsc(0.1), 0.531004, 2e-6)
	check(t, "erasure(0.6)", erasure(0.6), 0.4, 1e-6)
	check(t, "typewriter 26", typewriter(26, 2), math.Log2(13), 1e-6)
	check(t, "typewriter 27", typewriter(27, 2), math.Log2(13.5), 1e-6)
	check(t, "three letters", typewriter(26, 3), math.Log2(26.0/3), 1e-6)
	check(t, "five keys", typewriter(5, 2), math.Log2(2.5), 1e-6)
	p := check(t, "Z(1/2)", z(0.5), math.Log2(1.25), 1e-6)
	near(t, "weight", p[1], 0.4, 1e-4)
	near(t, "uniform", Information(z(0.5), []float64{0.5, 0.5}), 0.311278, 1e-6)
	check(t, "classes", [][]float64{{0.5, 0.25, 0.25}, {0.25, 0.25, 0.5}}, 0.0613, 5e-5)
	p = check(t, "wrong guess", [][]float64{{1, 0}, {0, 1}, {0.75, 0.25}}, 1, 1e-6)
	near(t, "third letter", p[2], 0, 1e-6)
	for _, a := range []float64{0.1, 0.25, 0.5, 0.75, 0.9} {
		p := check(t, "Z", z(a), math.Log2(1+(1-a)*math.Pow(a, a/(1-a))), 1e-6)
		near(t, "Z weight", p[1], 1/(1-a+math.Pow(a, -a/(1-a))), 1e-3)
	}
}

func TestRows(t *testing.T) {
	w := [][]float64{{0.7, 0.2, 0.1}, {0.1, 0.8, 0.1}, {0.3, 0.3, 0.4}}
	p, low, high, _ := Capacity(w, 1e-12)
	near(t, "low", low, 0.3288443, 1e-7)
	near(t, "high", high, 0.3288443, 1e-7)
	for i, a := range []float64{0.42400, 0.47009, 0.10592} {
		near(t, "p", p[i], a, 1e-5)
	}
	for i, a := range []float64{0.37558, 0.49264, 0.13178} {
		near(t, "q", Output(w, p)[i], a, 1e-5)
	}
	w[2] = []float64{0.4, 0.5, 0.1}
	p, low, _, _ = Capacity(w, 1e-12)
	near(t, "second", low, 0.3219814, 1e-7)
	for i, a := range []float64{0.48221, 0.51779, 0} {
		near(t, "p", p[i], a, 1e-5)
	}
	near(t, "third row", Divergence(w[2], Output(w, p)), 0.00037, 5e-6)
}

func TestTable(t *testing.T) {
	want := map[int][3]float64{
		0: {0.5, 0.315006, 0.415037}, 1: {0.46410, 0.319074, 0.380917},
		5: {0.41007, 0.321857, 0.331040}, 10: {0.40096, 0.321927, 0.322798},
		20: {0.40001, 0.321928, 0.321936},
	}
	w := z(0.5)
	p := Uniform(2)
	for s := range 21 {
		next, low, high := Step(w, p)
		if v, ok := want[s]; ok {
			near(t, "p", p[1], v[0], 5.1e-6)
			near(t, "low", low, v[1], 5.1e-7)
			near(t, "high", high, v[2], 5.1e-7)
		}
		p = next
	}
}

func TestSum(t *testing.T) {
	c := 1 - h(0.1)
	p := check(t, "bit or silence", sum(bsc(0.1), [][]float64{{1}}), math.Log2(math.Exp2(c)+1), 1e-6)
	near(t, "silence", p[2], 0.409, 5e-4)
	near(t, "number", math.Log2(math.Exp2(c)+1), 1.290, 5e-4)
	check(t, "two bits", sum(bsc(0.1), bsc(0.1)), 1+c, 1e-6)
	check(t, "two erasures", sum(erasure(0.5), erasure(0.5)), 1.5, 1e-6)
	p = check(t, "two typewriters", sum(typewriter(26, 2), typewriter(10, 2)), math.Log2(18), 1e-6)
	s := 0.0
	for _, a := range p[:26] {
		s += a
	}
	near(t, "large typewriter", s, 13.0/18, 1e-6)
}

func TestExercises(t *testing.T) {
	check(t, "random bit", [][]float64{{.5, .5, 0, 0}, {0, .5, .5, 0}, {0, 0, .5, .5}}, 1, 1e-6)
	check(t, "errors and erasures", [][]float64{{0.7, 0.2, 0.1}, {0.1, 0.2, 0.7}}, 0.8*(1-h(0.1/0.8)), 1e-6)
	line := bsc(0.5 * (1 - math.Pow(0.8, 3)))
	check(t, "three in a row", line, 1-h(0.244), 1e-6)
	// The channel and its mirror image.
	check(t, "not seen", bsc(0.25), 0.1887, 5e-5)
	seen := [][]float64{{0.5, 0, 0.25, 0.25}, {0.25, 0.25, 0, 0.5}}
	check(t, "seen", seen, 0.3113, 5e-5)
	near(t, "telegraph", math.Log2((1+math.Sqrt(5))/2), 0.694, 5e-4)
}

func TestSafe(t *testing.T) {
	cycle := func(m int) func(a, b int) bool {
		return func(a, b int) bool { return (a+1)%m == b || (b+1)%m == a }
	}
	for _, c := range []struct{ m, n, want int }{
		{5, 1, 2}, {5, 2, 5}, {7, 1, 3}, {7, 2, 10}, {26, 1, 13}, {27, 1, 13},
	} {
		if got := Safe(c.m, c.n, cycle(c.m)); got != c.want {
			t.Errorf("%d keys, %d strokes: %d words, want %d", c.m, c.n, got, c.want)
		}
	}
}

func TestCoins(t *testing.T) {
	want := []float64{.0290, .0569, .1345, .2467, .4233, .7288, .9170, .9913}
	unfair := []float64{.0073, .0145, .0358, .0698, .1334, .2943, .4911, .7267}
	rho := 2 * math.Sqrt(0.24)
	for i, n := range []int{1, 2, 5, 10, 20, 50, 100, 200} {
		check(t, "0.4 or 0.6", Coins(n, 0.4, 0.6), want[i], 5.1e-5)
		check(t, "0.5 or 0.6", Coins(n, 0.5, 0.6), unfair[i], 5.1e-5)
		if low := 1 - 3/(math.Sqrt2*math.Ln2)*math.Pow(rho, float64(n)); low > want[i] {
			t.Errorf("n = %d: the lower bound is %v", n, low)
		}
	}
}

// The generator is PCG with the seed (7, 100).
func TestRandomChannels(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 100))
	var all, full, slow []int
	for range 100 {
		w := Random(r, 4, 4)
		_, _, _, steps := Capacity(w, 1e-6)
		p, low, _, _ := Capacity(w, 1e-11)
		q := Output(w, p)
		gap := math.Inf(1) // the least distance of an unused letter from C
		for x := range w {
			switch g := low - Divergence(w[x], q); {
			case g > 1e-4 && p[x] < 1e-7:
				gap = min(gap, g)
			case g > 1e-8 || p[x] < 1e-3:
				t.Errorf("letter with the weight %v and the distance %v", p[x], g)
			}
		}
		all = append(all, steps)
		if math.IsInf(gap, 1) {
			full = append(full, steps)
		}
		if gap < 0.005 {
			slow = append(slow, steps)
		}
	}
	slices.Sort(all)
	slices.Sort(full)
	slices.Sort(slow)
	if all[0] != 39 || all[49] != 191 || all[50] != 191 || all[99] != 7253 {
		t.Errorf("steps: %v", all)
	}
	if !slices.Equal(full, []int{132, 238, 262, 274, 415, 450, 1243, 1370}) {
		t.Errorf("channels that use all letters: %v", full)
	}
	if !slices.Equal(slow, all[95:]) || slow[0] != 1529 {
		t.Errorf("channels with an unused letter that is nearly as good: %v", slow)
	}
}
