// Package macdonald checks the Macdonald identities and their specializations: Jacobi's triple product, the
// identities of Euler, Gauss and Jacobi, the identity of an untwisted affine matrix in Z[P][[q]], the powers of
// the Euler product, the strange formula, the quintuple product and the products of level 3. Series are stored
// as int64 coefficients, and every addition and product is checked for overflow. Forms and dimensions use
// math/big, so they are exact fractions.
//
// This file serves A20, Chapter 8, "The Macdonald identities and Jacobi's triple product".
package macdonald

import (
	"fmt"
	"math"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A20/cartan"
)

func add(a, b int64) int64 {
	s := a + b
	if (a > 0 && b > 0 && s < 0) || (a < 0 && b < 0 && s >= 0) {
		panic(fmt.Sprintf("macdonald: overflow in %d + %d", a, b))
	}
	return s
}

func mul(a, b int64) int64 {
	if a == 0 || b == 0 {
		return 0
	}
	if (a == -1 && b == math.MinInt64) || (b == -1 && a == math.MinInt64) {
		panic("macdonald: overflow in a product")
	}
	p := a * b
	if p/b != a {
		panic(fmt.Sprintf("macdonald: overflow in %d * %d", a, b))
	}
	return p
}

// Series is a power series in q, cut after q^N with N = len - 1.
type Series []int64

// One returns 1 up to q^n.
func One(n int) Series {
	s := make(Series, n+1)
	s[0] = 1
	return s
}

// MulBinom multiplies s by 1 + c q^e, with e >= 1, in place.
func (s Series) MulBinom(c int64, e int) Series {
	for k := len(s) - 1; k >= e; k-- {
		s[k] = add(s[k], mul(c, s[k-e]))
	}
	return s
}

// DivBinom divides s by 1 + c q^e, with e >= 1, in place.
func (s Series) DivBinom(c int64, e int) Series {
	for k := e; k < len(s); k++ {
		s[k] = add(s[k], -mul(c, s[k-e]))
	}
	return s
}

// Mul returns s t, cut at the shorter length.
func (s Series) Mul(t Series) Series {
	n := min(len(s), len(t))
	out := make(Series, n)
	for i := range n {
		for j := 0; i+j < n; j++ {
			out[i+j] = add(out[i+j], mul(s[i], t[j]))
		}
	}
	return out
}

// Pow returns s^k.
func (s Series) Pow(k int) Series {
	out := One(len(s) - 1)
	for range k {
		out = out.Mul(s)
	}
	return out
}

// Equal reports whether s and t agree up to the shorter length.
func (s Series) Equal(t Series) bool {
	for k := range min(len(s), len(t)) {
		if s[k] != t[k] {
			return false
		}
	}
	return true
}

// region euler
// Euler returns φ(q) = Π_{n>=1} (1 - q^n) up to q^N.
func Euler(n int) Series {
	s := One(n)
	for k := 1; k <= n; k++ {
		s.MulBinom(-1, k)
	}
	return s
}

// Pentagonal returns Σ_{j in Z} (-1)^j q^{j(3j-1)/2} up to q^N.
func Pentagonal(n int) Series {
	s := make(Series, n+1)
	for j := -n; j <= n; j++ {
		if e := j * (3*j - 1) / 2; e <= n {
			s[e] = add(s[e], sign(j))
		}
	}
	return s
}

// endregion

func sign(j int) int64 {
	if j%2 == 0 {
		return 1
	}
	return -1
}

// Partitions returns p(0), ..., p(N) by Euler's recursion p(n) = Σ_{k != 0} (-1)^{k+1} p(n - k(3k-1)/2).
func Partitions(n int) []int64 {
	p := make([]int64, n+1)
	p[0] = 1
	for m := 1; m <= n; m++ {
		for k := -m; k <= m; k++ {
			if e := k * (3*k - 1) / 2; k != 0 && e <= m {
				p[m] = add(p[m], mul(-sign(k), p[m-e]))
			}
		}
	}
	return p
}

