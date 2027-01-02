// Package cup computes cup products in the Tate cohomology of a finite group with trivial coefficients.
//
// The program uses the standard complete resolution in homogeneous form. For k >= 0 the basis of X_k is the set of
// tuples (g_0, ..., g_k). For k = -m <= -1 the basis of X_k is the set of tuples [g_1, ..., g_m]. The group acts on
// every entry from the left. A cochain of degree k with trivial coefficients is a function on the basis of X_k that
// does not change when we multiply all entries on the left by one element. The diagonal Delta_{i,j} sends X_{i+j} to
// X_i (x) X_j, and the cup product of two cochains is (f (x) h) composed with the diagonal.
package cup

// Group is a finite group given by its multiplication table. Element 0 is the identity.
type Group struct {
	Mul [][]int
	Inv []int
}

// Order returns the number of elements.
func (g Group) Order() int { return len(g.Mul) }

func fromTable(mul [][]int) Group {
	n := len(mul)
	inv := make([]int, n)
	for a := range n {
		for b := range n {
			if mul[a][b] == 0 {
				inv[a] = b
			}
		}
	}
	return Group{mul, inv}
}

// Cyclic returns Z/n. Element k is sigma^k for the generator sigma = 1.
func Cyclic(n int) Group {
	mul := make([][]int, n)
	for a := range n {
		mul[a] = make([]int, n)
		for b := range n {
			mul[a][b] = (a + b) % n
		}
	}
	return fromTable(mul)
}

// S3 returns the symmetric group on {0, 1, 2}. The elements are the permutations in the order
// id, (0 1), (0 2), (1 2), (0 1 2), (0 2 1), and the product pq is the map x -> p(q(x)).
func S3() Group {
	perms := [][3]int{{0, 1, 2}, {1, 0, 2}, {2, 1, 0}, {0, 2, 1}, {1, 2, 0}, {2, 0, 1}}
	mul := make([][]int, 6)
	for a := range 6 {
		mul[a] = make([]int, 6)
		for b := range 6 {
			var c [3]int
			for x := range 3 {
				c[x] = perms[a][perms[b][x]]
			}
			for k := range 6 {
				if perms[k] == c {
					mul[a][b] = k
				}
			}
		}
	}
	return fromTable(mul)
}

// Tuples returns all tuples of length q with entries in 0, ..., n-1.
func Tuples(n, q int) [][]int {
	out := [][]int{{}}
	for range q {
		var next [][]int
		for _, t := range out {
			for s := range n {
				next = append(next, append(append([]int{}, t...), s))
			}
		}
		out = next
	}
	return out
}

// Len returns the length of the basis tuples of X_k.
func Len(k int) int {
	if k >= 0 {
		return k + 1
	}
	return -k
}

// Term is C times the basis element T.
type Term struct {
	C int64
	T []int
}

// Pair is C times the basis element L (x) R of X_i (x) X_j.
type Pair struct {
	C    int64
	L, R []int
}

func cat(parts ...[]int) []int {
	var out []int
	for _, p := range parts {
		out = append(out, p...)
	}
	return out
}

func reversed(s []int) []int {
	out := make([]int, len(s))
	for i, x := range s {
		out[len(s)-1-i] = x
	}
	return out
}

// region boundary

// Boundary returns d(x) for a basis element x of X_k. The result lies in X_{k-1}.
func (g Group) Boundary(k int, x []int) []Term {
	var out []Term
	switch {
	case k >= 1: // delete the entry i, with the sign (-1)^i
		for i := range x {
			out = append(out, Term{sign(i), cat(x[:i], x[i+1:])})
		}
	case k == 0: // the joint: d(g_0) is the sum of all [s]
		for s := range g.Order() {
			out = append(out, Term{1, []int{s}})
		}
	default: // put s in the gap i, with the sign (-1)^i, and add over s
		for i := 0; i <= len(x); i++ {
			for s := range g.Order() {
				out = append(out, Term{sign(i), cat(x[:i], []int{s}, x[i:])})
			}
		}
	}
	return out
}

// endregion

func sign(i int) int64 {
	if i%2 == 0 {
		return 1
	}
	return -1
}

// region diagonal

