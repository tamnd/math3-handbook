package polya

import "math/big"

// GraphCount returns the number of graphs on n vertices up to isomorphism,
// the cycle index of S_n on pairs at p_k = 2: the sum over the cycle types m
// of 2^c(m) / z_m, where c(m) is the number of cycles on the pairs.
func GraphCount(n int) *big.Int {
	// region graphcount
	sum := new(big.Rat)
	for _, m := range Partitions(n) {
		c := 0
		for _, x := range PairType(m) {
			c += x
		}
		pow := new(big.Int).Lsh(big.NewInt(1), uint(c))
		sum.Add(sum, new(big.Rat).SetFrac(pow, Z(m)))
	}
	// endregion
	if !sum.IsInt() {
		panic("polya: the graph count is not an integer")
	}
	return sum.Num()
}

// BruteGraphs counts the graphs on n vertices up to isomorphism by brute
// force: each graph is a bit mask of its pairs, and its canonical form is the
// least mask over all relabellings. It is fast enough for n <= 6.
func BruteGraphs(n int) (total int, byEdges []int) {
	var pairs [][2]int
	idx := make([][]int, n)
	for i := range idx {
		idx[i] = make([]int, n)
	}
	for i := range n {
		for j := i + 1; j < n; j++ {
			idx[i][j], idx[j][i] = len(pairs), len(pairs)
			pairs = append(pairs, [2]int{i, j})
		}
	}
	id := make([]int, n)
	for i := range id {
		id[i] = i
	}
	perms := Closure(n, symGens(n))
	byEdges = make([]int, len(pairs)+1)
	for g := 0; g < 1<<len(pairs); g++ {
		least := g
		for _, p := range perms {
			h := 0
			for e, pr := range pairs {
				if g>>e&1 == 1 {
					h |= 1 << idx[p[pr[0]]][p[pr[1]]]
				}
			}
			least = min(least, h)
		}
		if least == g {
			total++
			byEdges[popcount(g)]++
		}
	}
	return total, byEdges
}

func popcount(x int) int {
	c := 0
	for ; x > 0; x &= x - 1 {
		c++
	}
	return c
}

// symGens returns a transposition and an n-cycle, which generate S_n.
func symGens(n int) [][]int {
	if n < 2 {
		return [][]int{make([]int, n)}
	}
	t := Rotation(n, 0)
	t[0], t[1] = 1, 0
	return [][]int{t, Rotation(n, 1)}
}

// Connected inverts the multiset construction: given the numbers a_0 = 1,
// a_1, ..., a_N of a class that is MSET of its connected objects, it returns
// the numbers c_1, ..., c_N of the connected ones (c[0] = 0). It uses
// n a_n = sum_k b_k a_(n-k) with b_k = sum over d | k of d c_d.
func Connected(a []*big.Int) []*big.Int {
	n := len(a) - 1
	b := make([]*big.Int, n+1)
	c := make([]*big.Int, n+1)
	c[0] = new(big.Int)
	for m := 1; m <= n; m++ {
		b[m] = new(big.Int).Mul(big.NewInt(int64(m)), a[m])
		for k := 1; k < m; k++ {
			b[m].Sub(b[m], new(big.Int).Mul(b[k], a[m-k]))
		}
		s := new(big.Int).Set(b[m])
		for d := 1; d < m; d++ {
			if m%d == 0 {
				s.Sub(s, new(big.Int).Mul(big.NewInt(int64(d)), c[d]))
			}
		}
		c[m] = s.Quo(s, big.NewInt(int64(m)))
	}
	return c
}

// Necklaces returns the number of necklaces with n beads in k colours,
// (1/n) sum over d | n of phi(d) k^(n/d).
func Necklaces(k, n int) *big.Int {
	return Colours(Cyclic(n), k).Num()
}

// Bracelets returns the number of bracelets with n beads in k colours, the
// necklaces up to rotation and reflection.
func Bracelets(k, n int) *big.Int {
	return Colours(Dihedral(n), k).Num()
}

// BruteNecklaces counts the classes of the words of length n over k letters
// under the group, by the least word of each class.
func BruteNecklaces(k, n int, group [][]int) int {
	total := 0
	w := make([]int, n)
	for {
		least := true
		for _, g := range group {
			v := make([]int, n)
			for i := range n {
				v[g[i]] = w[i]
			}
			if less(v, w) {
				least = false
				break
			}
		}
		if least {
			total++
		}
		i := n - 1
		for i >= 0 && w[i] == k-1 {
			w[i] = 0
			i--
		}
		if i < 0 {
			return total
		}
		w[i]++
	}
}

func less(v, w []int) bool {
	for i := range v {
		if v[i] != w[i] {
			return v[i] < w[i]
		}
	}
	return false
}

