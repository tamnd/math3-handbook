// Package mobiuslat has the programs of D13 Chapter 6. It computes the Möbius function of a finite lattice in four
// ways: by the recursion of D2 Chapter 9, by Weisner's theorem, by the sets of atoms, and by Crapo's complementation
// theorem. It also builds the Möbius algebra, the closed elements of a closure operator, the lattice of down-sets of a
// poset with its two order polynomials, and the determinants of meet matrices such as the matrix of the greatest
// common divisors. The tests check the theorems of the chapter on every lattice with at most seven elements.
package mobiuslat

import (
	"math/big"
	"math/bits"
	"sort"

	"github.com/tamnd/math3-handbook/examples/D13/lattice"
)

// Lat is a finite lattice on the elements 0, 1, ..., N - 1 with its tables of join and meet.
type Lat struct {
	N          int
	Leq        [][]bool
	Join, Meet [][]int
	Bot, Top   int
	order      []int // a linear extension: x comes after each element strictly below x
}

// FromLattice copies a lattice of the package lattice of Chapter 4.
func FromLattice(l *lattice.Lattice) *Lat {
	n := l.N
	L := &Lat{N: n, Leq: l.Leq, Bot: l.Bottom(), Top: l.Top(), Join: make([][]int, n), Meet: make([][]int, n)}
	for x := range n {
		L.Join[x] = make([]int, n)
		L.Meet[x] = make([]int, n)
		for y := range n {
			L.Join[x][y] = l.Join(x, y)
			L.Meet[x][y] = l.Meet(x, y)
		}
	}
	L.sortOrder()
	return L
}

func (L *Lat) sortOrder() {
	below := make([]int, L.N)
	for x := range L.N {
		for y := range L.N {
			if L.Leq[y][x] {
				below[x]++
			}
		}
	}
	L.order = make([]int, L.N)
	for i := range L.order {
		L.order[i] = i
	}
	sort.SliceStable(L.order, func(i, j int) bool { return below[L.order[i]] < below[L.order[j]] })
}

// fromOrder builds a Lat from an order whose joins and meets exist. It computes the tables by search.
func fromOrder(leq [][]bool) *Lat {
	n := len(leq)
	L := &Lat{N: n, Leq: leq, Join: make([][]int, n), Meet: make([][]int, n)}
	L.sortOrder()
	for x := range n {
		L.Join[x] = make([]int, n)
		L.Meet[x] = make([]int, n)
	}
	for x := range n {
		for y := range n {
			// the least upper bound is the first upper bound in the linear extension
			L.Join[x][y], L.Meet[x][y] = -1, -1
			for _, u := range L.order {
				if leq[x][u] && leq[y][u] {
					L.Join[x][y] = u
					break
				}
			}
			for i := n - 1; i >= 0; i-- {
				u := L.order[i]
				if leq[u][x] && leq[u][y] {
					L.Meet[x][y] = u
					break
				}
			}
		}
	}
	L.Bot, L.Top = L.order[0], L.order[n-1]
	return L
}

// Covers reports whether x < y with no element strictly between them.
func (L *Lat) Covers(x, y int) bool {
	if x == y || !L.Leq[x][y] {
		return false
	}
	for z := range L.N {
		if z != x && z != y && L.Leq[x][z] && L.Leq[z][y] {
			return false
		}
	}
	return true
}

// Atoms returns the elements that cover the least element.
func (L *Lat) Atoms() []int {
	var out []int
	for _, x := range L.order {
		if L.Covers(L.Bot, x) {
			out = append(out, x)
		}
	}
	return out
}

// Coatoms returns the elements that the greatest element covers.
func (L *Lat) Coatoms() []int {
	var out []int
	for _, x := range L.order {
		if L.Covers(x, L.Top) {
			out = append(out, x)
		}
	}
	return out
}

// Complements returns the elements y with x ∧ y = 0̂ and x ∨ y = 1̂.
func (L *Lat) Complements(x int) []int {
	var out []int
	for _, y := range L.order {
		if L.Meet[x][y] == L.Bot && L.Join[x][y] == L.Top {
			out = append(out, y)
		}
	}
	return out
}

// MuFrom returns the row m[t] = μ(s, t), with m[t] = 0 when s ≰ t. It uses the recursion of D2 Chapter 9.
func (L *Lat) MuFrom(s int) []int64 {
	m := make([]int64, L.N)
	for _, t := range L.order {
		if !L.Leq[s][t] {
			continue
		}
		if t == s {
			m[t] = 1
			continue
		}
		var sum int64
		for u := range L.N {
			if u != t && L.Leq[s][u] && L.Leq[u][t] {
				sum += m[u]
			}
		}
		m[t] = -sum
	}
	return m
}

