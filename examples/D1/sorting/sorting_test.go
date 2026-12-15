package sorting

import (
	"math/rand/v2"
	"slices"
	"testing"
	"time"
)

// permutations calls f with each permutation of 0, ..., n-1, in a fresh slice.
func permutations(n int, f func([]int)) {
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			f(slices.Clone(p))
			return
		}
		for i := k; i < n; i++ {
			p[k], p[i] = p[i], p[k]
			rec(k + 1)
			p[k], p[i] = p[i], p[k]
		}
	}
	rec(0)
}

func TestSortsAllPermutations(t *testing.T) {
	for n := 0; n <= 7; n++ {
		worstIns, worstMerge, totalShifts, count := 0, 0, 0, 0
		permutations(n, func(p []int) {
			inv := Inversions(p)
			m, cm := MergeSort(p)
			if !IsSorted(m) || len(m) != n {
				t.Fatalf("MergeSort(%v) = %v", p, m)
			}
			ci := InsertionSort(p)
			if !IsSorted(p) {
				t.Fatalf("InsertionSort gave %v", p)
			}
			if ci < inv || ci > inv+max(n-1, 0) {
				t.Errorf("n = %d: %d comparisons for %d inversions", n, ci, inv)
			}
			worstIns = max(worstIns, ci)
			worstMerge = max(worstMerge, cm)
			totalShifts += inv
			count++
		})
		if n >= 1 && worstIns != n*(n-1)/2 {
			t.Errorf("n = %d: insertion sort worst case %d, want %d", n, worstIns, n*(n-1)/2)
		}
		if n >= 1 && worstMerge != MergeWorst(n) {
			t.Errorf("n = %d: merge sort worst case %d, want %d", n, worstMerge, MergeWorst(n))
		}
		// The mean number of inversions is n(n-1)/4.
		if 4*totalShifts != n*(n-1)*count {
			t.Errorf("n = %d: total inversions %d over %d permutations", n, totalShifts, count)
		}
	}
}

func TestInsertionTrace(t *testing.T) {
	a := []int{5, 2, 4, 6, 1, 3}
	if c := InsertionSort(a); c != 12 || !slices.Equal(a, []int{1, 2, 3, 4, 5, 6}) {
		t.Errorf("got %v with %d comparisons, want 12", a, c)
	}
}

func TestMergeWorst(t *testing.T) {
	want := []int{0, 1, 3, 5, 8, 11, 14, 17, 21}
	for n := 1; n <= 9; n++ {
		if got := MergeWorst(n); got != want[n-1] {
			t.Errorf("MergeWorst(%d) = %d, want %d", n, got, want[n-1])
		}
		k := 0
		for 1<<k < n {
			k++
		}
		if MergeWorst(n) > n*k {
			t.Errorf("MergeWorst(%d) > n ceil(log2 n)", n)
		}
	}
}

func TestFitExponent(t *testing.T) {
	ns := []int{100, 200, 400, 800}
	ts := make([]float64, len(ns))
	for i, n := range ns {
		ts[i] = 3 * float64(n) * float64(n)
	}
	if e := FitExponent(ns, ts); e < 1.999 || e > 2.001 {
		t.Errorf("FitExponent = %v, want 2", e)
	}
}

// TestTiming prints the running times of the two sorts on random inputs, for the plot of the chapter. It is slow,
// so it is skipped under -short.
func TestTiming(t *testing.T) {
	if testing.Short() {
		t.Skip("timing is slow")
	}
	rng := rand.New(rand.NewPCG(16, 16))
	var ns []int
	var ti, tm []float64
	for n := 1000; n <= 128000; n *= 2 {
		a := make([]int, n)
		for i := range a {
			a[i] = rng.IntN(1 << 30)
		}
		// Each time is the smallest of five runs, to reduce the effect of other programs on the machine.
		di, dm := 1e9, 1e9
		for range 5 {
			b := slices.Clone(a)
			start := time.Now()
			InsertionSort(b)
			di = min(di, time.Since(start).Seconds())
			start = time.Now()
			MergeSort(a)
			dm = min(dm, time.Since(start).Seconds())
		}
		t.Logf("n = %6d  insertion %.6f s  merge %.6f s", n, di, dm)
		ns, ti, tm = append(ns, n), append(ti, di), append(tm, dm)
	}
	t.Logf("fitted exponents: insertion %.2f, merge %.2f", FitExponent(ns, ti), FitExponent(ns, tm))
}
