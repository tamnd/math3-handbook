// Package hashing has the programs of D15 Chapter 3. It checks the affine and polynomial families of Section 3.2
// exactly, builds the two-level tables of Fredman, Komlós and Szemerédi of Section 3.3, runs cuckoo hashing of
// Sections 3.4 and 3.5 with fully random functions, and computes the false positive rates of Bloom filters of
// Sections 3.6 and 3.7, with the exact law of Bose and others.
package hashing

import (
	"math"
	"math/big"
	"math/rand/v2"
)

// Months are the names of the months, for the opening of Section 3.1.
var Months = []string{"january", "february", "march", "april", "may", "june",
	"july", "august", "september", "october", "november", "december"}

// LetterSum returns the sum of the letters of a lowercase word, with a = 1, ..., z = 26.
func LetterSum(w string) int {
	s := 0
	for _, c := range w {
		s += int(c-'a') + 1
	}
	return s
}

// Affine returns (a x + b) mod p for 0 <= a, b, x < p.
func Affine(a, b, x, p uint64) uint64 {
	return (a*x + b) % p
}

// Poly returns c[0] + c[1] x + ... + c[k-1] x^(k-1) mod p by the rule of Horner.
func Poly(c []uint64, x, p uint64) uint64 {
	v := uint64(0)
	for i := len(c) - 1; i >= 0; i-- {
		v = (v*x + c[i]) % p
	}
	return v
}

