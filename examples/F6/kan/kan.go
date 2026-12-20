// Package kan computes Kan extensions of functors from finite categories to
// finite sets, as in Chapter 11 of F6. Along a functor K: C → D, the left
// Kan extension of F: C → FinSet has at d the colimit of F over the comma
// category K↓d, and the right Kan extension has at d the limit of F over
// d↓K. The package builds the comma categories, computes both extensions
// with the package finlim, and checks their universal properties by listing
// natural transformations. For a subgroup H of a group G of permutations it
// also builds the induced G-set G ×_H X and the coinduced G-set Hom_H(G, X).
package kan

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/F6/fincat"
	"github.com/tamnd/math3-handbook/examples/F6/finlim"
	"github.com/tamnd/math3-handbook/examples/F6/functors"
)

// Comma is a comma category of a functor K: C → D at an object d. Its
// object i is a pair (C[i], A[i]) of an object of C and a morphism of D,
// from K(C[i]) to d for K↓d and from d to K(C[i]) for d↓K. Its morphism m
// is the morphism H[m] of C.
type Comma struct {
	Cat *fincat.Cat
	C   []int
	A   []int
	H   []int
	key map[[2]int]int
}

// Index returns the number of the object (c, a), or -1.
func (k *Comma) Index(c, a int) int {
	if i, ok := k.key[[2]int{c, a}]; ok {
		return i
	}
	return -1
}

// Over returns the comma category K↓d. A morphism (c, a) → (c', a') is a
// morphism h: c → c' of C with a' ∘ K(h) = a.
func Over(K *functors.Functor, d int) *Comma {
	return comma(K, d, true)
}

// Under returns the comma category d↓K. A morphism (c, a) → (c', a') is a
// morphism h: c → c' of C with K(h) ∘ a = a'.
func Under(K *functors.Functor, d int) *Comma {
	return comma(K, d, false)
}

func comma(K *functors.Functor, d int, over bool) *Comma {
	C, D := K.C, K.D
	k := &Comma{Cat: &fincat.Cat{}, key: map[[2]int]int{}}
	// region comma
	for c := 0; c < C.Objects; c++ {
		hom := D.Hom(K.Ob[c], d) // the morphisms a: K(c) → d
		if !over {
			hom = D.Hom(d, K.Ob[c]) // the morphisms a: d → K(c)
		}
		for _, a := range hom {
			k.key[[2]int{c, a}] = len(k.C)
			k.C, k.A = append(k.C, c), append(k.A, a)
		}
	}
	n := len(k.C)
	mor := map[[3]int]int{} // (source, target, h) → number of the morphism
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for _, h := range C.Hom(k.C[i], k.C[j]) {
				ok := D.Comp[k.A[j]][K.Mor[h]] == k.A[i] // a' ∘ K(h) = a
				if !over {
					ok = D.Comp[K.Mor[h]][k.A[i]] == k.A[j] // K(h) ∘ a = a'
				}
				if ok {
					mor[[3]int{i, j, h}] = len(k.H)
					k.Cat.Src, k.Cat.Tgt = append(k.Cat.Src, i), append(k.Cat.Tgt, j)
					k.H = append(k.H, h)
				}
			}
		}
	}
	// endregion
	k.Cat.Objects = n
	k.Cat.Id = make([]int, n)
	for i := 0; i < n; i++ {
		k.Cat.Id[i] = mor[[3]int{i, i, C.Id[k.C[i]]}]
	}
	m := len(k.H)
	k.Cat.Comp = make([][]int, m)
	for g := 0; g < m; g++ {
		k.Cat.Comp[g] = make([]int, m)
		for f := 0; f < m; f++ {
			k.Cat.Comp[g][f] = fincat.None
			if k.Cat.Tgt[f] == k.Cat.Src[g] {
				k.Cat.Comp[g][f] = mor[[3]int{k.Cat.Src[f], k.Cat.Tgt[g], C.Comp[k.H[g]][k.H[f]]}]
			}
		}
	}
	return k
}

// restrict returns the diagram F ∘ π on a comma category, where π sends
// (c, a) to c.
func restrict(k *Comma, F *finlim.Diagram) *finlim.Diagram {
	E := &finlim.Diagram{Shape: k.Cat, Size: make([]int, len(k.C)), Map: make([][]int, len(k.H))}
	for i, c := range k.C {
		E.Size[i] = F.Size[c]
	}
	for m, h := range k.H {
		E.Map[m] = F.Map[h]
	}
	return E
}

