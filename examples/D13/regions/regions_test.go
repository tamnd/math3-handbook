package regions

import (
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/arrangement"
)

func hyp(a []int64, b int64) arrangement.Hyperplane {
	h, err := arrangement.NewHyperplane(a, b)
	if err != nil {
		panic(err)
	}
	return h
}

// random makes an arrangement of up to m hyperplanes in Q^n with small integer coefficients. With size 1 many
// hyperplanes are parallel. If flat is true, the last coordinate never occurs, so the arrangement is not essential.
func random(r *rand.Rand, n, m, size int, flat bool) arrangement.Arr {
	var hs []arrangement.Hyperplane
	for len(hs) < m {
		a := make([]int64, n)
		zero := true
		for i := range a {
			if flat && i == n-1 && n > 1 {
				continue
			}
			a[i] = int64(r.IntN(2*size+1) - size)
			if a[i] != 0 {
				zero = false
			}
		}
		if !zero {
			hs = append(hs, hyp(a, int64(r.IntN(2*size+1)-size)))
		}
	}
	return arrangement.New(n, hs)
}

func pow(b, e int64) int64 {
	p := int64(1)
	for range e {
		p *= b
	}
	return p
}

func sgn(k int) int64 {
	if k%2 == 0 {
		return 1
	}
	return -1
}

// zaslavsky returns (-1)^n χ(-1) and (-1)^rank χ(1).
func zaslavsky(a arrangement.Arr) (int64, int64) {
	chi := a.CharMobius()
	return sgn(a.N) * chi.Eval(-1), sgn(a.Rank()) * chi.Eval(1)
}

func hasParallel(a arrangement.Arr) bool {
	for i := range a.H {
		for j := range i {
			if arrangement.Rank([][]*big.Rat{a.H[i].A, a.H[j].A}) == 1 {
				return true
			}
		}
	}
	return false
}

// Zaslavsky's theorem on 300 random arrangements in dimensions 1, 2 and 3, with parallel hyperplanes and
// arrangements that are not essential among them.
func TestZaslavsky(t *testing.T) {
	r := rand.New(rand.NewPCG(13, 2026))
	par, flat := 0, 0
	for trial := range 300 {
		n := 1 + trial%3
		a := random(r, n, r.IntN(7), 1+trial%2, trial%5 == 0)
		R, B := Counts(a)
		wr, wb := zaslavsky(a)
		if int64(R) != wr || int64(B) != wb {
			t.Fatalf("%v: regions %d bounded %d, formula %d %d", a.Key(), R, B, wr, wb)
		}
		if hasParallel(a) {
			par++
		}
		if a.Rank() < n {
			flat++
		}
	}
	if par < 30 || flat < 30 {
		t.Fatalf("too few special cases: %d parallel, %d not essential", par, flat)
	}
}

// The recursion of Lemma lem:zsl-recursion for each hyperplane of random arrangements, and the rank of the restriction is rank A - 1.
func TestRecursion(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 13))
	same, drop := 0, 0
	for trial := range 150 {
		n := 1 + trial%3
		a := random(r, n, 1+r.IntN(6), 1+trial%2, trial%4 == 0)
		R, B := Counts(a)
		for k := range a.H {
			d, res := a.Delete(k), a.Restrict(k)
			R1, B1 := Counts(d)
			R2, B2 := Counts(res)
			if R != R1+R2 {
				t.Fatalf("regions %d != %d + %d", R, R1, R2)
			}
			if res.Rank() != a.Rank()-1 {
				t.Fatalf("rank of the restriction %d, rank %d", res.Rank(), a.Rank())
			}
			if d.Rank() == a.Rank() {
				same++
				if B != B1+B2 {
					t.Fatalf("bounded %d != %d + %d", B, B1, B2)
				}
			} else {
				drop++
				if B != 0 || B1 != B2 {
					t.Fatalf("rank drops, bounded %d, %d, %d", B, B1, B2)
				}
			}
		}
	}
	if same == 0 || drop == 0 {
		t.Fatal("a case of the recursion did not occur")
	}
}

func binom(n, k int64) int64 {
	if k < 0 || n < 0 || k > n {
		return 0
	}
	c := int64(1)
	for i := int64(1); i <= k; i++ {
		c = c * (n - k + i) / i
	}
	return c
}

// General position: R is the sum of C(m, i) for i <= n, and B = C(m-1, n) for m >= 1.
func TestGeneralPosition(t *testing.T) {
	// the hyperplanes x . (1, k, k^2, ...) = k^n + k for k = 1, 2, ... are in general position
	for n := 1; n <= 3; n++ {
		for m := 0; m <= 6; m++ {
			var hs []arrangement.Hyperplane
			for k := int64(1); k <= int64(m); k++ {
				a := make([]int64, n)
				for i := range a {
					a[i] = pow(k, int64(i))
				}
				hs = append(hs, hyp(a, pow(k, int64(n))+3*k*k))
			}
			a := arrangement.New(n, hs)
			R, B := Counts(a)
			var want int64
			for i := 0; i <= n; i++ {
				want += binom(int64(m), int64(i))
			}
			wantB := binom(int64(m-1), int64(n))
			if m == 0 {
				wantB = 1
			}
			if int64(R) != want || int64(B) != wantB {
				t.Fatalf("n=%d m=%d: %d %d, want %d %d", n, m, R, B, want, wantB)
			}
			if n == 3 && m == 5 && (R != 26 || B != 4) {
				t.Fatal("five planes")
			}
		}
	}
	// the planes of the text: k^2 x + k y + z = k^3 for k = 1, ..., 5
	var hs []arrangement.Hyperplane
	for k := int64(1); k <= 5; k++ {
		hs = append(hs, hyp([]int64{k * k, k, 1}, k*k*k))
	}
	if R, B := Counts(arrangement.New(3, hs)); R != 26 || B != 4 {
		t.Fatalf("five planes of the text: %d %d", R, B)
	}
}

