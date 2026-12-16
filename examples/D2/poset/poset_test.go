package poset

import (
	"slices"
	"testing"
)

func TestBoolean(t *testing.T) {
	for n := 0; n <= 5; n++ {
		p := Boolean(n)
		mu := p.Mobius()
		for s := range p.N {
			for u := range p.N {
				if !p.Leq[s][u] {
					continue
				}
				want := int64(1)
				if (popcount(u)-popcount(s))%2 == 1 {
					want = -1
				}
				if mu[s][u] != want {
					t.Fatalf("B_%d: mu(%b, %b) = %d, want %d", n, s, u, mu[s][u], want)
				}
			}
		}
	}
}

func popcount(m int) int {
	c := 0
	for ; m > 0; m &= m - 1 {
		c++
	}
	return c
}

func TestInverse(t *testing.T) {
	for _, n := range []int{12, 36, 60} {
		p, _ := Divisors(n)
		got := p.Mul(p.Zeta(), p.Mobius())
		if !slices.EqualFunc(got, p.Delta(), slices.Equal) {
			t.Fatalf("zeta mu is not delta for the divisors of %d", n)
		}
		got = p.Mul(p.Mobius(), p.Zeta())
		if !slices.EqualFunc(got, p.Delta(), slices.Equal) {
			t.Fatalf("mu zeta is not delta for the divisors of %d", n)
		}
	}
}

func TestDivisors(t *testing.T) {
	for _, n := range []int{12, 30, 36, 60, 360} {
		p, ds := Divisors(n)
		mu := p.Mobius()
		for s := range p.N {
			for u := range p.N {
				if p.Leq[s][u] && mu[s][u] != MobiusNumber(ds[u]/ds[s]) {
					t.Fatalf("mu(%d, %d) = %d", ds[s], ds[u], mu[s][u])
				}
			}
		}
	}
	// the arithmetic mu for n = 1, ..., 12
	want := []int64{1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0}
	for n := 1; n <= 12; n++ {
		if MobiusNumber(n) != want[n-1] {
			t.Errorf("MobiusNumber(%d) = %d", n, MobiusNumber(n))
		}
	}
}

func TestTotient(t *testing.T) {
	// phi(n) = sum over d | n of mu(d) n / d, and the sum of phi(d) over d | n is n
	phi := func(n int) int {
		c := 0
		for k := 1; k <= n; k++ {
			a, b := k, n
			for b != 0 {
				a, b = b, a%b
			}
			if a == 1 {
				c++
			}
		}
		return c
	}
	for n := 1; n <= 60; n++ {
		var byMu int64
		sum := 0
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				byMu += MobiusNumber(d) * int64(n/d)
				sum += phi(d)
			}
		}
		if byMu != int64(phi(n)) || sum != n {
			t.Fatalf("n = %d: %d, %d, phi = %d", n, byMu, sum, phi(n))
		}
	}
}

func TestSubspaces(t *testing.T) {
	sizes := []int{1, 2, 5, 16, 67, 374}
	for k := 0; k <= 5; k++ {
		p, sub := Subspaces(k)
		if p.N != sizes[k] {
			t.Fatalf("F_2^%d has %d subspaces, want %d", k, p.N, sizes[k])
		}
		if k > 4 {
			continue
		}
		mu := p.Mobius()
		for u := range p.N {
			j := popcount(int(sub[u])) // 2^dim
			dim := 0
			for ; j > 1; j /= 2 {
				dim++
			}
			want := int64(1) << (dim * (dim - 1) / 2)
			if dim%2 == 1 {
				want = -want
			}
			if mu[0][u] != want {
				t.Fatalf("k = %d: mu(0, U) = %d for dim U = %d", k, mu[0][u], dim)
			}
		}
	}
}

func TestPartitions(t *testing.T) {
	bell := []int{1, 1, 2, 5, 15, 52, 203}
	fact := int64(1)
	for n := 1; n <= 6; n++ {
		p, parts := Partitions(n)
		if p.N != bell[n] {
			t.Fatalf("Pi_%d has %d elements", n, p.N)
		}
		if Blocks(parts[0]) != n || Blocks(parts[p.N-1]) != 1 {
			t.Fatalf("Pi_%d: wrong ends", n)
		}
		want := fact
		if n%2 == 0 {
			want = -want
		}
		if got := p.Mobius()[0][p.N-1]; got != want {
			t.Errorf("mu of Pi_%d = %d, want %d", n, got, want)
		}
		fact *= int64(n)
	}
}