// CubeRotations returns the 24 rotations of the cube as permutations of the
// given points, which the rotations must permute: the 6 face centres, the 8
// vertices or the 12 midpoints of the edges.
func CubeRotations(points [][3]int) [][]int {
	rz := func(v [3]int) [3]int { return [3]int{-v[1], v[0], v[2]} }
	rx := func(v [3]int) [3]int { return [3]int{v[0], -v[2], v[1]} }
	at := map[[3]int]int{}
	for i, v := range points {
		at[v] = i
	}
	gen := func(f func([3]int) [3]int) []int {
		p := make([]int, len(points))
		for i, v := range points {
			j, ok := at[f(v)]
			if !ok {
				panic("polya: the rotation does not permute the points")
			}
			p[i] = j
		}
		return p
	}
	return Closure(len(points), [][]int{gen(rz), gen(rx)})
}

// CubeFaces, CubeVertices and CubeEdges are the points that CubeRotations
// permutes.
func CubeFaces() [][3]int {
	return [][3]int{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}
}

func CubeVertices() [][3]int {
	var out [][3]int
	for _, x := range []int{-1, 1} {
		for _, y := range []int{-1, 1} {
			for _, z := range []int{-1, 1} {
				out = append(out, [3]int{x, y, z})
			}
		}
	}
	return out
}

func CubeEdges() [][3]int {
	var out [][3]int
	for zero := range 3 {
		for _, s := range []int{-1, 1} {
			for _, t := range []int{-1, 1} {
				v := [3]int{}
				v[(zero+1)%3], v[(zero+2)%3] = s, t
				out = append(out, v)
			}
		}
	}
	return out
}

// series is a power series cut after x^N, with rational coefficients.
type series []*big.Rat

func zero(n int) series {
	s := make(series, n+1)
	for i := range s {
		s[i] = new(big.Rat)
	}
	return s
}

func (a series) mul(b series) series {
	c := zero(len(a) - 1)
	for i := range a {
		for j := 0; i+j < len(c); j++ {
			c[i+j].Add(c[i+j], new(big.Rat).Mul(a[i], b[j]))
		}
	}
	return c
}

// stretch returns a(x^k).
func (a series) stretch(k int) series {
	c := zero(len(a) - 1)
	for i := 0; i*k < len(c); i++ {
		c[i*k].Set(a[i])
	}
	return c
}

// subst returns the cycle index z at p_k = a(x^k), cut after x^N.
func subst(z Index, a series) series {
	sum := zero(len(a) - 1)
	for _, t := range z.Terms {
		v := zero(len(a) - 1)
		v[0].Set(t.Coef)
		for k := 1; k < len(t.M); k++ {
			for range t.M[k] {
				v = v.mul(a.stretch(k))
			}
		}
		for i := range sum {
			sum[i].Add(sum[i], v[i])
		}
	}
	return sum
}

// Alkyl returns r_0, ..., r_N, where r_n is the number of alkyl radicals
// C_n H_(2n+1) up to isomorphism (r_0 = 1 for the hydrogen atom). They are the
// rooted trees in which each vertex has at most 3 children, and
// R(x) = 1 + x Z(S_3)(R(x), R(x^2), R(x^3)).
func Alkyl(n int) []*big.Int {
	r := zero(n)
	r[0].SetInt64(1)
	z3 := Symmetric(3)
	for m := 1; m <= n; m++ {
		s := subst(z3, r)
		r[m].Set(s[m-1])
	}
	return ints(r)
}

// Alkanes returns a_1, ..., a_N (a[0] = 0), the numbers of alkanes
// C_n H_(2n+2) up to isomorphism: the trees with n vertices of degree at most
// 4. With R the series of Alkyl,
// A(x) = x Z(S_4)(R(x), ..., R(x^4)) - ((R(x) - 1)^2 - (R(x^2) - 1)) / 2.
func Alkanes(n int) []*big.Int {
	r := zero(n)
	for i, v := range Alkyl(n) {
		r[i].SetInt(v)
	}
	s := subst(Symmetric(4), r)
	a := zero(n)
	for m := 1; m <= n; m++ {
		a[m].Set(s[m-1])
	}
	r1 := zero(n)
	for i := 1; i <= n; i++ {
		r1[i].Set(r[i])
	}
	sq := r1.mul(r1)
	st := r1.stretch(2)
	for m := range a {
		d := new(big.Rat).Sub(sq[m], st[m])
		a[m].Sub(a[m], d.Quo(d, big.NewRat(2, 1)))
	}
	return ints(a)
}

func ints(s series) []*big.Int {
	out := make([]*big.Int, len(s))
	for i, v := range s {
		if !v.IsInt() {
			panic("polya: a count is not an integer")
		}
		out[i] = new(big.Int).Set(v.Num())
	}
	return out
}