// MuTo returns the column m[s] = μ(s, t), with the second form of the recursion.
func (L *Lat) MuTo(t int) []int64 {
	m := make([]int64, L.N)
	for i := L.N - 1; i >= 0; i-- {
		s := L.order[i]
		if !L.Leq[s][t] {
			continue
		}
		if s == t {
			m[s] = 1
			continue
		}
		var sum int64
		for u := range L.N {
			if u != s && L.Leq[s][u] && L.Leq[u][t] {
				sum += m[u]
			}
		}
		m[s] = -sum
	}
	return m
}

// Mu returns the whole table m[s][t] = μ(s, t).
func (L *Lat) Mu() [][]int64 {
	m := make([][]int64, L.N)
	for s := range L.N {
		m[s] = L.MuFrom(s)
	}
	return m
}

// MuWeisner returns m[x] = μ(0̂, x), computed with Weisner's theorem in each interval [0̂, x]: for an atom a ≤ x,
// μ(0̂, x) is minus the sum of μ(0̂, y) over the y < x with y ∨ a = x.
func (L *Lat) MuWeisner() []int64 {
	m := make([]int64, L.N)
	for _, x := range L.order {
		if x == L.Bot {
			m[x] = 1
			continue
		}
		// the first element above 0̂ and below x in the linear extension is an atom
		a := -1
		for _, u := range L.order {
			if u != L.Bot && L.Leq[u][x] {
				a = u
				break
			}
		}
		// region weisner
		var sum int64
		for y := range L.N {
			if y != x && L.Leq[y][x] && L.Join[y][a] == x {
				sum += m[y]
			}
		}
		m[x] = -sum
		// endregion
	}
	return m
}

// MuAtoms returns m[x] = μ(0̂, x) as the sum of (-1)^|S| over the sets S of atoms with join x. It needs at most 24
// atoms.
func (L *Lat) MuAtoms() []int64 {
	atoms := L.Atoms()
	k := len(atoms)
	if k > 24 {
		panic("mobiuslat: too many atoms")
	}
	m := make([]int64, L.N)
	// region atoms
	join := make([]int32, 1<<k)
	join[0] = int32(L.Bot) // the empty set has the join 0̂
	m[L.Bot]++
	for S := 1; S < 1<<k; S++ {
		low := bits.TrailingZeros(uint(S))
		j := L.Join[join[S&(S-1)]][atoms[low]]
		join[S] = int32(j)
		if bits.OnesCount(uint(S))%2 == 0 {
			m[j]++
		} else {
			m[j]--
		}
	}
	// endregion
	return m
}

// Crapo returns the sum of μ(0̂, x) μ(y, 1̂) over the complements x ≤ y of a. Crapo's theorem says that it equals
// μ(0̂, 1̂). The rows from = MuFrom(Bot) and to = MuTo(Top) are passed in so that one computation serves each a.
func (L *Lat) Crapo(a int, from, to []int64) int64 {
	comps := L.Complements(a)
	var sum int64
	for _, x := range comps {
		for _, y := range comps {
			if L.Leq[x][y] {
				sum += from[x] * to[y]
			}
		}
	}
	return sum
}

// IsCrosscut reports whether C is a crosscut: an antichain without 0̂ and 1̂ that meets each maximal chain.
func (L *Lat) IsCrosscut(C []int) bool {
	in := make([]bool, L.N)
	for _, c := range C {
		if c == L.Bot || c == L.Top {
			return false
		}
		in[c] = true
	}
	for _, c := range C {
		for _, d := range C {
			if c != d && L.Leq[c][d] {
				return false
			}
		}
	}
	// a maximal chain avoids C exactly when 1̂ can be reached from 0̂ by covers through elements outside C
	if L.Bot == L.Top {
		return false
	}
	reach := make([]bool, L.N)
	reach[L.Bot] = true
	for _, x := range L.order {
		if !reach[x] {
			continue
		}
		for y := range L.N {
			if !in[y] && L.Covers(x, y) {
				reach[y] = true
			}
		}
	}
	return !reach[L.Top]
}