// GaussSum returns Σ_{j in Z} (-1)^j q^{j^2} up to q^N.
func GaussSum(n int) Series {
	s := make(Series, n+1)
	for j := -n; j <= n; j++ {
		if j*j <= n {
			s[j*j] = add(s[j*j], sign(j))
		}
	}
	return s
}

// GaussProduct returns Π_{n>=1} (1 - q^n) / (1 + q^n) up to q^N.
func GaussProduct(n int) Series {
	s := One(n)
	for k := 1; k <= n; k++ {
		s.MulBinom(-1, k).DivBinom(1, k)
	}
	return s
}

// ThetaProduct returns Π_{n>=1} (1 - q^{2n}) (1 + c q^{2n-1})^2 up to q^N. With c = -1 it is the product side of
// Gauss's identity; with c = 1 it is the product for Σ q^{j^2}.
func ThetaProduct(n int, c int64) Series {
	s := One(n)
	for k := 1; 2*k-1 <= n; k++ {
		s.MulBinom(c, 2*k-1).MulBinom(c, 2*k-1)
		if 2*k <= n {
			s.MulBinom(-1, 2*k)
		}
	}
	return s
}

// ThetaSum returns Σ_{j in Z} q^{j^2} up to q^N.
func ThetaSum(n int) Series {
	s := make(Series, n+1)
	for j := -n; j <= n; j++ {
		if j*j <= n {
			s[j*j]++
		}
	}
	return s
}

// JacobiSum returns Σ_{j>=0} (-1)^j (2j+1) q^{j(j+1)/2} up to q^N.
func JacobiSum(n int) Series {
	s := make(Series, n+1)
	for j := 0; j*(j+1)/2 <= n; j++ {
		s[j*(j+1)/2] = add(s[j*(j+1)/2], mul(sign(j), int64(2*j+1)))
	}
	return s
}

// Bi is a series Σ c(a, b) u^a v^b in Z[[u, v]], cut after a, b <= N.
type Bi [][]int64

func newBi(n int) Bi {
	s := make(Bi, n+1)
	for a := range s {
		s[a] = make([]int64, n+1)
	}
	return s
}

// mulBinom multiplies s by 1 - u^p v^r, with p + r >= 1, in place.
func (s Bi) mulBinom(p, r int) {
	for a := len(s) - 1; a >= p; a-- {
		for b := len(s) - 1; b >= r; b-- {
			s[a][b] = add(s[a][b], -s[a-p][b-r])
		}
	}
}

// region triple
// TripleProduct returns Π_{n>=1} (1 - u^n v^n)(1 - u^{n-1} v^n)(1 - u^n v^{n-1}), cut after a, b <= N.
func TripleProduct(n int) Bi {
	s := newBi(n)
	s[0][0] = 1
	for k := 1; k <= n+1; k++ {
		s.mulBinom(k, k)
		s.mulBinom(k-1, k)
		s.mulBinom(k, k-1)
	}
	return s
}

// TripleSum returns Σ_{j in Z} (-1)^j u^{j(j+1)/2} v^{j(j-1)/2}, cut after a, b <= N.
func TripleSum(n int) Bi {
	s := newBi(n)
	for j := -2*n - 2; j <= 2*n+2; j++ {
		a, b := j*(j+1)/2, j*(j-1)/2
		if a <= n && b <= n {
			s[a][b] = add(s[a][b], sign(j))
		}
	}
	return s
}

// endregion

// Equal reports whether s and t agree.
func (s Bi) Equal(t Bi) bool { return fmt.Sprint(s) == fmt.Sprint(t) }

// UV is a series Σ_a c_a(v) u^a in Z[v][[u]], cut after a <= N; c_a is a polynomial in v.
type UV [][]int64

