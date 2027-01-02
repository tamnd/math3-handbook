// Package qmc holds the programs of C13, Chapter 5: radical inverses, van der Corput and Halton points, the star
// discrepancy in one dimension and by brute force, Warnock's formula for the L2 discrepancy, rank-1 lattice rules
// with the component-by-component construction, random shifts, a small Sobol' generator and a check of nets.
package qmc

import (
	"math"
	"math/rand/v2"
	"slices"
)

// RadicalInverse is phi_b(i): the base-b digits of i, lowest first, put after the point.
func RadicalInverse(i, b uint64) float64 {
	// region radical-inverse
	x, f := 0.0, 1.0/float64(b)
	for i > 0 {
		x += float64(i%b) * f
		i /= b
		f /= float64(b)
	}
	return x
	// endregion
}

// RadicalInverseFrac gives phi_b(i) = num/den exactly, with den a power of b.
func RadicalInverseFrac(i, b uint64) (num, den uint64) {
	num, den = 0, 1
	for i > 0 {
		num = num*b + i%b
		den *= b
		i /= b
	}
	return num, den
}

// VanDerCorput gives the first n points phi_b(0), ..., phi_b(n-1).
func VanDerCorput(n int, b uint64) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = RadicalInverse(uint64(i), b)
	}
	return x
}

// Halton gives the first n Halton points with the given bases.
func Halton(n int, bases []uint64) [][]float64 {
	pts := make([][]float64, n)
	for i := range pts {
		p := make([]float64, len(bases))
		for j, b := range bases {
			p[j] = RadicalInverse(uint64(i), b)
		}
		pts[i] = p
	}
	return pts
}

// Primes gives the first d primes.
func Primes(d int) []uint64 {
	var ps []uint64
	for c := uint64(2); len(ps) < d; c++ {
		prime := true
		for _, p := range ps {
			if p*p > c {
				break
			}
			if c%p == 0 {
				prime = false
				break
			}
		}
		if prime {
			ps = append(ps, c)
		}
	}
	return ps
}

// StarDiscrepancy1D is 1/(2n) + max_i |x_(i) - (2i-1)/(2n)| for the sorted points (the formula of Section 5.2).
func StarDiscrepancy1D(x []float64) float64 {
	// region star-1d
	s := slices.Clone(x)
	slices.Sort(s)
	n := float64(len(s))
	m := 0.0
	for i, v := range s {
		m = max(m, math.Abs(v-(2*float64(i)+1)/(2*n)))
	}
	return 1/(2*n) + m
	// endregion
}

// StarDiscrepancy computes D*_n by brute force. The supremum of A([0,a))/n - vol is a limit at a corner a whose
// coordinates are coordinates of points, with closed counts; the supremum of vol - A([0,a))/n is taken at a corner
// whose coordinates are coordinates of points or 1, with open counts. The cost is about n^(d+1).
func StarDiscrepancy(pts [][]float64) float64 {
	n := len(pts)
	d := len(pts[0])
	grid := make([][]float64, d)
	for j := range d {
		g := []float64{1}
		for _, p := range pts {
			g = append(g, p[j])
		}
		slices.Sort(g)
		grid[j] = slices.Compact(g)
	}
	idx := make([]int, d)
	u := make([]float64, d)
	best := 0.0
	for {
		vol := 1.0
		for j := range d {
			u[j] = grid[j][idx[j]]
			vol *= u[j]
		}
		closed, open := 0, 0
		for _, p := range pts {
			c, o := true, true
			for j := range d {
				if p[j] > u[j] {
					c = false
				}
				if p[j] >= u[j] {
					o = false
				}
			}
			if c {
				closed++
			}
			if o {
				open++
			}
		}
		best = max(best, float64(closed)/float64(n)-vol, vol-float64(open)/float64(n))
		j := 0
		for j < d {
			idx[j]++
			if idx[j] < len(grid[j]) {
				break
			}
			idx[j] = 0
			j++
		}
		if j == d {
			return best
		}
	}
}

