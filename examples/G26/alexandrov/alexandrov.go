// Package alexandrov checks the numbers of G26 Chapter 7, on the
// Alexandrov-Fenchel inequality.
//
// PolygonForm gives the matrix of twice the mixed area on a class of polygons
// with fixed outer normals, and BoxForm gives the matrix M of Section 7.4 for
// the class of boxes in space. ScaledForm turns M into the symmetric matrix
// P^(-1/2) M P^(-1/2), which has the same eigenvalues as A = P^(-1) M, and
// SymEigen finds these eigenvalues by the Jacobi method. MixedDiscriminant
// and Permanent are exact for integer matrices. ExtensionRows counts the
// linear extensions of a small poset by the place of one element.
// HullVolume3 finds the volume of the convex hull of points in space.
package alexandrov

import (
	"math"
	"math/big"
	"sort"
)

// region polygonform
// PolygonForm returns the m x m matrix M with 2V(x, y) = x^T M y on the
// class of polygons whose outer normals have the angles phi[0] < ... <
// phi[m-1] (counterclockwise, each gap less than pi). Row i is the edge
// length of the facet with normal i, as a linear function of the numbers.
func PolygonForm(phi []float64) [][]float64 {
	m := len(phi)
	M := make([][]float64, m)
	for i := range M {
		M[i] = make([]float64, m)
	}
	for i := 0; i < m; i++ {
		j := (i + 1) % m
		th := phi[j] - phi[i]
		if j == 0 {
			th += 2 * math.Pi
		}
		// The facets i and j are neighbours at the angle th.
		M[i][j] += 1 / math.Sin(th)
		M[j][i] += 1 / math.Sin(th)
		M[i][i] -= math.Cos(th) / math.Sin(th)
		M[j][j] -= math.Cos(th) / math.Sin(th)
	}
	return M
}

// endregion

// region boxform
// BoxForm returns the 6 x 6 matrix M of Section 7.4 for the class of boxes
// in space, with C_3 the box of sides s[0], s[1], s[2] and the centre at 0.
// The normals are in the order e1, -e1, e2, -e2, e3, -e3. For neighbours,
// M_ij is the length of the common edge of C_3 divided by 2.
func BoxForm(s [3]float64) [][]float64 {
	M := make([][]float64, 6)
	for i := range M {
		M[i] = make([]float64, 6)
	}
	for i := 0; i < 6; i++ {
		for j := 0; j < 6; j++ {
			a, b := i/2, j/2
			if a == b {
				continue
			}
			c := 3 - a - b // the axis of the common edge
			M[i][j] = s[c] / 2
		}
	}
	return M
}

// endregion

// region scaled
// ScaledForm returns S = P^(-1/2) M P^(-1/2), where p_i = (Mh)_i / h_i
// for the vector h of the body C_3 (all h_i > 0). Then Ah = h for
// A = P^(-1) M, and S has the same eigenvalues as A.
func ScaledForm(M [][]float64, h []float64) [][]float64 {
	m := len(M)
	p := make([]float64, m)
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			p[i] += M[i][j] * h[j]
		}
		p[i] /= h[i]
	}
	S := make([][]float64, m)
	for i := range S {
		S[i] = make([]float64, m)
		for j := range S[i] {
			S[i][j] = M[i][j] / math.Sqrt(p[i]*p[j])
		}
	}
	return S
}

// endregion