// IsPrime reports whether n is prime, by trial division.
func IsPrime(n uint64) bool {
	if n < 2 {
		return false
	}
	for d := uint64(2); d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

// StrongCounts returns, for the affine family over Z_p and the keys x != y, the least and the largest number of
// pairs (a, b) with (a x + b, a y + b) = (r, s), over all (r, s). Strong universality means that both are 1.
func StrongCounts(p, x, y uint64) (lo, hi int) {
	cnt := make([]int, p*p)
	for a := uint64(0); a < p; a++ {
		for b := uint64(0); b < p; b++ {
			cnt[Affine(a, b, x, p)*p+Affine(a, b, y, p)]++
		}
	}
	lo, hi = cnt[0], cnt[0]
	for _, c := range cnt {
		lo, hi = min(lo, c), max(hi, c)
	}
	return lo, hi
}

// Collisions returns the number of pairs (a, b), with a in [a0, p) and b in [0, p), such that
// ((a x + b) mod p) mod m = ((a y + b) mod p) mod m.
func Collisions(p, m, a0, x, y uint64) int {
	c := 0
	for a := a0; a < p; a++ {
		for b := uint64(0); b < p; b++ {
			if Affine(a, b, x, p)%m == Affine(a, b, y, p)%m {
				c++
			}
		}
	}
	return c
}

// PolyCounts returns, for the polynomials of degree less than k over Z_p and the distinct points xs (len k), the
// least and the largest number of polynomials that take each vector of values on xs.
func PolyCounts(p uint64, xs []uint64) (lo, hi int) {
	k := len(xs)
	total := 1
	for i := 0; i < k; i++ {
		total *= int(p)
	}
	cnt := make([]int, total)
	c := make([]uint64, k)
	for code := 0; code < total; code++ {
		r := code
		for i := 0; i < k; i++ {
			c[i] = uint64(r % int(p))
			r /= int(p)
		}
		idx := 0
		for i := k - 1; i >= 0; i-- {
			idx = idx*int(p) + int(Poly(c, xs[i], p))
		}
		cnt[idx]++
	}
	lo, hi = cnt[0], cnt[0]
	for _, v := range cnt {
		lo, hi = min(lo, v), max(hi, v)
	}
	return lo, hi
}

// UHash is a function x -> ((a x + b) mod p) mod s of the universal family of D12 (thm:dst-universal), with
// 1 <= a < p and 0 <= b < p. For s = 1 it is the zero function.
type UHash struct{ A, B, P, S uint64 }

// Eval returns the value of the function at x.
func (h UHash) Eval(x uint64) uint64 {
	return Affine(h.A, h.B, x, h.P) % h.S
}

// RandomUHash draws a function into s cells from the universal family.
func RandomUHash(p, s uint64, rng *rand.Rand) UHash {
	return UHash{A: 1 + rng.Uint64N(p-1), B: rng.Uint64N(p), P: p, S: s}
}

// FKS is a two-level table of Fredman, Komlós and Szemerédi.
type FKS struct {
	Top    UHash      // the first level, into n cells
	Second []UHash    // the function of each cell, into b_i^2 cells
	Slots  [][]uint64 // the second-level tables; empty slots hold p
	Tries1 int        // the number of first-level functions drawn
	Tries2 []int      // the number of functions drawn for each cell
	SumSq  int        // the sum of the b_i^2
}

// BuildFKS builds the table of alg:hash-fks for distinct keys in [0, p), with p prime and p > n^2.
func BuildFKS(keys []uint64, p uint64, rng *rand.Rand) *FKS {
	n := uint64(len(keys))
	t := &FKS{}
	var cells [][]uint64
	for { // first level: draw until the sum of squares is below 4n
		t.Tries1++
		t.Top = RandomUHash(p, n, rng)
		cells = make([][]uint64, n)
		for _, x := range keys {
			i := t.Top.Eval(x)
			cells[i] = append(cells[i], x)
		}
		t.SumSq = 0
		for _, c := range cells {
			t.SumSq += len(c) * len(c)
		}
		if uint64(t.SumSq) < 4*n {
			break
		}
	}
	// region fks
	t.Second = make([]UHash, n)
	t.Slots = make([][]uint64, n)
	t.Tries2 = make([]int, n)
	for i, c := range cells { // second level: draw until there is no collision
		s := uint64(len(c) * len(c))
		if s == 0 {
			continue
		}
		for ok := false; !ok; {
			t.Tries2[i]++
			t.Second[i] = RandomUHash(p, s, rng)
			t.Slots[i] = make([]uint64, s)
			for j := range t.Slots[i] {
				t.Slots[i][j] = p
			}
			ok = true
			for _, x := range c {
				j := t.Second[i].Eval(x)
				if t.Slots[i][j] != p {
					ok = false
					break
				}
				t.Slots[i][j] = x
			}
		}
	}
	// endregion fks
	return t
}

// Lookup reports whether x is in the table, with two function evaluations and one slot.
func (t *FKS) Lookup(x uint64) bool {
	i := t.Top.Eval(x)
	if len(t.Slots[i]) == 0 {
		return false
	}
	return t.Slots[i][t.Second[i].Eval(x)] == x
}

// Cuckoo is a cuckoo table with two tables of size R. The keys are 0, ..., n-1, and the fully random functions
// are given by the slices H1 and H2.
type Cuckoo struct {
	R      int
	H1, H2 []int
	T      [2][]int // T[0] and T[1]; -1 is an empty cell
	Moves  int      // the number of placements so far
}

// NewCuckoo makes an empty table for n keys with fully random functions drawn from rng.
func NewCuckoo(n, r int, rng *rand.Rand) *Cuckoo {
	c := &Cuckoo{R: r, H1: make([]int, n), H2: make([]int, n)}
	for x := 0; x < n; x++ {
		c.H1[x], c.H2[x] = rng.IntN(r), rng.IntN(r)
	}
	c.clear()
	return c
}

func (c *Cuckoo) clear() {
	for s := 0; s < 2; s++ {
		c.T[s] = make([]int, c.R)
		for i := range c.T[s] {
			c.T[s][i] = -1
		}
	}
}

func (c *Cuckoo) cell(side, x int) int {
	if side == 0 {
		return c.H1[x]
	}
	return c.H2[x]
}

// Insert runs alg:hash-cuckoo-insert with at most maxLoop placements. It returns the number of placements and
// false if a key is still without a cell after maxLoop placements.
func (c *Cuckoo) Insert(x, maxLoop int) (int, bool) {
	// region insert
	side := 0
	for i := 1; i <= maxLoop; i++ {
		pos := c.cell(side, x)
		x, c.T[side][pos] = c.T[side][pos], x // place x, and take out the old key
		c.Moves++
		if x == -1 {
			return i, true
		}
		side = 1 - side // the old key goes to its cell in the other table
	}
	return maxLoop, false
	// endregion insert
}

// Lookup reports whether x is in the table, with two probes.
func (c *Cuckoo) Lookup(x int) bool {
	return c.T[0][c.H1[x]] == x || c.T[1][c.H2[x]] == x
}

// Placeable reports whether the keys 0, ..., n-1 can be placed, by prop:hash-cuckoo-placeable: no component of the
// cuckoo graph has more edges than vertices.
func (c *Cuckoo) Placeable(n int) bool {
	parent := make([]int, 2*c.R)
	for i := range parent {
		parent[i] = i
	}
	var find func(int) int
	find = func(v int) int {
		for parent[v] != v {
			parent[v] = parent[parent[v]]
			v = parent[v]
		}
		return v
	}
	edges := make([]int, 2*c.R)
	verts := make([]int, 2*c.R)
	for i := range verts {
		verts[i] = 1
	}
	for x := 0; x < n; x++ {
		u, v := find(c.H1[x]), find(c.R+c.H2[x])
		if u != v {
			parent[u] = v
			edges[v] += edges[u] + 1
			verts[v] += verts[u]
		} else {
			edges[u]++
		}
	}
	for v := range parent {
		if find(v) == v && edges[v] > verts[v] {
			return false
		}
	}
	return true
}

// MaxLoop returns 3 ceil(2 log_{1+eps} r) + 3, the bound of thm:hash-cuckoo.
func MaxLoop(r int, eps float64) int {
	return 3*int(math.Ceil(2*math.Log(float64(r))/math.Log1p(eps))) + 3
}

// CuckooRun inserts the keys 0, ..., n-1 into a fresh table with tables of size r. It reports whether all
// insertions finished without a rehash, whether the keys are placeable, and the total number of placements.
func CuckooRun(n, r, maxLoop int, rng *rand.Rand) (ok, placeable bool, moves int) {
	c := NewCuckoo(n, r, rng)
	ok = true
	for x := 0; x < n && ok; x++ {
		_, ok = c.Insert(x, maxLoop)
	}
	return ok, c.Placeable(n), c.Moves
}

// Bloom is a Bloom filter with m bits and k fully random hash values per key.
type Bloom struct {
	M, K int
	Bits []bool
}

// Add sets the bits of the k values hs.
func (b *Bloom) Add(hs []int) {
	for _, h := range hs {
		b.Bits[h] = true
	}
}

// Query reports whether all bits of the k values hs are set.
func (b *Bloom) Query(hs []int) bool {
	for _, h := range hs {
		if !b.Bits[h] {
			return false
		}
	}
	return true
}

// Zeros returns the number of zero bits.
func (b *Bloom) Zeros() int {
	z := 0
	for _, v := range b.Bits {
		if !v {
			z++
		}
	}
	return z
}

// RateClassic returns (1 - (1 - 1/m)^{kn})^k.
func RateClassic(m, n, k int) float64 {
	return math.Pow(1-math.Pow(1-1/float64(m), float64(k*n)), float64(k))
}

// RateApprox returns (1 - e^{-kn/m})^k.
func RateApprox(m, n, k float64) float64 {
	return math.Pow(1-math.Exp(-k*n/m), k)
}

// RateClassicExact returns (1 - (1 - 1/m)^{kn})^k as an exact fraction.
func RateClassicExact(m, n, k int) *big.Rat {
	q := new(big.Rat).SetFrac(
		new(big.Int).Exp(big.NewInt(int64(m-1)), big.NewInt(int64(k*n)), nil),
		new(big.Int).Exp(big.NewInt(int64(m)), big.NewInt(int64(k*n)), nil))
	one := new(big.Rat).Sub(big.NewRat(1, 1), q)
	r := big.NewRat(1, 1)
	for i := 0; i < k; i++ {
		r.Mul(r, one)
	}
	return r
}

// Stirling2 returns the Stirling numbers S(N, i) of the second kind for i = 0, ..., N.
func Stirling2(N int) []*big.Int {
	s := []*big.Int{big.NewInt(1)}
	for j := 1; j <= N; j++ {
		t := make([]*big.Int, j+1)
		t[0] = big.NewInt(0)
		for i := 1; i <= j; i++ {
			v := new(big.Int)
			if i < j {
				v.Mul(big.NewInt(int64(i)), s[i])
			}
			v.Add(v, s[i-1])
			t[i] = v
		}
		s = t
	}
	return s
}

// OnesLaw returns P(W = i) for i = 0, ..., m, where W is the number of bits set to 1 by kn independent uniform
// values in [m]: P(W = i) = C(m, i) i! S(kn, i)/m^{kn}.
func OnesLaw(m, n, k int) []*big.Rat {
	N := k * n
	S := Stirling2(N)
	den := new(big.Int).Exp(big.NewInt(int64(m)), big.NewInt(int64(N)), nil)
	law := make([]*big.Rat, m+1)
	fall := big.NewInt(1) // m (m-1) ... (m-i+1) = C(m, i) i!
	for i := 0; i <= m; i++ {
		if i > 0 {
			fall.Mul(fall, big.NewInt(int64(m-i+1)))
		}
		num := big.NewInt(0)
		if i <= N {
			num.Mul(fall, S[i])
		}
		law[i] = new(big.Rat).SetFrac(num, den)
	}
	return law
}

// RateExact returns the exact false positive rate sum_i P(W = i) (i/m)^k of Bose and others.
func RateExact(m, n, k int) *big.Rat {
	law := OnesLaw(m, n, k)
	r := new(big.Rat)
	for i, p := range law {
		f := new(big.Rat).SetFrac(
			new(big.Int).Exp(big.NewInt(int64(i)), big.NewInt(int64(k)), nil),
			new(big.Int).Exp(big.NewInt(int64(m)), big.NewInt(int64(k)), nil))
		r.Add(r, f.Mul(f, p))
	}
	return r
}

// RateBrute returns the false positive rate by listing all m^{k(n+1)} outcomes of the k(n+1) hash values.
func RateBrute(m, n, k int) *big.Rat {
	N := k * (n + 1)
	total, good := 1, 0
	for i := 0; i < N; i++ {
		total *= m
	}
	v := make([]int, N)
	set := make([]bool, m)
	for code := 0; code < total; code++ {
		r := code
		for i := range v {
			v[i] = r % m
			r /= m
		}
		for i := range set {
			set[i] = false
		}
		for i := 0; i < k*n; i++ {
			set[v[i]] = true
		}
		fp := true
		for i := k * n; i < N; i++ {
			fp = fp && set[v[i]]
		}
		if fp {
			good++
		}
	}
	return big.NewRat(int64(good), int64(total))
}

// BloomRun inserts n keys into a filter with m bits and k values per key, then queries q other keys. It returns
// the number of zero bits and the number of false positives.
func BloomRun(m, n, k, q int, rng *rand.Rand) (zeros, fp int) {
	b := &Bloom{M: m, K: k, Bits: make([]bool, m)}
	hs := make([]int, k)
	for x := 0; x < n; x++ {
		for j := range hs {
			hs[j] = rng.IntN(m)
		}
		b.Add(hs)
	}
	for y := 0; y < q; y++ {
		for j := range hs {
			hs[j] = rng.IntN(m)
		}
		if b.Query(hs) {
			fp++
		}
	}
	return b.Zeros(), fp
}

// F converts an exact fraction to a float.
func F(r *big.Rat) float64 {
	f, _ := r.Float64()
	return f
}