// L2Discrepancy is D_2 from Warnock's formula
// D_2^2 = 3^-d - (2/n) sum_i prod_j (1 - x_ij^2)/2 + (1/n^2) sum_{i,k} prod_j (1 - max(x_ij, x_kj)).
func L2Discrepancy(pts [][]float64) float64 {
	// region warnock
	n := float64(len(pts))
	d := len(pts[0])
	s1, s2 := 0.0, 0.0
	for _, p := range pts {
		t := 1.0
		for _, v := range p {
			t *= (1 - v*v) / 2
		}
		s1 += t
		for _, q := range pts {
			t := 1.0
			for j := range d {
				t *= 1 - max(p[j], q[j])
			}
			s2 += t
		}
	}
	return math.Sqrt(math.Pow(3, -float64(d)) - 2*s1/n + s2/(n*n))
	// endregion
}

// VdCBound is the bound of Section 5.4 for van der Corput points: D*_n <= (1 + (b-1)(log n/log b + 1))/n.
func VdCBound(n int, b uint64) float64 {
	return (1 + float64(b-1)*(math.Log(float64(n))/math.Log(float64(b))+1)) / float64(n)
}

// HaltonBound is the bound of Section 5.4: D*_n <= (d + prod_j (b_j-1)(log n/log b_j + 1))/n.
func HaltonBound(n int, bases []uint64) float64 {
	p := 1.0
	for _, b := range bases {
		p *= float64(b-1) * (math.Log(float64(n))/math.Log(float64(b)) + 1)
	}
	return (float64(len(bases)) + p) / float64(n)
}

// DigitSum is the sum of the base-b digits of n.
func DigitSum(n, b uint64) uint64 {
	s := uint64(0)
	for n > 0 {
		s += n % b
		n /= b
	}
	return s
}

// LatticePoints gives the rank-1 lattice points {k z/n}, k = 0, ..., n-1.
func LatticePoints(n int, z []int) [][]float64 {
	pts := make([][]float64, n)
	for k := range pts {
		p := make([]float64, len(z))
		for j, zj := range z {
			p[j] = float64((k*zj)%n) / float64(n)
		}
		pts[k] = p
	}
	return pts
}

// Omega1 is sum_{h != 0} e^{2 pi i h x}/h^2 = 2 pi^2 (x^2 - x + 1/6) on [0, 1].
func Omega1(x float64) float64 { return 2 * math.Pi * math.Pi * (x*x - x + 1.0/6) }

// KorobovErr2 is the squared worst-case error of the lattice rule with vector z in the weighted Korobov space
// with alpha = 1 and product weights: -1 + (1/n) sum_k prod_j (1 + gamma_j Omega1({k z_j/n})).
func KorobovErr2(n int, z []int, gamma []float64) float64 {
	// region korobov-error
	s := 0.0
	for k := range n {
		t := 1.0
		for j, zj := range z {
			t *= 1 + gamma[j]*Omega1(float64((k*zj)%n)/float64(n))
		}
		s += t
	}
	return s/float64(n) - 1
	// endregion
}

// CBC runs the component-by-component construction for alpha = 1: z_1 = 1, and z_s in {1, ..., n-1} minimizes
// the squared error with z_1, ..., z_{s-1} fixed; ties go to the smallest z_s. It returns z and the squared errors
// e2[s-1] = e^2_{n,s}(z_1, ..., z_s).
func CBC(n, d int, gamma []float64) (z []int, e2 []float64) {
	// region cbc
	prod := make([]float64, n)
	om := make([]float64, n)
	for k := range n {
		prod[k] = 1
		om[k] = Omega1(float64(k) / float64(n))
	}
	for s := range d {
		bestC, bestE := 0, math.Inf(1)
		lo, hi := 1, n-1
		if s == 0 {
			hi = 1
		}
		for c := lo; c <= hi; c++ {
			e := 0.0
			for k := range n {
				e += prod[k] * (1 + gamma[s]*om[(k*c)%n])
			}
			e = e/float64(n) - 1
			if e < bestE {
				bestC, bestE = c, e
			}
		}
		for k := range n {
			prod[k] *= 1 + gamma[s]*om[(k*bestC)%n]
		}
		z = append(z, bestC)
		e2 = append(e2, bestE)
	}
	return z, e2
	// endregion
}

