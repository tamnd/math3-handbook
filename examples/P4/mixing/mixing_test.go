package mixing

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8f, want %.8f within %g", what, got, want, tol)
	}
}

func same(t *testing.T, what string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", what, got, want)
	}
}

// TestRiffleTV checks the table of the opening and of the exercise for 52 cards.
func TestRiffleTV(t *testing.T) {
	want := []float64{1, 1, 1, 1, 0.924, 0.614, 0.334, 0.167, 0.085, 0.043, 0.022, 0.011}
	for k, w := range want {
		near(t, "riffle", Float(RiffleTV(52, k+1)), w, 0.0005)
	}
	near(t, "7 shuffles", Float(RiffleTV(52, 7)), 0.3341, 0.00005)
	if q := RiffleTV(52, 4); q.Cmp(big.NewRat(999999, 1000000)) < 0 {
		t.Errorf("4 shuffles: %v", Float(q))
	}
	if q := RiffleTV(3, 2); q.Cmp(big.NewRat(7, 48)) != 0 {
		t.Errorf("3 cards, 2 shuffles: %v", q)
	}
	if q := RiffleTV(3, 1); q.Cmp(big.NewRat(1, 3)) != 0 {
		t.Errorf("3 cards, 1 shuffle: %v", q)
	}
}

// TestEulerian checks the counts, their sum n! and the share of the orders with at most 16 or 32 rising sequences.
func TestEulerian(t *testing.T) {
	for r, w := range []int64{0, 1, 11, 11, 1} {
		if Eulerian(4)[r].Int64() != w {
			t.Errorf("Eulerian(4)[%d] = %v", r, Eulerian(4)[r])
		}
	}
	sum, few := new(big.Int), new(big.Int)
	for r, c := range Eulerian(52) {
		sum.Add(sum, c)
		if r <= 16 {
			few.Add(few, c)
		}
	}
	if sum.Cmp(new(big.Int).MulRange(1, 52)) != 0 {
		t.Error("the Eulerian numbers do not add up to 52!")
	}
	near(t, "share with at most 16", Float(new(big.Rat).SetFrac(few, sum))*1e7, 4.67, 0.005)
}

// TestDistinctStrings checks the strong stationary time of the riffle shuffle.
func TestDistinctStrings(t *testing.T) {
	same(t, "pairs", 52*51/2, 1326)
	near(t, "1326/2^12", 1326/math.Pow(2, 12), 0.324, 0.0005)
	near(t, "1326/2^13", 1326/math.Pow(2, 13), 0.162, 0.0005)
	near(t, "P(tau > 12)", 1-DistinctStrings(52, 12), 0.278, 0.0005)
	near(t, "P(tau > 13)", 1-DistinctStrings(52, 13), 0.150, 0.0005)
	near(t, "P(tau > 8)", 1-DistinctStrings(52, 8), 0.996, 0.0005)
	near(t, "P(tau > 10)", 1-DistinctStrings(52, 10), 0.732, 0.0005)
}

func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(n - 1) {
		for i := range n {
			q := append(append(append([]int{}, p[:i]...), n-1), p[i:]...)
			out = append(out, q)
		}
	}
	return out
}

// shuffleChain is the chain on all orders of n cards whose moves from an order are listed by next, all equally likely.
func shuffleChain(n int, next func(deck []int) [][]int) (Matrix, []float64) {
	all, index := permutations(n), map[string]int{}
	key := func(d []int) string {
		b := make([]byte, n)
		for i, c := range d {
			b[i] = byte(c)
		}
		return string(b)
	}
	for i, d := range all {
		index[key(d)] = i
	}
	P, pi := zero(len(all)), make([]float64, len(all))
	for i, d := range all {
		ms := next(d)
		for _, m := range ms {
			P[i][index[key(m)]] += 1 / float64(len(ms))
		}
		pi[i] = 1 / float64(len(all))
	}
	return P, pi
}

// TestShuffles compares the two formulas with the matrices of the shuffles of 4 and 5 cards, forward and inverse.
func TestShuffles(t *testing.T) {
	forward := func(d []int) [][]int {
		var out [][]int
		for b := range 1 << len(d) {
			cut := len(d) - bits.OnesCount(uint(b))
			i, j, e := 0, cut, []int{}
			for p := range d {
				if b>>p&1 == 0 {
					e, i = append(e, d[i]), i+1
				} else {
					e, j = append(e, d[j]), j+1
				}
			}
			out = append(out, e)
		}
		return out
	}
	inverse := func(d []int) [][]int {
		var out [][]int
		for b := range 1 << len(d) {
			var e, f []int
			for p := range d {
				if b>>p&1 == 0 {
					e = append(e, d[p])
				} else {
					f = append(f, d[p])
				}
			}
			out = append(out, append(e, f...))
		}
		return out
	}
	topToRandom := func(d []int) [][]int {
		var out [][]int
		for i := range d {
			out = append(out, append(append(append([]int{}, d[1:i+1]...), d[0]), d[i+1:]...))
		}
		return out
	}
	for _, n := range []int{4, 5} {
		P, pi := shuffleChain(n, forward)
		Q, _ := shuffleChain(n, inverse)
		R, _ := shuffleChain(n, topToRandom)
		a, b, c := DistanceFrom(P, pi, 0, 8), DistanceFrom(Q, pi, 0, 8), DistanceFrom(R, pi, 0, 8)
		for k := 1; k <= 8; k++ {
			near(t, "forward riffle", a[k], Float(RiffleTV(n, k)), 1e-12)
			near(t, "inverse riffle", b[k], a[k], 1e-12)
			near(t, "top to random", c[k], TopToRandomTV(n, k), 1e-12)
		}
	}
}