func TestStirlingByMobius(t *testing.T) {
	// the sum of mu(0, tau) over the tau with k blocks is (-1)^(n-k) c(n, k)
	p, parts := Partitions(5)
	mu := p.Mobius()
	sum := make([]int64, 6)
	for u, a := range parts {
		sum[Blocks(a)] += mu[0][u]
	}
	want := []int64{0, 24, -50, 35, -10, 1}
	if !slices.Equal(sum, want) {
		t.Errorf("sums = %v, want %v", sum, want)
	}
}

func TestConnected(t *testing.T) {
	want := []int64{1, 1, 4, 38, 728, 26704}
	for n := 1; n <= 6; n++ {
		if got := ConnectedByInversion(n); got != want[n-1] {
			t.Errorf("ConnectedByInversion(%d) = %d, want %d", n, got, want[n-1])
		}
	}
}

// the six-element poset of the figure: 0 < a, b, c; a, b < d; d, c < 1
func six() *Poset {
	return FromCovers(6, [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 4}, {2, 4}, {4, 5}, {3, 5}})
}

func TestSix(t *testing.T) {
	p := six()
	mu := p.Mobius()
	got := []int64{mu[0][0], mu[0][1], mu[0][2], mu[0][3], mu[0][4], mu[0][5]}
	if !slices.Equal(got, []int64{1, -1, -1, -1, 1, 1}) {
		t.Errorf("mu(0, .) = %v", got)
	}
	c := p.Chains(0, 5)
	if !slices.Equal(c[:4], []int64{0, 1, 4, 2}) {
		t.Errorf("chains = %v", c)
	}
	if len(p.Interval(0, 5)) != 6 || len(p.Interval(1, 5)) != 3 {
		t.Errorf("intervals %v %v", p.Interval(0, 5), p.Interval(1, 5))
	}
}

func TestHall(t *testing.T) {
	// mu(s, t) is the alternating sum of the chain counts
	posets := []*Poset{six(), Boolean(4)}
	pd, _ := Divisors(72)
	pp, _ := Partitions(5)
	posets = append(posets, pd, pp)
	for _, p := range posets {
		mu := p.Mobius()
		c := p.Chains(0, p.N-1)
		var alt int64
		for i, x := range c {
			if i%2 == 0 {
				alt += x
			} else {
				alt -= x
			}
		}
		if alt != mu[0][p.N-1] {
			t.Errorf("Hall: %d, mu = %d", alt, mu[0][p.N-1])
		}
	}
}

func TestDuval(t *testing.T) {
	w := []int{1, 0, 1, 1, 0, 1, 0, 0, 1}
	f := Duval(w)
	want := [][]int{{1}, {0, 1, 1}, {0, 1}, {0, 0, 1}}
	if !slices.EqualFunc(f, want, slices.Equal) {
		t.Errorf("Duval = %v", f)
	}
	for k := 2; k <= 3; k++ {
		for n := 1; n <= 10; n++ {
			if got := int64(len(LyndonWords(k, n))); got != LyndonCount(k, n) {
				t.Errorf("k = %d, n = %d: %d Lyndon words, formula %d", k, n, got, LyndonCount(k, n))
			}
		}
	}
	six := LyndonWords(2, 6)
	if len(six) != 9 || !slices.Equal(six[0], []int{0, 0, 0, 0, 0, 1}) || !slices.Equal(six[8], []int{0, 1, 1, 1, 1, 1}) {
		t.Errorf("binary Lyndon words of length 6: %v", six)
	}
}

func TestNecklaces(t *testing.T) {
	// the necklaces of length n are the primitive necklaces of the lengths d | n
	phiSum := func(k, n int) int64 {
		var s int64
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				c := 0
				for j := 1; j <= d; j++ {
					a, b := j, d
					for b != 0 {
						a, b = b, a%b
					}
					if a == 1 {
						c++
					}
				}
				s += int64(c) * pow(int64(k), n/d)
			}
		}
		return s / int64(n)
	}
	for k := 2; k <= 4; k++ {
		for n := 1; n <= 12; n++ {
			var s int64
			for d := 1; d <= n; d++ {
				if n%d == 0 {
					s += LyndonCount(k, d)
				}
			}
			if s != phiSum(k, n) {
				t.Errorf("k = %d, n = %d: %d, %d", k, n, s, phiSum(k, n))
			}
		}
	}
}