func lines(eqs ...[3]int64) arrangement.Arr {
	var hs []arrangement.Hyperplane
	for _, e := range eqs {
		hs = append(hs, hyp([]int64{e[0], e[1]}, e[2]))
	}
	return arrangement.New(2, hs)
}

// The numbers of the chapter: Section 13.1, the table of Section 13.4 and the computing exercise.
func TestCounts(t *testing.T) {
	cases := []struct {
		name string
		a    arrangement.Arr
		r, b int
	}{
		{"three lines", lines([3]int64{1, 0, 0}, [3]int64{0, 1, 0}, [3]int64{1, 1, 1}), 7, 1},
		{"three lines through 0", lines([3]int64{1, 0, 0}, [3]int64{0, 1, 0}, [3]int64{1, 1, 0}), 6, 0},
		{"square", lines([3]int64{1, 0, 0}, [3]int64{1, 0, 1}, [3]int64{0, 1, 0}, [3]int64{0, 1, 1}), 9, 1},
		{"empty in Q^2", arrangement.New(2, nil), 1, 1},
		{"coordinate 3", arrangement.Coordinate(3), 8, 0},
		{"braid 3", arrangement.Braid(3), 6, 0},
		{"braid 4", arrangement.Braid(4), 24, 0},
		{"Shi 3", arrangement.Shi(3), 16, 4},
		{"Shi 4", arrangement.Shi(4), 125, 27},
		{"Catalan 3", arrangement.Catalan(3), 30, 12},
		{"Linial 3", arrangement.Linial(3), 7, 1},
		{"semiorder 3", arrangement.Semiorder(3), 19, 7},
		{"Linial 4", arrangement.Linial(4), 36, 4},
		{"semiorder 4", arrangement.Semiorder(4), 183, 61},
		{"coordinate 4", arrangement.Coordinate(4), 16, 0},
		{"type B 2", arrangement.TypeB(2), 8, 0},
		{"type B 3", arrangement.TypeB(3), 48, 0},
		{"parallel", arrangement.Parallel(2, 3), 4, 2},
	}
	for _, c := range cases {
		R, B := Counts(c.a)
		if R != c.r || B != c.b {
			t.Errorf("%s: %d regions, %d relatively bounded; want %d, %d", c.name, R, B, c.r, c.b)
		}
		if wr, wb := zaslavsky(c.a); int64(R) != wr || int64(B) != wb {
			t.Errorf("%s: formula %d %d", c.name, wr, wb)
		}
	}
	// Catalan: n! C_n regions, (2n-2)!/(n-1)! bounded ones
	for n, want := range map[int][2]int{2: {4, 2}, 3: {30, 12}, 4: {336, 120}} {
		if R, B := Counts(arrangement.Catalan(n)); R != want[0] || B != want[1] {
			t.Errorf("Catalan %d: %d %d", n, R, B)
		}
	}
}

// mobius returns μ(x, y) on the intersection poset.
func mobius(P *arrangement.Poset) func(x, y int) int64 {
	memo := map[[2]int]int64{}
	var mu func(x, y int) int64
	mu = func(x, y int) int64 {
		if x == y {
			return 1
		}
		if !P.Leq(x, y) {
			return 0
		}
		if v, ok := memo[[2]int{x, y}]; ok {
			return v
		}
		var s int64
		for z := range P.Dim {
			if z != y && P.Leq(x, z) && P.Leq(z, y) {
				s -= mu(x, z)
			}
		}
		memo[[2]int{x, y}] = s
		return s
	}
	return mu
}

// The faces: f_k is the sum of |μ(x, y)| over x <= y with dim x = k, and the alternating sum is (-1)^n.
func TestFaces(t *testing.T) {
	three := lines([3]int64{1, 0, 0}, [3]int64{0, 1, 0}, [3]int64{1, 1, 1})
	if f := FVector(three); f[0] != 3 || f[1] != 9 || f[2] != 7 {
		t.Fatalf("three lines: %v", f)
	}
	r := rand.New(rand.NewPCG(5, 5))
	for trial := range 120 {
		n := trial % 4
		a := random(r, max(n, 1), r.IntN(6), 1+trial%2, trial%3 == 0)
		if n == 0 {
			a = arrangement.New(0, nil)
		}
		f := FVector(a)
		P := a.Intersections()
		mu := mobius(P)
		want := make([]int, a.N+1)
		for x := range P.Dim {
			for y := range P.Dim {
				if P.Leq(x, y) {
					v := mu(x, y)
					if v < 0 {
						v = -v
					}
					want[P.Dim[x]] += int(v)
				}
			}
		}
		euler := 0
		for k := range f {
			if f[k] != want[k] {
				t.Fatalf("%v: f = %v, formula %v", a.Key(), f, want)
			}
			euler += int(sgn(k)) * f[k]
		}
		if int64(euler) != sgn(a.N) {
			t.Fatalf("Euler sum %d in dimension %d", euler, a.N)
		}
	}
	// the faces of the braid arrangement are the ordered partitions: 1, 3, 13, 75 for n = 1, 2, 3, 4
	for n, want := range []int{0, 1, 3, 13, 75} {
		if n == 0 {
			continue
		}
		total := 0
		for _, c := range FVector(arrangement.Braid(n)) {
			total += c
		}
		if total != want {
			t.Fatalf("braid %d: %d faces", n, total)
		}
	}
}