// region quotient
// TripleQuotient returns the triple product divided by its factor 1 - v, in Z[v][[u]] up to u^N. Every other
// factor has u-degree at least 1, so the coefficient of u^a is a finite product of polynomials in v.
func TripleQuotient(n int) UV {
	s := make(UV, n+1)
	s[0] = []int64{1}
	f := func(p, r int) { // multiply by 1 - u^p v^r with p >= 1
		for a := n; a >= p; a-- {
			c := s[a-p]
			if len(s[a]) < len(c)+r {
				s[a] = append(s[a], make([]int64, len(c)+r-len(s[a]))...)
			}
			for b, x := range c {
				s[a][b+r] = add(s[a][b+r], -x)
			}
		}
	}
	for k := 1; k <= n; k++ {
		f(k, k)
		f(k, k-1)
		f(k, k+1)
	}
	return s
}

// QuotientSum returns Σ_{j>=0} (-1)^j u^{j(j+1)/2} v^{j(j-1)/2} (1 + v + ... + v^{2j}) up to u^N.
func QuotientSum(n int) UV {
	s := make(UV, n+1)
	for j := 0; j*(j+1)/2 <= n; j++ {
		a, b := j*(j+1)/2, j*(j-1)/2
		if len(s[a]) < b+2*j+1 {
			s[a] = append(s[a], make([]int64, b+2*j+1-len(s[a]))...)
		}
		for i := 0; i <= 2*j; i++ {
			s[a][b+i] = add(s[a][b+i], sign(j))
		}
	}
	return s
}

// AtOne puts v = 1 and returns the series in u.
func (s UV) AtOne() Series {
	out := make(Series, len(s))
	for a, c := range s {
		for _, x := range c {
			out[a] = add(out[a], x)
		}
	}
	return out
}

// endregion

// Equal reports whether s and t agree, with trailing zeros ignored.
func (s UV) Equal(t UV) bool {
	trim := func(c []int64) []int64 {
		for len(c) > 0 && c[len(c)-1] == 0 {
			c = c[:len(c)-1]
		}
		return c
	}
	for a := range min(len(s), len(t)) {
		if fmt.Sprint(trim(s[a])) != fmt.Sprint(trim(t[a])) {
			return false
		}
	}
	return true
}

// Laurent is a series Σ c_k(z) q^k in Z[z, 1/z][[q]], cut after q^N. Row k holds the coefficients of z^m for
// -Z <= m <= Z at the index m + Z.
type Laurent struct {
	N, Z int
	c    [][]int64
}

func newLaurent(n, z int) *Laurent {
	l := &Laurent{N: n, Z: z, c: make([][]int64, n+1)}
	for k := range l.c {
		l.c[k] = make([]int64, 2*z+1)
	}
	return l
}

// Coef returns the coefficient of q^k z^m.
func (l *Laurent) Coef(k, m int) int64 {
	if m < -l.Z || m > l.Z {
		return 0
	}
	return l.c[k][m+l.Z]
}

func (l *Laurent) addAt(k, m int, x int64) {
	if k > l.N || x == 0 {
		return
	}
	if m < -l.Z || m > l.Z {
		panic("macdonald: a power of z leaves the box")
	}
	l.c[k][m+l.Z] = add(l.c[k][m+l.Z], x)
}

// mulBinom multiplies l by 1 - z^s q^e in place, with e >= 1, or with e = 0 and s >= 1.
func (l *Laurent) mulBinom(s, e int) {
	for k := l.N; k >= e; k-- {
		src := l.c[k-e]
		for i := len(src) - 1; i >= 0; i-- { // for e = 0 the entry i - s is read before it changes
			if x := src[i]; x != 0 {
				l.addAt(k, i-l.Z+s, -x)
			}
		}
	}
}

// region quintuple
// QuintupleProduct returns Π_{n>=1} (1-q^n)(1-z q^{n-1})(1-z^{-1} q^n)(1-z^2 q^{2n-1})(1-z^{-2} q^{2n-1}) up to
// q^N. At q^k only the powers z^m with -2k <= m <= 2k+1 occur.
func QuintupleProduct(n int) *Laurent {
	l := newLaurent(n, 2*n+2)
	l.addAt(0, 0, 1)
	for k := 1; k <= n+1; k++ {
		l.mulBinom(0, k)
		l.mulBinom(1, k-1)
		l.mulBinom(-1, k)
		l.mulBinom(2, 2*k-1)
		l.mulBinom(-2, 2*k-1)
	}
	return l
}

