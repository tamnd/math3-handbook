package zkproofs

import (
	"fmt"
	"math/rand/v2"
	"sort"
	"strings"
)

// Graph is a simple graph on the vertices 0, ..., N-1 with N at most 8. Bit
// 8i + j of E, for i < j, says that ij is an edge.
type Graph struct {
	N int
	E uint64
}

// NewGraph builds a graph from a list of edges.
func NewGraph(n int, edges [][2]int) Graph {
	g := Graph{N: n}
	for _, e := range edges {
		g = g.add(e[0], e[1])
	}
	return g
}

func (g Graph) add(i, j int) Graph {
	if i > j {
		i, j = j, i
	}
	g.E |= 1 << (8*i + j)
	return g
}

// Has says whether ij is an edge.
func (g Graph) Has(i, j int) bool {
	if i > j {
		i, j = j, i
	}
	return g.E>>(8*i+j)&1 == 1
}

// Edges lists the edges ij with i < j in order.
func (g Graph) Edges() [][2]int {
	var out [][2]int
	for i := 0; i < g.N; i++ {
		for j := i + 1; j < g.N; j++ {
			if g.Has(i, j) {
				out = append(out, [2]int{i, j})
			}
		}
	}
	return out
}

// String writes the edges as 01 12 ... .
func (g Graph) String() string {
	var s []string
	for _, e := range g.Edges() {
		s = append(s, fmt.Sprintf("%d%d", e[0], e[1]))
	}
	return strings.Join(s, " ")
}

// Perm is a permutation of 0, ..., n-1: vertex i goes to Perm[i].
type Perm []int

// Apply returns the graph pi(g), with the edge pi(i)pi(j) for each edge ij.
func (pi Perm) Apply(g Graph) Graph {
	h := Graph{N: g.N}
	for _, e := range g.Edges() {
		h = h.add(pi[e[0]], pi[e[1]])
	}
	return h
}

// Then returns the permutation "first pi, then rho".
func (pi Perm) Then(rho Perm) Perm {
	out := make(Perm, len(pi))
	for i := range pi {
		out[i] = rho[pi[i]]
	}
	return out
}

// Inverse returns the inverse permutation.
func (pi Perm) Inverse() Perm {
	out := make(Perm, len(pi))
	for i, j := range pi {
		out[j] = i
	}
	return out
}

// RandomPerm draws a uniform permutation of n points.
func RandomPerm(n int, r *rand.Rand) Perm {
	return Perm(r.Perm(n))
}

// AllPerms lists the n! permutations of n points.
func AllPerms(n int) []Perm {
	if n == 0 {
		return []Perm{{}}
	}
	var out []Perm
	for _, p := range AllPerms(n - 1) {
		for k := 0; k < n; k++ {
			q := make(Perm, 0, n)
			q = append(q, p[:k]...)
			q = append(q, n-1)
			q = append(q, p[k:]...)
			out = append(out, q)
		}
	}
	return out
}

// View is what the verifier sees in one round: the copy H, the challenge C
// and the answer Psi, a permutation with Psi(G_C) = H.
type View struct {
	H   Graph
	C   int
	Psi string
}

func view(h Graph, c int, psi Perm) View {
	return View{h, c, fmt.Sprint([]int(psi))}
}

// Verifier is the rule by which a verifier, honest or not, picks its
// challenge after it has seen the copy H.
type Verifier func(h Graph) int

// region isomorphism
// Round runs one round of the proof that G1 = sigma(G0). The prover draws
// pi and sends H = pi(G0). The verifier v picks c. The prover answers psi
// with psi(G_c) = H: psi = pi for c = 0, and pi after sigma^-1 for c = 1.
func Round(g0, g1 Graph, sigma Perm, v Verifier, r *rand.Rand) (View, bool) {
	pi := RandomPerm(g0.N, r)
	h := pi.Apply(g0)
	c := v(h)
	psi := pi
	if c == 1 {
		psi = sigma.Inverse().Then(pi)
	}
	gc := []Graph{g0, g1}[c]
	return view(h, c, psi), psi.Apply(gc) == h
}

// Simulate makes a view without sigma. It guesses the challenge c', draws
// psi and sends H = psi(G_c'), and keeps the try if the verifier asks c'.
// It returns the view and the number of tries.
func Simulate(g0, g1 Graph, v Verifier, r *rand.Rand) (View, int) {
	for tries := 1; ; tries++ {
		c := r.IntN(2)
		psi := RandomPerm(g0.N, r)
		h := psi.Apply([]Graph{g0, g1}[c])
		if v(h) == c {
			return view(h, c, psi), tries
		}
	}
}

// endregion

// RealLaw and SimLaw count the views exactly: RealLaw over all pi, and
// SimLaw over all guesses c' and all psi whose try is kept. Each view of a
// map has the same weight, so two maps with the same keys and counts give
// the same law.
func RealLaw(g0, g1 Graph, sigma Perm, v Verifier) map[View]int {
	out := map[View]int{}
	for _, pi := range AllPerms(g0.N) {
		h := pi.Apply(g0)
		c := v(h)
		psi := pi
		if c == 1 {
			psi = sigma.Inverse().Then(pi)
		}
		out[view(h, c, psi)]++
	}
	return out
}

// SimLaw: see RealLaw.
func SimLaw(g0, g1 Graph, v Verifier) map[View]int {
	out := map[View]int{}
	for c := 0; c < 2; c++ {
		for _, psi := range AllPerms(g0.N) {
			h := psi.Apply([]Graph{g0, g1}[c])
			if v(h) == c {
				out[view(h, c, psi)]++
			}
		}
	}
	return out
}

// Copies lists the distinct graphs pi(g) in a fixed order.
func Copies(g Graph) []Graph {
	seen := map[Graph]bool{}
	var out []Graph
	for _, pi := range AllPerms(g.N) {
		h := pi.Apply(g)
		if !seen[h] {
			seen[h] = true
			out = append(out, h)
		}
	}
	sort.Slice(out, func(i, j int) bool { return out[i].E < out[j].E })
	return out
}

// NonIsoRound runs one round of the proof that G0 and G1 are not
// isomorphic. The verifier draws b and pi and sends pi(G_b). The prover,
// with unlimited time, answers the b' with H isomorphic to G_b'.
func NonIsoRound(g0, g1 Graph, r *rand.Rand) bool {
	b := r.IntN(2)
	h := RandomPerm(g0.N, r).Apply([]Graph{g0, g1}[b])
	b2 := 1
	for _, pi := range AllPerms(g0.N) {
		if pi.Apply(g0) == h {
			b2 = 0
			break
		}
	}
	return b2 == b
}