// Zeta is the Riemann zeta function for s > 1, by a sum and the Euler-Maclaurin tail.
func Zeta(s float64) float64 {
	const N = 50
	sum := 0.0
	for k := 1; k < N; k++ {
		sum += math.Pow(float64(k), -s)
	}
	nf := float64(N)
	sum += math.Pow(nf, 1-s)/(s-1) + math.Pow(nf, -s)/2 + s*math.Pow(nf, -s-1)/12 -
		s*(s+1)*(s+2)*math.Pow(nf, -s-3)/720 + s*(s+1)*(s+2)*(s+3)*(s+4)*math.Pow(nf, -s-5)/30240
	return sum
}

// CBCBound is the bound of Section 5.7 for prime n, alpha = 1 and product weights:
// ((prod_j (1 + 2 zeta(2 lambda) gamma_j^lambda) - 1)/(n - 1))^(1/lambda), for 1/2 < lambda <= 1.
func CBCBound(n int, gamma []float64, lambda float64) float64 {
	p := 1.0
	z := Zeta(2 * lambda)
	for _, g := range gamma {
		p *= 1 + 2*z*math.Pow(g, lambda)
	}
	return math.Pow((p-1)/float64(n-1), 1/lambda)
}

// BestCBCBound minimizes CBCBound over lambda = 0.5 + i/1000, i = 1, ..., 500, and returns the bound and lambda.
func BestCBCBound(n int, gamma []float64) (bound, lambda float64) {
	bound = math.Inf(1)
	for i := 1; i <= 500; i++ {
		l := 0.5 + float64(i)/1000
		if b := CBCBound(n, gamma, l); b < bound {
			bound, lambda = b, l
		}
	}
	return bound, lambda
}

// ZarembaIndex is min prod_j max(1, |h_j|) over h != 0 with h.z = 0 mod n, in d = 2, with one h that attains it
// (the first in the order of the search, h_2 >= 0).
func ZarembaIndex(n int, z [2]int) (rho int, h [2]int) {
	rho = n * n
	for h2 := 0; h2 <= n; h2++ {
		for h1 := -n; h1 <= n; h1++ {
			if h1 == 0 && h2 == 0 {
				continue
			}
			if ((h1*z[0]+h2*z[1])%n+n)%n != 0 {
				continue
			}
			p := max(1, abs(h1)) * max(1, h2)
			if p < rho {
				rho, h = p, [2]int{h1, h2}
			}
		}
	}
	return rho, h
}

func abs(a int) int {
	if a < 0 {
		return -a
	}
	return a
}

// Rule is the equal-weight rule (1/n) sum_i f(x_i).
func Rule(f func([]float64) float64, pts [][]float64) float64 {
	s := 0.0
	for _, p := range pts {
		s += f(p)
	}
	return s / float64(len(pts))
}

// ShiftedLattice gives R estimates of the integral of f, each the lattice rule applied to the points {x_k + Delta}
// with an independent uniform shift Delta.
func ShiftedLattice(f func([]float64) float64, n int, z []int, R int, rng *rand.Rand) []float64 {
	// region random-shift
	base := LatticePoints(n, z)
	d := len(z)
	est := make([]float64, R)
	y := make([]float64, d)
	for r := range R {
		shift := make([]float64, d)
		for j := range shift {
			shift[j] = rng.Float64()
		}
		s := 0.0
		for _, p := range base {
			for j := range d {
				y[j] = p[j] + shift[j]
				if y[j] >= 1 {
					y[j]--
				}
			}
			s += f(y)
		}
		est[r] = s / float64(n)
	}
	return est
	// endregion
}

