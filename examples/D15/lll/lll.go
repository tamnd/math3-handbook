// Package lll has the programs of D15 Chapter 8. It runs the procedure Fix of Moser on formulas in conjunctive
// normal form, with the log of its calls, and rebuilds the random bits of a run from the log and the final values.
// It runs the resampling algorithm of Moser and Tardos and partial rejection sampling, it computes the exact law of
// the output of partial rejection sampling on small instances by a linear system over the rationals, it counts
// sink-free orientations, and it pops cycles of arrows on stacks as Wilson's algorithm and as partial rejection
// sampling do.
package lll

import (
	"math/big"
	"math/rand/v2"
	"sort"
)

// CNF is a formula in conjunctive normal form on the variables 0, ..., N-1. The literal v+1 stands for the
// variable v and the literal -(v+1) for its negation. The literals of a clause have distinct variables.
type CNF struct {
	N       int
	Clauses [][]int
}

// Var returns the variable of the literal l.
func Var(l int) int {
	if l > 0 {
		return l - 1
	}
	return -l - 1
}

// False reports whether the clause c is false under the values x.
func (f *CNF) False(c int, x []bool) bool {
	for _, l := range f.Clauses[c] {
		if x[Var(l)] == (l > 0) {
			return false
		}
	}
	return true
}

// Satisfied reports whether every clause is true under x.
func (f *CNF) Satisfied(x []bool) bool {
	for c := range f.Clauses {
		if f.False(c, x) {
			return false
		}
	}
	return true
}

// Nbr returns the list Γ[C] of each clause C: the clauses that share a variable with C, C included, in
// increasing order.
func (f *CNF) Nbr() [][]int {
	occ := make([][]int, f.N)
	for c, cl := range f.Clauses {
		for _, l := range cl {
			occ[Var(l)] = append(occ[Var(l)], c)
		}
	}
	nb := make([][]int, len(f.Clauses))
	mark := make([]int, len(f.Clauses))
	for c, cl := range f.Clauses {
		for _, l := range cl {
			for _, d := range occ[Var(l)] {
				if mark[d] != c+1 {
					mark[d] = c + 1
					nb[c] = append(nb[c], d)
				}
			}
		}
		sort.Ints(nb[c])
	}
	return nb
}

// Ring returns the formula of Section 8.1: the clause C_i, for i = 1, ..., 8, is (not x_{2i-1}) or x_{2i} or
// x_{2i+1}, with x_17 = x_1. In the program the clause i-1 has the variables 2i-2, 2i-1 and 2i mod 16.
func Ring() *CNF {
	f := &CNF{N: 16}
	for c := 0; c < 8; c++ {
		f.Clauses = append(f.Clauses, []int{-(2*c + 1), 2*c + 2, (2*c+2)%16 + 1})
	}
	return f
}

// RandomCNF returns a random formula with m clauses of k literals on n variables in which each clause shares a
// variable with at most d other clauses. Each clause has k distinct variables and random signs. A clause that
// would break the bound is drawn again; after 10000 failures in a row RandomCNF returns nil.
func RandomCNF(n, m, k, d int, r *rand.Rand) *CNF {
	f := &CNF{N: n}
	occ := make([][]int, n)
	deg := make([]int, 0, m)
	mark := make([]int, m) // mark[c] == stamp when the clause c meets the candidate
	vmark := make([]int, n)
	stamp := 0
	for len(f.Clauses) < m {
		ok := false
		for try := 0; try < 10000 && !ok; try++ {
			stamp++
			vars := make([]int, 0, k)
			for len(vars) < k {
				v := r.IntN(n)
				if vmark[v] != stamp {
					vmark[v] = stamp
					vars = append(vars, v)
				}
			}
			var meet []int
			ok = true
			for _, v := range vars {
				for _, c := range occ[v] {
					if mark[c] != stamp {
						mark[c] = stamp
						meet = append(meet, c)
						if len(meet) > d || deg[c]+1 > d {
							ok = false
						}
					}
				}
			}
			if !ok {
				continue
			}
			c := len(f.Clauses)
			cl := make([]int, k)
			for i, v := range vars {
				cl[i] = v + 1
				if r.IntN(2) == 1 {
					cl[i] = -(v + 1)
				}
				occ[v] = append(occ[v], c)
			}
			for _, e := range meet {
				deg[e]++
			}
			deg = append(deg, len(meet))
			f.Clauses = append(f.Clauses, cl)
		}
		if !ok {
			return nil
		}
	}
	return f
}

