// Package sheaf computes presheaves and sheaves of finite sets on a finite
// topological space (F6, Chapter 12).
//
// A finite space is a finitetop.Space, stored by the smallest open set U[x]
// of each point x. A presheaf F gives each open set u a set
// F(u) = {0, ..., n-1} and each pair of open sets v ⊆ u a restriction map
// F(u) → F(v), stored as the slice of its values. The package checks the
// sheaf condition over all covers, computes stalks and germs, and builds the
// sheafification from the compatible families of germs.
package sheaf

import (
	"fmt"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/G1/finitetop"
)

// Presheaf is a presheaf of finite sets on a finite space. F(Opens[i]) is
// the set {0, ..., Size[i]-1}, and for Opens[j] ⊆ Opens[i] the restriction
// map is Res[i][j], a slice of Size[i] values in F(Opens[j]).
type Presheaf struct {
	S     finitetop.Space
	Opens []uint32
	Size  []int
	Res   [][][]int
	index map[uint32]int
}

// Opens lists the open sets of s in increasing order of their masks.
func Opens(s finitetop.Space) []uint32 {
	var out []uint32
	for a := uint32(0); a <= s.Full(); a++ {
		if s.IsOpen(a) {
			out = append(out, a)
		}
	}
	return out
}

// New builds the presheaf with |F(u)| = size(u) and the restriction maps
// x ↦ res(u, v, x) for open sets v ⊆ u (alg:shv-presheaf).
func New(s finitetop.Space, size func(u uint32) int, res func(u, v uint32, x int) int) *Presheaf {
	p := &Presheaf{S: s, Opens: Opens(s), index: map[uint32]int{}}
	n := len(p.Opens)
	p.Size = make([]int, n)
	p.Res = make([][][]int, n)
	for i, u := range p.Opens {
		p.index[u] = i
		p.Size[i] = size(u)
	}
	// region presheaf
	for i, u := range p.Opens {
		p.Res[i] = make([][]int, n)
		for j, v := range p.Opens {
			if v&^u != 0 {
				continue // v is not a subset of u
			}
			p.Res[i][j] = make([]int, p.Size[i])
			for x := range p.Res[i][j] {
				p.Res[i][j][x] = res(u, v, x)
			}
		}
	}
	// endregion
	return p
}

// Index returns the position of the open set u in Opens.
func (p *Presheaf) Index(u uint32) int {
	i, ok := p.index[u]
	if !ok {
		panic(fmt.Sprintf("sheaf: %b is not open", u))
	}
	return i
}

// Restrict returns the restriction of the section x of F(u) to v ⊆ u.
func (p *Presheaf) Restrict(u, v uint32, x int) int {
	return p.Res[p.Index(u)][p.Index(v)][x]
}

// Check returns an error unless the values of the restriction maps lie in
// the right sets, the map from u to u is the identity, and restricting from
// u to v and then to w equals restricting from u to w.
func (p *Presheaf) Check() error {
	for i, u := range p.Opens {
		for j, v := range p.Opens {
			if v&^u != 0 {
				continue
			}
			for x, y := range p.Res[i][j] {
				if y < 0 || y >= p.Size[j] {
					return fmt.Errorf("value %d of F(%b) → F(%b) out of range", y, u, v)
				}
				if i == j && y != x {
					return fmt.Errorf("F(%b) → F(%b) is not the identity", u, u)
				}
				for k, w := range p.Opens {
					if w&^v == 0 && p.Res[j][k][y] != p.Res[i][k][x] {
						return fmt.Errorf("F(%b) → F(%b) → F(%b) differs from F(%b) → F(%b)", u, v, w, u, w)
					}
				}
			}
		}
	}
	return nil
}

// Covers calls f with each cover of u by open subsets of u, until f returns
// false. A cover is a list of open sets whose union is u.
func (p *Presheaf) Covers(u uint32, f func(cover []uint32) bool) {
	var inside []uint32
	for _, v := range p.Opens {
		if v&^u == 0 {
			inside = append(inside, v)
		}
	}
	for k := 0; k < 1<<len(inside); k++ {
		var cover []uint32
		var union uint32
		for i, v := range inside {
			if k>>i&1 == 1 {
				cover = append(cover, v)
				union |= v
			}
		}
		if union == u && !f(cover) {
			return
		}
	}
}