// MeanSE gives the mean of the numbers and the standard error s/sqrt(R), with the divisor R - 1 in s^2.
func MeanSE(x []float64) (mean, se float64) {
	for _, v := range x {
		mean += v
	}
	R := float64(len(x))
	mean /= R
	ss := 0.0
	for _, v := range x {
		ss += (v - mean) * (v - mean)
	}
	return mean, math.Sqrt(ss / (R - 1) / R)
}

// JoeKuo holds the first lines of the table new-joe-kuo-6.21201 of Joe and Kuo: for the dimensions 2 to 8, the
// degree s of the primitive polynomial, the number a that codes its middle coefficients, and m_1, ..., m_s.
var JoeKuo = []struct {
	S, A int
	M    []uint32
}{
	{1, 0, []uint32{1}},
	{2, 1, []uint32{1, 3}},
	{3, 1, []uint32{1, 3, 1}},
	{3, 2, []uint32{1, 1, 1}},
	{4, 1, []uint32{1, 1, 3, 3}},
	{4, 4, []uint32{1, 3, 5, 13}},
	{5, 2, []uint32{1, 1, 5, 5, 17}},
}

// SobolDirections gives the direction numbers V[k] = m_k 2^(32-k), k = 1, ..., 32, of the dimensions 1 to d <= 8.
// Dimension 1 has m_k = 1. Later m_k follow the recurrence of Sobol' with the polynomial of the table.
func SobolDirections(d int) [][33]uint32 {
	dirs := make([][33]uint32, d)
	for k := 1; k <= 32; k++ {
		dirs[0][k] = 1 << (32 - k)
	}
	for j := 1; j < d; j++ {
		// region sobol-directions
		e := JoeKuo[j-1]
		V := &dirs[j]
		for k := 1; k <= e.S; k++ {
			V[k] = e.M[k-1] << (32 - k)
		}
		for k := e.S + 1; k <= 32; k++ {
			V[k] = V[k-e.S] ^ (V[k-e.S] >> e.S)
			for l := 1; l < e.S; l++ {
				if (e.A>>(e.S-1-l))&1 == 1 {
					V[k] ^= V[k-l]
				}
			}
		}
		// endregion
	}
	return dirs
}

// SobolM recovers m_k = V[k]/2^(32-k).
func SobolM(dirs [][33]uint32, j, k int) uint32 { return dirs[j][k] >> (32 - k) }

// SobolInt gives the first n Sobol' points in d <= 8 dimensions as 32-bit integers (the point is x/2^32):
// coordinate j of point i is the XOR of V_j[k] over the bits k of i that are 1.
func SobolInt(n, d int) [][]uint32 {
	dirs := SobolDirections(d)
	pts := make([][]uint32, n)
	for i := range pts {
		p := make([]uint32, d)
		for j := range d {
			x := uint32(0)
			for k, ii := 1, i; ii > 0; k, ii = k+1, ii>>1 {
				if ii&1 == 1 {
					x ^= dirs[j][k]
				}
			}
			p[j] = x
		}
		pts[i] = p
	}
	return pts
}

// ToFloat turns 32-bit points into points of [0, 1)^d.
func ToFloat(pts [][]uint32) [][]float64 {
	out := make([][]float64, len(pts))
	for i, p := range pts {
		q := make([]float64, len(p))
		for j, v := range p {
			q[j] = float64(v) / (1 << 32)
		}
		out[i] = q
	}
	return out
}

