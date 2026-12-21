// Package chartab computes the character table of a finite group of permutations by the Burnside-Dixon algorithm:
// the common eigenvectors of the class matrices, found modulo a prime, give the central characters, and the values
// are lifted to exact numbers of Q(zeta_e), where e is the exponent of the group. It also checks a table: both
// orthogonality relations, the degrees that divide |G|, and the sum of their squares.
package chartab

import (
	"fmt"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A8/characters"
)

// This file serves A8, Chapter 4, "Character tables".

// Constants are the class algebra constants a[i][j][k]: the number of pairs (x, y) with x in the class i, y in the
// class j and xy = z, for the fixed element z = Rep[k] of the class k. So z_i z_j = sum over k of a[i][j][k] z_k.
func Constants(cl characters.Classes) [][][]int64 {
	r := len(cl.Rep)
	a := make([][][]int64, r)
	for i := range a {
		a[i] = make([][]int64, r)
		for j := range a[i] {
			a[i][j] = make([]int64, r)
		}
	}
	// region constants
	for x := range cl.G.Elems {
		for y := range cl.G.Elems {
			z := cl.G.Table[x][y]
			if k := cl.Of[z]; cl.Rep[k] == z {
				a[cl.Of[x]][cl.Of[y]][k]++
			}
		}
	}
	// endregion
	return a
}

