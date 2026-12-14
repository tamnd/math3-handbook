package limits

import (
	"math/big"
	"testing"
)

// a_n = (3n + 1)/(n + 2), with limit 3 and |a_n - 3| = 5/(n + 2).
func ratio(n int64) *big.Rat { return big.NewRat(3*n+1, n+2) }

// b_n = n/(n^2 + 1), with limit 0.
func small(n int64) *big.Rat { return big.NewRat(n, n*n+1) }

// c_n = 1 + (-1)^(n+1)/n, with limit 1: 2, 1/2, 4/3, 3/4 and so on.
func flip(n int64) *big.Rat {
	s := int64(1)
	if n%2 == 0 {
		s = -1
	}
	return new(big.Rat).Add(big.NewRat(1, 1), big.NewRat(s, n))
}

func TestIndexRatio(t *testing.T) {
	three := big.NewRat(3, 1)
	for _, c := range []struct {
		den  int64
		want int64
	}{{10, 49}, {100, 499}, {1000, 4999}} {
		got := Index(ratio, three, big.NewRat(1, c.den), 100000)
		if got != c.want {
			t.Errorf("eps = 1/%d: N = %d, want %d", c.den, got, c.want)
		}
	}
}

func TestIndexOthers(t *testing.T) {
	zero, one := new(big.Rat), big.NewRat(1, 1)
	// n/(n^2+1) < 1/100 iff n^2 - 100n + 1 > 0 iff n >= 100.
	if got := Index(small, zero, big.NewRat(1, 100), 10000); got != 100 {
		t.Errorf("small: N = %d, want 100", got)
	}
	// |c_n - 1| = 1/n < 1/10 iff n >= 11.
	if got := Index(flip, one, big.NewRat(1, 10), 1000); got != 11 {
		t.Errorf("flip: N = %d, want 11", got)
	}
	// (-1)^n does not tend to 1. With eps = 1 and max = 49 the last term -1 is outside, so N = max + 1.
	// With max = 50 the program answers 50, from one term: only a proof can say what happens later.
	alt := func(n int64) *big.Rat { return big.NewRat(1-2*(n%2), 1) }
	if got := Index(alt, one, big.NewRat(1, 1), 49); got != 50 {
		t.Errorf("alt, max 49: N = %d, want 50", got)
	}
	if got := Index(alt, one, big.NewRat(1, 1), 50); got != 50 {
		t.Errorf("alt, max 50: N = %d, want 50", got)
	}
}

func TestTerms(t *testing.T) {
	ts := Terms(flip, 50)
	want := []string{"2/1", "1/2", "4/3", "3/4"}
	for i, w := range want {
		if ts[i].RatString() != w && ts[i].String() != w {
			t.Errorf("term %d = %s, want %s", i+1, ts[i].String(), w)
		}
	}
	if len(ts) != 50 || ts[49].String() != "49/50" {
		t.Errorf("term 50 = %s, want 49/50", ts[49].String())
	}
}

// d_n = 1 + (-1)^n 10/n^2, with limit 1 and |d_n - 1| = 10/n^2 (exercise seq-index-compute).
func wobble(n int64) *big.Rat {
	s := int64(10)
	if n%2 == 1 {
		s = -10
	}
	return new(big.Rat).Add(big.NewRat(1, 1), big.NewRat(s, n*n))
}

func TestIndexExercise(t *testing.T) {
	one := big.NewRat(1, 1)
	for _, c := range []struct{ den, max, want int64 }{
		{10, 100000, 11}, {100, 100000, 32}, {1000, 100000, 101}, {1000, 20, 21},
	} {
		if got := Index(wobble, one, big.NewRat(1, c.den), c.max); got != c.want {
			t.Errorf("eps = 1/%d, max = %d: N = %d, want %d", c.den, c.max, got, c.want)
		}
	}
}