// Fixer runs the procedure Fix of Moser on a formula. It reads its random bits from Next, and it keeps the log of
// the calls and the clause of each call.
type Fixer struct {
	F     *CNF
	Nbr   [][]int
	B     int         // the number of bits of an index into a list Γ[C]
	Next  func() bool // the source of random bits
	Limit int         // if Limit > 0, the run stops right after the call number Limit has drawn its values
	X     []bool      // the current values
	Log   []bool      // the log, true for the bit 1
	Calls []int       // the clause of each call, in the order of the calls
}

// NewFixer returns a Fixer for f with the lists nb of f.Nbr(), or with f.Nbr() if nb is nil, and with
// B = ceil(log_2 of the longest list Γ[C]).
func NewFixer(f *CNF, nb [][]int, next func() bool) *Fixer {
	if nb == nil {
		nb = f.Nbr()
	}
	b := 0
	for _, l := range nb {
		for 1<<b < len(l) {
			b++
		}
	}
	return &Fixer{F: f, Nbr: nb, B: b, Next: next, X: make([]bool, f.N)}
}

func (s *Fixer) stop() bool { return s.Limit > 0 && len(s.Calls) >= s.Limit }

// firstFalse returns the place in Γ[c] of the first false clause, or -1 if all of them are true.
func (s *Fixer) firstFalse(c int) int {
	for j, d := range s.Nbr[c] {
		if s.F.False(d, s.X) {
			return j
		}
	}
	return -1
}

// region fix
// Solve draws all values. Then for i = 0, 1, ... it calls fix on the clause i if this clause is false when its
// turn comes. The log gets one bit for each i: 1 if fix is called on the clause i, and 0 if not.
func (s *Fixer) Solve() {
	for v := range s.X {
		s.X[v] = s.Next()
	}
	for c := range s.F.Clauses {
		if s.stop() {
			return
		}
		call := s.F.False(c, s.X)
		s.Log = append(s.Log, call)
		if call {
			s.fix(c)
		}
	}
}

// fix draws new values for the variables of the clause c. Then, while some clause of Γ[c] is false, it writes
// 1 and the place j of the first false clause in B bits, and calls fix on it. At the end it writes 0.
func (s *Fixer) fix(c int) {
	s.Calls = append(s.Calls, c)
	for _, l := range s.F.Clauses[c] {
		s.X[Var(l)] = s.Next()
	}
	for !s.stop() {
		j := s.firstFalse(c)
		if j < 0 {
			s.Log = append(s.Log, false)
			return
		}
		s.Log = append(s.Log, true)
		for i := s.B - 1; i >= 0; i-- {
			s.Log = append(s.Log, j>>i&1 == 1)
		}
		s.fix(s.Nbr[c][j])
	}
}

// endregion

// BitSource returns a source of random bits from r, and the slice of all bits that it has given so far.
func BitSource(r *rand.Rand) (func() bool, *[]bool) {
	read := &[]bool{}
	return func() bool {
		b := r.IntN(2) == 1
		*read = append(*read, b)
		return b
	}, read
}

// FromBits returns a source that gives the bits of r in order. It panics if they run out.
func FromBits(r []bool) func() bool {
	i := 0
	return func() bool {
		i++
		return r[i-1]
	}
}

// region decode
// Decode rebuilds the random bits of a run of Fix that stopped right after its call number t, from the log and
// the values x at the stop. It returns the clause of each call, and the bits: the n first values, then the
// k values that each call drew. It reports false if the log is not the log of such a run.
func Decode(f *CNF, nbr [][]int, b, t int, log, x []bool) ([]int, []bool, bool) {
	var calls []int
	pos := 0
	read := func() (bit, ok bool) {
		if pos >= len(log) {
			return false, false
		}
		pos++
		return log[pos-1], true
	}
	var call func(c int) bool
	call = func(c int) bool {
		calls = append(calls, c)
		for len(calls) < t {
			bit, ok := read()
			if !ok {
				return false
			}
			if !bit {
				return true
			}
			j := 0
			for i := 0; i < b; i++ {
				bit, ok := read()
				if !ok {
					return false
				}
				j = 2 * j
				if bit {
					j++
				}
			}
			if j >= len(nbr[c]) || !call(nbr[c][j]) {
				return false
			}
		}
		return true
	}
	for c := 0; c < len(f.Clauses) && len(calls) < t; c++ {
		bit, ok := read()
		if !ok || bit && !call(c) {
			return nil, nil, false
		}
	}
	if len(calls) != t || pos != len(log) {
		return nil, nil, false
	}
	// From the last call to the first: a call drew the values that its variables have now, and before the call
	// its clause was false, which fixes the old values.
	y := append([]bool(nil), x...)
	drawn := make([][]bool, t)
	for i := t - 1; i >= 0; i-- {
		for _, l := range f.Clauses[calls[i]] {
			drawn[i] = append(drawn[i], y[Var(l)])
			y[Var(l)] = l < 0
		}
	}
	for _, d := range drawn {
		y = append(y, d...)
	}
	return calls, y, true
}