// SpanSum returns the sum of (-1)^|S| over the subsets S of X with join 1̂ (if joinTop) and with meet 0̂ (if
// meetBot). The empty set has the join 0̂ and the meet 1̂.
func (L *Lat) SpanSum(X []int, joinTop, meetBot bool) int64 {
	var sum int64
	for S := 0; S < 1<<len(X); S++ {
		j, m := L.Bot, L.Top
		for i, x := range X {
			if S>>i&1 == 1 {
				j, m = L.Join[j][x], L.Meet[m][x]
			}
		}
		if (!joinTop || j == L.Top) && (!meetBot || m == L.Bot) {
			if bits.OnesCount(uint(S))%2 == 0 {
				sum++
			} else {
				sum--
			}
		}
	}
	return sum
}

// NBBSum returns the sum of (-1)^|S| over the sets S of atoms with join 1̂ that contain no bounded below subset, for
// the total order of the atoms given by rank (rank[i] is the place of atom i of Atoms()). A nonempty set D of atoms
// is bounded below when some atom a comes before each element of D and a ≤ ∨D.
func (L *Lat) NBBSum(rank []int) int64 {
	atoms := L.Atoms()
	k := len(atoms)
	join := make([]int, 1<<k)
	join[0] = L.Bot
	for S := 1; S < 1<<k; S++ {
		join[S] = L.Join[join[S&(S-1)]][atoms[bits.TrailingZeros(uint(S))]]
	}
	bounded := make([]bool, 1<<k)
	for D := 1; D < 1<<k; D++ {
		for a := range k {
			ok := L.Leq[atoms[a]][join[D]]
			for d := range k {
				if D>>d&1 == 1 && rank[a] >= rank[d] {
					ok = false
				}
			}
			if ok {
				bounded[D] = true
			}
		}
	}
	var sum int64
	for S := 0; S < 1<<k; S++ {
		if join[S] != L.Top {
			continue
		}
		nbb := true
		for D := S; D > 0; D = (D - 1) & S {
			if bounded[D] {
				nbb = false
				break
			}
		}
		if nbb {
			if bits.OnesCount(uint(S))%2 == 0 {
				sum++
			} else {
				sum--
			}
		}
	}
	return sum
}

// MulMeet multiplies two elements of the Möbius algebra with the product x · y = x ∧ y. An element is a vector of
// coefficients over the basis L.
func (L *Lat) MulMeet(u, v []int64) []int64 {
	w := make([]int64, L.N)
	for x := range L.N {
		for y := range L.N {
			w[L.Meet[x][y]] += u[x] * v[y]
		}
	}
	return w
}

// MulJoin multiplies with the product x · y = x ∨ y.
func (L *Lat) MulJoin(u, v []int64) []int64 {
	w := make([]int64, L.N)
	for x := range L.N {
		for y := range L.N {
			w[L.Join[x][y]] += u[x] * v[y]
		}
	}
	return w
}

// Idempotent returns e_x = sum of μ(y, x) y over y ≤ x, from the table mu of Mu().
func (L *Lat) Idempotent(mu [][]int64, x int) []int64 {
	e := make([]int64, L.N)
	for y := range L.N {
		e[y] = mu[y][x]
	}
	return e
}

// ClosureCheck tests the proposition on closure operators for the closure clo (clo[x] is the closure of x). For
// each x and each closed w it compares the sum of μ(x, z) over the z ≥ x with closure w against μ_Q(x, w) in the
// lattice Q of the closed elements when x is closed, and against 0 when x is not closed.
func (L *Lat) ClosureCheck(clo []int, mu [][]int64) bool {
	var closed []int
	for x := range L.N {
		if clo[x] == x {
			closed = append(closed, x)
		}
	}
	q := len(closed)
	leq := make([][]bool, q)
	for i := range q {
		leq[i] = make([]bool, q)
		for j := range q {
			leq[i][j] = L.Leq[closed[i]][closed[j]]
		}
	}
	muQ := fromOrder(leq).Mu()
	idx := map[int]int{}
	for i, c := range closed {
		idx[c] = i
	}
	for x := range L.N {
		for _, w := range closed {
			var sum int64
			for z := range L.N {
				if L.Leq[x][z] && clo[z] == w {
					sum += mu[x][z]
				}
			}
			want := int64(0)
			if clo[x] == x {
				want = muQ[idx[x]][idx[w]]
			}
			if sum != want {
				return false
			}
		}
	}
	return true
}

// Closures returns the closure operators of L: one for each set of elements that holds 1̂ and is closed under meet.
func (L *Lat) Closures() [][]int {
	var out [][]int
	for mask := 0; mask < 1<<L.N; mask++ {
		if mask>>L.Top&1 == 0 {
			continue
		}
		ok := true
		for x := range L.N {
			for y := range L.N {
				if mask>>x&1 == 1 && mask>>y&1 == 1 && mask>>L.Meet[x][y]&1 == 0 {
					ok = false
				}
			}
		}
		if !ok {
			continue
		}
		clo := make([]int, L.N)
		for x := range L.N {
			c := L.Top
			for y := range L.N {
				if mask>>y&1 == 1 && L.Leq[x][y] {
					c = L.Meet[c][y]
				}
			}
			clo[x] = c
		}
		out = append(out, clo)
	}
	return out
}

