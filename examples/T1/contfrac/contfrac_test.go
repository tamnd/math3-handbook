package contfrac

import (
	"math/big"
	"reflect"
	"testing"
)

const pi50 = "3.14159265358979323846264338327950288419716939937510"

func TestExpand(t *testing.T) {
	if got := Expand(67, 29); !reflect.DeepEqual(got, []int64{2, 3, 4, 2}) {
		t.Fatalf("67/29: %v", got)
	}
	if got := Expand(-7, 3); !reflect.DeepEqual(got, []int64{-3, 1, 2}) {
		t.Fatalf("-7/3: %v", got)
	}
	p, q := Convergents(Ints(Expand(67, 29)))
	want := [][2]int64{{2, 1}, {7, 3}, {30, 13}, {67, 29}}
	for i, w := range want {
		if p[i].Int64() != w[0] || q[i].Int64() != w[1] {
			t.Fatalf("convergent %d: %v/%v", i, p[i], q[i])
		}
	}
}

func TestPi(t *testing.T) {
	x, _ := new(big.Rat).SetString(pi50)
	a := ExpandRat(x)
	want := []int64{3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1}
	for i, w := range want {
		if a[i].Int64() != w {
			t.Fatalf("a_%d = %v, want %d", i, a[i], w)
		}
	}
	p, q := Convergents(a[:6])
	got := []string{}
	for i := range p {
		got = append(got, new(big.Rat).SetFrac(p[i], q[i]).RatString())
	}
	if !reflect.DeepEqual(got, []string{"3", "22/7", "333/106", "355/113", "103993/33102", "104348/33215"}) {
		t.Fatalf("convergents of pi: %v", got)
	}
	// The determinant p_n q_{n-1} - p_{n-1} q_n = (-1)^(n-1).
	p, q = Convergents(a[:40])
	for n := 1; n < len(p); n++ {
		det := new(big.Int).Sub(new(big.Int).Mul(p[n], q[n-1]), new(big.Int).Mul(p[n-1], q[n]))
		if det.Int64() != 1-2*int64((n-1)%2) {
			t.Fatalf("determinant at %d: %v", n, det)
		}
	}
	for _, c := range []struct {
		n    int64
		want string
	}{{7, "22/7"}, {100, "311/99"}, {1000, "355/113"}, {16603, "355/113"}, {16604, "52163/16604"}, {40000, "104348/33215"}} {
		if got := Best(x, c.n).RatString(); got != c.want {
			t.Fatalf("Best(pi, %d) = %s, want %s", c.n, got, c.want)
		}
	}
}

// bruteBest finds the nearest fraction with denominator at most n by search.
func bruteBest(x *big.Rat, n int64) *big.Rat {
	var best *big.Rat
	for q := int64(1); q <= n; q++ {
		num := new(big.Int).Mul(x.Num(), big.NewInt(q))
		p := new(big.Int).Quo(num, x.Denom())
		for _, pp := range []*big.Int{p, new(big.Int).Add(p, big.NewInt(1))} {
			c := new(big.Rat).SetFrac(pp, big.NewInt(q))
			if best == nil || dist(x, c).Cmp(dist(x, best)) < 0 {
				best = c
			}
		}
	}
	return best
}

func TestBestBrute(t *testing.T) {
	for _, s := range []string{pi50, "0.2422", "1.41421356237309504880", "2.71828182845904523536", "0.6"} {
		x, _ := new(big.Rat).SetString(s)
		for n := int64(1); n <= 300; n++ {
			if got, want := Best(x, n), bruteBest(x, n); got.Cmp(want) != 0 {
				t.Fatalf("Best(%s, %d) = %s, search gives %s", s, n, got.RatString(), want.RatString())
			}
		}
	}
}

func TestSqrt(t *testing.T) {
	cases := map[int64][]int64{2: {2}, 3: {1, 2}, 7: {1, 1, 1, 4}, 13: {1, 1, 1, 1, 6}, 19: {2, 1, 3, 1, 2, 8}, 61: {1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14}}
	for d, want := range cases {
		if _, got := Sqrt(d); !reflect.DeepEqual(got, want) {
			t.Fatalf("sqrt %d: %v", d, got)
		}
	}
	longest, at := 0, int64(0)
	for d := int64(2); d <= 1000; d++ {
		a0, per := Sqrt(d)
		if per == nil {
			if a0*a0 != d {
				t.Fatalf("%d is no square", d)
			}
			continue
		}
		k := len(per)
		if d <= 200 && k > longest {
			longest, at = k, d
		}
		// The period ends with 2 a_0, and the rest of it is a palindrome.
		for i := 0; i < k-1; i++ {
			if per[i] != per[k-2-i] {
				t.Fatalf("period of sqrt %d is no palindrome: %v", d, per)
			}
		}
		// p_{k-1}^2 - d q_{k-1}^2 = (-1)^k, a solution of Pell's equation (Chapter 8).
		a := append([]int64{a0}, per[:k-1]...)
		p, q := Convergents(Ints(a))
		v := new(big.Int).Sub(new(big.Int).Mul(p[k-1], p[k-1]), new(big.Int).Mul(big.NewInt(d), new(big.Int).Mul(q[k-1], q[k-1])))
		if v.Int64() != 1-2*int64(k%2) {
			t.Fatalf("sqrt %d: p^2 - d q^2 = %v", d, v)
		}
	}
	if longest != 22 || at != 166 {
		t.Fatalf("longest period for d <= 200: %d at %d", longest, at)
	}
}

// TestPeriods counts the period lengths for d <= 10^5, for the exercise.
func TestPeriods(t *testing.T) {
	odd, longest, at := 0, 0, int64(0)
	for d := int64(2); d <= 100000; d++ {
		_, per := Sqrt(d)
		if len(per)%2 == 1 {
			odd++
		}
		if len(per) > longest {
			longest, at = len(per), d
		}
	}
	t.Logf("d <= 10^5: %d odd periods, longest period %d at d = %d", odd, longest, at)
}