// Exponent is the least common multiple of the orders of the elements of the group of cl.
func Exponent(cl characters.Classes) int {
	e := 1
	for _, x := range cl.Rep {
		n, y := 1, x
		for y != 0 {
			y, n = cl.G.Table[x][y], n+1
		}
		e = e / gcd(e, n) * n
	}
	return e
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Prime is the least prime p with p = 1 modulo e and p^2 > 4n, so that p > 2 sqrt(n).
func Prime(e, n int) int64 {
	for p := e + 1; ; p += e {
		if p*p > 4*n && isPrime(p) {
			return int64(p)
		}
	}
}

func isPrime(n int) bool {
	if n < 2 {
		return false
	}
	for d := 2; d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

func mod(x, p int64) int64 {
	x %= p
	if x < 0 {
		x += p
	}
	return x
}

func power(b, k, p int64) int64 {
	r, b := int64(1), mod(b, p)
	for ; k > 0; k >>= 1 {
		if k&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
	}
	return r
}

func inverse(a, p int64) int64 { return power(a, p-2, p) }

// nullspace is a basis of the solutions x of A x = 0 over F_p, for a matrix A with n columns.
func nullspace(A [][]int64, n int, p int64) [][]int64 {
	A = append([][]int64(nil), A...)
	var pivots []int
	row := 0
	for c := 0; c < n && row < len(A); c++ {
		k := row
		for k < len(A) && A[k][c] == 0 {
			k++
		}
		if k == len(A) {
			continue
		}
		A[row], A[k] = A[k], A[row]
		iv := inverse(A[row][c], p)
		r := make([]int64, n)
		for j := range r {
			r[j] = A[row][j] * iv % p
		}
		A[row] = r
		for i := range A {
			if i != row && A[i][c] != 0 {
				f, s := A[i][c], make([]int64, n)
				for j := range s {
					s[j] = mod(A[i][j]-f*r[j], p)
				}
				A[i] = s
			}
		}
		pivots, row = append(pivots, c), row+1
	}
	var out [][]int64
	for f := 0; f < n; f++ {
		if contains(pivots, f) {
			continue
		}
		v := make([]int64, n)
		v[f] = 1
		for i, c := range pivots {
			v[c] = mod(-A[i][f], p)
		}
		out = append(out, v)
	}
	return out
}

func contains(xs []int, x int) bool {
	for _, y := range xs {
		if y == x {
			return true
		}
	}
	return false
}

// eigenspace is a basis of the vectors v in the span of B with M v = lambda v over F_p.
func eigenspace(M [][]int64, B [][]int64, lambda, p int64) [][]int64 {
	r := len(M)
	A := make([][]int64, r)
	for j := range A {
		A[j] = make([]int64, len(B))
		for t, b := range B {
			s := -lambda * b[j]
			for k := range b {
				s += M[j][k] * b[k]
			}
			A[j][t] = mod(s, p)
		}
	}
	var out [][]int64
	for _, c := range nullspace(A, len(B), p) {
		v := make([]int64, r)
		for t, b := range B {
			for j := range v {
				v[j] = mod(v[j]+c[t]*b[j], p)
			}
		}
		out = append(out, v)
	}
	return out
}

// Eigenvectors splits F_p^r into the common eigenspaces of the class matrices M_i, with (M_i)[j][k] = a[i][j][k].
// It returns one vector for each space, scaled so that its entry at the class of 1 is 1, and fails unless all the
// spaces are lines.
func Eigenvectors(a [][][]int64, p int64) ([][]int64, error) {
	r := len(a)
	// region dixon
	start := make([][]int64, r)
	for k := range start {
		start[k] = make([]int64, r)
		start[k][k] = 1
	}
	spaces := [][][]int64{start}
	for i := 1; i < r; i++ {
		var next [][][]int64
		for _, B := range spaces {
			if len(B) == 1 {
				next = append(next, B)
				continue
			}
			for lambda := int64(0); lambda < p; lambda++ {
				if E := eigenspace(a[i], B, lambda, p); len(E) > 0 {
					next = append(next, E)
				}
			}
		}
		spaces = next
	}
	// endregion
	if len(spaces) != r {
		return nil, fmt.Errorf("%d common eigenspaces for %d classes", len(spaces), r)
	}
	out := make([][]int64, r)
	for n, B := range spaces {
		if len(B) != 1 || B[0][0] == 0 {
			return nil, fmt.Errorf("the common eigenspace %d is not a line", n)
		}
		iv := inverse(B[0][0], p)
		out[n] = make([]int64, r)
		for k, x := range B[0] {
			out[n][k] = x * iv % p
		}
	}
	return out, nil
}

// rootOfUnity is an element of order e in F_p, for e dividing p - 1.
func rootOfUnity(e int, p int64) int64 {
	for g := int64(2); g < p; g++ {
		z := power(g, (p-1)/int64(e), p)
		ok := true
		for q := 2; q <= e; q++ {
			if e%q == 0 && isPrime(q) && power(z, int64(e/q), p) == 1 {
				ok = false
			}
		}
		if ok {
			return z
		}
	}
	return 0
}

// Table is the character table of the group of cl by the Burnside-Dixon algorithm. Row n is an irreducible
// character, column k its value at the class k, as an exact number of Q(zeta_e) for the exponent e. The rows are
// sorted by degree.
func Table(cl characters.Classes) ([][]characters.Cyc, error) {
	G, r := cl.G, len(cl.Rep)
	order := int64(len(G.Elems))
	e := Exponent(cl)
	p := Prime(e, len(G.Elems))
	W, err := Eigenvectors(Constants(cl), p)
	if err != nil {
		return nil, err
	}
	inv := make([]int, r)   // inv[k] is the class of the inverses of the class k
	pow := make([][]int, r) // pow[k][l] is the class of g^l for g = Rep[k]
	for k, x := range cl.Rep {
		y := 0
		for l := 0; l < e; l++ {
			pow[k] = append(pow[k], cl.Of[y])
			y = G.Table[x][y]
		}
		inv[k] = pow[k][e-1]
	}
	z := rootOfUnity(e, p)
	T := make([][]characters.Cyc, r)
	for n, w := range W {
		// region values
		s := int64(0)
		for k := range w {
			s = mod(s+w[k]*w[inv[k]]%p*inverse(int64(cl.Size[k]), p), p)
		}
		d2 := order % p * inverse(s, p) % p
		d := int64(1)
		for d < p && d*d%p != d2 {
			d++
		}
		x := make([]int64, r) // chi(Rep[k]) modulo p
		for k := range x {
			x[k] = d * w[k] % p * inverse(int64(cl.Size[k]), p) % p
		}
		for k := range x {
			v := characters.Int(e, 0)
			for t := 0; t < e; t++ {
				m := int64(0)
				for l := 0; l < e; l++ {
					m = mod(m+x[pow[k][l]]*power(z, int64((e-t)*l%e), p), p)
				}
				m = m * inverse(int64(e), p) % p
				v.C[t].SetInt64(m)
			}
			T[n] = append(T[n], v)
		}
		// endregion
		if d*d > order {
			return nil, fmt.Errorf("no degree for the eigenvector %d", n)
		}
	}
	sort.SliceStable(T, func(i, j int) bool { return T[i][0].C[0].Cmp(T[j][0].C[0]) < 0 })
	return T, nil
}

// Check tests a character table T of the group of cl: the rows are orthonormal, the columns are orthogonal with
// the sum |C_G(g)| = |G|/|C| at the class C of g, each degree is an integer that divides |G|, and the squares of the
// degrees add up to |G|.
func Check(cl characters.Classes, T [][]characters.Cyc) error {
	n, r := len(cl.G.Elems), len(cl.Rep)
	if len(T) != r {
		return fmt.Errorf("%d rows for %d classes", len(T), r)
	}
	m := T[0][0].M
	// region check
	for i := range T {
		for j := range T {
			want := characters.Int(m, 0)
			if i == j {
				want = characters.Int(m, 1)
			}
			if !characters.Equal(characters.Inner(cl, T[i], T[j]), want) {
				return fmt.Errorf("the rows %d and %d are not orthonormal", i, j)
			}
		}
	}
	for c := range r {
		for d := range r {
			s, want := characters.Int(m, 0), characters.Int(m, 0)
			for _, chi := range T {
				s = s.Add(chi[c].Mul(chi[d].Conj()))
			}
			if c == d {
				want = characters.Int(m, int64(n/cl.Size[c]))
			}
			if !characters.Equal(s, want) {
				return fmt.Errorf("the columns %d and %d fail column orthogonality", c, d)
			}
		}
	}
	sum := int64(0)
	for _, chi := range T {
		q, ok := chi[cl.Of[0]].Rational()
		if !ok || !q.IsInt() || q.Sign() <= 0 || int64(n)%q.Num().Int64() != 0 {
			return fmt.Errorf("the degree %v does not divide %d", chi[cl.Of[0]].C, n)
		}
		sum += q.Num().Int64() * q.Num().Int64()
	}
	if sum != int64(n) {
		return fmt.Errorf("the squares of the degrees add up to %d, not %d", sum, n)
	}
	// endregion
	return nil
}

// Degrees is the list of the degrees chi(1) of the rows of T.
func Degrees(cl characters.Classes, T [][]characters.Cyc) []int64 {
	var out []int64
	for _, chi := range T {
		q, _ := chi[cl.Of[0]].Rational()
		out = append(out, q.Num().Int64())
	}
	return out
}

// CommutingPairs is the number of pairs (x, y) of elements of the group of cl with xy = yx.
func CommutingPairs(cl characters.Classes) int {
	n := 0
	for x := range cl.G.Elems {
		for y := range cl.G.Elems {
			if cl.G.Table[x][y] == cl.G.Table[y][x] {
				n++
			}
		}
	}
	return n
}