// Partitions returns the lattice Π_n of the partitions of {0, ..., n-1} by refinement, with each partition as block
// labels in the order of first appearance. The tables are computed from the blocks, so n = 7 is fast.
func Partitions(n int) (*Lat, [][]int) {
	var ps [][]int
	var grow func(p []int, k, nb int)
	grow = func(p []int, k, nb int) {
		if k == n {
			ps = append(ps, append([]int(nil), p...))
			return
		}
		for b := 0; b <= nb; b++ {
			p[k] = b
			grow(p, k+1, max(nb, b+1))
		}
	}
	grow(make([]int, n), 0, 0)
	if n == 0 {
		ps = [][]int{{}}
	}
	key := func(p []int) string {
		b := make([]byte, len(p))
		for i, v := range p {
			b[i] = byte(v)
		}
		return string(b)
	}
	index := map[string]int{}
	for i, p := range ps {
		index[key(p)] = i
	}
	canon := func(lab []int) int {
		seen := map[int]int{}
		out := make([]int, n)
		for i, v := range lab {
			if _, ok := seen[v]; !ok {
				seen[v] = len(seen)
			}
			out[i] = seen[v]
		}
		return index[key(out)]
	}
	N := len(ps)
	L := &Lat{N: N, Leq: make([][]bool, N), Join: make([][]int, N), Meet: make([][]int, N)}
	for x := range N {
		L.Leq[x] = make([]bool, N)
		L.Join[x] = make([]int, N)
		L.Meet[x] = make([]int, N)
	}
	for x := range N {
		for y := range N {
			// x ≤ y when each block of x lies in a block of y
			le := true
			for i := range n {
				for k := range n {
					if ps[x][i] == ps[x][k] && ps[y][i] != ps[y][k] {
						le = false
					}
				}
			}
			L.Leq[x][y] = le
			// the meet has the blocks B ∩ C
			lab := make([]int, n)
			for i := range n {
				lab[i] = ps[x][i]*n + ps[y][i]
			}
			L.Meet[x][y] = canon(lab)
			// the join merges blocks that share a point
			par := make([]int, n)
			for i := range par {
				par[i] = i
			}
			var find func(int) int
			find = func(i int) int {
				for par[i] != i {
					i = par[i]
				}
				return i
			}
			for i := range n {
				for k := range n {
					if ps[x][i] == ps[x][k] || ps[y][i] == ps[y][k] {
						par[find(i)] = find(k)
					}
				}
			}
			for i := range n {
				lab[i] = find(i)
			}
			L.Join[x][y] = canon(lab)
		}
	}
	L.sortOrder()
	L.Bot, L.Top = L.order[0], L.order[N-1]
	return L, ps
}

// Poset is a finite poset on 0, ..., N-1 with Less[x][y] for x < y.
type Poset struct {
	N    int
	Less [][]bool
}

// Posets returns the posets on n elements in which x < y only if x < y as numbers. Each finite poset has such a
// numbering, so each type of poset with n elements appears, some of them more than once.
func Posets(n int) []Poset {
	var pairs [][2]int
	for x := range n {
		for y := x + 1; y < n; y++ {
			pairs = append(pairs, [2]int{x, y})
		}
	}
	var out []Poset
	for mask := 0; mask < 1<<len(pairs); mask++ {
		less := make([][]bool, n)
		for x := range n {
			less[x] = make([]bool, n)
		}
		for i, p := range pairs {
			if mask>>i&1 == 1 {
				less[p[0]][p[1]] = true
			}
		}
		ok := true
		for x := range n {
			for y := range n {
				for z := range n {
					if less[x][y] && less[y][z] && !less[x][z] {
						ok = false
					}
				}
			}
		}
		if ok {
			out = append(out, Poset{n, less})
		}
	}
	return out
}