// QuintupleSum returns Σ_{k in Z} q^{k(3k-1)/2} (z^{3k} - z^{1-3k}) up to q^N.
func QuintupleSum(n int) *Laurent {
	l := newLaurent(n, 2*n+2)
	for k := -n; k <= n; k++ {
		if e := k * (3*k - 1) / 2; e <= n {
			l.addAt(e, 3*k, 1)
			l.addAt(e, 1-3*k, -1)
		}
	}
	return l
}

// endregion

// Equal reports whether l and m agree.
func (l *Laurent) Equal(m *Laurent) bool { return fmt.Sprint(l.c) == fmt.Sprint(m.c) }

// QuintupleExponent returns b(m) = m(m-1)/6 and the sign of the term -m α_0 - b(m) δ of the sum over W for
// A_2^(2); ok is false for m ≡ 2 (mod 3), where no term exists.
func QuintupleExponent(m int) (b int, s int64, ok bool) {
	switch ((m % 3) + 3) % 3 {
	case 0:
		return m * (m - 1) / 6, 1, true
	case 1:
		return m * (m - 1) / 6, -1, true
	}
	return 0, 0, false
}

// RogersRamanujan returns Π 1/((1 - q^{5n-r})(1 - q^{5n-5+r})) up to q^N, for r = 1 (the parts ≡ ±1 mod 5) or
// r = 2 (the parts ≡ ±2 mod 5).
func RogersRamanujan(n, r int) Series {
	s := One(n)
	for k := 1; k <= n; k++ {
		if m := k % 5; m == r || m == 5-r {
			s.DivBinom(-1, k)
		}
	}
	return s
}

// RogersRamanujanSum returns Σ_{m>=0} q^{m^2 + c m} / ((1-q)...(1-q^m)) up to q^N, for c = 0 or c = 1.
func RogersRamanujanSum(n, c int) Series {
	s := make(Series, n+1)
	for m := 0; m*m+c*m <= n; m++ {
		t := make(Series, n+1)
		t[m*m+c*m] = 1
		for k := 1; k <= m; k++ {
			t.DivBinom(-1, k)
		}
		for i := range s {
			s[i] = add(s[i], t[i])
		}
	}
	return s
}

// Finite holds the data of a connected matrix of finite type for the Macdonald identity of its untwisted affine
// matrix. Vectors are in the basis of the simple roots, and the form is normalized by |θ|^2 = 2.
type Finite struct {
	Name  string
	A     cartan.Matrix
	Pos   [][]int      // the positive roots
	Gram  [][]*big.Rat // (α_i | α_j)
	Rho   []*big.Rat   // ρ̇
	Eps   []*big.Rat   // (α_i | α_i) / 2, in {1, 1/2, 1/3}
	HDual int64        // h^∨ = 1 + (ρ̇ | θ)
	Dim   int          // ℓ + 2 |Φ_+|
}

func rat(x int64) *big.Rat { return big.NewRat(x, 1) }

// NewFinite computes the data of a.
func NewFinite(name string, a cartan.Matrix) *Finite {
	n := len(a)
	d, ok := cartan.Symmetrize(a)
	if !ok {
		panic("macdonald: not symmetrizable")
	}
	// (α_i | α_j) = a_ij / d_i, scaled so that the largest (α_i | α_i) is 2.
	dmin := d[0]
	for _, x := range d {
		if x.Cmp(dmin) < 0 {
			dmin = x
		}
	}
	f := &Finite{Name: name, A: a, Pos: cartan.PositiveRoots(a), Dim: n}
	f.Gram = make([][]*big.Rat, n)
	f.Eps = make([]*big.Rat, n)
	for i := range n {
		f.Gram[i] = make([]*big.Rat, n)
		for j := range n {
			f.Gram[i][j] = new(big.Rat).Mul(rat(int64(a[i][j])), new(big.Rat).Quo(dmin, d[i]))
		}
		f.Eps[i] = new(big.Rat).Quo(f.Gram[i][i], rat(2))
	}
	f.Dim += 2 * len(f.Pos)
	f.Rho = make([]*big.Rat, n)
	for i := range n {
		f.Rho[i] = new(big.Rat)
		for _, r := range f.Pos {
			f.Rho[i].Add(f.Rho[i], big.NewRat(int64(r[i]), 2))
		}
	}
	theta := ratVec(cartan.Highest(a))
	if f.Form(theta, theta).Cmp(rat(2)) != 0 {
		panic("macdonald: |θ|^2 is not 2")
	}
	h := new(big.Rat).Add(rat(1), f.Form(f.Rho, theta))
	if !h.IsInt() {
		panic("macdonald: h^∨ is not an integer")
	}
	f.HDual = h.Num().Int64()
	return f
}

