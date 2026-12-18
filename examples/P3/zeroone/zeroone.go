// Package zeroone computes the examples of P3 Chapter 3 on independence and
// the zero-one laws.
//
// It has the longest run of heads in a sequence of tosses with its exact law
// by a recursion, the pairwise independent family of 2^k - 1 bits made from k
// fair bits with exact checks by counting, the count of the events "a run of
// length ceil(c log2 n) starts at n", the estimate of the radius of
// convergence of a random power series, the random walk and its returns to
// 0, the random series of the terms ±1/n, and the left-right crossing of a
// box in bond percolation.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package zeroone

import (
	"math"
	"math/bits"
	"math/rand/v2"
)

// Tosses returns n fair coin tosses, true for a head. It uses each of the 64
// bits of a call of rng.Uint64.
func Tosses(rng *rand.Rand, n int) []bool {
	xs := make([]bool, n)
	var w uint64
	for i := range n {
		if i%64 == 0 {
			w = rng.Uint64()
		}
		xs[i] = w&1 == 1
		w >>= 1
	}
	return xs
}

// LongestRun is the length of the longest run of heads in xs.
func LongestRun(xs []bool) int {
	// region longest
	best, cur := 0, 0
	for _, h := range xs {
		if h {
			cur++ // the run that ends here grows by one
			best = max(best, cur)
		} else {
			cur = 0 // a tail ends the run
		}
	}
	return best
	// endregion
}

// LongestRunPrefixes returns the longest run of heads in the first n tosses
// of xs, for each n in ns (in increasing order), in one pass.
func LongestRunPrefixes(xs []bool, ns []int) []int {
	out := make([]int, len(ns))
	best, cur, j := 0, 0, 0
	for i, h := range xs {
		if h {
			cur++
			best = max(best, cur)
		} else {
			cur = 0
		}
		for j < len(ns) && ns[j] == i+1 {
			out[j] = best
			j++
		}
	}
	return out
}

// NoRunProb is the probability that n fair tosses have no run of m heads,
// that is P(L_n < m), by the recursion on the position of the first tail:
// q_n = 1 for n < m and q_n = sum_{j=1}^{m} 2^{-j} q_{n-j} for n >= m.
func NoRunProb(n, m int) float64 {
	// region norun
	if m <= 0 {
		return 0
	}
	q := make([]float64, n+1)
	for i := 0; i <= n; i++ {
		if i < m {
			q[i] = 1 // too short for a run of m heads
			continue
		}
		s, w := 0.0, 0.5
		for j := 1; j <= m; j++ {
			s += w * q[i-j] // j-1 heads, then the first tail at place j
			w /= 2
		}
		q[i] = s
	}
	return q[n]
	// endregion
}

// LongestRunLaw returns P(L_n = m) for m = 0, ..., n.
func LongestRunLaw(n int) []float64 {
	p := make([]float64, n+1)
	prev := 0.0 // P(L_n < 0)
	for m := 0; m <= n; m++ {
		c := NoRunProb(n, m+1) // P(L_n <= m)
		p[m] = c - prev
		prev = c
		if c == 1 {
			break // the rest of the law is 0
		}
	}
	return p
}

// MeanLongestRun is the exact mean of L_n, the sum of P(L_n >= m) over m >= 1.
// By the union bound P(L_n >= m) <= n 2^{-m}, so the terms with m above
// log2 n + 50 add less than 2^{-49} and the sum stops there.
func MeanLongestRun(n int) float64 {
	top := min(n, bits.Len(uint(n))+50)
	s := 0.0
	for m := 1; m <= top; m++ {
		s += 1 - NoRunProb(n, m)
	}
	return s
}

// PairwiseBit is the bit Y_S(x), the sum modulo 2 of the bits of x in the
// places of the nonempty set S, coded as a mask.
func PairwiseBit(s, x uint) int {
	// region pairwise
	return bits.OnesCount(s&x) & 1 // the parity of the bits of x in S
	// endregion
}

// PairwiseFamily returns the 2^k - 1 bits Y_S(x), S = 1, ..., 2^k - 1, made
// from the k fair bits of x.
func PairwiseFamily(k int, x uint) []int {
	ys := make([]int, 0, 1<<k-1)
	for s := uint(1); s < 1<<k; s++ {
		ys = append(ys, PairwiseBit(s, x))
	}
	return ys
}

// PairCounts counts, over all 2^k seeds x, the four values of (Y_S, Y_T).
// The family is pairwise independent when each count is 2^{k-2}.
func PairCounts(k int, s, t uint) [4]int {
	var c [4]int
	for x := uint(0); x < 1<<k; x++ {
		c[2*PairwiseBit(s, x)+PairwiseBit(t, x)]++
	}
	return c
}

