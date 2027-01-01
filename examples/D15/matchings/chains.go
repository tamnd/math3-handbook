package matchings

import (
	"math"
	"math/big"
	"sort"
)

// Chain is a reversible chain on a finite list of states, with exact
// rational transition probabilities and stationary law.
type Chain struct {
	States []uint64
	Index  map[uint64]int
	Pi     []*big.Rat
	P      []map[int]*big.Rat // P[i][j] for the entries that are not 0
}

func newChain(states []uint64) *Chain {
	c := &Chain{States: states, Index: map[uint64]int{}}
	for i, s := range states {
		c.Index[s] = i
	}
	c.P = make([]map[int]*big.Rat, len(states))
	for i := range c.P {
		c.P[i] = map[int]*big.Rat{}
	}
	return c
}

func (c *Chain) add(i, j int, p *big.Rat) {
	if q, ok := c.P[i][j]; ok {
		q.Add(q, p)
	} else {
		c.P[i][j] = new(big.Rat).Set(p)
	}
}

// fillDiagonal puts on the diagonal what each row lacks to sum to 1.
func (c *Chain) fillDiagonal() {
	for i := range c.P {
		rest := big.NewRat(1, 1)
		for j, p := range c.P[i] {
			if j != i {
				rest.Sub(rest, p)
			}
		}
		c.P[i][i] = rest
	}
}

func ratPow(x *big.Rat, k int) *big.Rat {
	p := big.NewRat(1, 1)
	for ; k > 0; k-- {
		p.Mul(p, x)
	}
	return p
}

// region js-chain

// JSChain returns the lazy chain of Jerrum and Sinclair on all matchings
// of g with the activity lambda > 0: stay with probability 1/2, else pick
// an edge i uniformly, propose Move(s, i), and accept the proposal with
// probability min(1, pi(s')/pi(s)), where pi(s) is proportional to
// lambda^|s|.
func JSChain(g *Graph, lambda *big.Rat) *Chain {
	c := newChain(AllMatchings(g))
	z := new(big.Rat)
	w := make([]*big.Rat, len(c.States))
	for i, s := range c.States {
		w[i] = ratPow(lambda, Size(s))
		z.Add(z, w[i])
	}
	for i := range c.States {
		c.Pi = append(c.Pi, new(big.Rat).Quo(w[i], z))
	}
	half := big.NewRat(1, int64(2*g.M()))
	for i, s := range c.States {
		for e := 0; e < g.M(); e++ {
			t, ok := g.Move(s, e)
			if !ok {
				continue
			}
			j := c.Index[t]
			acc := new(big.Rat).Quo(w[j], w[i])
			if acc.Cmp(big.NewRat(1, 1)) > 0 {
				acc.SetInt64(1)
			}
			c.add(i, j, acc.Mul(acc, half))
		}
	}
	c.fillDiagonal()
	return c
}

// endregion

// BroderChain returns the lazy chain of Broder on the perfect and the
// near-perfect matchings of a graph with 2n vertices: stay with
// probability 1/2, else pick an edge i uniformly and make Move(s, i) if
// the result has at least n-1 edges. Its stationary law is uniform.
func BroderChain(g *Graph) *Chain {
	n := g.N / 2
	var states []uint64
	for _, s := range AllMatchings(g) {
		if Size(s) >= n-1 {
			states = append(states, s)
		}
	}
	c := newChain(states)
	for range states {
		c.Pi = append(c.Pi, big.NewRat(1, int64(len(states))))
	}
	p := big.NewRat(1, int64(2*g.M()))
	for i, s := range states {
		for e := 0; e < g.M(); e++ {
			t, ok := g.Move(s, e)
			if ok && Size(t) >= n-1 {
				c.add(i, c.Index[t], p)
			}
		}
	}
	c.fillDiagonal()
	return c
}

// DetailedBalance reports whether pi(i)P(i,j) = pi(j)P(j,i) for all i, j.
func (c *Chain) DetailedBalance() bool {
	for i := range c.P {
		for j, p := range c.P[i] {
			q, ok := c.P[j][i]
			if !ok {
				return false
			}
			a := new(big.Rat).Mul(c.Pi[i], p)
			b := new(big.Rat).Mul(c.Pi[j], q)
			if a.Cmp(b) != 0 {
				return false
			}
		}
	}
	return true
}

// Q returns pi(i)P(i,j).
func (c *Chain) Q(i, j int) *big.Rat {
	p, ok := c.P[i][j]
	if !ok {
		return new(big.Rat)
	}
	return new(big.Rat).Mul(c.Pi[i], p)
}