// Families returns the compatible families of a cover: the lists (x_i) with
// x_i in F(cover[i]) that agree on each intersection cover[i] ∩ cover[j].
func (p *Presheaf) Families(cover []uint32) [][]int {
	var out [][]int
	fam := make([]int, len(cover))
	var walk func(i int)
	walk = func(i int) {
		if i == len(cover) {
			out = append(out, append([]int(nil), fam...))
			return
		}
		for x := 0; x < p.Size[p.Index(cover[i])]; x++ {
			fam[i] = x
			ok := true
			for j := 0; j < i && ok; j++ {
				w := cover[i] & cover[j]
				ok = p.Restrict(cover[i], w, x) == p.Restrict(cover[j], w, fam[j])
			}
			if ok {
				walk(i + 1)
			}
		}
	}
	walk(0)
	return out
}

// IsSheaf reports whether p is a sheaf: for each open set u and each cover
// of u, the map from F(u) to the compatible families of the cover is a
// bijection (alg:shv-check). If not, it describes the first failure.
func (p *Presheaf) IsSheaf() (bool, string) {
	ok, why := true, ""
	for _, u := range p.Opens {
		p.Covers(u, func(cover []uint32) bool {
			// region check
			seen := map[string]bool{}
			for x := 0; x < p.Size[p.Index(u)]; x++ {
				key := make([]int, len(cover))
				for i, v := range cover {
					key[i] = p.Restrict(u, v, x)
				}
				if seen[fmt.Sprint(key)] {
					ok, why = false, fmt.Sprintf("locality fails for the cover %b of %b", cover, u)
					return false
				}
				seen[fmt.Sprint(key)] = true
			}
			if fams := p.Families(cover); len(fams) != len(seen) {
				ok, why = false, fmt.Sprintf("gluing fails for the cover %b of %b", cover, u)
				return false
			}
			// endregion
			return true
		})
		if !ok {
			break
		}
	}
	return ok, why
}

// Stalk returns the number of elements of the stalk F_x. In a finite space
// the open sets that contain x have the smallest member U[x], so the
// stalk is F(U[x]) (alg:shv-stalks).
func (p *Presheaf) Stalk(x int) int {
	return p.Size[p.Index(p.S.U[x])]
}

// Germ returns the germ at the point x of u of the section s of F(u), as an
// element of F(U[x]).
func (p *Presheaf) Germ(u uint32, x int, s int) int {
	return p.Restrict(u, p.S.U[x], s)
}

// Sheafify returns the sheafification of p and the map from F(u) to its
// sheafification for each open set u (alg:shv-sheafify). A section over u
// is a family (g_x) of germs at the points x of u with g_y equal to the
// germ of g_x at y for each y in U[x]. The family is stored as the list of
// N values, with -1 at the points outside u.
func (p *Presheaf) Sheafify() (*Presheaf, [][]int) {
	s := p.S
	sections := make([][][]int, len(p.Opens))
	where := make([]map[string]int, len(p.Opens))
	for i, u := range p.Opens {
		where[i] = map[string]int{}
		// region sheafify
		g := make([]int, s.N)
		var walk func(x int)
		walk = func(x int) {
			if x == s.N {
				where[i][key(g)] = len(sections[i])
				sections[i] = append(sections[i], append([]int(nil), g...))
				return
			}
			if u>>x&1 == 0 {
				g[x] = -1
				walk(x + 1)
				return
			}
			for t := 0; t < p.Stalk(x); t++ {
				g[x] = t
				if p.compatible(g, u, x) {
					walk(x + 1)
				}
			}
		}
		walk(0)
		// endregion
	}
	q := New(s, func(u uint32) int { return len(sections[p.Index(u)]) },
		func(u, v uint32, t int) int {
			h := append([]int(nil), sections[p.Index(u)][t]...)
			for x := range h {
				if v>>x&1 == 0 {
					h[x] = -1
				}
			}
			return where[p.Index(v)][key(h)]
		})
	unit := make([][]int, len(p.Opens))
	for i, u := range p.Opens {
		unit[i] = make([]int, p.Size[i])
		for t := range unit[i] {
			h := make([]int, s.N)
			for x := range h {
				h[x] = -1
				if u>>x&1 == 1 {
					h[x] = p.Germ(u, x, t)
				}
			}
			unit[i][t] = where[i][key(h)]
		}
	}
	return q, unit
}