// TestRisingSequences checks that k riffle shuffles give at most 2^k rising sequences.
func TestRisingSequences(t *testing.T) {
	same(t, "example", RisingSequences([]int{0, 4, 1, 2, 5, 6, 3, 7}), 2)
	rng := newRNG(1)
	for range 1000 {
		deck := make([]int, 52)
		for i := range deck {
			deck[i] = i
		}
		for k := 1; k <= 6; k++ {
			deck = Riffle(deck, rng)
			if r := RisingSequences(deck); r > 1<<k {
				t.Fatalf("%d rising sequences after %d shuffles", r, k)
			}
		}
	}
}

// TestTopToRandom checks the bounds for 52 cards and the exact mixing time.
func TestTopToRandom(t *testing.T) {
	n := 52.0
	near(t, "upper bound", n*math.Log(4*n), 277.55, 0.005)
	near(t, "lower bound", n*math.Log(n)-2.4*n, 80.7, 0.05)
	near(t, "d(178)", TopToRandomTV(52, 178), 0.251, 0.0005)
	near(t, "d(179)", TopToRandomTV(52, 179), 0.246, 0.0005)
	same(t, "P(tau > 269) <= 1/4", btoi(1-Collected(52, 269)[52] <= 0.25), 1)
	same(t, "P(tau > 268) <= 1/4", btoi(1-Collected(52, 268)[52] <= 0.25), 0)
	h := 0.0
	for k := 1; k <= 52; k++ {
		h += n / float64(k)
	}
	near(t, "mean of tau", h, 236, 0.5)
}

func btoi(b bool) int {
	if b {
		return 1
	}
	return 0
}

// TestCycle checks the numbers of the text for the lazy walk on the cycle.
func TestCycle(t *testing.T) {
	P, pi := LazyCycle(20)
	d, dbar := Distance(P, pi, 200), TwoStarts(P, 40)
	near(t, "d(10)", d[10], 0.535, 0.0005)
	near(t, "d(37)", d[37], 0.255, 0.0005)
	near(t, "d(38)", d[38], 0.248, 0.0005)
	near(t, "d(76)", d[76], 0.096, 0.0005)
	near(t, "dbar(20)", dbar[20], 0.765, 0.0005)
	near(t, "dbar(40)", dbar[40], 0.469, 0.0005)
	near(t, "dbar(20)^2", dbar[20]*dbar[20], 0.586, 0.0005)
	same(t, "t_mix(1/4)", MixingTime(d, 0.25), 38)
	same(t, "t_mix(0.01)", MixingTime(d, 0.01), 168)
	same(t, "t_mix(1/128)", MixingTime(d, 1.0/128), 178)
	for n, w := range map[int]int{10: 10, 20: 38, 40: 152, 80: 608} {
		P, pi := LazyCycle(n)
		same(t, "t_mix of the cycle", MixingTime(DistanceFrom(P, pi, 0, 1000), 0.25), w)
	}
	for _, n := range []int{5, 10, 20, 33} {
		P, pi := LazyCycle(n)
		near(t, "gap", Gap(P, pi, 4000, newRNG(1)), (1-math.Cos(2*math.Pi/float64(n)))/2, 1e-9)
	}
	near(t, "t_rel", 2/(1-math.Cos(math.Pi/10)), 40.86, 0.005)
	near(t, "gap 20", (1-math.Cos(math.Pi/10))/2, 0.02447, 0.000005)
	near(t, "spectral lower", 39.863*math.Ln2, 27.6, 0.05)
	near(t, "spectral upper", 40.863*math.Log(80), 179.1, 0.05)
	for _, n := range []int{4, 8, 12} {
		P, pi := LazyCycle(n)
		phi, _ := Conductance(P, pi)
		near(t, "conductance of the even cycle", phi, 1/float64(n), 1e-12)
	}
}

