// Package dimred has the programs of D15 Chapter 7. It computes the numbers k of the lemma of Johnson and
// Lindenstrauss in Sections 7.2 and 7.4, the exact tails of a chi-squared law with an even number of degrees of
// freedom, and Gaussian and sign projections of points given as sets of coordinates, as in Sections 7.1 and 7.3. It
// builds the tables of locality-sensitive hashing for bit sampling in Hamming space (Sections 7.5 and 7.6), and it
// computes MinHash and SimHash (Section 7.7).
package dimred

import (
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
)

// D returns eps^2/2 - eps^3/3 exactly, for eps = p/q.
func D(p, q int64) *big.Rat {
	e := big.NewRat(p, q)
	e2 := new(big.Rat).Mul(e, e)
	e3 := new(big.Rat).Mul(e2, e)
	a := new(big.Rat).Mul(e2, big.NewRat(1, 2))
	b := new(big.Rat).Mul(e3, big.NewRat(1, 3))
	return a.Sub(a, b)
}

// KReal returns c ln n / (eps^2/2 - eps^3/3) for eps = p/q, as a real number.
func KReal(c float64, n float64, p, q int64) float64 {
	d, _ := D(p, q).Float64()
	return c * math.Log(n) / d
}

// K returns the least integer k with k >= c ln n / (eps^2/2 - eps^3/3), and the distance of the real bound from the
// nearest integer, which must be large enough for float64 to round safely.
func K(c float64, n float64, p, q int64) (int, float64) {
	x := KReal(c, n, p, q)
	return int(math.Ceil(x)), math.Abs(x - math.Round(x))
}

// ChiUpper returns P(Y >= x) for Y chi-squared with k = 2m degrees of freedom: e^{-x/2} sum_{j<m} (x/2)^j / j!.
func ChiUpper(m int, x float64) float64 {
	h := x / 2
	t, s := 1.0, 0.0
	for j := 0; j < m; j++ {
		if j > 0 {
			t *= h / float64(j)
		}
		s += t
	}
	return math.Exp(-h) * s
}

// ChiLower returns P(Y <= x) for Y chi-squared with k = 2m degrees of freedom: e^{-x/2} sum_{j>=m} (x/2)^j / j!.
func ChiLower(m int, x float64) float64 {
	h := x / 2
	lt := float64(m)*math.Log(h) - lgamma(m+1)
	t, s := math.Exp(lt-h), 0.0
	for j := m; t > 1e-300 || j < m+10; j++ {
		s += t
		t *= h / float64(j+1)
		if j > m+100000 {
			break
		}
	}
	return s
}

func lgamma(n int) float64 {
	v, _ := math.Lgamma(float64(n))
	return v
}

// RandomSets returns n sets, each of size s, drawn uniformly from {0, ..., d-1}, each sorted.
func RandomSets(n, s, d int, rng *rand.Rand) [][]int {
	out := make([][]int, n)
	for i := range out {
		seen := map[int]bool{}
		a := make([]int, 0, s)
		for len(a) < s {
			x := rng.IntN(d)
			if !seen[x] {
				seen[x] = true
				a = append(a, x)
			}
		}
		sort.Ints(a)
		out[i] = a
	}
	return out
}

// SymDiff returns |A \ B| + |B \ A| for sorted sets, the squared distance of their 0-1 vectors.
func SymDiff(a, b []int) int {
	i, j, c := 0, 0, 0
	for i < len(a) && j < len(b) {
		switch {
		case a[i] == b[j]:
			i++
			j++
		case a[i] < b[j]:
			c++
			i++
		default:
			c++
			j++
		}
	}
	return c + len(a) - i + len(b) - j
}

// Project maps each set, as a 0-1 vector of R^d, to (1/sqrt k) R x, where R is a k x d matrix with independent
// entries: standard normal if sign is false, uniform on {-1, 1} if sign is true. The rows of R are drawn one after
// the other from rng. out[i][r] is coordinate r of the image of set i.
func Project(sets [][]int, d, k int, sign bool, rng *rand.Rand) [][]float64 {
	out := make([][]float64, len(sets))
	for i := range out {
		out[i] = make([]float64, k)
	}
	g := make([]float64, d)
	sc := 1 / math.Sqrt(float64(k))
	for r := 0; r < k; r++ {
		for j := range g {
			if sign {
				g[j] = float64(2*int(rng.Uint64()&1) - 1)
			} else {
				g[j] = rng.NormFloat64()
			}
		}
		for i, a := range sets {
			s := 0.0
			for _, x := range a {
				s += g[x]
			}
			out[i][r] = s * sc
		}
	}
	return out
}

// Change returns |f(x) - f(y)|^2 / |x - y|^2 - 1 for the images fx, fy and the squared distance d2 of x and y.
func Change(fx, fy []float64, d2 int) float64 {
	s := 0.0
	for r := range fx {
		t := fx[r] - fy[r]
		s += t * t
	}
	return s/float64(d2) - 1
}

