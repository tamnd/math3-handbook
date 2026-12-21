package derandom

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func randomGraph(n int, p float64, rng *rand.Rand) [][2]int {
	var edges [][2]int
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if rng.Float64() < p {
				edges = append(edges, [2]int{u, v})
			}
		}
	}
	return edges
}

// On 1000 random graphs, MaxCut and EnumerationCut cut at least half the
// edges, and MaxCut reports the true size of its cut.
func TestCutHalf(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 1))
	for trial := 0; trial < 1000; trial++ {
		n := rng.IntN(30)
		edges := randomGraph(n, rng.Float64(), rng)
		side, cut, err := MaxCut(n, edges)
		if err != nil {
			t.Fatal(err)
		}
		if len(side) != n || cut != cutSize(side, edges) || 2*cut < len(edges) {
			t.Fatalf("MaxCut n=%d m=%d: cut %d", n, len(edges), cut)
		}
		eside, ecut, err := EnumerationCut(n, edges)
		if err != nil {
			t.Fatal(err)
		}
		if len(eside) != n || ecut != cutSize(eside, edges) || 2*ecut < len(edges) {
			t.Fatalf("EnumerationCut n=%d m=%d: cut %d", n, len(edges), ecut)
		}
	}
}

// On the 5-cycle the sides are 0, 1, 0, 1, 0 and the cut has 4 edges.
func TestMaxCutCycle(t *testing.T) {
	edges := [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}}
	side, cut, err := MaxCut(5, edges)
	if err != nil || cut != 4 {
		t.Fatalf("cut %d, err %v", cut, err)
	}
	want := []int{0, 1, 0, 1, 0}
	for v := range want {
		if side[v] != want[v] {
			t.Fatalf("sides %v, want %v", side, want)
		}
	}
}

// The empty graph gives an empty cut, and bad input gives an error.
func TestCutEdges(t *testing.T) {
	if side, cut, err := MaxCut(0, nil); err != nil || cut != 0 || len(side) != 0 {
		t.Errorf("empty graph: %v %d %v", side, cut, err)
	}
	if _, cut, err := EnumerationCut(0, nil); err != nil || cut != 0 {
		t.Errorf("empty graph: %d %v", cut, err)
	}
	bad := []struct {
		n     int
		edges [][2]int
	}{{-1, nil}, {2, [][2]int{{0, 2}}}, {2, [][2]int{{-1, 0}}}, {2, [][2]int{{1, 1}}}}
	for _, b := range bad {
		if _, _, err := MaxCut(b.n, b.edges); err == nil {
			t.Errorf("MaxCut(%d, %v) gives no error", b.n, b.edges)
		}
		if _, _, err := EnumerationCut(b.n, b.edges); err == nil {
			t.Errorf("EnumerationCut(%d, %v) gives no error", b.n, b.edges)
		}
	}
}

// The mean of a uniform random assignment times 2^L, for L the longest clause.
func scaledMean(clauses [][]int) *big.Int {
	L := 0
	for _, c := range clauses {
		L = max(L, len(c))
	}
	s := new(big.Int)
	for _, c := range clauses {
		s.Add(s, new(big.Int).Lsh(big.NewInt(1), uint(L)))
		s.Sub(s, new(big.Int).Lsh(big.NewInt(1), uint(L-len(c))))
	}
	return s
}

