package discrepancy

import (
	"math"
	"math/rand/v2"
	"testing"
)

func isColoring(x []int, n int) bool {
	if len(x) != n {
		return false
	}
	for _, v := range x {
		if v != 1 && v != -1 {
			return false
		}
	}
	return true
}

func TestDiscSmall(t *testing.T) {
	// Three sets of 4 points; the coloring (+1, -1, -1, +1) gives the sums 0, -2 and 1.
	s := &System{N: 4, Sets: [][]int{{0, 1}, {1, 2}, {0, 2, 3}}}
	x := []int{1, -1, -1, 1}
	want := []int{0, -2, 1}
	for i, set := range s.Sets {
		if got := SetSum(set, x); got != want[i] {
			t.Fatalf("x(S_%d) = %d, want %d", i, got, want[i])
		}
	}
	if d := s.Disc(x); d != 2 {
		t.Fatalf("Disc = %d, want 2", d)
	}
	if tt := s.MaxDegree(); tt != 2 {
		t.Fatalf("MaxDegree = %d, want 2", tt)
	}
}

func TestEdgeInputs(t *testing.T) {
	empty := &System{N: 0}
	if d := empty.Disc(nil); d != 0 {
		t.Fatalf("Disc of the empty system = %d, want 0", d)
	}
	if empty.MaxDegree() != 0 || RandomBound(0, 0) != 0 || RandomBound(5, 0) != 0 {
		t.Fatal("the empty system needs degree 0 and bound 0")
	}
	rng := rand.New(rand.NewPCG(1, 2))
	if s := RandomSystem(-3, -2, 2, rng); s.N != 0 || len(s.Sets) != 0 {
		t.Fatalf("RandomSystem(-3, -2) = %v, want the empty system", s)
	}
	if x := RandomColoring(-1, rng); len(x) != 0 {
		t.Fatalf("RandomColoring(-1) has length %d", len(x))
	}
	if x, ok := ColorRandom(&System{N: 3}, 0, rng); x != nil || ok {
		t.Fatal("ColorRandom with 0 tries must give nil and false")
	}
	if x, ok := ColorRandom(&System{N: 3}, 1, rng); !ok || !isColoring(x, 3) {
		t.Fatal("a system with no sets is balanced by every coloring")
	}
	if Sylvester(-1) != nil || Sylvester(13) != nil {
		t.Fatal("Sylvester must refuse k < 0 and k > 12")
	}
	if _, _, err := ExactDisc(&System{N: 25}); err != ErrTooLarge {
		t.Fatal("ExactDisc must refuse 25 points")
	}
	if _, err := PartialSearch(&System{N: 21}, 1); err != ErrTooLarge {
		t.Fatal("PartialSearch must refuse 21 points")
	}
	if _, err := PartialSearch(&System{N: 3}, 0); err == nil {
		t.Fatal("PartialSearch must refuse delta = 0")
	}
	if y, err := PartialSearch(&System{N: 0}, 1); err != nil || len(y) != 0 {
		t.Fatal("PartialSearch on 0 points must give the empty partial coloring")
	}
	if x := BeckFiala(empty); len(x) != 0 {
		t.Fatal("BeckFiala on 0 points must give the empty coloring")
	}
	// Points in no set: the floating coloring still ends at a full coloring.
	if x := BeckFiala(&System{N: 3, Sets: [][]int{{}}}); !isColoring(x, 3) {
		t.Fatalf("BeckFiala with an empty set gave %v", x)
	}
	if x := Greedy(empty); len(x) != 0 {
		t.Fatal("Greedy on 0 points must give the empty coloring")
	}
	if _, _, ok := Walk(empty, 0, 1, rng, 10); ok {
		t.Fatal("Walk must refuse delta = 0")
	}
	if _, _, ok := Walk(empty, 1, -1, rng, 10); ok {
		t.Fatal("Walk must refuse gamma < 0")
	}
	if x, _, ok := Walk(empty, 1, 0.1, rng, 10); !ok || len(x) != 0 {
		t.Fatal("Walk on 0 points must give the empty coloring")
	}
	if p := Progressions(0); p.N != 0 || len(p.Sets) != 0 {
		t.Fatal("Progressions(0) must be empty")
	}
}

