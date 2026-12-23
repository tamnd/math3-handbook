package amenable

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand"
	"testing"
)

// The counts 4, 28 and 232 for F_2, by words and by the distance.
func TestFreeReturns(t *testing.T) {
	words, tree := Returns("", Letters, Free, 6), TreeReturns(4, 60)
	for k, want := range []int64{1, 4, 28, 232, 2092} {
		if words[k].Int64() != want {
			t.Errorf("%d words of length %d, want %d", words[k], 2*k, want)
		}
	}
	for k, w := range words {
		if w.Cmp(tree[k]) != 0 {
			t.Errorf("length %d: %d and %d", 2*k, w, tree[k])
		}
	}
	last := 0.0
	for k := 1; k <= 60; k++ {
		r := Root(tree[k], 4, k)
		if r <= last || r >= math.Sqrt(3)/2 {
			t.Errorf("root %d is %f", k, r)
		}
		last = r
	}
}

// In Z the count is the binomial number of 2k over k, in Z^2 its square.
func TestAbelianReturns(t *testing.T) {
	line, plane := Returns(Vec{}, One, Add, 20), Returns(Vec{}, Two, Add, 20)
	for k := range line {
		b := new(big.Int).Binomial(int64(2*k), int64(k))
		if line[k].Cmp(b) != 0 || plane[k].Cmp(new(big.Int).Mul(b, b)) != 0 {
			t.Errorf("length %d: %d and %d", 2*k, line[k], plane[k])
		}
	}
}

// Roots of the return chances from the table of Section 7.9.
func TestRoots(t *testing.T) {
	plane, heis := Returns(Vec{}, Two, Add, 12), Returns(Vec{}, Two, Heisenberg, 12)
	lamp, tree := Returns(Lamp{}, Lamps, Lamplighter, 12), TreeReturns(4, 20)
	for k, want := range map[int][4]float64{5: {0.7555, 0.6793, 0.7565, 0.6726}, 10: {0.8406, 0.7672, 0.8218, 0.7336}} {
		got := [4]float64{Root(plane[k], 4, k), Root(heis[k], 4, k), Root(lamp[k], 3, k), Root(tree[k], 4, k)}
		for i := range got {
			if math.Abs(got[i]-want[i]) > 6e-5 {
				t.Errorf("length %d: %.4f, want %.4f", 2*k, got, want)
			}
		}
	}
	if x := Root(tree[20], 4, 20); math.Abs(x-0.7798) > 6e-5 {
		t.Errorf("F_2, length 40: %f", x)
	}
}

// The set of the lamplighter group with n places has n 2^n elements and 2 * 2^n edges that leave it.
func TestLampRatio(t *testing.T) {
	var sets []map[Lamp]bool
	for n := 1; n <= 10; n++ {
		f := LampSet(n)
		sets = append(sets, f)
		if e := Boundary(f, Lamps, Lamplighter); len(f) != n<<n || e != 2<<n {
			t.Errorf("n = %d: %d elements, %d edges", n, len(f), e)
		}
	}
	if i, r := Least(sets, Lamps, Lamplighter); i != 9 || r.Cmp(big.NewRat(1, 5)) != 0 {
		t.Errorf("least ratio %v at %d", r, i)
	}
}

// Boxes in Z^2 and Z^3, boxes in the Heisenberg group, and sets in BS(1, 2).
func TestBoxes(t *testing.T) {
	for n := 1; n <= 8; n++ {
		if e := Boundary(Box(n, n, 1), Two, Add); e != 4*n {
			t.Errorf("square %d: %d", n, e)
		}
		if e := Boundary(Box(n, n, n), Three, Add); e != 6*n*n {
			t.Errorf("cube %d: %d", n, e)
		}
		f := AffineSet(n)
		if e := Boundary(f, Maps, BS); len(f) != n<<n || e != 4<<n-2 {
			t.Errorf("BS %d: %d, %d", n, len(f), e)
		}
	}
	for _, n := range []int{1, 2, 5, 10} {
		if e := Boundary(Box(n, n, n*n), Two, Heisenberg); e != 4*n*n*n+n*(n-1)*(n-1) {
			t.Errorf("Heisenberg group, n = %d: %d edges", n, e)
		}
	}
}

// A connected set of n vertices of the tree has 2n + 2 edges that leave it.
func TestTreeSets(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for range 500 {
		n := 1 + r.Intn(60)
		f, list := map[string]bool{"": true}, []string{""}
		for len(list) < n {
			if x := Free(list[r.Intn(len(list))], Letters[r.Intn(4)]); !f[x] {
				f[x] = true
				list = append(list, x)
			}
		}
		if e := Boundary(f, Letters, Free); e != 2*n+2 {
			t.Fatalf("%d vertices, %d edges", n, e)
		}
	}
}

// In a cyclic group kappa^2/2 <= lambda <= 2 kappa, where kappa is the least ratio over the sets with at most half of the
// elements, divided by |S|, and lambda is the least positive eigenvalue of 1 - A.
func TestCyclic(t *testing.T) {
	for n := 5; n <= 15; n++ {
		for _, steps := range [][]int{{1}, {1, 2}} {
			lambda := 2.0
			for k := 1; k < n; k++ {
				sum := 0.0
				for _, s := range steps {
					sum += math.Cos(2 * math.Pi * float64(k*s) / float64(n))
				}
				lambda = min(lambda, 1-sum/float64(len(steps)))
			}
			kappa := math.Inf(1)
			for f := uint32(1); f < 1<<n; f++ {
				if size := bits.OnesCount32(f); 2*size <= n {
					edges := 0
					for _, s := range steps {
						edges += bits.OnesCount32(f ^ (f<<s|f>>(n-s))&(1<<n-1))
					}
					kappa = min(kappa, float64(edges)/float64(size*2*len(steps)))
				}
			}
			if kappa*kappa/2 > lambda || lambda > 2*kappa {
				t.Errorf("n = %d, steps %v: kappa %f, lambda %f", n, steps, kappa, lambda)
			}
		}
	}
}

// Lower bounds for the norm of A from balls. For F_2 the values stay below sqrt(3)/2.
func TestBallNorm(t *testing.T) {
	want := []float64{0.5, 0.6614, 0.7334, 0.8197, 0.8623, 0.9001, 0.9219}
	for i, w := range want {
		if h := BallNorm(Vec{}, Two, Heisenberg, i+1, 400); math.Abs(h-w) > 6e-5 {
			t.Errorf("Heisenberg group, radius %d: %f, want %f", i+1, h, w)
		}
	}
	free := []float64{0.5, 0.6614, 0.7334, 0.7722, 0.7958, 0.8114, 0.8222, 0.8300, 0.8359, 0.8404}
	for i, w := range free {
		x := TreeNorm(4, i+1)
		if math.Abs(x-w) > 6e-5 || x >= math.Sqrt(3)/2 {
			t.Errorf("F_2, radius %d: %f, want %f", i+1, x, w)
		}
		if i < 5 {
			if y := BallNorm("", Letters, Free, i+1, 400); math.Abs(x-y) > 1e-6 {
				t.Errorf("F_2, radius %d: %f and %f", i+1, x, y)
			}
		}
	}
}