// Restrict returns S ∘ K, the restriction K*(S) of S: D → FinSet along K.
func Restrict(K *functors.Functor, S *finlim.Diagram) *finlim.Diagram {
	R := &finlim.Diagram{Shape: K.C, Size: make([]int, K.C.Objects), Map: make([][]int, K.C.Morphisms())}
	for c := range R.Size {
		R.Size[c] = S.Size[K.Ob[c]]
	}
	for f := range R.Map {
		R.Map[f] = S.Map[K.Mor[f]]
	}
	return R
}

// Lan returns the left Kan extension L of F: C → FinSet along K by the
// pointwise formula, with the unit: eta[c][x] is the image in L(K(c)) of
// the element x of F(c).
func Lan(K *functors.Functor, F *finlim.Diagram) (L *finlim.Diagram, eta [][]int) {
	C, D := K.C, K.D
	L = &finlim.Diagram{Shape: D, Size: make([]int, D.Objects), Map: make([][]int, D.Morphisms())}
	commas := make([]*Comma, D.Objects)
	class := make([][]int, D.Objects)
	offset := make([][]int, D.Objects)
	// region lan
	for d := 0; d < D.Objects; d++ {
		commas[d] = Over(K, d)
		class[d], offset[d], L.Size[d] = restrict(commas[d], F).Colimit()
	}
	for g := 0; g < D.Morphisms(); g++ { // g: d → e sends [(c, a), x] to [(c, g ∘ a), x]
		d, e := D.Src[g], D.Tgt[g]
		L.Map[g] = make([]int, L.Size[d])
		for i := range commas[d].C {
			c, a := commas[d].C[i], commas[d].A[i]
			j := commas[e].Index(c, D.Comp[g][a])
			for x := 0; x < F.Size[c]; x++ {
				L.Map[g][class[d][offset[d][i]+x]] = class[e][offset[e][j]+x]
			}
		}
	}
	// endregion
	eta = make([][]int, C.Objects)
	for c := range eta {
		d := K.Ob[c]
		i := commas[d].Index(c, D.Id[d])
		eta[c] = make([]int, F.Size[c])
		for x := range eta[c] {
			eta[c][x] = class[d][offset[d][i]+x]
		}
	}
	return L, eta
}

// Ran returns the right Kan extension R of F: C → FinSet along K by the
// pointwise formula, with the counit: eps[c][y] is the element of F(c)
// that the element y of R(K(c)) gives. An element of R(d) is a compatible
// family (x_i), one element of F(c) for each object i = (c, a) of d↓K.
func Ran(K *functors.Functor, F *finlim.Diagram) (R *finlim.Diagram, eps [][]int) {
	C, D := K.C, K.D
	R = &finlim.Diagram{Shape: D, Size: make([]int, D.Objects), Map: make([][]int, D.Morphisms())}
	commas := make([]*Comma, D.Objects)
	fams := make([][][]int, D.Objects)
	index := make([]map[string]int, D.Objects)
	// region ran
	for d := 0; d < D.Objects; d++ {
		commas[d] = Under(K, d)
		fams[d] = restrict(commas[d], F).Limit()
		R.Size[d] = len(fams[d])
		index[d] = map[string]int{}
		for n, t := range fams[d] {
			index[d][fmt.Sprint(t)] = n
		}
	}
	for g := 0; g < D.Morphisms(); g++ { // g: d → e sends (x_i) to the family with entry x_(c, a ∘ g) at (c, a)
		d, e := D.Src[g], D.Tgt[g]
		R.Map[g] = make([]int, R.Size[d])
		for n, t := range fams[d] {
			u := make([]int, len(commas[e].C))
			for j := range u {
				u[j] = t[commas[d].Index(commas[e].C[j], D.Comp[commas[e].A[j]][g])]
			}
			R.Map[g][n] = index[e][fmt.Sprint(u)]
		}
	}
	// endregion
	eps = make([][]int, C.Objects)
	for c := range eps {
		d := K.Ob[c]
		i := commas[d].Index(c, D.Id[d])
		eps[c] = make([]int, R.Size[d])
		for n, t := range fams[d] {
			eps[c][n] = t[i]
		}
	}
	return R, eps
}

// Nats lists the natural transformations from F to G, two functors from
// one finite category to finite sets. A transformation is a list a of
// maps, with a[x][i] in G(x) for i in F(x). The search tries all families
// of maps, so it suits small sets only.
func Nats(F, G *finlim.Diagram) [][][]int {
	C := F.Shape
	var out [][][]int
	a := make([][]int, C.Objects)
	var walk func(x int)
	walk = func(x int) {
		if x == C.Objects {
			for f := range C.Src {
				s, t := C.Src[f], C.Tgt[f]
				for i := 0; i < F.Size[s]; i++ {
					if G.Map[f][a[s][i]] != a[t][F.Map[f][i]] {
						return
					}
				}
			}
			b := make([][]int, C.Objects)
			for y := range a {
				b[y] = append([]int{}, a[y]...)
			}
			out = append(out, b)
			return
		}
		for _, m := range finlim.Tuples(repeat(G.Size[x], F.Size[x])) {
			a[x] = m
			walk(x + 1)
		}
	}
	walk(0)
	return out
}