// On random formulas, with clauses of 1 to 5 distinct variables, MaxSat
// satisfies at least the mean number of clauses, exactly in rationals;
// for 3-SAT this is at least 7/8 of the clauses.
func TestMaxSatMean(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 2))
	for trial := 0; trial < 500; trial++ {
		n := 5 + rng.IntN(20)
		m := rng.IntN(80)
		fixed := trial%2 == 0
		clauses := make([][]int, m)
		L := 0
		for i := range clauses {
			k := 3
			if !fixed {
				k = 1 + rng.IntN(5)
			}
			for _, v := range rng.Perm(n)[:k] {
				lit := v + 1
				if rng.IntN(2) == 0 {
					lit = -lit
				}
				clauses[i] = append(clauses[i], lit)
			}
			L = max(L, k)
		}
		value, sat, err := MaxSat(n, clauses)
		if err != nil {
			t.Fatal(err)
		}
		if sat != satisfied(value, clauses) {
			t.Fatalf("reported %d, true %d", sat, satisfied(value, clauses))
		}
		lhs := new(big.Int).Lsh(big.NewInt(int64(sat)), uint(L))
		if lhs.Cmp(scaledMean(clauses)) < 0 {
			t.Fatalf("n=%d m=%d: %d satisfied, below the mean", n, m, sat)
		}
		if fixed && 8*sat < 7*m {
			t.Fatalf("3-SAT n=%d m=%d: %d satisfied", n, m, sat)
		}
	}
}

// An empty clause is never satisfied, and bad literals give an error.
func TestMaxSatEdges(t *testing.T) {
	if _, sat, err := MaxSat(2, [][]int{{}, {1, -2}}); err != nil || sat != 1 {
		t.Errorf("empty clause: %d %v", sat, err)
	}
	if _, sat, err := MaxSat(0, nil); err != nil || sat != 0 {
		t.Errorf("no clause: %d %v", sat, err)
	}
	for _, c := range [][][]int{{{0}}, {{3}}, {{-3}}, {{1, -1}}, {{2, 2}}, {{math.MinInt}}} {
		if _, _, err := MaxSat(2, c); err == nil {
			t.Errorf("MaxSat(2, %v) gives no error", c)
		}
	}
	if _, _, err := MaxSat(-1, nil); err == nil {
		t.Error("n < 0 gives no error")
	}
}

func randomMaker(rng *rand.Rand) func([]int) int {
	return func(owner []int) int {
		var free []int
		for x, o := range owner {
			if o == Free {
				free = append(free, x)
			}
		}
		return free[rng.IntN(len(free))]
	}
}

// greedyMaker takes the point that Breaker would take: the point of most weight.
func greedyMaker(sets [][]int) func([]int) int {
	return func(owner []int) int {
		y, _ := BreakerMove(owner, sets)
		return y
	}
}

// On random boards with sum of 2^(-|A|) less than 1/2 (exact), Breaker
// never loses against a random Maker and against a greedy Maker.
func TestBreakerWins(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 3))
	half := big.NewRat(1, 2)
	boards := 0
	for boards < 300 {
		points := 4 + rng.IntN(20)
		var sets [][]int
		sum := new(big.Rat)
		for i := rng.IntN(40); i > 0; i-- {
			k := 1 + rng.IntN(min(points, 8))
			sets = append(sets, rng.Perm(points)[:k])
			sum.Add(sum, big.NewRat(1, int64(1)<<k))
		}
		if sum.Cmp(half) >= 0 {
			continue
		}
		boards++
		for _, maker := range []func([]int) int{randomMaker(rng), greedyMaker(sets)} {
			won, err := PlayGame(points, sets, maker)
			if err != nil {
				t.Fatal(err)
			}
			if won {
				t.Fatalf("Maker wins on %d points with sets %v", points, sets)
			}
		}
	}
}

// With the sets {0, 1} and {0, 2} the sum is 1/2, and Maker wins by taking 0
// first: the hypothesis of the theorem cannot be weakened to <= 1/2.
func TestBreakerTight(t *testing.T) {
	sets := [][]int{{0, 1}, {0, 2}}
	maker := func(owner []int) int {
		if owner[0] == Free {
			return 0
		}
		for x, o := range owner {
			if o == Free {
				return x
			}
		}
		return -1
	}
	won, err := PlayGame(3, sets, maker)
	if err != nil || !won {
		t.Fatalf("won %v, err %v", won, err)
	}
}

