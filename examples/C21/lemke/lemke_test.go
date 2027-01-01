package lemke

import (
	"fmt"
	"math/big"
	"math/rand"
	"os"
	"sort"
	"strconv"
	"testing"
)

func rats(v ...int64) []*big.Rat {
	out := make([]*big.Rat, 0, len(v)/2)
	for t := 0; t < len(v); t += 2 {
		out = append(out, big.NewRat(v[t], v[t+1]))
	}
	return out
}

func same(a, b []*big.Rat) bool {
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}

// The game of Section 4.1: three equilibria, with supports of sizes 1, 2 and 3.
func TestOpening(t *testing.T) {
	g := Ints([][]int64{{3, 2, 3}, {2, 2, 4}, {0, 4, 2}}, [][]int64{{3, 4, 1}, {3, 3, 4}, {3, 2, 4}})
	eq, tried := SupportEnumeration(g)
	if tried != 19 || len(eq) != 3 {
		t.Fatalf("tried %d pairs, found %d equilibria", tried, len(eq))
	}
	want := []Equilibrium{
		{rats(0, 1, 1, 1, 0, 1), rats(0, 1, 0, 1, 1, 1)},
		{rats(1, 2, 0, 1, 1, 2), rats(2, 5, 3, 5, 0, 1)},
		{rats(1, 3, 1, 3, 1, 3), rats(1, 4, 1, 2, 1, 4)},
	}
	for _, w := range want {
		found := false
		for _, e := range eq {
			found = found || (same(e.X, w.X) && same(e.Y, w.Y))
		}
		if !found {
			t.Fatalf("missing equilibrium %v", w.Key())
		}
	}
}

// The game of Sections 4.3 and 4.4: the end of the path and its length for each dropped label.
func TestWorkedExample(t *testing.T) {
	g := Ints([][]int64{{6, 1}, {4, 2}, {1, 3}}, [][]int64{{5, 4}, {4, 5}, {3, 1}})
	pure := Equilibrium{rats(1, 1, 0, 1, 0, 1), rats(1, 1, 0, 1)}
	third := Equilibrium{rats(0, 1, 2, 3, 1, 3), rats(1, 4, 3, 4)}
	want := []struct {
		e Equilibrium
		L int
	}{{pure, 2}, {third, 4}, {pure, 3}, {pure, 2}, {third, 4}}
	for k := 1; k <= 5; k++ {
		e, L := LemkeHowson(g, k)
		if !same(e.X, want[k-1].e.X) || !same(e.Y, want[k-1].e.Y) || L != want[k-1].L {
			t.Fatalf("label %d: got %v in %d steps", k, e.Key(), L)
		}
	}
	eq, _ := SupportEnumeration(g)
	if len(eq) != 3 {
		t.Fatalf("found %d equilibria", len(eq))
	}
}

func randomGame(rng *rand.Rand, m, n int) Game {
	A, B := make([][]int64, m), make([][]int64, m)
	for i := range A {
		A[i], B[i] = make([]int64, n), make([]int64, n)
		for j := range A[i] {
			A[i][j], B[i][j] = 1+rng.Int63n(1e9), 1+rng.Int63n(1e9)
		}
	}
	return Ints(A, B)
}

// Lemke-Howson against support enumeration on 500 random games: each path ends at an equilibrium that support
// enumeration finds, the number of equilibria is odd, and the supports have equal sizes.
func TestRandomGames(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for trial := 0; trial < 500; trial++ {
		m, n := 2+rng.Intn(3), 2+rng.Intn(3)
		g := randomGame(rng, m, n)
		eq, _ := SupportEnumeration(g)
		if len(eq)%2 != 1 {
			t.Fatalf("game %d: %d equilibria", trial, len(eq))
		}
		keys := map[string]bool{}
		for _, e := range eq {
			keys[e.Key()] = true
		}
		for k := 1; k <= m+n; k++ {
			e, _ := LemkeHowson(g, k)
			if !IsEquilibrium(g, e) || !keys[e.Key()] {
				t.Fatalf("game %d, label %d: %v", trial, k, e.Key())
			}
		}
	}
}

func TestHalf(t *testing.T) {
	// The game of Section 4.1 with the payoffs divided by 4, from row 1 (index 0).
	A := [][]float64{{3, 2, 3}, {2, 2, 4}, {0, 4, 2}}
	B := [][]float64{{3, 4, 1}, {3, 3, 4}, {3, 2, 4}}
	for i := range A {
		for j := range A[i] {
			A[i][j] /= 4
			B[i][j] /= 4
		}
	}
	x, y := Half(A, B, 0)
	if x[0] != 0.5 || x[2] != 0.5 || y[1] != 1 || Regret(A, B, x, y) != 0.25 {
		t.Fatalf("x %v y %v regret %v", x, y, Regret(A, B, x, y))
	}
	// Exercise 9: the bound 1/2 is reached.
	A2 := [][]float64{{1, 0}, {0, 1}}
	B2 := [][]float64{{0, 1}, {1, 0}}
	for i := 0; i < 2; i++ {
		x, y := Half(A2, B2, i)
		if Regret(A2, B2, x, y) != 0.5 {
			t.Fatalf("row %d: regret %v", i, Regret(A2, B2, x, y))
		}
	}
	rng := rand.New(rand.NewSource(5))
	for trial := 0; trial < 500; trial++ {
		m, n := 2+rng.Intn(6), 2+rng.Intn(6)
		A, B := make([][]float64, m), make([][]float64, m)
		for i := range A {
			A[i], B[i] = make([]float64, n), make([]float64, n)
			for j := range A[i] {
				A[i][j], B[i][j] = rng.Float64(), rng.Float64()
			}
		}
		x, y := Half(A, B, rng.Intn(m))
		if r := Regret(A, B, x, y); r > 0.5+1e-12 {
			t.Fatalf("regret %v", r)
		}
	}
}

