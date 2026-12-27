package barriers

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func TestCounts(t *testing.T) {
	var count [5]int
	for f := range 256 {
		count[Size(3, Table(f))]++
	}
	if count != [5]int{5, 33, 114, 80, 24} {
		t.Fatalf("counts %v", count)
	}
}

func TestFourVariables(t *testing.T) {
	x := Inputs(4)[2:]
	f := x[0]&x[1] ^ x[2]&x[3]
	if f != 0b0111100010001000 || Size(4, f) != 3 {
		t.Fatalf("table %016b, size %d", f, Size(4, f))
	}
}

func TestGap(t *testing.T) {
	random, family := Gap(func(f Table) bool { return !Fits(f, 2, Inputs(3)) }, 3, Keyed)
	if random != 104.0/256 || family != 0 {
		t.Fatalf("random %v, family %v", random, family)
	}
	seen := map[Table]bool{}
	for y := range 8 {
		seen[Keyed(y)] = true
	}
	if len(seen) != 8 {
		t.Fatalf("%d different functions", len(seen))
	}
}

// TestMean compares the mean size of random functions of three variables with the exact mean.
func TestMean(t *testing.T) {
	var size [256]int
	for f := range size {
		size[f] = Size(3, Table(f))
	}
	r := rand.New(rand.NewPCG(9, 1))
	sum := 0
	for range 10000 {
		sum += size[r.IntN(256)]
	}
	mean := float64(sum) / 10000
	t.Logf("mean %v", mean)
	if math.Abs(mean-597.0/256) > 0.04 {
		t.Fatalf("mean %v", mean)
	}
}

func TestExtend(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 2))
	for _, p := range []int{2, 3, 5, 101} {
		for range 50 {
			n := 1 + r.IntN(5)
			f := make([]int, 1<<n)
			for i := range f {
				f[i] = r.IntN(p)
			}
			x := make([]int, n)
			sum := 0
			for i := range f {
				for j := range x {
					x[j] = i >> (n - 1 - j) & 1
				}
				if Extend(p, f, x) != f[i] {
					t.Fatalf("p=%d f=%v x=%v", p, f, x)
				}
				sum += f[i]
			}
			if p > 2 { // the point (1/2, ..., 1/2) gives the sum divided by 2^n
				for j := range x {
					x[j] = (p + 1) / 2
				}
				v := Extend(p, f, x)
				if (v<<n-sum)%p != 0 {
					t.Fatalf("p=%d f=%v: value %d at 1/2, sum %d", p, f, v, sum)
				}
			}
		}
	}
	f := []int{1, 2, 3, 3}
	if got := Extend(5, f, []int{3, 3}); got != 4*(1+2+3+3)%5 {
		t.Fatalf("value %d at (3, 3)", got)
	}
}

// TestZeros checks the example with three questions over the field with five elements.
func TestZeros(t *testing.T) {
	q := []int{1, 4, 3, 2}
	w := []int{0, 1, 0, 0}
	r := func(x []int) int { return 4 * Extend(5, q, x) * Extend(5, w, x) % 5 }
	for _, y := range [][]int{{3, 3}, {2, 4}, {0, 3}} {
		if r(y) != 0 {
			t.Fatalf("value %d at %v", r(y), y)
		}
	}
	got := []int{r([]int{0, 0}), r([]int{0, 1}), r([]int{1, 0}), r([]int{1, 1})}
	if !slices.Equal(got, []int{0, 1, 0, 0}) {
		t.Fatalf("values %v on the words", got)
	}
}