// IsNet says whether the n = 2^m points form a (t, m, d)-net in base 2: every elementary interval with k_1 + ...
// + k_d = m - t, which is a product of intervals [c 2^-k_j, (c+1) 2^-k_j), holds exactly 2^t points.
func IsNet(pts [][]uint32, m, t int) bool {
	d := len(pts[0])
	k := make([]int, d)
	var rec func(j, left int) bool
	rec = func(j, left int) bool {
		if j == d-1 {
			k[j] = left
			cnt := map[uint64]int{}
			for _, p := range pts {
				key := uint64(0)
				for i := range d {
					if k[i] > 0 {
						key = key<<k[i] | uint64(p[i]>>(32-k[i]))
					}
				}
				cnt[key]++
			}
			if len(cnt) != 1<<(m-t) {
				return false
			}
			for _, c := range cnt {
				if c != 1<<t {
					return false
				}
			}
			return true
		}
		for a := 0; a <= left; a++ {
			k[j] = a
			if !rec(j+1, left-a) {
				return false
			}
		}
		return true
	}
	return rec(0, m-t)
}

// TValue is the smallest t for which the 2^m points form a (t, m, d)-net in base 2.
func TValue(pts [][]uint32, m int) int {
	for t := 0; t < m; t++ {
		if IsNet(pts, m, t) {
			return t
		}
	}
	return m
}

// NetBound is the bound of Section 5.6: n D*_n <= b^t sum_{i=0}^{d-1} C(m-t, i) (b-1)^i for a (t, m, d)-net.
func NetBound(b, t, m, d int) float64 {
	s, c, p := 0.0, 1.0, 1.0
	for i := 0; i < d; i++ {
		if i > m-t {
			break
		}
		s += c * p
		c = c * float64(m-t-i) / float64(i+1)
		p *= float64(b - 1)
	}
	return math.Pow(float64(b), float64(t)) * s
}

// ExpProduct is h_d(x) = prod_j e^{x_j}/(e - 1), with integral 1.
func ExpProduct(x []float64) float64 {
	p := 1.0
	for _, v := range x {
		p *= math.Exp(v) / (math.E - 1)
	}
	return p
}

// Stock is g_d(x) = prod_j (1 + (x_j - 1/2)/j), with integral 1.
func Stock(x []float64) float64 {
	p := 1.0
	for j, v := range x {
		p *= 1 + (v-0.5)/float64(j+1)
	}
	return p
}

// KorobovTest is prod_j (1 + Omega1(x_j)); its Fourier coefficients are 1/prod_{h_j != 0} h_j^2 and its integral
// is 1, so the error of a lattice rule on it equals the squared worst-case error with all weights 1.
func KorobovTest(x []float64) float64 {
	p := 1.0
	for _, v := range x {
		p *= 1 + Omega1(v)
	}
	return p
}

// ExpSigma2 is the variance of h_d(U): ((e+1)/(2(e-1)))^d - 1.
func ExpSigma2(d int) float64 { return math.Pow((math.E+1)/(2*(math.E-1)), float64(d)) - 1 }

// MidpointExpError is the error of the product midpoint rule with k^d nodes on h_d:
// ((1/(2k))/sinh(1/(2k)))^d - 1.
func MidpointExpError(k, d int) float64 {
	t := 1 / (2 * float64(k))
	return math.Pow(t/math.Sinh(t), float64(d)) - 1
}

// RothBound runs the proof of Section 5.5 on points of [0, 1)^2: m is the level with 2^(m-1) <= 2n < 2^m, E[r] is
// the number of empty dyadic rectangles of size 2^-r by 2^(r-m), and bound = 2^(-3m/2) (sum_r E[r])^(1/2)/16.
func RothBound(pts [][]float64) (m int, E []int, bound float64) {
	n := len(pts)
	for 1<<m <= 2*n {
		m++
	}
	total := 0
	for r := 0; r <= m; r++ {
		occ := map[[2]int]bool{}
		for _, p := range pts {
			occ[[2]int{int(p[0] * float64(int(1)<<r)), int(p[1] * float64(int(1)<<(m-r)))}] = true
		}
		E = append(E, 1<<m-len(occ))
		total += 1<<m - len(occ)
	}
	return m, E, math.Pow(2, -1.5*float64(m)) * math.Sqrt(float64(total)) / 16
}

// RothC is the constant 1/(64 sqrt(2 ln 2)) of Section 5.5.
var RothC = 1 / (64 * math.Sqrt(2*math.Ln2))