// The weights of BreakerMove: point 2 lies in two sets with one free point
// each, so it outweighs point 0; a full board gives -1; bad input gives an error.
func TestBreakerMove(t *testing.T) {
	owner := []int{Free, Maker, Free, Maker, Free}
	sets := [][]int{{0, 4}, {1, 2}, {2, 3}, {0, 1, 4}}
	y, err := BreakerMove(owner, sets)
	if err != nil || y != 2 {
		t.Errorf("move %d, err %v", y, err)
	}
	y, err = BreakerMove([]int{Maker, Breaker}, sets[:0])
	if err != nil || y != -1 {
		t.Errorf("full board: move %d, err %v", y, err)
	}
	if _, err := BreakerMove([]int{3}, nil); err == nil {
		t.Error("bad owner gives no error")
	}
	if _, err := BreakerMove([]int{Free}, [][]int{{1}}); err == nil {
		t.Error("point out of range gives no error")
	}
	if _, err := BreakerMove([]int{Free, Free}, [][]int{{1, 1}}); err == nil {
		t.Error("repeated point gives no error")
	}
	if _, err := PlayGame(-1, nil, randomMaker(rand.New(rand.NewPCG(1, 1)))); err == nil {
		t.Error("points < 0 gives no error")
	}
	if _, err := PlayGame(2, nil, nil); err == nil {
		t.Error("nil Maker gives no error")
	}
	if _, err := PlayGame(2, nil, func([]int) int { return 5 }); err == nil {
		t.Error("a bad Maker move gives no error")
	}
}

// The space for p = 7 and k = 3 has 343 rows, and each triple of distinct
// coordinates takes each of the 343 triples of values in exactly one row.
func TestPolySpaceThreeWise(t *testing.T) {
	space, err := PolySpace(7, 3)
	if err != nil {
		t.Fatal(err)
	}
	if len(space) != 343 {
		t.Fatalf("%d rows", len(space))
	}
	for a := 0; a < 7; a++ {
		for b := a + 1; b < 7; b++ {
			for c := b + 1; c < 7; c++ {
				var count [343]int
				for _, row := range space {
					count[49*row[a]+7*row[b]+row[c]]++
				}
				for i, k := range count {
					if k != 1 {
						t.Fatalf("coordinates %d %d %d: values %d appear %d times", a, b, c, i, k)
					}
				}
			}
		}
	}
}

// The space for p = 7 and k = 3 is not 4-wise independent: 343 rows cannot
// take all 2401 quadruples of values.
func TestPolySpaceNotFourWise(t *testing.T) {
	space, _ := PolySpace(7, 3)
	seen := map[[4]int]bool{}
	for _, row := range space {
		seen[[4]int{row[0], row[1], row[2], row[3]}] = true
	}
	if len(seen) != 343 {
		t.Fatalf("%d quadruples", len(seen))
	}
}

// Small cases and refused input: k = 1 gives constant rows, k = p = 2 gives
// all four functions on two points, and bad p or k gives an error.
func TestPolySpaceEdges(t *testing.T) {
	space, err := PolySpace(5, 1)
	if err != nil || len(space) != 5 || space[3][0] != 3 || space[3][4] != 3 {
		t.Errorf("p=5 k=1: %v %v", space, err)
	}
	space, err = PolySpace(2, 2)
	if err != nil || len(space) != 4 {
		t.Fatalf("p=2 k=2: %v %v", space, err)
	}
	seen := map[[2]int]bool{}
	for _, row := range space {
		seen[[2]int{row[0], row[1]}] = true
	}
	if len(seen) != 4 {
		t.Errorf("p=2 k=2 gives %d pairs", len(seen))
	}
	for _, c := range [][2]int{{1, 1}, {4, 2}, {0, 1}, {-3, 1}, {5, 0}, {5, 6}, {3, -1}, {1031, 3}} {
		if _, err := PolySpace(c[0], c[1]); err == nil {
			t.Errorf("PolySpace(%d, %d) gives no error", c[0], c[1])
		}
	}
}
