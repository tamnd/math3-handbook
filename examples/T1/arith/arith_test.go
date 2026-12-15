package arith

import "testing"

const n = 100000

func brute(m int) (phi, tau, sigma int64, mu int) {
	for d := 1; d <= m; d++ {
		if m%d == 0 {
			tau++
			sigma += int64(d)
		}
		if gcd(d, m) == 1 {
			phi++
		}
	}
	mu, r := 1, m
	for p := 2; p*p <= r; p++ {
		if r%p == 0 {
			r /= p
			if r%p == 0 {
				return phi, tau, sigma, 0
			}
			mu = -mu
		}
	}
	if r > 1 {
		mu = -mu
	}
	return
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func TestSieveSmall(t *testing.T) {
	tb := Sieve(2000)
	for m := 1; m <= 2000; m++ {
		phi, tau, sigma, mu := brute(m)
		if tb.Phi[m] != phi || tb.Tau[m] != tau || tb.Sigma[m] != sigma || tb.Mu[m] != mu {
			t.Fatalf("m = %d: got %d %d %d %d, want %d %d %d %d", m, tb.Phi[m], tb.Tau[m], tb.Sigma[m], tb.Mu[m],
				phi, tau, sigma, mu)
		}
	}
	if tb.Tau[72] != 12 || tb.Sigma[72] != 195 {
		t.Fatal("72")
	}
}

func TestIdentities(t *testing.T) {
	tb := Sieve(n)
	one, id, eps, mu := make([]int64, n+1), make([]int64, n+1), make([]int64, n+1), make([]int64, n+1)
	for m := 1; m <= n; m++ {
		one[m], id[m], mu[m] = 1, int64(m), int64(tb.Mu[m])
	}
	eps[1] = 1
	check := func(name string, got, want []int64) {
		for m := 1; m <= n; m++ {
			if got[m] != want[m] {
				t.Fatalf("%s fails at %d: %d != %d", name, m, got[m], want[m])
			}
		}
	}
	check("mu * 1 = eps", Conv(mu, one), eps)
	check("phi * 1 = id", Conv(tb.Phi, one), id)
	check("id * 1 = sigma", Conv(id, one), tb.Sigma)
	check("1 * 1 = tau", Conv(one, one), tb.Tau)
	check("inverse of 1 = mu", Inverse(one), mu)
	check("phi = mu * id", Conv(mu, id), tb.Phi)
	if f := Conv(tb.Tau, Inverse(tb.Tau)); f[1] != 1 {
		t.Fatal("tau * tau^-1")
	} else {
		check("tau * tau^-1 = eps", f, eps)
	}
}

// irreducible counts the monic irreducible polynomials of degree d modulo p by trial division.
func irreducible(p, d int) int {
	polys := func(deg int) [][]int { // all monic polynomials of degree deg, low coefficient first
		var out [][]int
		total := 1
		for i := 0; i < deg; i++ {
			total *= p
		}
		for k := 0; k < total; k++ {
			c, x := make([]int, deg+1), k
			for i := 0; i < deg; i++ {
				c[i], x = x%p, x/p
			}
			c[deg] = 1
			out = append(out, c)
		}
		return out
	}
	divides := func(g, f []int) bool { // g monic
		r := append([]int(nil), f...)
		for i := len(r) - 1; i >= len(g)-1; i-- {
			q := r[i]
			for j := range g {
				r[i-len(g)+1+j] = ((r[i-len(g)+1+j]-q*g[j])%p + p) % p
			}
		}
		for i := 0; i < len(g)-1; i++ {
			if r[i] != 0 {
				return false
			}
		}
		return true
	}
	count := 0
	for _, f := range polys(d) {
		ok := true
		for e := 1; 2*e <= d && ok; e++ {
			for _, g := range polys(e) {
				if divides(g, f) {
					ok = false
					break
				}
			}
		}
		if ok {
			count++
		}
	}
	return count
}

func TestIrreducibleCount(t *testing.T) {
	tb := Sieve(20)
	formula := func(p, d int) int {
		s := 0
		for e := 1; e <= d; e++ {
			if d%e == 0 {
				pw := 1
				for i := 0; i < d/e; i++ {
					pw *= p
				}
				s += tb.Mu[e] * pw
			}
		}
		return s / d
	}
	for _, c := range []struct{ p, maxd int }{{2, 8}, {3, 5}, {5, 3}} {
		for d := 1; d <= c.maxd; d++ {
			if got, want := irreducible(c.p, d), formula(c.p, d); got != want {
				t.Errorf("p = %d, degree %d: %d irreducible, formula %d", c.p, d, got, want)
			}
		}
	}
}
