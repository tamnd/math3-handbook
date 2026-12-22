// Package mixing computes the examples of P4 Chapter 4 on the time a finite Markov chain needs to come close to its
// stationary law.
//
// It finds the distance d(t) by powers of the transition matrix, the exact distance after k riffle shuffles in
// rational numbers, the spectral gap of a reversible chain by the power method, and the conductance of a small chain
// by a search over all sets. The random parts take a generator of Go's math/rand/v2, so that a run with a fixed seed
// prints the same numbers each time.
package mixing

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// Matrix is the transition matrix of a chain on 0, ..., len-1.
type Matrix [][]float64

func zero(n int) Matrix {
	P := make(Matrix, n)
	for i := range P {
		P[i] = make([]float64, n)
	}
	return P
}

// region tv
// Mul returns the matrix product PQ.
func Mul(P, Q Matrix) Matrix {
	R := zero(len(P))
	for x := range P {
		for z, p := range P[x] {
			for y, q := range Q[z] {
				R[x][y] += p * q
			}
		}
	}
	return R
}

// TV returns the total variation distance of two laws on the same finite set.
func TV(mu, nu []float64) float64 {
	s := 0.0
	for i := range mu {
		s += math.Abs(mu[i] - nu[i])
	}
	return s / 2
}

// Distance returns d(0), ..., d(T): d(t) is the largest total variation distance between a row of P^t and the
// stationary law pi.
func Distance(P Matrix, pi []float64, T int) []float64 {
	d, Pt := make([]float64, T+1), zero(len(P))
	for x := range Pt {
		Pt[x][x] = 1
	}
	for t := range d {
		for x := range Pt {
			d[t] = max(d[t], TV(Pt[x], pi))
		}
		Pt = Mul(Pt, P)
	}
	return d
}

// MixingTime returns the first t with d[t] <= eps, or -1 if there is none.
func MixingTime(d []float64, eps float64) int {
	for t, v := range d {
		if v <= eps {
			return t
		}
	}
	return -1
}

// endregion

// DistanceFrom returns the distances from the start x only, by vector-matrix products.
func DistanceFrom(P Matrix, pi []float64, x, T int) []float64 {
	d, mu := make([]float64, T+1), make([]float64, len(P))
	mu[x] = 1
	for t := range d {
		d[t] = TV(mu, pi)
		next := make([]float64, len(P))
		for z, m := range mu {
			if m > 0 {
				for y, p := range P[z] {
					next[y] += m * p
				}
			}
		}
		mu = next
	}
	return d
}

// TwoStarts returns the largest total variation distance between two rows of P^t, for t = 0, ..., T.
func TwoStarts(P Matrix, T int) []float64 {
	d, Pt := make([]float64, T+1), zero(len(P))
	for x := range Pt {
		Pt[x][x] = 1
	}
	for t := range d {
		for x := range Pt {
			for y := range x {
				d[t] = max(d[t], TV(Pt[x], Pt[y]))
			}
		}
		Pt = Mul(Pt, P)
	}
	return d
}

// Lazy returns (P + I)/2.
func Lazy(P Matrix) Matrix {
	L := zero(len(P))
	for x := range P {
		for y, p := range P[x] {
			L[x][y] = p / 2
		}
		L[x][x] += 0.5
	}
	return L
}

// GraphWalk returns the walk to a uniform neighbour on a graph with the given adjacency test, and its stationary law
// deg(x) / sum of the degrees.
func GraphWalk(n int, adjacent func(x, y int) bool) (Matrix, []float64) {
	P, deg, vol := zero(n), make([]float64, n), 0.0
	for x := range n {
		for y := range n {
			if x != y && adjacent(x, y) {
				P[x][y] = 1
				deg[x]++
			}
		}
		vol += deg[x]
	}
	for x := range n {
		for y := range n {
			P[x][y] /= deg[x]
		}
		deg[x] /= vol
	}
	return P, deg
}

// LazyCycle is the lazy walk on the cycle of n >= 3 states.
func LazyCycle(n int) (Matrix, []float64) {
	P, pi := GraphWalk(n, func(x, y int) bool { return (x+1)%n == y || (y+1)%n == x })
	return Lazy(P), pi
}