// AllChanges returns the changes of all pairs i < j, in the order (0,1), (0,2), ..., (1,2), ...
func AllChanges(sets [][]int, img [][]float64) []float64 {
	n := len(sets)
	out := make([]float64, 0, n*(n-1)/2)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			out = append(out, Change(img[i], img[j], SymDiff(sets[i], sets[j])))
		}
	}
	return out
}

// Stats returns the largest |change| and the share of changes with |change| < tol.
func Stats(ch []float64, tol float64) (float64, float64) {
	m, c := 0.0, 0
	for _, x := range ch {
		a := math.Abs(x)
		m = math.Max(m, a)
		if a < tol {
			c++
		}
	}
	return m, float64(c) / float64(len(ch))
}

// Quantile returns the q-quantile of |change| (the value at index floor(q (len-1)) after sorting).
func Quantile(ch []float64, q float64) float64 {
	a := make([]float64, len(ch))
	for i, x := range ch {
		a[i] = math.Abs(x)
	}
	sort.Float64s(a)
	return a[int(q*float64(len(a)-1))]
}

// Hamming returns the Hamming distance of two 16-bit words.
func Hamming(a, b uint16) int {
	x, c := a^b, 0
	for x != 0 {
		c += int(x & 1)
		x >>= 1
	}
	return c
}

// LSH holds L tables for bit sampling on 16-bit words. Table j uses the positions Pos[j][0..k-1], drawn uniformly
// and independently from {0, ..., 15}.
type LSH struct {
	K, L   int
	Pos    [][]int
	Tables []map[string][]int
	Words  []uint16
}

// fullKey returns the k sampled bits themselves, so that two words share a bucket exactly when g_j agrees.
func fullKey(w uint16, pos []int) string {
	b := make([]byte, len(pos))
	for i, p := range pos {
		b[i] = byte('0' + (w>>p)&1)
	}
	return string(b)
}

// NewLSH builds the tables for the words.
func NewLSH(words []uint16, k, l int, rng *rand.Rand) *LSH {
	t := &LSH{K: k, L: l, Words: words}
	for j := 0; j < l; j++ {
		pos := make([]int, k)
		for i := range pos {
			pos[i] = rng.IntN(16)
		}
		m := map[string][]int{}
		for idx, w := range words {
			m[fullKey(w, pos)] = append(m[fullKey(w, pos)], idx)
		}
		t.Pos = append(t.Pos, pos)
		t.Tables = append(t.Tables, m)
	}
	return t
}

// Query scans the buckets of q in tables 1, ..., L. It computes the distance to each stored word whose k bits agree
// with those of q, returns the first word within distance cr, and gives up after limit words farther than cr. It
// returns the index (or -1), the number of hash evaluations (sampled bits) and the number of distance computations.
func (t *LSH) Query(q uint16, cr, limit int) (int, int, int) {
	hashes, dists, far := 0, 0, 0
	for j := 0; j < t.L; j++ {
		hashes += t.K
		for _, idx := range t.Tables[j][fullKey(q, t.Pos[j])] {
			dists++
			if Hamming(q, t.Words[idx]) <= cr {
				return idx, hashes, dists
			}
			far++
			if far >= limit {
				return -1, hashes, dists
			}
		}
	}
	return -1, hashes, dists
}

// Jaccard returns |A cap B| / |A cup B| for sorted sets.
func Jaccard(a, b []int) *big.Rat {
	inter := (len(a) + len(b) - SymDiff(a, b)) / 2
	return big.NewRat(int64(inter), int64(len(a)+len(b)-inter))
}

// MinHash returns the least value pi(x) over x in a.
func MinHash(a []int, pi []int) int {
	m := math.MaxInt
	for _, x := range a {
		m = min(m, pi[x])
	}
	return m
}

// RandomPair returns two sets in {0, ..., m-1}: the union has u elements, of which t are in both sets and the others
// go to one set each with equal chance; both sets are nonempty.
func RandomPair(m, u, t int, rng *rand.Rand) ([]int, []int) {
	for {
		perm := rng.Perm(m)[:u]
		var a, b []int
		for i, x := range perm {
			switch {
			case i < t:
				a, b = append(a, x), append(b, x)
			case rng.IntN(2) == 0:
				a = append(a, x)
			default:
				b = append(b, x)
			}
		}
		if len(a) > 0 && len(b) > 0 {
			sort.Ints(a)
			sort.Ints(b)
			return a, b
		}
	}
}

// SimHashShare draws runs standard Gaussian vectors g in R^d and returns the share of runs in which the signs of
// <g, x> and <g, y> differ.
func SimHashShare(x, y []float64, runs int, rng *rand.Rand) float64 {
	c := 0
	for r := 0; r < runs; r++ {
		sx, sy := 0.0, 0.0
		for i := range x {
			g := rng.NormFloat64()
			sx += g * x[i]
			sy += g * y[i]
		}
		if (sx >= 0) != (sy >= 0) {
			c++
		}
	}
	return float64(c) / float64(runs)
}