func TestRandomBound(t *testing.T) {
	// The bound for n = m = 100 is sqrt(200 ln 200) = 32.55...
	if b := RandomBound(100, 100); math.Abs(b-math.Sqrt(200*math.Log(200))) > 1e-12 || b < 32.5 || b > 32.6 {
		t.Fatalf("RandomBound(100, 100) = %v", b)
	}
	// On 20 random systems of 100 sets of 100 points, ColorRandom finds a coloring within the bound.
	for seed := uint64(1); seed <= 20; seed++ {
		rng := rand.New(rand.NewPCG(seed, 7))
		s := RandomSystem(100, 100, 0.5, rng)
		x, ok := ColorRandom(s, 100, rng)
		if !ok || !isColoring(x, 100) || float64(s.Disc(x)) > RandomBound(100, 100) {
			t.Fatalf("seed %d: ColorRandom failed, disc %d", seed, s.Disc(x))
		}
	}
}

func TestHadamard16(t *testing.T) {
	h := Sylvester(4)
	n := len(h)
	if n != 16 {
		t.Fatalf("Sylvester(4) has order %d", n)
	}
	// H^T H = 16 I, and the first column is all ones.
	for i := 0; i < n; i++ {
		if h[i][0] != 1 {
			t.Fatalf("H[%d][0] = %d", i, h[i][0])
		}
		for j := 0; j < n; j++ {
			d := 0
			for k := 0; k < n; k++ {
				d += h[k][i] * h[k][j]
			}
			want := 0
			if i == j {
				want = n
			}
			if d != want {
				t.Fatalf("(H^T H)[%d][%d] = %d, want %d", i, j, d, want)
			}
		}
	}
	// thm:dsc-hadamard-lower gives disc >= sqrt(16)/2 = 2, more than the 1.5 of the plan; the search finds 2.
	d, x, err := ExactDisc(HadamardSystem(h))
	if err != nil || d != 2 || !isColoring(x, n) || HadamardSystem(h).Disc(x) != 2 {
		t.Fatalf("the discrepancy of the Hadamard sets of order 16 is %d, want 2", d)
	}
}

func TestPartialSearch(t *testing.T) {
	// 16 random sets of 16 points. With delta = 4 sqrt(16 ln 2), the hypothesis of thm:dsc-partial-coloring
	// holds (m = n), so y has at least 16/10 nonzero points, that is at least 2, and every |y(S)| < delta.
	for seed := uint64(1); seed <= 5; seed++ {
		s := RandomSystem(16, 16, 0.5, rand.New(rand.NewPCG(seed, 3)))
		for _, delta := range []float64{4 * math.Sqrt(16*math.Log(2)), 3, 1.5} {
			y, err := PartialSearch(s, delta)
			if err != nil {
				t.Fatal(err)
			}
			nz := 0
			for _, v := range y {
				if v < -1 || v > 1 {
					t.Fatalf("y has the entry %d", v)
				}
				if v != 0 {
					nz++
				}
			}
			if float64(s.Disc(y)) >= delta {
				t.Fatalf("seed %d, delta %.2f: a set sum %d is not below delta", seed, delta, s.Disc(y))
			}
			if delta > 13 && nz < 2 {
				t.Fatalf("seed %d: only %d nonzero points", seed, nz)
			}
		}
	}
}