// LazyCube is the lazy walk on the hypercube {0, 1}^n. The state x lists the coordinates as the bits of x.
func LazyCube(n int) (Matrix, []float64) {
	P, pi := GraphWalk(1<<n, func(x, y int) bool { return bits.OnesCount(uint(x^y)) == 1 })
	return Lazy(P), pi
}

// LazyCliques is the lazy walk on two complete graphs with n vertices each, joined by the edge from n-1 to n.
func LazyCliques(n int) (Matrix, []float64) {
	P, pi := GraphWalk(2*n, func(x, y int) bool {
		return (x < n) == (y < n) || x+y == 2*n-1 && (x == n || y == n)
	})
	return Lazy(P), pi
}

// CubeWeight is the number of ones of the lazy walk on {0, 1}^n, a chain on 0, ..., n with the binomial law as its
// stationary law. From the state 0 its distance to stationarity is that of the walk itself.
func CubeWeight(n int) (Matrix, []float64) {
	P, pi := zero(n+1), make([]float64, n+1)
	pi[0] = math.Pow(2, -float64(n))
	for k := range n + 1 {
		P[k][k] = 0.5
		if k < n {
			P[k][k+1] = float64(n-k) / float64(2*n)
			pi[k+1] = pi[k] * float64(n-k) / float64(k+1)
		}
		if k > 0 {
			P[k][k-1] = float64(k) / float64(2*n)
		}
	}
	return P, pi
}

// region riffle
// Eulerian returns a[r], the number of orders of n cards with exactly r rising sequences, for r = 1, ..., n.
func Eulerian(n int) []*big.Int {
	a := []*big.Int{big.NewInt(0), big.NewInt(1)}
	for m := 2; m <= n; m++ {
		b := make([]*big.Int, m+1)
		b[0] = big.NewInt(0)
		for r := 1; r <= m; r++ {
			b[r] = new(big.Int).Mul(big.NewInt(int64(m-r+1)), a[r-1])
			if r < m {
				b[r].Add(b[r], new(big.Int).Mul(big.NewInt(int64(r)), a[r]))
			}
		}
		a = b
	}
	return a
}

// RiffleTV returns the exact total variation distance between n cards after k riffle shuffles and the uniform law.
// Each order with r rising sequences has the probability C(2^k + n - r, n) / 2^(nk).
func RiffleTV(n, k int) *big.Rat {
	uniform := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).MulRange(1, int64(n)))
	all := new(big.Int).Lsh(big.NewInt(1), uint(n*k))
	sum := new(big.Rat)
	for r, count := range Eulerian(n) {
		if r == 0 {
			continue
		}
		ways := new(big.Int)
		if top := int64(1)<<k + int64(n-r); top >= int64(n) {
			ways.Binomial(top, int64(n))
		}
		q := new(big.Rat).SetFrac(ways, all)
		q.Sub(q, uniform).Abs(q)
		sum.Add(sum, q.Mul(q, new(big.Rat).SetInt(count)))
	}
	return sum.Mul(sum, big.NewRat(1, 2))
}

// endregion

// Float returns the float64 nearest to q.
func Float(q *big.Rat) float64 { v, _ := q.Float64(); return v }

// DistinctStrings returns the probability that n random strings of t fair bits are distinct.
func DistinctStrings(n, t int) float64 {
	p := 1.0
	for k := range n {
		p *= max(0, 1-float64(k)/math.Pow(2, float64(t)))
	}
	return p
}

// Collected returns the law of the number of different kinds among t uniform draws from n kinds.
func Collected(n, t int) []float64 {
	p := make([]float64, n+1)
	p[0] = 1
	for range t {
		for m := n; m >= 0; m-- {
			p[m] *= float64(m) / float64(n)
			if m > 0 {
				p[m] += p[m-1] * float64(n-m+1) / float64(n)
			}
		}
	}
	return p
}

// TopToRandomTV returns the exact total variation distance between n cards after t top-to-random shuffles and the
// uniform law, by the formula of the exercise on the inverse shuffle.
func TopToRandomTV(n, t int) float64 {
	p := Collected(n, t)
	sum, ratio, fact := 0.0, 0.0, 1.0 // ratio = n! times the probability of an order, fact = l!
	for l := 1; l <= n; l++ {
		fact *= float64(l)
		if l == 1 {
			ratio = p[n] + p[n-1]
		} else {
			ratio += p[n-l] * fact
		}
		share := 1 / fact
		if l < n {
			share -= 1 / (fact * float64(l+1))
		}
		sum += share * math.Abs(ratio-1)
	}
	return sum / 2
}