// compatible checks the germ g[x] against the germs g[y] at the points
// y < x of u: if y lies in U[x], then g[y] is the germ of g[x] at y, and
// if x lies in U[y], then g[x] is the germ of g[y] at x.
func (p *Presheaf) compatible(g []int, u uint32, x int) bool {
	U := p.S.U
	for y := 0; y < x; y++ {
		if u>>y&1 == 0 {
			continue
		}
		if U[x]>>y&1 == 1 && p.Restrict(U[x], U[y], g[x]) != g[y] {
			return false
		}
		if U[y]>>x&1 == 1 && p.Restrict(U[y], U[x], g[y]) != g[x] {
			return false
		}
	}
	return true
}

func key(g []int) string {
	var b strings.Builder
	for _, t := range g {
		b.WriteString(strconv.Itoa(t))
		b.WriteByte(',')
	}
	return b.String()
}

// Constant returns the constant presheaf with the value {0, ..., k-1} on
// each nonempty open set, a point on the empty set, and identity maps.
func Constant(s finitetop.Space, k int) *Presheaf {
	return New(s, func(u uint32) int {
		if u == 0 {
			return 1
		}
		return k
	}, func(u, v uint32, x int) int {
		if v == 0 {
			return 0
		}
		return x
	})
}

// OpenSubsets returns the presheaf of open subsets: F(u) is the set of open
// sets inside u, in the order of Opens, and the restriction to v sends w to
// w ∩ v. It is the presheaf of continuous maps to the Sierpinski space.
func OpenSubsets(s finitetop.Space) *Presheaf {
	opens := Opens(s)
	inside := func(u uint32) []uint32 {
		var out []uint32
		for _, w := range opens {
			if w&^u == 0 {
				out = append(out, w)
			}
		}
		return out
	}
	pos := func(u, w uint32) int {
		for i, x := range inside(u) {
			if x == w {
				return i
			}
		}
		panic("sheaf: not an open subset")
	}
	return New(s, func(u uint32) int { return len(inside(u)) },
		func(u, v uint32, x int) int { return pos(v, inside(u)[x]&v) })
}

// EachPresheaf calls f with each presheaf on s whose sets have between 1
// and k elements, until f returns false. It tries all restriction maps and
// keeps the ones that pass Check.
func EachPresheaf(s finitetop.Space, k int, f func(*Presheaf) bool) {
	opens := Opens(s)
	n := len(opens)
	type pair struct{ i, j int }
	var pairs []pair
	for i, u := range opens {
		for j, v := range opens {
			if i != j && v&^u == 0 {
				pairs = append(pairs, pair{i, j})
			}
		}
	}
	size := make([]int, n)
	maps := make(map[pair][]int)
	stop := false
	var choose func(t int)
	choose = func(t int) {
		if stop {
			return
		}
		if t == len(pairs) {
			p := New(s, func(u uint32) int { return size[indexOf(opens, u)] }, func(u, v uint32, x int) int {
				i, j := indexOf(opens, u), indexOf(opens, v)
				if i == j {
					return x
				}
				return maps[pair{i, j}][x]
			})
			if p.Check() == nil && !f(p) {
				stop = true
			}
			return
		}
		pr := pairs[t]
		m := make([]int, size[pr.i])
		var fill func(x int)
		fill = func(x int) {
			if stop {
				return
			}
			if x == len(m) {
				maps[pr] = append([]int(nil), m...)
				choose(t + 1)
				return
			}
			for y := 0; y < size[pr.j]; y++ {
				m[x] = y
				fill(x + 1)
			}
		}
		fill(0)
	}
	var sizes func(i int)
	sizes = func(i int) {
		if i == n {
			choose(0)
			return
		}
		for c := 1; c <= k && !stop; c++ {
			size[i] = c
			sizes(i + 1)
		}
	}
	sizes(0)
}

func indexOf(opens []uint32, u uint32) int {
	for i, v := range opens {
		if v == u {
			return i
		}
	}
	return -1
}