func repeat(v, n int) []int {
	s := make([]int, n)
	for i := range s {
		s[i] = v
	}
	return s
}

// IsLan reports whether (L, eta) has the universal property of a left Kan
// extension of F along K, tested against the functor S: the map that sends
// beta: L ⇒ S to (beta K) ∘ eta must be a bijection onto the
// transformations F ⇒ S ∘ K.
func IsLan(K *functors.Functor, F, L *finlim.Diagram, eta [][]int, S *finlim.Diagram) bool {
	seen := map[string]bool{}
	for _, beta := range Nats(L, S) {
		alpha := make([][]int, K.C.Objects)
		for c := range alpha {
			alpha[c] = make([]int, F.Size[c])
			for x := range alpha[c] {
				alpha[c][x] = beta[K.Ob[c]][eta[c][x]]
			}
		}
		k := fmt.Sprint(alpha)
		if seen[k] {
			return false // two beta give one alpha
		}
		seen[k] = true
	}
	return len(seen) == len(Nats(F, Restrict(K, S)))
}

// IsRan reports whether (R, eps) has the universal property of a right
// Kan extension of F along K, tested against S: the map beta ↦ eps ∘ (beta K)
// from S ⇒ R to S ∘ K ⇒ F must be a bijection.
func IsRan(K *functors.Functor, F, R *finlim.Diagram, eps [][]int, S *finlim.Diagram) bool {
	seen := map[string]bool{}
	for _, beta := range Nats(S, R) {
		alpha := make([][]int, K.C.Objects)
		for c := range alpha {
			alpha[c] = make([]int, S.Size[K.Ob[c]])
			for x := range alpha[c] {
				alpha[c][x] = eps[c][beta[K.Ob[c]][x]]
			}
		}
		k := fmt.Sprint(alpha)
		if seen[k] {
			return false
		}
		seen[k] = true
	}
	return len(seen) == len(Nats(Restrict(K, S), F))
}

// Table returns the multiplication table of a list of permutations that
// form a group: t[a][b] is the number of G[a] ∘ G[b].
func Table(G []perm.Perm) [][]int {
	num := map[string]int{}
	for i, g := range G {
		num[g.Key()] = i
	}
	t := make([][]int, len(G))
	for a := range G {
		t[a] = make([]int, len(G))
		for b := range G {
			t[a][b] = num[perm.Mul(G[a], G[b]).Key()]
		}
	}
	return t
}

// Induced returns the G-set G ×_H X. The list H gives the numbers in G of
// the elements of a subgroup, and act[h][x] is h · x for the h-th element
// of H acting on X = {0, ..., len(act[0]) - 1}. The pair (g, x) has the
// number g |X| + x. The result gives the class of each pair, the number of
// classes, and the action: gact[g][k] is the class of g · [g', x] = [g g', x]
// for any pair (g', x) in the class k.
func Induced(G []perm.Perm, H []int, act [][]int) (class []int, k int, gact [][]int) {
	t := Table(G)
	nx := len(act[0])
	// region induced
	u := finlim.NewUnionFind(len(G) * nx)
	for g := range G {
		for hi, h := range H {
			for x := 0; x < nx; x++ {
				u.Union(t[g][h]*nx+x, g*nx+act[hi][x]) // (g h, x) ~ (g, h · x)
			}
		}
	}
	class, k = u.Classes()
	// endregion
	gact = make([][]int, len(G))
	for g := range G {
		gact[g] = make([]int, k)
		for p := range class {
			gact[g][class[p]] = class[t[g][p/nx]*nx+p%nx]
		}
	}
	return class, k, gact
}

// Coinduced lists the elements of Hom_H(G, X): the maps phi: G → X with
// phi(h g) = h · phi(g). A map is fixed by its values on one element of
// each right coset H g, so there are |X|^[G : H] of them.
func Coinduced(G []perm.Perm, H []int, act [][]int) [][]int {
	t := Table(G)
	nx := len(act[0])
	var reps []int
	covered := make([]bool, len(G))
	for g := range G {
		if !covered[g] {
			reps = append(reps, g)
			for _, h := range H {
				covered[t[h][g]] = true
			}
		}
	}
	var out [][]int
	for _, v := range finlim.Tuples(repeat(nx, len(reps))) {
		phi := make([]int, len(G))
		for r, g := range reps {
			for hi, h := range H {
				phi[t[h][g]] = act[hi][v[r]]
			}
		}
		out = append(out, phi)
	}
	return out
}