// Diagonal returns Delta_{i,j}(x) for a basis element x of X_{i+j}. All coefficients are 1.
func (g Group) Diagonal(i, j int, x []int) []Pair {
	n := i + j
	var out []Pair
	switch {
	case i >= 0 && j >= 0: // (g_0..g_i) (x) (g_i..g_n)
		out = append(out, Pair{1, x[:i+1], x[i:]})
	case i < 0 && j < 0: // [g_1..g_p] (x) [g_{p+1}..g_{p+q}]
		out = append(out, Pair{1, x[:-i], x[-i:]})
	case i >= 0 && n >= 0: // j = -q: sum of (x, s) (x) [s reversed] over s in G^q
		for _, s := range Tuples(g.Order(), -j) {
			out = append(out, Pair{1, cat(x, s), reversed(s)})
		}
	case i >= 0: // n < 0: sum of (g_1, s) (x) [s reversed, x] over s in G^i
		for _, s := range Tuples(g.Order(), i) {
			out = append(out, Pair{1, cat(x[:1], s), cat(reversed(s), x)})
		}
	case n >= 0: // i = -p, j >= 0: sum of [s reversed] (x) (s, x) over s in G^p
		for _, s := range Tuples(g.Order(), -i) {
			out = append(out, Pair{1, reversed(s), cat(s, x)})
		}
	default: // i = -p, j >= 0, n < 0: sum of [x, s reversed] (x) (s, g_m) over s in G^j
		for _, s := range Tuples(g.Order(), j) {
			out = append(out, Pair{1, cat(x, reversed(s)), cat(s, x[len(x)-1:])})
		}
	}
	return out
}

// endregion

// Cochain is a cochain of degree Deg with values in Z/Mod, where Mod = 0 means Z. F gives the value on a basis
// tuple of X_Deg.
type Cochain struct {
	Deg int
	Mod int64
	F   func(t []int) int64
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

func reduce(v, m int64) int64 {
	if m == 0 {
		return v
	}
	return (v%m + m) % m
}

// Coboundary returns df = f o d, a cochain of degree Deg+1.
func (g Group) Coboundary(f Cochain) Cochain {
	return Cochain{f.Deg + 1, f.Mod, func(x []int) int64 {
		var v int64
		for _, t := range g.Boundary(f.Deg+1, x) {
			v += t.C * f.F(t.T)
		}
		return reduce(v, f.Mod)
	}}
}

// region cup

// Cup returns f u h = (f (x) h) o Delta_{i,j}. The coefficients multiply in Z/a (x) Z/b = Z/gcd(a, b).
func (g Group) Cup(f, h Cochain) Cochain {
	m := gcd(f.Mod, h.Mod)
	return Cochain{f.Deg + h.Deg, m, func(x []int) int64 {
		var v int64
		for _, p := range g.Diagonal(f.Deg, h.Deg, x) {
			v = reduce(v+p.C*f.F(p.L)*h.F(p.R), m)
		}
		return v
	}}
}

// endregion

// FromInhomogeneous turns an inhomogeneous cochain phi of degree k >= 0 into a homogeneous one:
// f(g_0, ..., g_k) = phi(g_0^-1 g_1, ..., g_{k-1}^-1 g_k).
func (g Group) FromInhomogeneous(k int, mod int64, phi func(a []int) int64) Cochain {
	return Cochain{k, mod, func(x []int) int64 {
		a := make([]int, k)
		for i := range k {
			a[i] = g.Mul[g.Inv[x[i]]][x[i+1]]
		}
		return reduce(phi(a), mod)
	}}
}

// region bar

// Bar returns a cochain of degree -2 for the class e-bar in H^-2(G, Z) = G^ab. Its value on [a, b] is 1 when
// b = a e^-1 and 0 otherwise.
func (g Group) Bar(e int) Cochain {
	return Cochain{-2, 0, func(x []int) int64 {
		if x[1] == g.Mul[x[0]][g.Inv[e]] {
			return 1
		}
		return 0
	}}
}

// endregion

// region deltachi

// DeltaChi returns the inhomogeneous 2-cocycle of delta(chi) in H^2(G, Z) for a homomorphism chi: G -> Q/Z with
// chi(s) = k[s]/n and 0 <= k[s] < n. The lift of chi to [0, 1) has coboundary (k[s] + k[t] - k[st])/n, which is 0
// or 1: it is the carry when we add chi(s) and chi(t).
func (g Group) DeltaChi(k []int64, n int64) func(a []int) int64 {
	return func(a []int) int64 {
		return (k[a[0]] + k[a[1]] - k[g.Mul[a[0]][a[1]]]) / n
	}
}

// endregion

// Character returns the character of the cyclic group Z/n with chi(sigma) = b/n, as a list of numerators.
func Character(n int, b int64) []int64 {
	k := make([]int64, n)
	for a := range n {
		k[a] = int64(a) * b % int64(n)
	}
	return k
}

// H0 returns the class in H^0(G, Z/Mod) = Z/gcd(Mod, |G|) of a cocycle of degree 0.
func (g Group) H0(f Cochain) int64 {
	return reduce(f.F([]int{0}), gcd(f.Mod, int64(g.Order())))
}

// region iota

// Iota returns the sum of phi(e, t) over all t in G for an inhomogeneous 2-cochain phi.
func (g Group) Iota(phi func(a []int) int64, e int) int64 {
	var v int64
	for t := range g.Order() {
		v += phi([]int{e, t})
	}
	return v
}

// endregion