// SymEigen returns the eigenvalues of a symmetric matrix, largest first, by
// the cyclic Jacobi method.
func SymEigen(a [][]float64) []float64 {
	n := len(a)
	A := make([][]float64, n)
	for i := range a {
		A[i] = append([]float64(nil), a[i]...)
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += A[i][j] * A[i][j]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if math.Abs(A[p][q]) < 1e-300 {
					continue
				}
				theta := (A[q][q] - A[p][p]) / (2 * A[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ {
					akp, akq := A[k][p], A[k][q]
					A[k][p] = c*akp - s*akq
					A[k][q] = s*akp + c*akq
				}
				for k := 0; k < n; k++ {
					apk, aqk := A[p][k], A[q][k]
					A[p][k] = c*apk - s*aqk
					A[q][k] = s*apk + c*aqk
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range ev {
		ev[i] = A[i][i]
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(ev)))
	return ev
}

// detInt returns the determinant of an integer matrix by the fraction-free
// elimination of Bareiss.
func detInt(a [][]*big.Int) *big.Int {
	n := len(a)
	A := make([][]*big.Int, n)
	for i := range a {
		A[i] = make([]*big.Int, n)
		for j := range a[i] {
			A[i][j] = new(big.Int).Set(a[i][j])
		}
	}
	sign := 1
	prev := big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if A[k][k].Sign() == 0 {
			r := k + 1
			for r < n && A[r][k].Sign() == 0 {
				r++
			}
			if r == n {
				return big.NewInt(0)
			}
			A[k], A[r] = A[r], A[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				x := new(big.Int).Mul(A[i][j], A[k][k])
				x.Sub(x, new(big.Int).Mul(A[i][k], A[k][j]))
				A[i][j] = x.Quo(x, prev)
			}
		}
		prev = A[k][k]
	}
	d := new(big.Int).Set(A[n-1][n-1])
	if sign < 0 {
		d.Neg(d)
	}
	return d
}

// region discriminant
// MixedDiscriminant returns D(A_1, ..., A_k) for k integer matrices of size
// k x k, exactly, by k! D = sum over nonempty J of (-1)^(k-|J|) det(sum of
// A_j for j in J).
func MixedDiscriminant(As [][][]int64) *big.Rat {
	k := len(As)
	total := new(big.Int)
	for J := 1; J < 1<<k; J++ {
		S := make([][]*big.Int, k)
		for r := 0; r < k; r++ {
			S[r] = make([]*big.Int, k)
			for c := 0; c < k; c++ {
				S[r][c] = new(big.Int)
			}
		}
		size := 0
		for j := 0; j < k; j++ {
			if J>>j&1 == 1 {
				size++
				for r := 0; r < k; r++ {
					for c := 0; c < k; c++ {
						S[r][c].Add(S[r][c], big.NewInt(As[j][r][c]))
					}
				}
			}
		}
		d := detInt(S)
		if (k-size)%2 == 1 {
			d.Neg(d)
		}
		total.Add(total, d)
	}
	fact := big.NewInt(1)
	for i := 2; i <= k; i++ {
		fact.Mul(fact, big.NewInt(int64(i)))
	}
	return new(big.Rat).SetFrac(total, fact)
}

// endregion

// Permanent returns the permanent of an integer square matrix, by the sum
// over all permutations.
func Permanent(a [][]int64) *big.Int {
	n := len(a)
	used := make([]bool, n)
	var rec func(r int) *big.Int
	rec = func(r int) *big.Int {
		if r == n {
			return big.NewInt(1)
		}
		s := new(big.Int)
		for c := 0; c < n; c++ {
			if !used[c] && a[r][c] != 0 {
				used[c] = true
				t := rec(r + 1)
				s.Add(s, t.Mul(t, big.NewInt(a[r][c])))
				used[c] = false
			}
		}
		return s
	}
	return rec(0)
}

// region extensions
// ExtensionRows counts the linear extensions of the poset on 0, ..., n-1
// with the relations less[k][0] < less[k][1]. It returns the total and the
// row N with N[i-1] the number of extensions that put z in place i.
func ExtensionRows(n int, less [][2]int, z int) (int64, []int64) {
	pred := make([]int, n) // pred[v]: the set of elements directly below v
	for _, r := range less {
		pred[r[1]] |= 1 << r[0]
	}
	full := 1<<n - 1
	// f[S]: the number of ways to list S first; g[S]: to list the rest last.
	f := make([]int64, 1<<n)
	g := make([]int64, 1<<n)
	f[0] = 1
	for S := 0; S <= full; S++ {
		if f[S] == 0 {
			continue
		}
		for v := 0; v < n; v++ {
			if S>>v&1 == 0 && pred[v]&^S == 0 {
				f[S|1<<v] += f[S]
			}
		}
	}
	g[full] = 1
	for S := full; S >= 0; S-- {
		for v := 0; v < n; v++ {
			if S>>v&1 == 0 && pred[v]&^S == 0 {
				g[S] += g[S|1<<v]
			}
		}
	}
	N := make([]int64, n)
	for S := 0; S <= full; S++ {
		if S>>z&1 == 0 && pred[z]&^S == 0 && f[S] > 0 {
			k := 0
			for v := 0; v < n; v++ {
				k += S >> v & 1
			}
			N[k] += f[S] * g[S|1<<z]
		}
	}
	return f[full], N
}

// endregion

type vec3 [3]float64

func sub3(a, b vec3) vec3 { return vec3{a[0] - b[0], a[1] - b[1], a[2] - b[2]} }
func dot3(a, b vec3) float64 {
	return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
}
func cross3(a, b vec3) vec3 {
	return vec3{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// region hull3
// HullVolume3 returns the volume of the convex hull of points in space. It
// finds each supporting plane through three of the points, and it adds
// h(u) area(F(u)) / 3 over these planes.
func HullVolume3(pts [][3]float64) float64 {
	const eps = 1e-9
	type plane struct {
		u vec3
		h float64
	}
	var planes []plane
	n := len(pts)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			for k := j + 1; k < n; k++ {
				u := cross3(sub3(pts[j], pts[i]), sub3(pts[k], pts[i]))
				l := math.Sqrt(dot3(u, u))
				if l < eps {
					continue
				}
				u = vec3{u[0] / l, u[1] / l, u[2] / l}
				h := dot3(u, pts[i])
				above, below := false, false
				for _, p := range pts {
					d := dot3(u, p) - h
					above = above || d > eps
					below = below || d < -eps
				}
				if above && below {
					continue
				}
				if above {
					u, h = vec3{-u[0], -u[1], -u[2]}, -h
				}
				dup := false
				for _, q := range planes {
					if dot3(sub3(q.u, u), sub3(q.u, u)) < eps && math.Abs(q.h-h) < eps {
						dup = true
					}
				}
				if !dup {
					planes = append(planes, plane{u, h})
				}
			}
		}
	}
	vol := 0.0
	for _, q := range planes {
		// An orthonormal pair e, f in the plane, and the facet in it.
		a := vec3{1, 0, 0}
		if math.Abs(q.u[0]) > 0.9 {
			a = vec3{0, 1, 0}
		}
		e := cross3(q.u, a)
		le := math.Sqrt(dot3(e, e))
		e = vec3{e[0] / le, e[1] / le, e[2] / le}
		f := cross3(q.u, e)
		var face [][2]float64
		for _, p := range pts {
			if math.Abs(dot3(q.u, p)-q.h) < 1e-7 {
				face = append(face, [2]float64{dot3(e, p), dot3(f, p)})
			}
		}
		vol += q.h * hullArea(face) / 3
	}
	return vol
}

// endregion

// hullArea returns the area of the convex hull of points in the plane.
func hullArea(P [][2]float64) float64 {
	P = append([][2]float64(nil), P...)
	sort.Slice(P, func(i, j int) bool {
		if P[i][0] != P[j][0] {
			return P[i][0] < P[j][0]
		}
		return P[i][1] < P[j][1]
	})
	if len(P) < 3 {
		return 0
	}
	cr := func(o, a, b [2]float64) float64 {
		return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
	}
	var H [][2]float64
	for pass := 0; pass < 2; pass++ {
		start := len(H)
		for _, p := range P {
			for len(H) >= start+2 && cr(H[len(H)-2], H[len(H)-1], p) <= 1e-12 {
				H = H[:len(H)-1]
			}
			H = append(H, p)
		}
		H = H[:len(H)-1]
		for i, j := 0, len(P)-1; i < j; i, j = i+1, j-1 {
			P[i], P[j] = P[j], P[i]
		}
	}
	a := 0.0
	for i := range H {
		j := (i + 1) % len(H)
		a += H[i][0]*H[j][1] - H[j][0]*H[i][1]
	}
	return math.Abs(a) / 2
}

// region cutcube
// CutCube returns the corners of Q = [0, 1]^3 and of L, the cube with the
// corner at 0 cut off by the plane x + y + z = c, for 0 < c <= 1.
func CutCube(c float64) (Q, L [][3]float64) {
	for i := 0; i < 8; i++ {
		x, y, z := float64(i&1), float64(i>>1&1), float64(i>>2&1)
		p := [3]float64{x, y, z}
		Q = append(Q, p)
		if i != 0 {
			L = append(L, p)
		}
	}
	L = append(L, [3]float64{c, 0, 0}, [3]float64{0, c, 0})
	L = append(L, [3]float64{0, 0, c})
	return Q, L
}

// MixedVolumes3 returns V(K, K, L) and V(K, L, L) from the volumes of
// aK + bL for (a, b) = (1, 0), (0, 1), (1, 1) and (2, 1).
func MixedVolumes3(K, L [][3]float64) (vKKL, vKLL float64) {
	sum := func(a, b float64) [][3]float64 {
		var S [][3]float64
		for _, p := range K {
			for _, q := range L {
				var v [3]float64
				for k := range v {
					v[k] = a*p[k] + b*q[k]
				}
				S = append(S, v)
			}
		}
		return S
	}
	vK, vL := HullVolume3(K), HullVolume3(L)
	// With B = V(K, K, L) and C = V(K, L, L): s = 3B + 3C, r = 12B + 6C.
	s := HullVolume3(sum(1, 1)) - vK - vL
	r := HullVolume3(sum(2, 1)) - 8*vK - vL
	vKKL = (r - 2*s) / 6
	vKLL = s/3 - vKKL
	return vKKL, vKLL
}

// endregion
