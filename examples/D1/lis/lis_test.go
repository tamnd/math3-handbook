package lis

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

// perms calls f on each permutation of 1, ..., n.
func perms(n int, f func([]int)) {
	a := make([]int, n)
	used := make([]bool, n+1)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			f(a)
			return
		}
		for v := 1; v <= n; v++ {
			if !used[v] {
				used[v] = true
				a[i] = v
				rec(i + 1)
				used[v] = false
			}
		}
	}
	rec(0)
}

func increasingSubsequence(sub, a []int) bool {
	j := 0
	for _, x := range a {
		if j < len(sub) && x == sub[j] {
			j++
		}
	}
	if j != len(sub) {
		return false
	}
	for k := 1; k < len(sub); k++ {
		if sub[k-1] >= sub[k] {
			return false
		}
	}
	return true
}

func TestPatienceOnAllSmallPermutations(t *testing.T) {
	for n := 0; n <= 8; n++ {
		perms(n, func(a []int) {
			s := Patience(a)
			if len(s) != LongestBrute(a) || !increasingSubsequence(s, a) {
				t.Fatalf("Patience(%v) = %v", a, s)
			}
		})
	}
}

func TestPatienceOnRandomSequences(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 4))
	for trial := 0; trial < 300; trial++ {
		a := make([]int, r.IntN(200))
		for i := range a {
			a[i] = r.IntN(50) // repeated values: the subsequence must still be strict
		}
		s := Patience(a)
		if len(s) != LongestBrute(a) || !increasingSubsequence(s, a) {
			t.Fatalf("Patience(%v) = %v", a, s)
		}
	}
}

func TestLabelsAreDistinct(t *testing.T) {
	for n := 1; n <= 7; n++ {
		perms(n, func(a []int) {
			up, down := Labels(a)
			seen := map[[2]int]bool{}
			for i := range a {
				key := [2]int{up[i], down[i]}
				if seen[key] {
					t.Fatalf("%v: label %v twice", a, key)
				}
				seen[key] = true
			}
		})
	}
}

func TestErdosSzekeres(t *testing.T) {
	for r := 1; r <= 3; r++ {
		for s := 1; s <= 3; s++ {
			if r*s+1 > 8 {
				continue
			}
			perms(r*s+1, func(a []int) {
				up, down := Labels(a)
				ok := false
				for i := range a {
					if up[i] > r || down[i] > s {
						ok = true
					}
				}
				if !ok {
					t.Fatalf("r=%d s=%d: %v has no long monotone subsequence", r, s, a)
				}
			})
			e := Extremal(r, s)
			up, down := Labels(e)
			for i := range e {
				if up[i] > r || down[i] > s {
					t.Fatalf("Extremal(%d,%d) = %v is not extremal", r, s, e)
				}
			}
		}
	}
}

func TestMeanLongestNearTwoRootN(t *testing.T) {
	for _, n := range []int{100, 1000, 10000} {
		m := MeanLongest(n, 200, 7)
		ratio := m / math.Sqrt(float64(n))
		if ratio < 1.5 || ratio > 2 {
			t.Fatalf("n=%d: mean %.2f, ratio %.3f", n, m, ratio)
		}
	}
}

func TestDirichlet(t *testing.T) {
	alphas := []float64{math.Sqrt2, math.Pi, math.E, (1 + math.Sqrt(5)) / 2, 0.5, 0.123456, 3}
	for _, alpha := range alphas {
		for n := 1; n <= 300; n++ {
			p, q := Dirichlet(alpha, n)
			if q < 1 || q > n || math.Abs(float64(q)*alpha-float64(p)) > 1/float64(n+1)+1e-9 {
				t.Fatalf("alpha=%v n=%d: p=%d q=%d", alpha, n, p, q)
			}
		}
	}
}

func TestDivisorPair(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 5))
	for trial := 0; trial < 2000; trial++ {
		n := 1 + r.IntN(30)
		xs := r.Perm(2 * n)[:n+1]
		for i := range xs {
			xs[i]++
		}
		a, b := DivisorPair(xs)
		if a == 0 || a == b || b%a != 0 {
			t.Fatalf("%v: pair %d, %d", xs, a, b)
		}
	}
	// n numbers can avoid it: n+1, ..., 2n.
	if a, _ := DivisorPair([]int{6, 7, 8, 9, 10}); a != 0 {
		t.Fatalf("found a pair in 6..10")
	}
}

func ExamplePatience() {
	fmt.Println(Patience([]int{3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7}))
	// Output: [1 2 3 5 8 9]
}

func ExampleDirichlet() {
	p, q := Dirichlet(math.Pi, 10)
	fmt.Println(p, q)
	// Output: 22 7
}