// endregion

// MoserTardos draws all values from r, and while some clause is false, it draws new values for the variables of
// the first false clause. It returns the values and the number of resamplings.
func MoserTardos(f *CNF, r *rand.Rand) ([]bool, int) {
	x := make([]bool, f.N)
	for v := range x {
		x[v] = r.IntN(2) == 1
	}
	steps := 0
	for {
		c := -1
		for d := range f.Clauses {
			if f.False(d, x) {
				c = d
				break
			}
		}
		if c < 0 {
			return x, steps
		}
		for _, l := range f.Clauses[c] {
			x[Var(l)] = r.IntN(2) == 1
		}
		steps++
	}
}

// Instance is a family of events fixed by independent variables. The variable i is uniform on 0, ..., Dom[i]-1.
// The event j depends on the variables Vars[j], and it happens under x when Occurs(j, x) holds.
type Instance struct {
	Dom    []int
	Vars   [][]int
	Occurs func(j int, x []int) bool
}

// Resample returns, for the values x, the variables of all events that happen and the number of these events.
func (in *Instance) Resample(x []int) ([]int, int) {
	redo := make([]bool, len(in.Dom))
	bad := 0
	for j := range in.Vars {
		if in.Occurs(j, x) {
			bad++
			for _, i := range in.Vars[j] {
				redo[i] = true
			}
		}
	}
	var vars []int
	for i, b := range redo {
		if b {
			vars = append(vars, i)
		}
	}
	return vars, bad
}

// region prs
// PRS draws all variables. While some event happens, it draws again all variables of all events that happen.
// It returns the final values, the number of rounds and the number of resampled events.
func PRS(in *Instance, r *rand.Rand) (x []int, rounds, events int) {
	x = make([]int, len(in.Dom))
	for i := range x {
		x[i] = r.IntN(in.Dom[i])
	}
	for {
		vars, bad := in.Resample(x)
		if bad == 0 {
			return x, rounds, events
		}
		rounds++
		events += bad
		for _, i := range vars {
			x[i] = r.IntN(in.Dom[i])
		}
	}
}

// endregion

// Index returns the place of x in the order of the mixed radix with the digits Dom, the first digit lowest.
func Index(dom, x []int) int {
	idx, w := 0, 1
	for i, d := range dom {
		idx += x[i] * w
		w *= d
	}
	return idx
}

// Values returns the values with the place idx, the inverse of Index.
func Values(dom []int, idx int) []int {
	x := make([]int, len(dom))
	for i, d := range dom {
		x[i] = idx % d
		idx /= d
	}
	return x
}

