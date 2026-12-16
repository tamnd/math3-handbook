package sorting

import (
	"math"
	"math/rand"
	"slices"
	"testing"
)

func randomInts(rnd *rand.Rand, n, m int) []int {
	a := make([]int, n)
	for i := range a {
		a[i] = rnd.Intn(m)
	}
	return a
}

func TestSortsAgreeWithSlicesSort(t *testing.T) {
	rnd := rand.New(rand.NewSource(1))
	for trial := 0; trial < 500; trial++ {
		n := rnd.Intn(60)
		a := randomInts(rnd, n, 1000)
		want := slices.Clone(a)
		slices.Sort(want)
		h := slices.Clone(a)
		Heapsort(h)
		q := slices.Clone(a)
		Quicksort(q, rnd)
		l := slices.Clone(a)
		QuicksortLast(l)
		r := RadixSort(a, 10, 3)
		for name, got := range map[string][]int{"heap": h, "quick": q, "last": l, "radix": r} {
			if !slices.Equal(got, want) {
				t.Fatalf("%s sort of %v gave %v", name, a, got)
			}
		}
	}
}

func TestBuildHeap(t *testing.T) {
	rnd := rand.New(rand.NewSource(2))
	for n := 1; n < 200; n++ {
		a := randomInts(rnd, n, 50)
		c := BuildHeap(a)
		for i := 1; i < n; i++ {
			if a[(i-1)/2] < a[i] {
				t.Fatalf("not a heap at %d", i)
			}
		}
		if c > 2*n {
			t.Fatalf("build-heap made %d comparisons for n = %d", c, n)
		}
	}
}

func TestCountingSortStable(t *testing.T) {
	rnd := rand.New(rand.NewSource(3))
	a := make([]Item, 300)
	for i := range a {
		a[i] = Item{Key: rnd.Intn(7), Val: string(rune('A' + i%26))}
	}
	want := slices.Clone(a)
	slices.SortStableFunc(want, func(x, y Item) int { return x.Key - y.Key })
	if got := CountingSort(a, 7); !slices.Equal(got, want) {
		t.Fatal("counting sort is not stable")
	}
}

func TestBucketSort(t *testing.T) {
	rnd := rand.New(rand.NewSource(4))
	const n, trials = 100, 2000
	sum := 0.0
	for trial := 0; trial < trials; trial++ {
		a := make([]float64, n)
		for i := range a {
			a[i] = rnd.Float64()
		}
		got, sizes := BucketSort(a)
		want := slices.Clone(a)
		slices.Sort(want)
		if !slices.Equal(got, want) {
			t.Fatal("bucket sort is wrong")
		}
		sum += float64(sizes[0] * sizes[0])
	}
	// E[n_0^2] = 2 - 1/n.
	if mean := sum / trials; math.Abs(mean-(2-1.0/n)) > 0.15 {
		t.Fatalf("mean square bucket size %.3f", mean)
	}
}

func TestMinMax(t *testing.T) {
	rnd := rand.New(rand.NewSource(5))
	for n := 1; n < 100; n++ {
		a := randomInts(rnd, n, 1000)
		lo, hi, c := MinMax(a)
		if lo != slices.Min(a) || hi != slices.Max(a) {
			t.Fatalf("wrong min or max for %v", a)
		}
		if c != (3*n+1)/2-2 {
			t.Fatalf("n = %d: %d comparisons, want %d", n, c, (3*n+1)/2-2)
		}
	}
}

func TestSelect(t *testing.T) {
	rnd := rand.New(rand.NewSource(6))
	for trial := 0; trial < 300; trial++ {
		n := 1 + rnd.Intn(300)
		a := randomInts(rnd, n, 100)
		s := slices.Clone(a)
		slices.Sort(s)
		k := 1 + rnd.Intn(n)
		if v, _ := RandomizedSelect(slices.Clone(a), k, rnd); v != s[k-1] {
			t.Fatalf("randomized select: got %d, want %d", v, s[k-1])
		}
		v, c := Select(a, k)
		if v != s[k-1] {
			t.Fatalf("select: got %d, want %d", v, s[k-1])
		}
		if c > 40*n {
			t.Fatalf("select made %d comparisons for n = %d", c, n)
		}
	}
}

// The mean number of comparisons of quicksort on n distinct keys is
// 2(n+1)H_n - 4n, which is close to 2n ln n.
func TestQuicksortMean(t *testing.T) {
	rnd := rand.New(rand.NewSource(7))
	const n, trials = 1000, 400
	h := 0.0
	for k := 1; k <= n; k++ {
		h += 1 / float64(k)
	}
	exact := 2*(n+1)*h - 4*n
	sum := 0
	for trial := 0; trial < trials; trial++ {
		a := rnd.Perm(n)
		sum += Quicksort(a, rnd)
	}
	if mean := float64(sum) / trials; math.Abs(mean-exact) > 0.02*exact {
		t.Fatalf("mean %.1f, exact %.1f", mean, exact)
	}
}

// Exhaustive check of the exact mean for small n.
func TestQuicksortExactSmall(t *testing.T) {
	for n := 1; n <= 8; n++ {
		p := make([]int, n)
		for i := range p {
			p[i] = i
		}
		total, count := 0, 0
		var perm func(k int)
		perm = func(k int) {
			if k == n {
				total += QuicksortLast(slices.Clone(p))
				count++
				return
			}
			for i := k; i < n; i++ {
				p[k], p[i] = p[i], p[k]
				perm(k + 1)
				p[k], p[i] = p[i], p[k]
			}
		}
		perm(0)
		h := 0.0
		for k := 1; k <= n; k++ {
			h += 1 / float64(k)
		}
		want := 2*float64(n+1)*h - 4*float64(n)
		if got := float64(total) / float64(count); math.Abs(got-want) > 1e-9 {
			t.Fatalf("n = %d: mean %.6f, want %.6f", n, got, want)
		}
	}
}

func TestInversionsMean(t *testing.T) {
	rnd := rand.New(rand.NewSource(8))
	const n, trials = 40, 4000
	sum := 0
	for trial := 0; trial < trials; trial++ {
		sum += Inversions(rnd.Perm(n))
	}
	if mean := float64(sum) / trials; math.Abs(mean-n*(n-1)/4.0) > 5 {
		t.Fatalf("mean inversions %.1f", mean)
	}
}