// TripleCount counts the seeds x with Y_S = Y_T = Y_U = 1. Under mutual
// independence it would be 2^{k-3}.
func TripleCount(k int, s, t, u uint) int {
	n := 0
	for x := uint(0); x < 1<<k; x++ {
		if PairwiseBit(s, x)+PairwiseBit(t, x)+PairwiseBit(u, x) == 3 {
			n++
		}
	}
	return n
}

// SumLaw is the law of the sum of the 2^k - 1 bits of the family, as counts
// over the 2^k seeds.
func SumLaw(k int) map[int]int {
	m := map[int]int{}
	for x := uint(0); x < 1<<k; x++ {
		s := 0
		for _, y := range PairwiseFamily(k, x) {
			s += y
		}
		m[s]++
	}
	return m
}

// CutBySeeds colours vertex v of a graph with the bit Y_{v+1}(x) and returns,
// for each seed x of k bits, the number of edges that join two colours. It
// needs 2^k > the number of vertices.
func CutBySeeds(k int, edges [][2]int) []int {
	// region cut
	cuts := make([]int, 1<<k)
	for x := uint(0); x < 1<<k; x++ {
		for _, e := range edges {
			a := PairwiseBit(uint(e[0]+1), x)
			b := PairwiseBit(uint(e[1]+1), x)
			cuts[x] += a ^ b // the edge is cut when the colours differ
		}
	}
	return cuts
	// endregion
}

// Petersen returns the 15 edges of the Petersen graph on the vertices 0..9.
func Petersen() [][2]int {
	var e [][2]int
	for i := range 5 {
		e = append(e, [2]int{i, (i + 1) % 5})     // the outer cycle
		e = append(e, [2]int{i, i + 5})           // the spokes
		e = append(e, [2]int{i + 5, (i+2)%5 + 5}) // the inner star
	}
	return e
}

// MaxCut is the largest cut of a graph with n vertices, by brute force.
func MaxCut(n int, edges [][2]int) int {
	best := 0
	for c := 0; c < 1<<n; c++ {
		k := 0
		for _, e := range edges {
			k += (c>>e[0] ^ c>>e[1]) & 1
		}
		best = max(best, k)
	}
	return best
}

// RunLength returns r_n = max(1, ceil(c log2 n)).
func RunLength(n int, c float64) int {
	return max(1, int(math.Ceil(c*math.Log2(float64(n))-1e-12)))
}

// RunEvents counts, for each N in ns, the n in [2, N] such that the tosses
// n, ..., n + r_n - 1 are all heads (the event A_n), on one sequence of
// tosses of the generator.
func RunEvents(rng *rand.Rand, ns []int, c float64) []int {
	// region runs
	nmax := ns[len(ns)-1]
	xs := Tosses(rng, nmax+RunLength(nmax, c)+2) // xs[i] is toss i+1
	h := make([]int, len(xs)+1)                  // h[i]: the run of heads from toss i+1
	for i := len(xs) - 1; i >= 0; i-- {
		if xs[i] {
			h[i] = h[i+1] + 1
		}
	}
	out := make([]int, len(ns))
	count, j := 0, 0
	for n := 2; n <= nmax; n++ {
		if h[n-1] >= RunLength(n, c) {
			count++ // A_n happens
		}
		for j < len(ns) && ns[j] == n {
			out[j] = count
			j++
		}
	}
	return out
	// endregion
}

// ExpectedRunEvents is the sum of P(A_n) = 2^{-r_n} over n in [2, N].
func ExpectedRunEvents(nmax int, c float64) float64 {
	s := 0.0
	for n := 2; n <= nmax; n++ {
		s += math.Ldexp(1, -RunLength(n, c))
	}
	return s
}

// RunEventsVariance is the exact variance of the number of the events A_n,
// n in [2, N]. A_m and A_n with m < n are independent when the stretches
// do not meet, and otherwise A_m ∩ A_n asks for heads on the union of the
// two stretches.
func RunEventsVariance(nmax int, c float64) float64 {
	v := 0.0
	for m := 2; m <= nmax; m++ {
		rm := RunLength(m, c)
		pm := math.Ldexp(1, -rm)
		v += pm - pm*pm
		for n := m + 1; n < m+rm && n <= nmax; n++ {
			rn := RunLength(n, c)
			pn := math.Ldexp(1, -rn)
			end := max(m+rm, n+rn)
			v += 2 * (math.Ldexp(1, -(end-m)) - pm*pn)
		}
	}
	return v
}