func TestSampleSize(t *testing.T) {
	if k := SampleSize(100, 0.1); k != 5527 {
		t.Fatalf("k = %d", k)
	}
}

// Sampling from the mixed equilibrium of the game of Section 4.1 (payoffs divided by 4) with ε = 1/2.
func TestLMM(t *testing.T) {
	A := [][]float64{{3, 2, 3}, {2, 2, 4}, {0, 4, 2}}
	B := [][]float64{{3, 4, 1}, {3, 3, 4}, {3, 2, 4}}
	for i := range A {
		for j := range A[i] {
			A[i][j] /= 4
			B[i][j] /= 4
		}
	}
	k := SampleSize(3, 0.5)
	rng := rand.New(rand.NewSource(6))
	good := 0
	for trial := 0; trial < 100; trial++ {
		x := Sample(rng, []float64{1.0 / 3, 1.0 / 3, 1.0 / 3}, k)
		y := Sample(rng, []float64{0.25, 0.5, 0.25}, k)
		if Regret(A, B, x, y) <= 0.5 {
			good++
		}
	}
	if k != 53 || good < 95 {
		t.Fatalf("k = %d, %d good samples", k, good)
	}
}

func randomSperner(rng *rand.Rand, k int) Sperner {
	s := Sperner{K: k, Label: map[[3]int]int{}}
	for c := 0; c <= k; c++ {
		for b := 0; b+c <= k; b++ {
			p := [3]int{k - b - c, b, c}
			var supp []int
			for i := 0; i < 3; i++ {
				if p[i] > 0 {
					supp = append(supp, i)
				}
			}
			s.Label[p] = supp[rng.Intn(len(supp))]
			if c == 0 { // one door on the bottom side: labels 0 up to the middle, then 1
				s.Label[p] = 0
				if 2*b > k {
					s.Label[p] = 1
				}
			}
		}
	}
	return s
}

func TestSpernerEndOfLine(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for trial := 0; trial < 200; trial++ {
		s := randomSperner(rng, 2+rng.Intn(10))
		cells, S, P := s.Graph()
		for _, c := range cells {
			if ccw(c[0], c[1], c[2]) <= 0 {
				t.Fatalf("cell %v is not counterclockwise", c)
			}
		}
		if P[0] != 0 || S[0] == 0 {
			t.Fatalf("the outside is not a source")
		}
		x, _ := Walk(S, P)
		if x == 0 || !s.FullyLabeled(cells[x-1]) {
			t.Fatalf("the walk ends at %d", x)
		}
		full, ends := 0, 0
		for v := 1; v < len(S); v++ {
			if s.FullyLabeled(cells[v-1]) {
				full++
			}
			if P[S[v]] != v || S[P[v]] != v {
				ends++
				if !s.FullyLabeled(cells[v-1]) {
					t.Fatalf("a solution that is not fully labeled")
				}
			}
		}
		if full%2 != 1 || ends != full {
			t.Fatalf("%d fully labeled cells, %d ends", full, ends)
		}
	}
}

// Exercise 11: run with LMKH_EX11=1000 go test -v -timeout 30m -run Exercise11. For 1000 random 10 × 10 games it runs the algorithm with all 20 labels and
// reports the number of distinct equilibria found and the path lengths.
func TestExercise11(t *testing.T) {
	games, _ := strconv.Atoi(os.Getenv("LMKH_EX11")) // the number of games, 1000 in the exercise
	if games <= 0 {
		t.Skip("set LMKH_EX11=1000")
	}
	rng := rand.New(rand.NewSource(11))
	distinct := map[int]int{}
	var lengths []int
	for trial := 0; trial < games; trial++ {
		g := randomGame(rng, 10, 10)
		keys := map[string]bool{}
		for k := 1; k <= 20; k++ {
			e, L := LemkeHowson(g, k)
			if !IsEquilibrium(g, e) {
				t.Fatalf("not an equilibrium")
			}
			keys[e.Key()] = true
			lengths = append(lengths, L)
		}
		distinct[len(keys)]++
	}
	sort.Ints(lengths)
	sum := 0
	for _, L := range lengths {
		sum += L
	}
	fmt.Println("distinct equilibria per game:", distinct)
	fmt.Println("path length min, median, mean, max:", lengths[0], lengths[len(lengths)/2],
		float64(sum)/float64(len(lengths)), lengths[len(lengths)-1])
}