// Dirichlet returns (1/2) sum_{x,y} pi(x)P(x,y)(f(x)-f(y))^2.
func (c *Chain) Dirichlet(f []*big.Rat) *big.Rat {
	e := new(big.Rat)
	for i := range c.P {
		for j, p := range c.P[i] {
			d := new(big.Rat).Sub(f[i], f[j])
			d.Mul(d, d)
			d.Mul(d, p)
			d.Mul(d, c.Pi[i])
			e.Add(e, d)
		}
	}
	return e.Quo(e, big.NewRat(2, 1))
}

// Variance returns the variance of f under pi.
func (c *Chain) Variance(f []*big.Rat) *big.Rat {
	m, m2 := new(big.Rat), new(big.Rat)
	for i := range f {
		m.Add(m, new(big.Rat).Mul(c.Pi[i], f[i]))
		m2.Add(m2, new(big.Rat).Mul(c.Pi[i], new(big.Rat).Mul(f[i], f[i])))
	}
	return m2.Sub(m2, m.Mul(m, m))
}

// Eigenvalues returns the eigenvalues of P in decreasing order. It
// diagonalises the symmetric matrix sqrt(pi(i)/pi(j)) P(i,j) by the cyclic
// method of Jacobi in double precision, until the entries off the
// diagonal have a sum of squares below 1e-26.
func (c *Chain) Eigenvalues() []float64 {
	n := len(c.States)
	a := make([][]float64, n)
	pi := make([]float64, n)
	for i := range pi {
		pi[i], _ = c.Pi[i].Float64()
	}
	for i := range a {
		a[i] = make([]float64, n)
		for j, p := range c.P[i] {
			v, _ := p.Float64()
			a[i][j] = math.Sqrt(pi[i]/pi[j]) * v
		}
	}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			m := (a[i][j] + a[j][i]) / 2
			a[i][j], a[j][i] = m, m
		}
	}
	return jacobi(a)
}

func jacobi(a [][]float64) []float64 {
	n := len(a)
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += a[i][j] * a[i][j]
			}
		}
		if off < 1e-26 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if math.Abs(a[p][q]) < 1e-300 {
					continue
				}
				theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				if theta < 0 {
					t = -t
				}
				cs := 1 / math.Sqrt(t*t+1)
				sn := t * cs
				for k := 0; k < n; k++ {
					akp, akq := a[k][p], a[k][q]
					a[k][p] = cs*akp - sn*akq
					a[k][q] = sn*akp + cs*akq
				}
				for k := 0; k < n; k++ {
					apk, aqk := a[p][k], a[q][k]
					a[p][k] = cs*apk - sn*aqk
					a[q][k] = sn*apk + cs*aqk
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range ev {
		ev[i] = a[i][i]
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(ev)))
	return ev
}

// Gap returns 1 - lambda_2, the spectral gap, in double precision.
func (c *Chain) Gap() float64 {
	ev := c.Eigenvalues()
	return 1 - ev[1]
}

// GapAtLeast reports exactly whether the spectral gap is at least b, that
// is, whether E(f, f) >= b Var(f) for all f. It tests whether the
// symmetric rational matrix D(I - P) - b(D - pi pi^T), with D = diag(pi),
// is positive semidefinite, by elimination without row exchanges.
func (c *Chain) GapAtLeast(b *big.Rat) bool {
	n := len(c.States)
	k := make([][]*big.Rat, n)
	for i := range k {
		k[i] = make([]*big.Rat, n)
		for j := range k[i] {
			v := new(big.Rat).Mul(b, new(big.Rat).Mul(c.Pi[i], c.Pi[j]))
			if i == j {
				v.Add(v, new(big.Rat).Mul(c.Pi[i], new(big.Rat).Sub(big.NewRat(1, 1), b)))
			}
			if p, ok := c.P[i][j]; ok {
				v.Sub(v, new(big.Rat).Mul(c.Pi[i], p))
			}
			k[i][j] = v
		}
	}
	for p := 0; p < n; p++ {
		d := k[p][p]
		switch d.Sign() {
		case -1:
			return false
		case 0:
			for j := p + 1; j < n; j++ {
				if k[p][j].Sign() != 0 {
					return false
				}
			}
			continue
		}
		for i := p + 1; i < n; i++ {
			if k[i][p].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(k[i][p], d)
			for j := p + 1; j < n; j++ {
				if k[p][j].Sign() != 0 {
					k[i][j].Sub(k[i][j], new(big.Rat).Mul(f, k[p][j]))
				}
			}
		}
	}
	return true
}
