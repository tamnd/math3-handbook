package arrangement

import (
	"math/big"
	"slices"
	"strings"
)

// Poset is the intersection poset L(A): the nonempty intersections of sets of hyperplanes, with Q^n as the least
// element, ordered by reverse inclusion. Element 0 is Q^n. Has[x][k] says that hyperplane k contains x.
type Poset struct {
	Dim  []int
	Has  [][]bool
	rows [][][]*big.Rat
	Mu   []int64 // Mu[x] = μ(0̂, x)
}

func keyOf(rows [][]*big.Rat) string {
	var sb strings.Builder
	for _, r := range rows {
		for _, v := range r {
			sb.WriteString(v.RatString())
			sb.WriteByte(',')
		}
		sb.WriteByte(';')
	}
	return sb.String()
}

// Leq reports whether x ≤ y in L(A), that is, y ⊆ x.
func (P *Poset) Leq(x, y int) bool {
	for k, h := range P.Has[x] {
		if h && !P.Has[y][k] {
			return false
		}
	}
	return true
}

// Intersections builds L(A) and the Möbius function μ(0̂, x).
func (a Arr) Intersections() *Poset {
	P := &Poset{}
	index := map[string]int{}
	add := func(rows [][]*big.Rat) {
		k := keyOf(rows)
		if _, ok := index[k]; ok {
			return
		}
		index[k] = len(P.Dim)
		P.Dim = append(P.Dim, a.N-len(rows))
		P.rows = append(P.rows, rows)
		has := make([]bool, len(a.H))
		for i, h := range a.H {
			has[i] = Rank(append(slices.Clone(rows), h.row())) == len(rows)
		}
		P.Has = append(P.Has, has)
	}
	add(nil)
	for x := 0; x < len(P.Dim); x++ {
		for i, h := range a.H {
			if P.Has[x][i] {
				continue
			}
			rows, piv := rref(append(slices.Clone(P.rows[x]), h.row()))
			if piv[len(piv)-1] == a.N {
				continue // no common point
			}
			add(rows)
		}
	}
	// region mobius
	order := make([]int, len(P.Dim))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(x, y int) int { return P.Dim[y] - P.Dim[x] })
	P.Mu = make([]int64, len(P.Dim))
	for _, x := range order {
		if x == 0 {
			P.Mu[x] = 1
			continue
		}
		var s int64
		for _, y := range order {
			if P.Dim[y] <= P.Dim[x] {
				break
			}
			if P.Leq(y, x) {
				s += P.Mu[y]
			}
		}
		P.Mu[x] = -s
	}
	// endregion
	return P
}

// CharMobius is χ(A, t), the sum of μ(0̂, x) t^dim(x) over x in L(A).
func (a Arr) CharMobius() Poly {
	P := a.Intersections()
	p := make(Poly, a.N+1)
	for x, d := range P.Dim {
		p[d] += P.Mu[x]
	}
	return p.trim()
}

// CharWhitney is Whitney's sum of (-1)^|B| t^dim(∩B) over the central subsets B of A.
func (a Arr) CharWhitney() Poly {
	m := len(a.H)
	p := make(Poly, a.N+1)
	for mask := 0; mask < 1<<m; mask++ {
		var s []int
		for k := range m {
			if mask>>k&1 == 1 {
				s = append(s, k)
			}
		}
		if ok, d := a.Meet(s); ok {
			if len(s)%2 == 0 {
				p[d]++
			} else {
				p[d]--
			}
		}
	}
	return p.trim()
}

// Delete returns A without hyperplane k.
func (a Arr) Delete(k int) Arr {
	return Arr{N: a.N, H: slices.Delete(slices.Clone(a.H), k, k+1)}
}

