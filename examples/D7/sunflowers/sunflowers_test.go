package sunflowers

import (
	"math"
	"math/bits"
	"slices"
	"testing"
)

var psi = (3 - math.Sqrt(5)) / 2

// The two families of the text: two disjoint triangles, and ten triples of six points.
var (
	triangles = []Set{Of(1, 2), Of(1, 3), Of(2, 3), Of(4, 5), Of(4, 6), Of(5, 6)}
	ten       = []Set{Of(1, 2, 3), Of(1, 2, 4), Of(1, 3, 5), Of(1, 4, 6), Of(1, 5, 6), Of(2, 3, 6), Of(2, 4, 5),
		Of(2, 5, 6), Of(3, 4, 5), Of(3, 4, 6)}
)

func TestLargest(t *testing.T) {
	for _, c := range []struct{ n, w, r, size, count int }{
		{3, 2, 3, 3, 1}, {4, 2, 3, 4, 3}, {5, 2, 3, 5, 12}, {6, 2, 3, 6, 10}, {7, 2, 3, 6, 70}, {5, 2, 4, 7, 30}, {6, 2, 4, 9, 70},
		{4, 3, 3, 4, 1}, {5, 3, 3, 6, 10}, {6, 3, 3, 10, 12},
	} {
		fam, count := Largest(Subsets(c.n, c.w), c.r)
		if len(fam) != c.size || count != c.count || Has(fam, c.r) {
			t.Errorf("n=%d w=%d r=%d: %d sets, %d families", c.n, c.w, c.r, len(fam), count)
		}
	}
}

func TestCube(t *testing.T) {
	for n, size := range []int{1, 2, 3, 5, 8} {
		pool := make([]Set, 1<<n)
		for i := range pool {
			pool[i] = Set(i)
		}
		if fam, _ := Largest(pool, 3); len(fam) != size {
			t.Errorf("n=%d: %d sets", n, len(fam))
		}
	}
}

func TestProduct(t *testing.T) {
	twenty := append(slices.Clone(ten), Product([]Set{0}, ten, 6)...)
	if Has(triangles, 3) || Has(ten, 3) || Has(twenty, 3) || len(twenty) != 20 {
		t.Fatal("a factor holds a sunflower")
	}
	for i, a := range ten { // every two triples meet, so two copies have no new sunflowers
		for _, b := range ten[:i] {
			if a&b == 0 {
				t.Error("two disjoint triples")
			}
		}
	}
	for _, c := range []struct {
		fam  []Set
		w, m int
	}{{Product(triangles, triangles, 6), 4, 36}, {Product(triangles, twenty, 6), 5, 120}, {Product(twenty, twenty, 12), 6, 400}} {
		if len(c.fam) != c.m || Has(c.fam, 3) {
			t.Errorf("product with w=%d: %d sets", c.w, len(c.fam))
		}
		for _, a := range c.fam {
			if bits.OnesCount32(a) != c.w {
				t.Fatal("wrong size")
			}
		}
	}
	mixed := []Set{0, Of(1)} // sets of different sizes: the product has a sunflower
	if Has(mixed, 3) || !Has(Product(mixed, mixed, 1), 3) {
		t.Error("the example with sets of two sizes is wrong")
	}
}

func TestFind(t *testing.T) {
	r := Rand(7)
	for _, c := range []struct{ n, w, r, m int }{{8, 2, 3, 9}, {8, 3, 3, 49}, {9, 2, 4, 19}, {7, 1, 5, 5}} {
		for range 200 {
			pool := Subsets(c.n, c.w)
			for i := len(pool) - 1; i > 0; i-- {
				j := int(r.Float() * float64(i+1))
				pool[i], pool[j] = pool[j], pool[i]
			}
			fam := pool[:c.m]
			s := Find(slices.Clone(fam), c.r)
			if len(s) != c.r || !IsSunflower(s) {
				t.Fatalf("n=%d w=%d r=%d: no sunflower", c.n, c.w, c.r)
			}
			for _, a := range s {
				if !slices.Contains(fam, a) {
					t.Fatal("not a member")
				}
			}
		}
	}
	// A small family can hold a sunflower that Find does not see: here 12, 34, 56.
	small := []Set{Of(2, 3), Of(1, 2), Of(3, 4), Of(5, 6)}
	if !Has(small, 3) || Find(small, 3) != nil {
		t.Error("small family")
	}
}

func TestCrossings(t *testing.T) {
	for r, want := range map[int][]int{2: {1909, 2048, 2083}, 3: {1431}, 10: {963, 1024, 1059}} {
		if got := Crossings(r, 4096); !slices.Equal(got, want) {
			t.Errorf("r=%d: %v", r, got)
		}
	}
}

func TestUnionClosedOnFourPoints(t *testing.T) {
	total, half := 0, 0
	for m := 1; m < 1<<16; m++ {
		var fam []Set
		for s := Set(0); s < 16; s++ {
			if m>>s&1 == 1 {
				fam = append(fam, s)
			}
		}
		if !UnionClosed(fam) {
			continue
		}
		total++
		if UnionEntropy(fam) > math.Log2(float64(len(fam)))+1e-9 {
			t.Fatal("the union leaves the family")
		}
		if fam[len(fam)-1] == 0 {
			continue // the family {empty set}
		}
		top := Top(fam)
		if float64(top) < psi*float64(len(fam)) || 2*top < len(fam) {
			t.Fatal(fam)
		}
		if 2*top == len(fam) {
			half++
		}
	}
	if total != 4959 || half != 51 {
		t.Error(total, half)
	}
}

func TestClosure(t *testing.T) {
	fam := Closure([]Set{Of(1), Of(1, 2), Of(3)})
	if !UnionClosed(fam) || len(fam) != 5 {
		t.Error(fam)
	}
	r := Rand(3)
	for range 100 {
		if fam := r.RandomClosed(10, 8, 0.2); !UnionClosed(fam) {
			t.Fatal("not closed")
		}
	}
}

func TestInequality(t *testing.T) {
	phi := (1 + math.Sqrt(5)) / 2
	for i := 0; i <= 400; i++ {
		x := float64(i) / 400
		if H(x*x) < phi*x*H(x)-1e-12 {
			t.Fatal(x)
		}
		for j := 0; j <= 400; j++ {
			y := float64(j) / 400
			if H(x*y) < phi/2*(x*H(y)+y*H(x))-1e-12 {
				t.Fatal(x, y)
			}
		}
	}
	if a := 1 / phi; math.Abs(H(a*a)-phi*a*H(a)) > 1e-12 {
		t.Error("no equality at 1/phi")
	}
}

// TestTable logs the table of Section 7.9.
func TestTable(t *testing.T) {
	r := Rand(1)
	for _, p := range []float64{0.05, 0.1, 0.2, 0.3, 0.5} {
		lo, sum, size, runs := 1.0, 0.0, 0.0, 0
		for runs < 1000 {
			fam := r.RandomClosed(12, 8, p)
			if len(fam) == 1 && fam[0] == 0 {
				continue
			}
			q := float64(Top(fam)) / float64(len(fam))
			lo, sum, size, runs = min(lo, q), sum+q, size+float64(len(fam)), runs+1
		}
		t.Logf("p=%.2f  mean size %.1f  mean top %.3f  least top %.3f", p, size/1000, sum/1000, lo)
		if lo < 0.5 {
			t.Error("a counterexample to the conjecture")
		}
	}
}