// TestCube checks the numbers of the text for the lazy walk on the hypercube.
func TestCube(t *testing.T) {
	P, pi := LazyCube(3)
	phi, A := Conductance(P, pi)
	near(t, "conductance", phi, 1.0/6, 1e-12)
	same(t, "size of the set", bits.OnesCount(A), 4)
	near(t, "gap", Gap(P, pi, 400, newRNG(1)), 1.0/3, 1e-12)
	W, bin := CubeWeight(3)
	a, b := Distance(P, pi, 20), DistanceFrom(W, bin, 0, 20)
	for k := range a {
		near(t, "lumped", a[k], b[k], 1e-12)
	}
	for n, w := range map[int]int{10: 16, 20: 39, 100: 275} {
		W, bin := CubeWeight(n)
		same(t, "t_mix of the cube", MixingTime(DistanceFrom(W, bin, 0, 1000), 0.25), w)
	}
	near(t, "coupling 10", 10*math.Log(40), 36.9, 0.05)
	near(t, "coupling 20", 20*math.Log(80), 87.6, 0.05)
	near(t, "coupling 100", 100*math.Log(400), 599.1, 0.05)
	near(t, "spectral lower", 19*math.Ln2, 13.2, 0.05)
	near(t, "spectral upper", 20*22*math.Ln2, 305.0, 0.05)
	near(t, "exercise 20", 10*math.Log(20)+15, 44.96, 0.005)
	near(t, "exercise 100", 50*math.Log(100)+75, 305.3, 0.05)
	near(t, "exercise constant", math.Sqrt(math.Exp(math.Exp(-1.5))-1)/2, 0.25, 0.001)
}

// TestCliques checks the two cliques joined by an edge.
func TestCliques(t *testing.T) {
	for _, n := range []int{3, 4, 8} {
		P, pi := LazyCliques(n)
		phi, A := Conductance(P, pi)
		near(t, "conductance", phi, 1/float64(2*(n*n-n+1)), 1e-12)
		if left := uint(1<<n - 1); A != left && A != left<<n {
			t.Errorf("the set %b is not one of the two cliques of size %d", A, n)
		}
	}
	P, pi := LazyCliques(8)
	g := Gap(P, pi, 3000, newRNG(1))
	near(t, "gap", g, 0.01441, 0.000005)
	near(t, "relaxation time", 1/g, 69.4, 0.05)
	same(t, "t_mix", MixingTime(Distance(P, pi, 100), 0.25), 50)
	near(t, "gap from the start", 114.0/4, 28.5, 0)
	near(t, "1/114", 1.0/114, 0.00877, 0.000005)
	near(t, "2/114", 2.0/114, 0.0175, 0.00005)
	near(t, "Cheeger lower", 1/(2*114.0*114.0)*1e5, 3.85, 0.005)
}

// TestTwoModes checks the Metropolis chain with two modes.
func TestTwoModes(t *testing.T) {
	P, pi := TwoModes(6)
	near(t, "ratio", pi[7]/pi[15], math.Exp(6), 1e-9)
	mass := 0.0
	for _, p := range pi[:15] {
		mass += p
	}
	near(t, "pi(A)", mass, 0.4998, 0.00005)
	phi := pi[14] * P[14][15] / mass
	near(t, "Phi(A)", phi*1e4, 4.115, 0.0005)
	near(t, "bottleneck", 1/(4*phi), 607.5, 0.05)
	g := Gap(P, pi, 200000, newRNG(1))
	near(t, "gap", g*1e4, 1.574, 0.0005)
	near(t, "t_rel", 1/g, 6352, 1)
	near(t, "spectral lower", (1/g-1)*math.Ln2, 4403, 1)
	// d(t) at t = 4431 and 4432.
	R, S := P, zero(31)
	for x := range S {
		S[x][x] = 1
	}
	for k := 4431; k > 0; k >>= 1 {
		if k&1 == 1 {
			S = Mul(S, R)
		}
		R = Mul(R, R)
	}
	worst := func(M Matrix) (d float64) {
		for x := range M {
			d = max(d, TV(M[x], pi))
		}
		return
	}
	if a, b := worst(S), worst(Mul(S, P)); a <= 0.25 || b > 0.25 {
		t.Errorf("d(4431) = %g, d(4432) = %g", a, b)
	}
}

// TestSmallChains checks numbers of the text and of the exercises for some small chains.
func TestSmallChains(t *testing.T) {
	P, pi := GraphWalk(16, func(x, y int) bool { return x != y })
	same(t, "t_mix of the complete graph", MixingTime(Distance(Lazy(P), pi, 10), 0.25), 2)
	near(t, "t_rel of the walk that always moves", 1/(1-math.Cos(math.Pi/21)), 89.5, 0.05)
	near(t, "t_rel of the lazy walk", 2/(1-math.Cos(2*math.Pi/21)), 45.0, 0.05)
	near(t, "test function on the cycle", 12.0/408, 0.0294, 0.00005)
	near(t, "depth 6", math.Exp(6)/2, 201.7, 0.05)
	// The binary tree of depth 4: the children of x are 2x+1 and 2x+2.
	P, pi = GraphWalk(31, func(x, y int) bool { return y == 2*x+1 || y == 2*x+2 || x == 2*y+1 || x == 2*y+2 })
	same(t, "t_mix of the tree", MixingTime(Distance(Lazy(P), pi, 200), 0.25), 69)
	near(t, "32 cards, 6 shuffles", Float(RiffleTV(32, 6)), 0.322, 0.0005)
	near(t, "32 cards, 7 shuffles", Float(RiffleTV(32, 7)), 0.164, 0.0005)
	near(t, "104 cards, 8 shuffles", Float(RiffleTV(104, 8)), 0.454, 0.0005)
	near(t, "104 cards, 9 shuffles", Float(RiffleTV(104, 9)), 0.237, 0.0005)
}
