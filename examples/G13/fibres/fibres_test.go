package fibres

import (
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G13/spec"
)

// primes returns the primes below n.
func primes(n int) []int {
	var ps []int
next:
	for p := 2; p < n; p++ {
		for _, q := range ps {
			if p%q == 0 {
				continue next
			}
		}
		ps = append(ps, p)
	}
	return ps
}

// f is x^3 - x - 1.
var f = []int{-1, -1, 0, 1}

func TestCubicFibres(t *testing.T) {
	inert := []Points{{3, 1, 1}}
	mixed := []Points{{1, 1, 1}, {2, 1, 1}}
	want := map[int][]Points{
		2: inert, 3: inert, 5: mixed, 7: mixed, 11: mixed, 13: inert, 17: mixed, 19: mixed,
		23: {{1, 1, 1}, {1, 2, 1}}, 29: inert, 31: inert, 37: mixed, 41: inert, 43: mixed, 47: inert, 53: mixed,
		59: {{1, 1, 3}},
	}
	for _, p := range primes(60) {
		got, ok := Fibre(f, p)
		if !ok || !reflect.DeepEqual(got, want[p]) {
			t.Errorf("fibre over %d: %v, want %v", p, got, want[p])
		}
	}
}

// Over 23 the point x = 10 is double and x = 3 is simple.
func TestDoublePoint(t *testing.T) {
	R := spec.Poly{P: 23}
	q := []int{-10, 1}
	if got := R.Mul(R.Reduce([]int{-3, 1}), R.Mul(R.Reduce(q), R.Reduce(q))); !reflect.DeepEqual(got, R.Reduce(f)) {
		t.Errorf("(x - 3)(x - 10)^2 = %v modulo 23", got)
	}
}

// The factorization by trial division of Chapter 2 gives the same points.
func TestAgainstTrialDivision(t *testing.T) {
	fs := [][]int{f, {-3, 0, 1}, {1, 0, 1}, {1, 2, 3, 2, 1}, {0, 0, 0, 5, 1}, {4, 0, 4, 0, 1}, {-1, 0, 0, 0, 0, 0, 1}, {7, 14, 21}}
	for _, p := range primes(20) {
		for _, g := range fs {
			pts, ok1 := spec.Fibre([][]int{g}, p)
			want := map[[2]int]int{}
			for _, q := range pts {
				want[[2]int{q.Deg, q.Mult}]++
			}
			got, ok2 := Fibre(g, p)
			have := map[[2]int]int{}
			for _, q := range got {
				have[[2]int{q.Deg, q.Mult}] += q.N
			}
			if ok1 != ok2 || !reflect.DeepEqual(have, want) {
				t.Errorf("%v modulo %d: %v, want %v", g, p, have, want)
			}
		}
	}
}

// The frequencies of the three ways to split below 1000.
func TestFrequencies(t *testing.T) {
	split, mixed, inert := 0, 0, 0
	for _, p := range primes(1000) {
		pts, _ := Fibre(f, p)
		switch {
		case p == 23:
		case pts[0].N == 3:
			split++
		case len(pts) == 2:
			mixed++
		default:
			inert++
		}
	}
	if split != 25 || mixed != 87 || inert != 55 {
		t.Errorf("split %d, mixed %d, inert %d", split, mixed, inert)
	}
}

func TestCount(t *testing.T) {
	want := []int{2, 4, 8, 4, 8, 8, 16, 12, 8, 12, 32, 12}
	for i, w := range want {
		if got := Count(i + 2); got != w {
			t.Errorf("solutions modulo %d: %d, want %d", i+2, got, w)
		}
	}
	for m := 1; m <= 40; m++ {
		n := 0
		for x := range m {
			for y := range m {
				if (x*x+y*y-1)%m == 0 {
					n++
				}
			}
		}
		if got := Count(m); got != n {
			t.Errorf("solutions modulo %d: %d, want %d", m, got, n)
		}
	}
	for k, m := 2, 4; k < 12; k, m = k+1, 2*m {
		if got := Count(m); got != 2*m {
			t.Errorf("solutions modulo 2^%d: %d, want %d", k, got, 2*m)
		}
	}
}