func ratVec(v []int) []*big.Rat {
	out := make([]*big.Rat, len(v))
	for i, x := range v {
		out[i] = rat(int64(x))
	}
	return out
}

// Form returns (x | y).
func (f *Finite) Form(x, y []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for i := range x {
		for j := range y {
			s.Add(s, new(big.Rat).Mul(x[i], new(big.Rat).Mul(f.Gram[i][j], y[j])))
		}
	}
	return s
}

// ints returns 6(α_i|α_j), which are integers, and 2ρ̇.
func (f *Finite) ints() (g6 [][]int64, twoRho []int64) {
	l := len(f.A)
	g6 = make([][]int64, l)
	twoRho = make([]int64, l)
	for i := range l {
		g6[i] = make([]int64, l)
		for j := range l {
			x := new(big.Rat).Mul(rat(6), f.Gram[i][j])
			if !x.IsInt() {
				panic("macdonald: 6(α_i|α_j) is not an integer")
			}
			g6[i][j] = x.Num().Int64()
		}
		twoRho[i] = new(big.Rat).Mul(rat(2), f.Rho[i]).Num().Int64()
	}
	return g6, twoRho
}

// region strange
// Strange returns |ρ̇|^2 and h^∨ dim / 12, the two sides of the strange formula.
func (f *Finite) Strange() (lhs, rhs *big.Rat) {
	return f.Form(f.Rho, f.Rho), big.NewRat(f.HDual*int64(f.Dim), 12)
}

// endregion

// TraceForm reports whether Σ_{α>0} (α | x)(α | y) = h^∨ (x | y) for all x and y, by a check on the basis. It
// compares Σ_{α>0} 6(α|α_i) 6(α|α_j) with 6h^∨ · 6(α_i|α_j).
func (f *Finite) TraceForm() bool {
	g6, _ := f.ints()
	l := len(f.A)
	pair := make([][]int64, len(f.Pos)) // 6(α|α_i)
	for k, r := range f.Pos {
		pair[k] = make([]int64, l)
		for i := range l {
			for j := range l {
				pair[k][i] = add(pair[k][i], mul(int64(r[j]), g6[j][i]))
			}
		}
	}
	for i := range l {
		for j := range l {
			var s int64
			for _, p := range pair {
				s = add(s, mul(p[i], p[j]))
			}
			if s != mul(6*f.HDual, g6[i][j]) {
				return false
			}
		}
	}
	return true
}

// Term is a term q^N χ̇(h^∨β) of the Macdonald identity; Beta is β in the basis of the simple roots.
type Term struct {
	Beta []int
	N    int64
	D    *big.Int // the Weyl dimension d(h^∨β), which may be 0 or negative
}

