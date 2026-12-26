package equations

import (
	"math/big"
	"slices"
)

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// Smooth lists the integers from 1 to n that have only the given primes.
func Smooth(primes []int64, n int64) []int64 {
	s := []int64{1}
	for _, p := range primes {
		var t []int64
		for _, x := range s {
			for ; x <= n; x *= p {
				t = append(t, x)
			}
		}
		s = t
	}
	slices.Sort(s)
	return s
}

// region equations

// Equations lists the triples a + b = c of coprime positive integers with
// a <= b and c <= n whose prime factors are all in the list.
func Equations(primes []int64, n int64) [][3]int64 {
	s := Smooth(primes, n)
	in := make(map[int64]bool, len(s))
	for _, x := range s {
		in[x] = true
	}
	var out [][3]int64
	for _, c := range s {
		for _, a := range s {
			if 2*a > c {
				break
			}
			if in[c-a] && gcd(a, c) == 1 {
				out = append(out, [3]int64{a, c - a, c})
			}
		}
	}
	return out
}

// Pairs lists the solutions of x + y = 1 that come from the equations: the
// number x is one of a/c, b/c, c/a, c/b, -a/b, -b/a.
func Pairs(eq [][3]int64) map[string]bool {
	out := map[string]bool{}
	for _, e := range eq {
		a, b, c := e[0], e[1], e[2]
		for _, f := range [][2]int64{{a, c}, {b, c}, {c, a}, {c, b}, {-a, b}, {-b, a}} {
			out[big.NewRat(f[0], f[1]).String()] = true
		}
	}
	return out
}

// endregion

// Form is a binary form: Form[k] is the coefficient of a^(n-k) b^k, where n
// is the degree len(Form) - 1.
type Form []*big.Int

func zero(n int) Form {
	f := make(Form, n+1)
	for i := range f {
		f[i] = new(big.Int)
	}
	return f
}

// Times returns the product of two forms.
func (f Form) Times(g Form) Form {
	h := zero(len(f) + len(g) - 2)
	for i, x := range f {
		for j, y := range g {
			h[i+j].Add(h[i+j], new(big.Int).Mul(x, y))
		}
	}
	return h
}

// Plus returns f + s g for two forms of the same degree.
func (f Form) Plus(s int64, g Form) Form {
	if len(f) != len(g) {
		panic("equations: different degrees")
	}
	h := zero(len(f) - 1)
	for i := range h {
		h[i].Add(f[i], new(big.Int).Mul(big.NewInt(s), g[i]))
	}
	return h
}

// Equal says that two forms have the same coefficients.
func (f Form) Equal(g Form) bool {
	return slices.EqualFunc(f, g, func(x, y *big.Int) bool { return x.Cmp(y) == 0 })
}

// Power returns f^n.
func (f Form) Power(n int) Form {
	r := NewForm(1)
	for range n {
		r = r.Times(f)
	}
	return r
}

// NewForm returns the form with the given coefficients.
func NewForm(c ...int64) Form {
	f := make(Form, len(c))
	for i, x := range c {
		f[i] = big.NewInt(x)
	}
	return f
}

// Thue returns the forms A_N, B_N and C_N of Section 10.5.
func Thue(n int) (a, b, c Form) {
	a, b, c = zero(n), zero(n), zero(n)
	for k := range n + 1 {
		x := new(big.Int).Binomial(int64(3*n+1), int64(k))
		x.Mul(x, new(big.Int).Binomial(int64(2*n-k), int64(n)))
		a[k] = x
		b[n-k] = new(big.Int).Set(x)
		if n%2 == 1 {
			b[n-k].Neg(b[n-k])
		}
		// A_N(a + b, -b) has the term x (a + b)^(n-k) (-b)^k.
		c = c.Plus(1, NewForm(1, 1).Power(n-k).Times(NewForm(0, -1).Power(k)).Times(Form{x}))
	}
	return a, b, c
}

// Radicals returns the products of the different primes of 0, ..., n.
func Radicals(n int64) []int64 {
	r := make([]int64, n+1)
	for i := range r {
		r[i] = 1
	}
	for p := int64(2); p <= n; p++ {
		if r[p] == 1 {
			for k := p; k <= n; k += p {
				r[k] *= p
			}
		}
	}
	return r
}

// Hits counts the equations a + b = c of coprime integers 1 <= a <= b with
// c < n, and lists the ones with rad(abc) < c.
func Hits(n int64) (all int, hits [][3]int64) {
	r := Radicals(n)
	for c := int64(2); c < n; c++ {
		for a := int64(1); 2*a <= c; a++ {
			if gcd(a, c) != 1 {
				continue
			}
			all++
			if r[a]*r[c-a]*r[c] < c {
				hits = append(hits, [3]int64{a, c - a, c})
			}
		}
	}
	return all, hits
}