// DownSets returns the lattice J(P) of the down-sets of P, ordered by inclusion, with each down-set as a bit mask.
func (P Poset) DownSets() (*Lat, []uint) {
	var ds []uint
	for mask := uint(0); mask < 1<<P.N; mask++ {
		ok := true
		for x := range P.N {
			for y := range P.N {
				if P.Less[x][y] && mask>>y&1 == 1 && mask>>x&1 == 0 {
					ok = false
				}
			}
		}
		if ok {
			ds = append(ds, mask)
		}
	}
	n := len(ds)
	leq := make([][]bool, n)
	for i := range n {
		leq[i] = make([]bool, n)
		for j := range n {
			leq[i][j] = ds[i]&^ds[j] == 0
		}
	}
	return fromOrder(leq), ds
}

// IsAntichain reports whether no two elements of the set S are comparable.
func (P Poset) IsAntichain(S uint) bool {
	for x := range P.N {
		for y := range P.N {
			if S>>x&1 == 1 && S>>y&1 == 1 && P.Less[x][y] {
				return false
			}
		}
	}
	return true
}

// CountMaps returns the number of maps f : P → [m] with f(x) ≤ f(y) for x < y (strict false), or with f(x) < f(y)
// for x < y (strict true). These are Ω(P, m) and Ω°(P, m).
func (P Poset) CountMaps(m int, strict bool) int64 {
	f := make([]int, P.N)
	var count int64
	var rec func(k int)
	rec = func(k int) {
		if k == P.N {
			count++
			return
		}
		for v := 1; v <= m; v++ {
			ok := true
			for x := range k {
				if P.Less[x][k] && (f[x] > v || strict && f[x] == v) {
					ok = false
				}
				if P.Less[k][x] && (v > f[x] || strict && v == f[x]) {
					ok = false
				}
			}
			if ok {
				f[k] = v
				rec(k + 1)
			}
		}
	}
	rec(0)
	return count
}

// OrderPolyAt returns Ω(P, t) for any integer t, from the values at m = 0, ..., N by the formula of Lagrange.
func (P Poset) OrderPolyAt(t int) *big.Rat {
	n := P.N
	vals := make([]int64, n+1)
	for m := range n + 1 {
		vals[m] = P.CountMaps(m, false)
	}
	return lagrange(vals, t)
}

// lagrange evaluates at t the polynomial of degree at most len(vals) - 1 with the value vals[m] at m.
func lagrange(vals []int64, t int) *big.Rat {
	sum := new(big.Rat)
	for i := range vals {
		term := new(big.Rat).SetInt64(vals[i])
		for j := range vals {
			if j != i {
				term.Mul(term, big.NewRat(int64(t-j), int64(i-j)))
			}
		}
		sum.Add(sum, term)
	}
	return sum
}

// MeetDet returns the determinant of the matrix [f(x ∧ y)] over the elements xs of a finite set closed under meet,
// computed by Gauss elimination in exact rational numbers.
func MeetDet(xs []int, meet func(x, y int) int, f func(x int) *big.Rat) *big.Rat {
	n := len(xs)
	a := make([][]*big.Rat, n)
	for i := range n {
		a[i] = make([]*big.Rat, n)
		for j := range n {
			a[i][j] = f(meet(xs[i], xs[j]))
		}
	}
	return Det(a)
}

// Det returns the determinant of a square matrix of rational numbers. It changes the matrix.
func Det(a [][]*big.Rat) *big.Rat {
	n := len(a)
	det := big.NewRat(1, 1)
	for c := range n {
		p := -1
		for r := c; r < n; r++ {
			if a[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return new(big.Rat)
		}
		if p != c {
			a[p], a[c] = a[c], a[p]
			det.Neg(det)
		}
		det.Mul(det, a[c][c])
		for r := c + 1; r < n; r++ {
			if a[r][c].Sign() == 0 {
				continue
			}
			q := new(big.Rat).Quo(a[r][c], a[c][c])
			for k := c; k < n; k++ {
				a[r][k] = new(big.Rat).Sub(a[r][k], new(big.Rat).Mul(q, a[c][k]))
			}
		}
	}
	return det
}

// Gcd returns the greatest common divisor of two positive integers.
func Gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Jordan returns J_k(n) = n^k times the product of 1 - p^(-k) over the primes p that divide n. J_1 is Euler's φ.
func Jordan(n, k int) *big.Int {
	num := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(k)), nil)
	r := new(big.Rat).SetInt(num)
	m := n
	for p := 2; p <= m; p++ {
		if m%p == 0 {
			for m%p == 0 {
				m /= p
			}
			pk := new(big.Int).Exp(big.NewInt(int64(p)), big.NewInt(int64(k)), nil)
			r.Mul(r, new(big.Rat).SetFrac(new(big.Int).Sub(pk, big.NewInt(1)), pk))
		}
	}
	return new(big.Int).Set(r.Num())
}