// region eta
// Terms returns the β in M = Z{α_i / ε_i} with n(β) = (ρ̇|β) + h^∨|β|^2/2 <= N, sorted by n(β), with
// d(h^∨β) = Π_{α>0} (h^∨β + ρ̇ | α) / (ρ̇ | α). The search uses the integers 6(x|y) and 2ρ̇, so that
// 12 n(β) = 6(2ρ̇|β) + 6h^∨|β|^2.
func (f *Finite) Terms(n int) []Term {
	l := len(f.A)
	// |β| <= R from n(β) >= h^∨|β|^2/2 - |ρ̇||β|, and |β_i| = |(β | ω_i^∨)| <= R |ω_i^∨|.
	rho2, _ := f.Form(f.Rho, f.Rho).Float64()
	h := float64(f.HDual)
	r := (math.Sqrt(rho2) + math.Sqrt(rho2+2*h*float64(n))) / h
	inv := inverse(f.Gram)
	box := make([]int, l)
	step := make([]int64, l) // 1/ε_i
	for i := range l {
		w, _ := inv[i][i].Float64()
		e, _ := f.Eps[i].Float64()
		box[i] = int(r*math.Sqrt(w)*e) + 1 // |c_i| = |β_i| ε_i
		x := new(big.Rat).Inv(f.Eps[i])
		if !x.IsInt() {
			panic("macdonald: 1/ε_i is not an integer")
		}
		step[i] = x.Num().Int64()
	}
	g6, twoRho := f.ints()
	dot := func(x, y []int64) int64 { // 6(x|y)
		var s int64
		for i := range l {
			for j := range l {
				s = add(s, mul(x[i], mul(g6[i][j], y[j])))
			}
		}
		return s
	}
	pos := make([][]int64, len(f.Pos))
	den := big.NewInt(1)
	for k, a := range f.Pos {
		pos[k] = make([]int64, l)
		for i, x := range a {
			pos[k][i] = int64(x)
		}
		den.Mul(den, big.NewInt(dot(twoRho, pos[k])))
	}
	var out []Term
	c := make([]int, l)
	beta := make([]int64, l)
	lam := make([]int64, l)
	var rec func(i int)
	rec = func(i int) {
		if i < l {
			for x := -box[i]; x <= box[i]; x++ {
				c[i] = x
				rec(i + 1)
			}
			return
		}
		for j := range l {
			beta[j] = mul(int64(c[j]), step[j])
		}
		q12 := add(dot(twoRho, beta), mul(f.HDual, dot(beta, beta)))
		if q12%12 != 0 || q12 < 0 {
			panic("macdonald: n(β) is not a natural number")
		}
		if q12/12 > int64(n) {
			return
		}
		for j := range l {
			lam[j] = add(mul(2*f.HDual, beta[j]), twoRho[j]) // 2(h^∨β + ρ̇)
		}
		num := big.NewInt(1)
		for _, a := range pos {
			num.Mul(num, big.NewInt(dot(lam, a)))
		}
		d, m := new(big.Int).QuoRem(num, den, new(big.Int))
		if m.Sign() != 0 {
			panic("macdonald: the dimension is not an integer")
		}
		ib := make([]int, l)
		for j := range l {
			ib[j] = int(beta[j])
		}
		out = append(out, Term{Beta: ib, N: q12 / 12, D: d})
	}
	rec(0)
	sort.SliceStable(out, func(i, j int) bool { return out[i].N < out[j].N })
	return out
}

// EtaSum returns Σ_{β} d(h^∨β) q^{n(β)} up to q^N, the right side of φ(q)^dim = Σ_β d(h^∨β) q^{n(β)}.
func (f *Finite) EtaSum(n int) Series {
	s := make(Series, n+1)
	for _, t := range f.Terms(n) {
		if !t.D.IsInt64() {
			panic("macdonald: a dimension overflows int64")
		}
		s[t.N] = add(s[t.N], t.D.Int64())
	}
	return s
}

// endregion