// Restrict returns the restriction of A to hyperplane k, an arrangement in Q^(n-1). The coordinate x_j with the
// first nonzero coefficient of hyperplane k is eliminated. Hyperplanes parallel to it give nothing, and several
// hyperplanes may give the same hyperplane of the restriction.
func (a Arr) Restrict(k int) Arr {
	h := a.H[k]
	j := slices.IndexFunc(h.A, func(r *big.Rat) bool { return r.Sign() != 0 })
	var hs []Hyperplane
	for i, g := range a.H {
		if i == k {
			continue
		}
		f := new(big.Rat).Quo(g.A[j], h.A[j])
		nh := Hyperplane{B: new(big.Rat).Sub(g.B, new(big.Rat).Mul(f, h.B))}
		zero := true
		for c := range a.N {
			if c == j {
				continue
			}
			v := new(big.Rat).Sub(g.A[c], new(big.Rat).Mul(f, h.A[c]))
			if v.Sign() != 0 {
				zero = false
			}
			nh.A = append(nh.A, v)
		}
		if zero {
			if nh.B.Sign() == 0 {
				panic("two equal hyperplanes")
			}
			continue // g is parallel to h
		}
		hs = append(hs, nh)
	}
	return New(a.N-1, hs)
}

// CharRecursion computes χ(A, t) by deletion and restriction: χ(A) is χ(A without H) minus χ(A restricted to H), and χ = t^n for the empty arrangement.
func (a Arr) CharRecursion() Poly {
	memo := map[string]Poly{}
	var rec func(b Arr) Poly
	rec = func(b Arr) Poly {
		if len(b.H) == 0 {
			return T(b.N)
		}
		k := b.Key()
		if p, ok := memo[k]; ok {
			return p
		}
		last := len(b.H) - 1
		p := rec(b.Delete(last)).Sub(rec(b.Restrict(last)))
		memo[k] = p
		return p
	}
	return rec(a)
}

// Cone returns the cone over A in Q^(n+1): a·x = b x_(n+1) for each hyperplane, and x_(n+1) = 0.
func (a Arr) Cone() Arr {
	var hs []Hyperplane
	for _, h := range a.H {
		g := Hyperplane{B: rat(0)}
		for _, v := range h.A {
			g.A = append(g.A, new(big.Rat).Set(v))
		}
		g.A = append(g.A, new(big.Rat).Neg(h.B))
		hs = append(hs, g)
	}
	h0 := Hyperplane{B: rat(0), A: make([]*big.Rat, a.N+1)}
	for i := range h0.A {
		h0.A[i] = rat(0)
	}
	h0.A[a.N] = rat(1)
	return New(a.N+1, append(hs, h0))
}

// Essential returns the arrangement of the hyperplanes H ∩ U in the coordinates y of U, where the columns of u
// (an n × r matrix of integers) are a basis of a complement U of the common solutions of a·x = 0. It returns false
// if the columns do not give such a complement.
func (a Arr) Essential(u [][]int64) (Arr, bool) {
	r := a.Rank()
	if len(u) != a.N || (r > 0 && len(u[0]) != r) {
		return Arr{}, false
	}
	// U is a complement exactly when no nonzero u y lies in W, that is, when the r × r matrix (a_i · u_j) for a
	// basis a_i of the span of the normals has rank r.
	rows := make([][]*big.Rat, len(a.H))
	for i, h := range a.H {
		rows[i] = make([]*big.Rat, r)
		for j := range r {
			s := new(big.Rat)
			for c := range a.N {
				s.Add(s, new(big.Rat).Mul(h.A[c], rat(u[c][j])))
			}
			rows[i][j] = s
		}
	}
	if Rank(rows) != r {
		return Arr{}, false
	}
	hs := make([]Hyperplane, len(a.H))
	for i, h := range a.H {
		hs[i] = Hyperplane{A: rows[i], B: new(big.Rat).Set(h.B)}
	}
	return New(r, hs), true
}

// Regions is (-1)^n χ(A, -1), the number that Chapter 13 relates to the regions of a real arrangement.
func (a Arr) Regions() int64 {
	v := a.CharMobius().Eval(-1)
	if a.N%2 == 1 {
		v = -v
	}
	return v
}