// Exact returns the exact law of the output of a resampling chain on uniform variables with the domains dom: all
// variables are drawn, and while res(x) gives a nonempty set of variables, these variables are drawn again. The
// second result of res is a count that the chain adds up, as the number of resampled events. Exact also returns
// the mean number of rounds and the mean of the added count. It solves the linear system of the transient
// states over the rationals, so it suits small instances only.
func Exact(dom []int, res func(x []int) ([]int, int)) (law []*big.Rat, rounds, count *big.Rat) {
	total := 1
	for _, d := range dom {
		total *= d
	}
	place := make([]int, total) // the row of a transient state, or -1
	var trans []int
	vars := make([][]int, total)
	cnt := make([]int, total)
	for s := 0; s < total; s++ {
		vars[s], cnt[s] = res(Values(dom, s))
		place[s] = -1
		if len(vars[s]) > 0 {
			place[s] = len(trans)
			trans = append(trans, s)
		}
	}
	t := len(trans)
	// The rows: (I - Q) h = b, with the columns: one for each state as a final state, then rounds, then count.
	cols := total + 2
	a := make([][]*big.Rat, t)
	for i, s := range trans {
		a[i] = make([]*big.Rat, t+cols)
		for j := range a[i] {
			a[i][j] = new(big.Rat)
		}
		a[i][i].SetInt64(1)
		a[i][t+total].SetInt64(1)
		a[i][t+total+1].SetInt64(int64(cnt[s]))
		x := Values(dom, s)
		ways := 1
		for _, v := range vars[s] {
			ways *= dom[v]
		}
		p := big.NewRat(1, int64(ways))
		y := append([]int(nil), x...)
		for w := 0; w < ways; w++ {
			r := w
			for _, v := range vars[s] {
				y[v] = r % dom[v]
				r /= dom[v]
			}
			u := Index(dom, y)
			if place[u] >= 0 {
				a[i][place[u]].Sub(a[i][place[u]], p)
			} else {
				a[i][t+u].Add(a[i][t+u], p)
			}
		}
	}
	gaussJordan(a, t)
	law = make([]*big.Rat, total)
	rounds, count = new(big.Rat), new(big.Rat)
	mu := big.NewRat(1, int64(total))
	for s := 0; s < total; s++ {
		law[s] = new(big.Rat)
	}
	for s := 0; s < total; s++ {
		if place[s] < 0 {
			law[s].Add(law[s], mu)
			continue
		}
		row := a[place[s]]
		for u := 0; u < total; u++ {
			law[u].Add(law[u], new(big.Rat).Mul(mu, row[t+u]))
		}
		rounds.Add(rounds, new(big.Rat).Mul(mu, row[t+total]))
		count.Add(count, new(big.Rat).Mul(mu, row[t+total+1]))
	}
	return law, rounds, count
}

// gaussJordan brings the first t columns of a to the identity by row operations. The matrix I - Q of a chain
// that leaves the transient states with probability 1 is invertible.
func gaussJordan(a [][]*big.Rat, t int) {
	for c := 0; c < t; c++ {
		p := c
		for a[p][c].Sign() == 0 {
			p++
		}
		a[c], a[p] = a[p], a[c]
		inv := new(big.Rat).Inv(a[c][c])
		for j := range a[c] {
			a[c][j].Mul(a[c][j], inv)
		}
		for i := range a {
			if i == c || a[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(a[i][c])
			for j := c; j < len(a[i]); j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(f, a[c][j]))
			}
		}
	}
}

// SinkFree returns the instance of the sink-free orientations of the graph with n vertices and the given edges.
// The variable e is 0 if the edge e = uv points from u to v, and 1 if it points from v to u. The event v is
// "v is a sink": every edge at v points to v.
func SinkFree(n int, edges [][2]int) *Instance {
	in := &Instance{Dom: make([]int, len(edges)), Vars: make([][]int, n)}
	for e, uv := range edges {
		in.Dom[e] = 2
		in.Vars[uv[0]] = append(in.Vars[uv[0]], e)
		in.Vars[uv[1]] = append(in.Vars[uv[1]], e)
	}
	in.Occurs = func(v int, x []int) bool {
		if len(in.Vars[v]) == 0 {
			return false
		}
		for _, e := range in.Vars[v] {
			if Head(edges[e], x[e]) != v {
				return false
			}
		}
		return true
	}
	return in
}

// Head returns the vertex that the edge uv points to under the value b.
func Head(uv [2]int, b int) int {
	if b == 0 {
		return uv[1]
	}
	return uv[0]
}

// Sinks returns the sinks of the orientation x of the graph with n vertices and the given edges, among the
// vertices with at least one edge.
func Sinks(n int, edges [][2]int, x []int) []int {
	out := make([]int, n)
	deg := make([]int, n)
	for e, uv := range edges {
		h := Head(uv, x[e])
		out[uv[0]+uv[1]-h]++
		deg[uv[0]]++
		deg[uv[1]]++
	}
	var s []int
	for v := 0; v < n; v++ {
		if deg[v] > 0 && out[v] == 0 {
			s = append(s, v)
		}
	}
	return s
}

// SinkCounts returns, over the 2^m orientations, the number with no sink and, for each vertex v, the number in
// which v is the only sink.
func SinkCounts(n int, edges [][2]int) (none int, only []int) {
	only = make([]int, n)
	x := make([]int, len(edges))
	for s := 0; s < 1<<len(edges); s++ {
		for e := range x {
			x[e] = s >> e & 1
		}
		switch sk := Sinks(n, edges, x); len(sk) {
		case 0:
			none++
		case 1:
			only[sk[0]]++
		}
	}
	return none, only
}