// region gap
// Gap estimates the spectral gap 1 - lambda_2 of an irreducible reversible chain P with the stationary law pi and
// lambda_2 > -1. It runs the power method on (I + A)/2, where A(x, y) = sqrt(pi(x)/pi(y)) P(x, y) is symmetric, and
// keeps the vector orthogonal to the eigenvector sqrt(pi) of the eigenvalue 1. The estimate is never below the gap,
// up to rounding. Only the chain that always jumps between two states has lambda_2 = -1.
func Gap(P Matrix, pi []float64, steps int, rng *rand.Rand) float64 {
	n := len(P)
	v, w := make([]float64, n), make([]float64, n)
	for x := range v {
		v[x] = rng.NormFloat64()
	}
	lambda := 0.0
	for range steps {
		dot, norm := 0.0, 0.0
		for x := range v {
			dot += v[x] * math.Sqrt(pi[x])
		}
		for x := range v {
			v[x] -= dot * math.Sqrt(pi[x])
			norm += v[x] * v[x]
		}
		lambda = 0
		for x := range v {
			w[x] = 0
			for y := range v {
				w[x] += math.Sqrt(pi[x]/pi[y]) * P[x][y] * v[y]
			}
			lambda += v[x] * w[x] / norm
		}
		for x := range v {
			v[x] = (v[x] + w[x]) / 2 / math.Sqrt(norm)
		}
	}
	return 1 - lambda
}

// endregion

// region conductance
// Conductance returns the smallest Q(A, not A) / pi(A) over the sets A with 0 < pi(A) <= 1/2, and a set where it is
// attained. Bit x of the set says whether x is in A. The work grows like 2^n, so n should be at most about 20.
func Conductance(P Matrix, pi []float64) (phi float64, set uint) {
	n := len(P)
	phi = math.Inf(1)
	for A := uint(1); A < 1<<n; A++ {
		mass, flow := 0.0, 0.0
		for x := range n {
			if A>>x&1 == 0 {
				continue
			}
			mass += pi[x]
			for y := range n {
				if A>>y&1 == 0 {
					flow += pi[x] * P[x][y]
				}
			}
		}
		if mass <= 0.5+1e-12 && flow/mass < phi {
			phi, set = flow/mass, A
		}
	}
	return phi, set
}

// endregion

// TwoModes returns the Metropolis chain on {0, ..., 30} for the target proportional to
// exp(-beta ((x-15)^2 - 64)^2 / 64^2), and the target. The modes are 7 and 23. The proposal is a step up or down with
// the probability 1/2 each, and a step out of the set is rejected.
func TwoModes(beta float64) (Matrix, []float64) {
	P, pi, sum := zero(31), make([]float64, 31), 0.0
	for x := range pi {
		u := (float64((x-15)*(x-15)) - 64) / 64
		pi[x] = math.Exp(-beta * u * u)
		sum += pi[x]
	}
	for x := range pi {
		pi[x] /= sum
	}
	for x := range pi {
		stay := 1.0
		for _, y := range []int{x - 1, x + 1} {
			if y >= 0 && y < len(pi) {
				P[x][y] = min(1, pi[y]/pi[x]) / 2
				stay -= P[x][y]
			}
		}
		P[x][x] = stay
	}
	return P, pi
}

// Riffle returns the deck after one riffle shuffle: each place of the new deck draws a fair bit, the places with the
// bit 0 take the top packet in order, and the places with the bit 1 take the rest in order.
func Riffle(deck []int, rng *rand.Rand) []int {
	b, cut := make([]int, len(deck)), 0
	for i := range b {
		b[i] = rng.IntN(2)
		cut += 1 - b[i]
	}
	out, next := make([]int, len(deck)), [2]int{0, cut}
	for i := range b {
		out[i] = deck[next[b[i]]]
		next[b[i]]++
	}
	return out
}

// RisingSequences returns the number of rising sequences of an order of the cards 0, ..., n-1.
func RisingSequences(deck []int) int {
	place := make([]int, len(deck))
	for i, c := range deck {
		place[c] = i
	}
	r := 1
	for c := 1; c < len(deck); c++ {
		if place[c] < place[c-1] {
			r++
		}
	}
	return r
}