// RadiusEstimate returns 1 / max_{N/2 < j <= N} |X_j|^{1/j} for the standard
// normal coefficients X_1, ..., X_N drawn from the generator, an estimate of
// the radius of convergence of the power series sum_n X_n z^n.
func RadiusEstimate(rng *rand.Rand, nmax int) float64 {
	// region radius
	best := 0.0
	for j := 1; j <= nmax; j++ {
		x := math.Abs(rng.NormFloat64())
		if 2*j > nmax {
			best = max(best, math.Log(x)/float64(j)) // log |X_j|^{1/j}
		}
	}
	return math.Exp(-best)
	// endregion
}

// WalkReturns runs m random walks with steps +1 (probability p) and -1, for
// n steps each. It returns the fraction of walks that come back to 0 at some
// time in [1, n], the fraction that come back at some time in [k, n], and
// the mean number of returns in [1, n].
func WalkReturns(rng *rand.Rand, p float64, n, k, m int) (ever, late, mean float64) {
	// region walk
	var e, l, r int
	for range m {
		s, first, last := 0, 0, 0
		for t := 1; t <= n; t++ {
			if rng.Float64() < p {
				s++
			} else {
				s--
			}
			if s == 0 {
				r++
				last = t
				if first == 0 {
					first = t
				}
			}
		}
		if first > 0 {
			e++
		}
		if last >= k {
			l++
		}
	}
	return float64(e) / float64(m), float64(l) / float64(m), float64(r) / float64(m)
	// endregion
}

// SignSeries returns the partial sums sum_{j <= N} eps_j / j^a, for each N in
// ns, of one sequence of fair signs eps_j.
func SignSeries(rng *rand.Rand, ns []int, a float64) []float64 {
	out := make([]float64, len(ns))
	s, j := 0.0, 0
	xs := Tosses(rng, ns[len(ns)-1])
	for i, h := range xs {
		t := math.Pow(float64(i+1), -a)
		if h {
			s += t
		} else {
			s -= t
		}
		for j < len(ns) && ns[j] == i+1 {
			out[j] = s
			j++
		}
	}
	return out
}

// find is the root of a union-find forest, with path halving.
func find(parent []int, i int) int {
	for parent[i] != i {
		parent[i] = parent[parent[i]]
		i = parent[i]
	}
	return i
}

// Crosses opens each bond of the L x L grid of sites with probability p, and
// reports whether an open path joins the left column to the right column.
func Crosses(rng *rand.Rand, l int, p float64) bool {
	// region percolation
	n := l * l
	parent := make([]int, n+2) // the sites, then a left and a right node
	for i := range parent {
		parent[i] = i
	}
	union := func(a, b int) { parent[find(parent, a)] = find(parent, b) }
	for y := range l {
		union(y*l, n)       // the left column joins the left node
		union(y*l+l-1, n+1) // the right column joins the right node
		for x := range l {
			if x+1 < l && rng.Float64() < p {
				union(y*l+x, y*l+x+1) // an open horizontal bond
			}
			if y+1 < l && rng.Float64() < p {
				union(y*l+x, (y+1)*l+x) // an open vertical bond
			}
		}
	}
	return find(parent, n) == find(parent, n+1)
	// endregion
}

// CrossingFraction is the fraction of m samples in which Crosses is true.
func CrossingFraction(rng *rand.Rand, l int, p float64, m int) float64 {
	c := 0
	for range m {
		if Crosses(rng, l, p) {
			c++
		}
	}
	return float64(c) / float64(m)
}

// TwoDice counts, for the two dice X and Y on the 36 equally likely outcomes,
// the pairs (A, B) with A in σ(X) and B in σ(Y) such that P(A ∩ B) =
// P(A) P(B), and the pairs with A in σ(X) and B in σ(X + Y). Events of σ(X)
// are the sets {X ∈ a} for the 64 subsets a of {1, ..., 6}.
func TwoDice() (indep, total, sumIndep, sumTotal int) {
	// region dice
	for a := 0; a < 64; a++ {
		for b := 0; b < 64; b++ {
			na, nb, nab := 0, 0, 0 // counts out of 36
			for x := range 6 {
				for y := range 6 {
					inA, inB := a>>x&1 == 1, b>>y&1 == 1
					if inA {
						na++
					}
					if inB {
						nb++
					}
					if inA && inB {
						nab++
					}
				}
			}
			total++
			if 36*nab == na*nb { // P(A ∩ B) = P(A) P(B), times 36^2
				indep++
			}
		}
	}
	// endregion
	for a := 0; a < 64; a++ {
		for b := 0; b < 1<<11; b++ { // B = {X + Y ∈ b}, sums 2..12
			na, nb, nab := 0, 0, 0
			for x := range 6 {
				for y := range 6 {
					inA, inB := a>>x&1 == 1, b>>(x+y)&1 == 1
					if inA {
						na++
					}
					if inB {
						nb++
					}
					if inA && inB {
						nab++
					}
				}
			}
			sumTotal++
			if 36*nab == na*nb {
				sumIndep++
			}
		}
	}
	return
}