func inverse(g [][]*big.Rat) [][]*big.Rat {
	n := len(g)
	m := make([][]*big.Rat, n)
	for i := range n {
		m[i] = make([]*big.Rat, 2*n)
		for j := range n {
			m[i][j] = new(big.Rat).Set(g[i][j])
			m[i][n+j] = new(big.Rat)
		}
		m[i][n+i].SetInt64(1)
	}
	for c := range n {
		p := c
		for m[p][c].Sign() == 0 {
			p++
		}
		m[c], m[p] = m[p], m[c]
		piv := new(big.Rat).Set(m[c][c])
		for j := range 2 * n {
			m[c][j].Quo(m[c][j], piv)
		}
		for i := range n {
			if i != c && m[i][c].Sign() != 0 {
				x := new(big.Rat).Set(m[i][c])
				for j := range 2 * n {
					m[i][j].Sub(m[i][j], new(big.Rat).Mul(x, m[c][j]))
				}
			}
		}
	}
	out := make([][]*big.Rat, n)
	for i := range n {
		out[i] = m[i][n:]
	}
	return out
}

// region lattice
// LatticeIndex returns the index of M = Z{α_i / ε_i} in the root lattice, and reports whether the long roots
// lie in M and span a sublattice of the same index, so that M = ZẆθ.
func (f *Finite) LatticeIndex() (int64, bool) {
	l := len(f.A)
	idx := int64(1)
	for _, e := range f.Eps {
		idx *= new(big.Rat).Inv(e).Num().Int64()
	}
	var long [][]int64
	for _, r := range f.Pos {
		v := ratVec(r)
		if f.Form(v, v).Cmp(rat(2)) != 0 {
			continue
		}
		row := make([]int64, l)
		for i, x := range r {
			if !new(big.Rat).Mul(rat(int64(x)), f.Eps[i]).IsInt() {
				return idx, false
			}
			row[i] = int64(x)
		}
		long = append(long, row)
	}
	return idx, latticeDet(long, l) == idx
}

// endregion

// latticeDet returns the index in Z^l of the lattice spanned by the rows, by integer row reduction; 0 if the rows
// do not span a lattice of full rank.
func latticeDet(rows [][]int64, l int) int64 {
	m := make([][]int64, len(rows))
	for i := range rows {
		m[i] = append([]int64(nil), rows[i]...)
	}
	det := int64(1)
	top := 0
	for c := 0; c < l; c++ {
		for {
			p := -1
			for i := top; i < len(m); i++ {
				if m[i][c] != 0 && (p < 0 || abs(m[i][c]) < abs(m[p][c])) {
					p = i
				}
			}
			if p < 0 {
				return 0
			}
			m[top], m[p] = m[p], m[top]
			done := true
			for i := top + 1; i < len(m); i++ {
				if m[i][c] != 0 {
					q := m[i][c] / m[top][c]
					for j := range l {
						m[i][j] = add(m[i][j], -mul(q, m[top][j]))
					}
					if m[i][c] != 0 {
						done = false
					}
				}
			}
			if done {
				break
			}
		}
		det = mul(det, abs(m[top][c]))
		top++
	}
	return det
}

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

// region dyson
// DysonTau returns τ(1), ..., τ(n) from the Macdonald identity of sl5: τ(k) is the sum of
// Π_{i<j} (v_i - v_j) / 288 over the integer vectors v with v_i ≡ i (mod 5), Σ v_i = 0 and Σ v_i^2 = 10k.
func DysonTau(n int) []int64 {
	r := 0
	for r*r <= 10*n {
		r++
	}
	tau := make([]int64, n+1)
	v := make([]int64, 5)
	var rec func(i int, sum, sq int64)
	rec = func(i int, sum, sq int64) {
		if sq > int64(10*n) {
			return
		}
		if i == 5 {
			if sum != 0 || sq%10 != 0 || sq == 0 {
				return
			}
			p := int64(1)
			for a := range 5 {
				for b := a + 1; b < 5; b++ {
					p = mul(p, v[a]-v[b])
				}
			}
			if p%288 != 0 {
				panic("macdonald: the product is not divisible by 288")
			}
			tau[sq/10] = add(tau[sq/10], p/288)
			return
		}
		for x := -r; x <= r; x++ {
			if ((x-(i+1))%5+5)%5 == 0 {
				v[i] = int64(x)
				rec(i+1, sum+int64(x), sq+int64(x*x))
			}
		}
	}
	rec(0, 0, 0)
	return tau[1:]
}

// endregion
