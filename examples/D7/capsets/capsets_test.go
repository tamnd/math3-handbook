package capsets

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func TestLargest(t *testing.T) {
	for n, want := range []int{0, 2, 4, 9} {
		if n == 0 {
			continue
		}
		best, count, _ := Largest(n)
		if len(best) != want || count != []int{0, 1, 3, 18}[n] || HasLine(best) {
			t.Errorf("dimension %d: %d points %v", n, len(best), best)
		}
	}
}

// Every set of 5 points of the plane has a line, and in dimension 3 the points x3 = x1^2 + x2^2 have none.
func TestPlane(t *testing.T) {
	four := 0
	for s := range 1 << 9 {
		var set []int
		for p := range 9 {
			if s>>p&1 == 1 {
				set = append(set, p)
			}
		}
		if len(set) == 5 && !HasLine(set) {
			t.Error("a cap set with 5 points", set)
		}
		if len(set) == 4 && !HasLine(set) {
			four++
		}
	}
	if four != 54 {
		t.Error("cap sets with 4 points:", four)
	}
	var bowl []int
	for x := range 3 {
		for y := range 3 {
			bowl = append(bowl, Point(x, y, (x*x+y*y)%3))
		}
	}
	if len(bowl) != 9 || HasLine(bowl) {
		t.Error("the bowl")
	}
}

func TestQuadric(t *testing.T) {
	q := Quadric()
	if len(q) != 20 || HasLine(q) {
		t.Fatal(len(q), q)
	}
	in := map[int]bool{}
	for _, p := range q {
		in[p] = true
	}
	for p := range 81 { // no point can be added
		if !in[p] && !HasLine(append(q[:20:20], p)) {
			t.Error("can add", Coords(p, 4))
		}
	}
}

// The numbers of hyperplane directions by the sizes of the three parts, for the 20 points.
func TestHyperplanes(t *testing.T) {
	got := map[string]int{}
	for h := 1; h < 81; h++ {
		a := Coords(h, 4)
		first := 0
		for _, x := range a {
			if x != 0 {
				first = x
				break
			}
		}
		if first != 1 {
			continue // h and 2h have the same hyperplanes
		}
		var parts [3]int
		for _, p := range Quadric() {
			s := 0
			for i, x := range Coords(p, 4) {
				s += a[i] * x
			}
			parts[s%3]++
		}
		got[fmt.Sprint(parts)]++
	}
	if len(got) != 2 || got["[2 9 9]"] != 10 || got["[8 6 6]"] != 30 {
		t.Error(got)
	}
}

func TestProduct(t *testing.T) {
	c4, _, _ := Largest(2)
	c9, _, _ := Largest(3)
	p := Product(c4, 2, c9)
	if len(p) != 36 || HasLine(p) {
		t.Error("product of 4 and 9 points", len(p))
	}
	if p := Product(Quadric(), 4, c4); len(p) != 80 || HasLine(p) {
		t.Error("product of 20 and 4 points", len(p))
	}
}

func TestTriple(t *testing.T) {
	a0, a1, a2 := Triple()
	if len(a0) != 12 || len(a1) != 112 || len(a2) != 112 {
		t.Fatal(len(a0), len(a1), len(a2))
	}
	if HasLine(a0) || HasLine(a1) || HasLine(a2) {
		t.Error("a line in one of the sets")
	}
	if !Fits(a0, a0, a1) || !Fits(a0, a0, a2) || !Fits(a0, a1, a2) {
		t.Error("the sets do not fit")
	}
	// the union of the two products A0 x A2 and A1 x A0 in dimension 12
	u := append(Product(a0, 6, a2), Product(a1, 6, a0)...)
	if len(u) != 2688 || HasLine(u) {
		t.Error("union of products", len(u))
	}
	size := big.NewInt(25 * 12)
	size.Mul(size, new(big.Int).Exp(big.NewInt(112), big.NewInt(24), nil))
	if r := Root(size, 150); math.Abs(r-2.20998) > 5e-6 {
		t.Error("rate of the union in dimension 150:", r)
	}
}

func TestM(t *testing.T) {
	want := []int64{3, 9, 30, 45, 153, 504, 822, 2781, 9183, 15579}
	for i, w := range want {
		if got := new(big.Int).Mul(big.NewInt(3), M(i+1, 2)); got.Int64() != w {
			t.Error(i+1, got, w)
		}
	}
	for i, w := range []int64{6, 18, 105, 366} { // three times the number for the prime 5
		if got := new(big.Int).Mul(big.NewInt(3), M(i+1, 4)); got.Int64() != w {
			t.Error("prime 5:", i+1, got, w)
		}
	}
	if M(12, 2).Int64() != 57720 {
		t.Error("M(12) =", M(12, 2))
	}
	for n := 1; n <= 100; n++ {
		if r := Root(M(n, 2), n); r >= 2.7552 {
			t.Error(n, r)
		}
	}
	for _, n := range []int{1, 2, 3, 4, 5, 6, 10, 20, 50, 100, 200, 500} {
		m := M(n, 2)
		t.Logf("n = %d: root %.4f, share %.3g", n, Root(m, n), math.Exp(float64(n)*(math.Log(Root(m, n))-math.Log(3)))*3)
	}
	if s := M(100, 2).String(); s != "8845969200673059603962232596619425062261020" {
		t.Error("M(100) =", s)
	}
}

func TestSunflower(t *testing.T) {
	last := 0
	for n := 1; n <= 110; n++ {
		two := new(big.Int).Lsh(big.NewInt(1), uint(n))
		if Sunflower(n).Cmp(two) >= 0 {
			last = n
		}
	}
	if last != 63 {
		t.Error("last n where the bound says nothing:", last)
	}
}

func TestGreedy(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 9))
	for n := 2; n <= 5; n++ {
		sizes := map[int]int{}
		for range 1000 {
			set := Greedy(n, rng)
			if HasLine(set) {
				t.Fatal("line")
			}
			sizes[len(set)]++
		}
		t.Log(n, sizes)
	}
}