// Arrows is a graph with a root for cycle popping: Adj[x] lists the neighbours of x, and the variable of x != Root
// is a place in Adj[x], the arrow from x to that neighbour.
type Arrows struct {
	Adj  [][]int
	Root int
}

// Cycles returns the vertices on the cycles of the arrows y: y[x] is the place in Adj[x] of the arrow out of x,
// for x != Root. Each vertex has one arrow out, so the cycles share no vertex.
func (g *Arrows) Cycles(y []int) []int {
	n := len(g.Adj)
	state := make([]int, n) // 0 not seen, 1 on the current path, 2 done
	var on []int
	for s := 0; s < n; s++ {
		var path []int
		u := s
		for u != g.Root && state[u] == 0 {
			state[u] = 1
			path = append(path, u)
			u = g.Adj[u][y[u]]
		}
		if u != g.Root && state[u] == 1 {
			for i := len(path) - 1; i >= 0; i-- {
				on = append(on, path[i])
				if path[i] == u {
					break
				}
			}
		}
		for _, w := range path {
			state[w] = 2
		}
	}
	sort.Ints(on)
	return on
}

// Popping returns the domains and the resampling rule of cycle popping as a chain for Exact: the variable of the
// root has one value and is never drawn again.
func (g *Arrows) Popping() ([]int, func(y []int) ([]int, int)) {
	dom := make([]int, len(g.Adj))
	for x := range dom {
		dom[x] = len(g.Adj[x])
		if x == g.Root {
			dom[x] = 1
		}
	}
	return dom, func(y []int) ([]int, int) {
		on := g.Cycles(y)
		return on, len(on)
	}
}

// Acyclic returns the number of choices of one arrow out of each vertex x != Root with no cycle.
func (g *Arrows) Acyclic() int {
	dom, _ := g.Popping()
	for _, d := range dom {
		if d == 0 {
			return 0
		}
	}
	total := 1
	for _, d := range dom {
		total *= d
	}
	n := 0
	for s := 0; s < total; s++ {
		if len(g.Cycles(Values(dom, s))) == 0 {
			n++
		}
	}
	return n
}

// Stacks gives, for each vertex x != Root, the stack of arrows: S[x][i] is the place in Adj[x] of the arrow at
// the level i, the colour i+1 of the text.
type Stacks [][]int

// RandomStacks draws stacks of the given depth from r.
func RandomStacks(g *Arrows, depth int, r *rand.Rand) Stacks {
	s := make(Stacks, len(g.Adj))
	for x := range s {
		if x == g.Root {
			continue
		}
		for i := 0; i < depth; i++ {
			s[x] = append(s[x], r.IntN(len(g.Adj[x])))
		}
	}
	return s
}

// region pop
// PopRounds runs partial rejection sampling on the stacks: in each round it pops all visible cycles at once.
// It returns the arrows of the tree, the number of arrows popped at each vertex and the number of rounds. It
// reports false if a stack runs out.
func PopRounds(g *Arrows, s Stacks) (tree, popped []int, rounds int, ok bool) {
	level := make([]int, len(g.Adj))
	y := make([]int, len(g.Adj))
	for {
		for x := range y {
			if x != g.Root {
				if level[x] >= len(s[x]) {
					return nil, nil, rounds, false
				}
				y[x] = s[x][level[x]]
			}
		}
		on := g.Cycles(y)
		if len(on) == 0 {
			return y, level, rounds, true
		}
		rounds++
		for _, x := range on {
			level[x]++
		}
	}
}

// endregion

// WilsonStacks runs Wilson's algorithm on the stacks, with the vertices in the order 0, 1, ...: a step from x
// reads the next arrow of the stack at x. It returns the arrows of the tree and the number of arrows popped at
// each vertex, which is the number read minus one. It reports false if a stack runs out.
func WilsonStacks(g *Arrows, s Stacks) (tree, popped []int, ok bool) {
	n := len(g.Adj)
	inTree := make([]bool, n)
	read := make([]int, n)
	tree = make([]int, n)
	inTree[g.Root] = true
	for i := 0; i < n; i++ {
		for u := i; !inTree[u]; u = g.Adj[u][tree[u]] {
			if read[u] >= len(s[u]) {
				return nil, nil, false
			}
			tree[u] = s[u][read[u]]
			read[u]++
		}
		for u := i; !inTree[u]; u = g.Adj[u][tree[u]] {
			inTree[u] = true
		}
	}
	popped = make([]int, n)
	for x := range popped {
		if x != g.Root {
			popped[x] = read[x] - 1
		}
	}
	return tree, popped, true
}
