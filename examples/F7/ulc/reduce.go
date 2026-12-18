package ulc

import (
	"fmt"
	"strings"
)

// Path is the place of a subterm: a string of the letters f (the function of
// an application), a (its argument) and b (the body of a λ), read from the
// root. The empty path is the root.
type Path string

// At gives the subterm of m at the path p.
func At(m *Term, p Path) *Term {
	for _, c := range p {
		switch c {
		case 'f':
			m = m.Fun
		case 'a':
			m = m.Arg
		case 'b':
			m = m.Body
		}
	}
	return m
}

// IsBetaRedex says whether m is a β-redex (λ.M) N.
func IsBetaRedex(m *Term) bool { return m.Kind == App && m.Fun.Kind == Lam }

// IsEtaRedex says whether m is an η-redex λ.M 0 where 0 is not free in M.
func IsEtaRedex(m *Term) bool {
	return m.Kind == Lam && m.Body.Kind == App && m.Body.Arg.Kind == Var && m.Body.Arg.Index == 0 &&
		!Loose(0, m.Body.Fun)
}

// Redexes lists the places of the β-redexes of m, and of the η-redexes too
// when eta is true, in the order of their first symbol from the left.
func Redexes(m *Term, eta bool) []Path {
	var out []Path
	var walk func(m *Term, p Path)
	walk = func(m *Term, p Path) {
		if IsBetaRedex(m) || (eta && IsEtaRedex(m)) {
			out = append(out, p)
		}
		switch m.Kind {
		case Lam:
			walk(m.Body, p+"b")
		case App:
			walk(m.Fun, p+"f")
			walk(m.Arg, p+"a")
		}
	}
	walk(m, "")
	return out
}

// region contract
// Contract contracts the redex at the path p of m, and gives the new term.
func Contract(m *Term, p Path) *Term {
	if p == "" {
		if IsBetaRedex(m) {
			return Beta(m.Fun.Body, m.Arg)
		}
		if IsEtaRedex(m) {
			return Shift(-1, 0, m.Body.Fun)
		}
		panic("no redex at the path")
	}
	switch p[0] {
	case 'f':
		return A(Contract(m.Fun, p[1:]), m.Arg)
	case 'a':
		return A(m.Fun, Contract(m.Arg, p[1:]))
	}
	return &Term{Kind: Lam, Name: m.Name, Body: Contract(m.Body, p[1:])}
}

// endregion

// Strategy chooses the redex of the next step from the redexes of a term.
type Strategy int

// NormalOrder contracts the leftmost outermost redex. ApplicativeOrder
// contracts the leftmost innermost redex, a redex with no redex inside it.
const (
	NormalOrder Strategy = iota
	ApplicativeOrder
)

func (s Strategy) String() string {
	if s == NormalOrder {
		return "normal order"
	}
	return "applicative order"
}

// Choose gives the place of the redex that the strategy contracts in m, or
// false when m is in normal form.
func Choose(s Strategy, m *Term) (Path, bool) {
	rs := Redexes(m, false)
	if len(rs) == 0 {
		return "", false
	}
	if s == NormalOrder {
		return rs[0], true
	}
	for i, r := range rs {
		inner := false
		for _, q := range rs[i+1:] {
			if strings.HasPrefix(string(q), string(r)) {
				inner = true
				break
			}
		}
		if !inner {
			return r, true
		}
	}
	panic("unreachable")
}

// Normal says whether m has no β-redex.
func Normal(m *Term) bool { return len(Redexes(m, false)) == 0 }

// region reduce
// Reduce runs the strategy on m for at most limit steps. It gives the terms
// of the reduction, m first, and says whether the last one is in normal form.
func Reduce(s Strategy, m *Term, limit int) ([]*Term, bool) {
	trace := []*Term{m}
	for len(trace) <= limit {
		p, ok := Choose(s, m)
		if !ok {
			return trace, true
		}
		m = Contract(m, p)
		trace = append(trace, m)
	}
	return trace, Normal(m)
}

// endregion

// Trace prints a reduction, one term in named form on each line with its
// number.
func Trace(ts []*Term) string {
	var b strings.Builder
	for i, t := range ts {
		fmt.Fprintf(&b, "%d  %s\n", i, Show(t))
	}
	return b.String()
}

// Reducts lists the terms that m reaches in one step, without repeats.
func Reducts(m *Term, eta bool) []*Term {
	var out []*Term
	seen := map[string]bool{}
	for _, p := range Redexes(m, eta) {
		n := Contract(m, p)
		if k := Key(n); !seen[k] {
			seen[k] = true
			out = append(out, n)
		}
	}
	return out
}

// Graph is the reduction graph of a term: the terms that it reaches, the
// term itself first, and an edge i -> j for each step from Nodes[i] to Nodes[j].
type Graph struct {
	Nodes    []*Term
	Edges    [][2]int
	Complete bool // false when the search stopped at the limit
}

// ReductionGraph finds the terms that m reaches, by a search in breadth that
// stops after limit terms.
func ReductionGraph(m *Term, eta bool, limit int) Graph {
	g := Graph{Nodes: []*Term{m}, Complete: true}
	index := map[string]int{Key(m): 0}
	for i := 0; i < len(g.Nodes); i++ {
		for _, n := range Reducts(g.Nodes[i], eta) {
			j, ok := index[Key(n)]
			if !ok {
				if len(g.Nodes) == limit {
					g.Complete = false
					return g
				}
				j = len(g.Nodes)
				index[Key(n)] = j
				g.Nodes = append(g.Nodes, n)
			}
			g.Edges = append(g.Edges, [2]int{i, j})
		}
	}
	return g
}

// Longest gives ν(m), the length of the longest reduction of m, when the
// reduction graph is finite and has no cycle within the limit. It returns
// false when the graph is too big or has a cycle: then m is not strongly
// normalizing, or the limit is too small to tell.
func Longest(m *Term, limit int) (int, bool) {
	g := ReductionGraph(m, false, limit)
	if !g.Complete {
		return 0, false
	}
	out := make([][]int, len(g.Nodes))
	for _, e := range g.Edges {
		out[e[0]] = append(out[e[0]], e[1])
	}
	const (
		unseen = iota
		active
		done
	)
	state := make([]int, len(g.Nodes))
	length := make([]int, len(g.Nodes))
	cycle := false
	var visit func(i int)
	visit = func(i int) {
		state[i] = active
		for _, j := range out[i] {
			switch state[j] {
			case active:
				cycle = true
			case unseen:
				visit(j)
			}
			if length[j]+1 > length[i] {
				length[i] = length[j] + 1
			}
		}
		state[i] = done
	}
	visit(0)
	if cycle {
		return 0, false
	}
	return length[0], true
}
