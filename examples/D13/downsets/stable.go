package downsets

import "math/rand/v2"

// Problem is a stable matching problem with N proposers and N receivers, as in D1 Chapter 12. Prop[p] lists all
// receivers in the order of preference of proposer p, best first, and Recv[r] lists all proposers in the order of
// receiver r. RankP[p][r] is the place of r in the list of p, and RankR[r][p] the place of p in the list of r.
type Problem struct {
	N            int
	Prop, Recv   [][]int
	RankP, RankR [][]int
}

// NewProblem builds a problem from the two families of lists.
func NewProblem(prop, recv [][]int) *Problem {
	n := len(prop)
	pr := &Problem{N: n, Prop: prop, Recv: recv, RankP: make([][]int, n), RankR: make([][]int, n)}
	for i := range n {
		pr.RankP[i], pr.RankR[i] = make([]int, n), make([]int, n)
		for k, r := range prop[i] {
			pr.RankP[i][r] = k
		}
		for k, p := range recv[i] {
			pr.RankR[i][p] = k
		}
	}
	return pr
}

// Random returns a problem with n proposers and n receivers and lists in random order.
func Random(n int, rng *rand.Rand) *Problem {
	prop, recv := make([][]int, n), make([][]int, n)
	for i := range n {
		prop[i], recv[i] = rng.Perm(n), rng.Perm(n)
	}
	return NewProblem(prop, recv)
}

// IsStable reports whether the perfect matching m, with m[p] the receiver of proposer p, has no blocking pair.
func (pr *Problem) IsStable(m []int) bool {
	inv := make([]int, pr.N)
	for p, r := range m {
		inv[r] = p
	}
	for p := range pr.N {
		for r := range pr.N {
			if pr.RankP[p][r] < pr.RankP[p][m[p]] && pr.RankR[r][p] < pr.RankR[r][inv[r]] {
				return false
			}
		}
	}
	return true
}

// Stable returns all stable matchings. It gives receivers to the proposers 0, 1, ... in turn and drops a partial
// matching as soon as two of its pairs give a blocking pair.
func (pr *Problem) Stable() [][]int {
	var out [][]int
	m := make([]int, pr.N)
	used := make([]bool, pr.N)
	var walk func(p int)
	walk = func(p int) {
		if p == pr.N {
			out = append(out, append([]int(nil), m...))
			return
		}
		for r := range pr.N {
			if used[r] {
				continue
			}
			ok := true
			for q := range p {
				s := m[q]
				// (p, s) blocks if p prefers s to r and s prefers p to q; (q, r) in the same way.
				if pr.RankP[p][s] < pr.RankP[p][r] && pr.RankR[s][p] < pr.RankR[s][q] {
					ok = false
					break
				}
				if pr.RankP[q][r] < pr.RankP[q][s] && pr.RankR[r][q] < pr.RankR[r][p] {
					ok = false
					break
				}
			}
			if ok {
				m[p], used[r] = r, true
				walk(p + 1)
				used[r] = false
			}
		}
	}
	walk(0)
	return out
}

// Join gives each proposer the better of its two receivers in a and b.
func (pr *Problem) Join(a, b []int) []int {
	// region join
	c := make([]int, pr.N)
	for p := range pr.N {
		c[p] = a[p]
		if pr.RankP[p][b[p]] < pr.RankP[p][a[p]] {
			c[p] = b[p]
		}
	}
	// endregion
	return c
}

// Meet gives each proposer the worse of its two receivers in a and b.
func (pr *Problem) Meet(a, b []int) []int {
	c := make([]int, pr.N)
	for p := range pr.N {
		c[p] = a[p]
		if pr.RankP[p][b[p]] > pr.RankP[p][a[p]] {
			c[p] = b[p]
		}
	}
	return c
}

// Below reports whether each proposer likes its receiver in b at least as much as its receiver in a.
func (pr *Problem) Below(a, b []int) bool {
	for p := range pr.N {
		if pr.RankP[p][b[p]] > pr.RankP[p][a[p]] {
			return false
		}
	}
	return true
}

// GaleShapley returns the matching of the algorithm of deferred acceptance with the proposers proposing.
func (pr *Problem) GaleShapley() []int {
	next := make([]int, pr.N)
	holder := make([]int, pr.N)
	for r := range holder {
		holder[r] = -1
	}
	free := make([]int, 0, pr.N)
	for p := pr.N - 1; p >= 0; p-- {
		free = append(free, p)
	}
	for len(free) > 0 {
		p := free[len(free)-1]
		free = free[:len(free)-1]
		r := pr.Prop[p][next[p]]
		next[p]++
		switch q := holder[r]; {
		case q < 0:
			holder[r] = p
		case pr.RankR[r][p] < pr.RankR[r][q]:
			holder[r] = p
			free = append(free, q)
		default:
			free = append(free, p)
		}
	}
	m := make([]int, pr.N)
	for r, p := range holder {
		m[p] = r
	}
	return m
}

// Gadget returns the problem of Exercise brk-blair for a poset p with n >= 1 elements. For each x the proposers
// are a_x = 2x and b_x = 2x + 1, and the receivers are c_x = 2x and d_x = 2x + 1. The lists, best first, are
//
//	a_x: c_x, then c_y for y < x, then d_x, then the rest;
//	b_x: d_x, c_x, then the rest;
//	c_y: b_y, then a_x for x > y, then a_y, then the rest;
//	d_x: a_x, b_x, then the rest.
func Gadget(p *Poset) *Problem {
	n := 2 * p.N
	prop, recv := make([][]int, n), make([][]int, n)
	rest := func(head []int) []int {
		in := make([]bool, n)
		for _, v := range head {
			in[v] = true
		}
		for v := range n {
			if !in[v] {
				head = append(head, v)
			}
		}
		return head
	}
	for x := range p.N {
		a := []int{2 * x}
		for y := range p.N {
			if p.Less(y, x) {
				a = append(a, 2*y)
			}
		}
		prop[2*x] = rest(append(a, 2*x+1))
		prop[2*x+1] = rest([]int{2*x + 1, 2 * x})
		c := []int{2*x + 1}
		for z := range p.N {
			if p.Less(x, z) {
				c = append(c, 2*z)
			}
		}
		recv[2*x] = rest(append(c, 2*x))
		recv[2*x+1] = rest([]int{2 * x, 2*x + 1})
	}
	return NewProblem(prop, recv)
}

// GadgetState returns the set of the x whose two proposers have the receivers d_x and c_x, the state 1 of the
// exercise. It returns ok = false if the matching has another pair.
func GadgetState(m []int) (s uint64, ok bool) {
	for x := range len(m) / 2 {
		switch {
		case m[2*x] == 2*x && m[2*x+1] == 2*x+1:
		case m[2*x] == 2*x+1 && m[2*x+1] == 2*x:
			s |= 1 << uint(x)
		default:
			return 0, false
		}
	}
	return s, true
}