func TestBeckFiala(t *testing.T) {
	// 100 random systems of 30 sets of 30 points with p = 0.1; each needs a coloring with disc <= 2t - 1.
	for seed := uint64(1); seed <= 100; seed++ {
		s := RandomSystem(30, 30, 0.1, rand.New(rand.NewPCG(seed, 5)))
		x := BeckFiala(s)
		tt := s.MaxDegree()
		if !isColoring(x, 30) {
			t.Fatalf("seed %d: %v is not a coloring", seed, x)
		}
		if tt >= 1 && s.Disc(x) > 2*tt-1 {
			t.Fatalf("seed %d: disc %d > 2t - 1 = %d", seed, s.Disc(x), 2*tt-1)
		}
	}
}

func TestGreedy(t *testing.T) {
	// Greedy gives a coloring, and on small systems it never beats the exact discrepancy.
	for seed := uint64(1); seed <= 10; seed++ {
		s := RandomSystem(12, 12, 0.5, rand.New(rand.NewPCG(seed, 11)))
		x := Greedy(s)
		d, _, _ := ExactDisc(s)
		if !isColoring(x, 12) || s.Disc(x) < d {
			t.Fatalf("seed %d: greedy disc %d, exact %d", seed, s.Disc(x), d)
		}
	}
}

func TestWalk(t *testing.T) {
	// The walk ends at a full coloring, and every set sum is at most the last bound.
	for seed := uint64(1); seed <= 10; seed++ {
		rng := rand.New(rand.NewPCG(seed, 13))
		s := RandomSystem(50, 50, 0.5, rng)
		delta := math.Sqrt(50)
		x, bound, ok := Walk(s, delta, 0.1, rng, 100000)
		if !ok || !isColoring(x, 50) {
			t.Fatalf("seed %d: the walk did not end at a full coloring", seed)
		}
		if float64(s.Disc(x)) > bound+1e-6 || bound < delta {
			t.Fatalf("seed %d: disc %d, bound %.2f", seed, s.Disc(x), bound)
		}
	}
}

func TestProgressions(t *testing.T) {
	// [4] has 13 progressions and [5] has 22, all distinct as sets.
	for _, c := range []struct{ n, want int }{{4, 13}, {5, 22}} {
		p := Progressions(c.n)
		if len(p.Sets) != c.want {
			t.Fatalf("Progressions(%d) has %d sets, want %d", c.n, len(p.Sets), c.want)
		}
		seen := map[string]bool{}
		for _, set := range p.Sets {
			k := ""
			for _, j := range set {
				k += string(rune('a' + j))
			}
			if seen[k] {
				t.Fatalf("the progression %v appears twice", set)
			}
			seen[k] = true
		}
	}
	// The alternating coloring of [8] has the progression {0, 2, 4, 6} with sum 4.
	x := []int{1, -1, 1, -1, 1, -1, 1, -1}
	if d := Progressions(8).Disc(x); d != 4 {
		t.Fatalf("disc of the alternating coloring = %d, want 4", d)
	}
}

func TestInvalid(t *testing.T) {
	bad := []*System{{N: -1}, {N: 3, Sets: [][]int{{0, 3}}}, {N: 3, Sets: [][]int{{-1}}}}
	for _, s := range bad {
		if _, _, err := ExactDisc(s); err != ErrInvalid {
			t.Fatalf("ExactDisc(%v): want ErrInvalid, got %v", s, err)
		}
		if _, err := PartialSearch(s, 1); err != ErrInvalid {
			t.Fatalf("PartialSearch(%v): want ErrInvalid, got %v", s, err)
		}
		if _, _, ok := Walk(s, 1, 0.1, rand.New(rand.NewPCG(1, 1)), 10); ok {
			t.Fatalf("Walk(%v): want false", s)
		}
		for _, f := range []func(*System) []int{BeckFiala, Greedy} {
			func() {
				defer func() {
					if recover() != ErrInvalid {
						t.Fatalf("%v: want a panic with ErrInvalid", s)
					}
				}()
				f(s)
			}()
		}
	}
	if (&System{N: 0}).Valid() != nil {
		t.Fatal("the empty system is valid")
	}
}
