// Package discrepancy colors the points of a set system red (+1) and blue (-1) so that every set is nearly
// balanced, as in D4, Chapter 10: a random coloring, the box search behind the partial coloring lemma, the floating
// coloring of Beck and Fiala, a greedy coloring and a simple form of the walk of Lovett and Meka.
package discrepancy

import (
	"errors"
	"math"
	"math/rand/v2"
)

// System is a list of sets of the points 0, ..., N-1. A set may be empty, and two sets may be equal.
type System struct {
	N    int
	Sets [][]int
}

// SetSum returns x(S), the sum of x[j] over the points j of S.
func SetSum(set []int, x []int) int {
	s := 0
	for _, j := range set {
		s += x[j]
	}
	return s
}

// Disc returns the largest |x(S)| over the sets of s, for a coloring or a partial coloring x. A system with no
// sets gives 0.
func (s *System) Disc(x []int) int {
	d := 0
	for _, set := range s.Sets {
		if v := abs(SetSum(set, x)); v > d {
			d = v
		}
	}
	return d
}

// MaxDegree returns t, the largest number of sets that contain one point (0 for a system with no points).
func (s *System) MaxDegree() int {
	deg := make([]int, s.N)
	t := 0
	for _, set := range s.Sets {
		for _, j := range set {
			deg[j]++
			if deg[j] > t {
				t = deg[j]
			}
		}
	}
	return t
}

// RandomSystem returns m sets of n points, where each point lies in each set with probability p, independently.
// Negative m or n count as 0, and p is clamped to [0, 1].
func RandomSystem(m, n int, p float64, rng *rand.Rand) *System {
	m, n = max(m, 0), max(n, 0)
	s := &System{N: n, Sets: make([][]int, m)}
	for i := range s.Sets {
		s.Sets[i] = []int{}
		for j := 0; j < n; j++ {
			if rng.Float64() < p {
				s.Sets[i] = append(s.Sets[i], j)
			}
		}
	}
	return s
}

// RandomBound returns sqrt(2 n ln(2m)), the bound of thm:dsc-random for m >= 1 sets of n points. It returns 0
// when m < 1 or n < 1, since then every set sum is 0.
func RandomBound(n, m int) float64 {
	if m < 1 || n < 1 {
		return 0
	}
	return math.Sqrt(2 * float64(n) * math.Log(2*float64(m)))
}

// RandomColoring returns a uniform random coloring of n points (empty for n <= 0).
func RandomColoring(n int, rng *rand.Rand) []int {
	x := make([]int, max(n, 0))
	for j := range x {
		x[j] = 2*rng.IntN(2) - 1
	}
	return x
}

// ColorRandom draws random colorings until every set sum is at most RandomBound, as alg:dsc-random does. It
// gives up after tries draws and then returns the last coloring (nil for tries <= 0) and false.
func ColorRandom(s *System, tries int, rng *rand.Rand) ([]int, bool) {
	bound := RandomBound(s.N, len(s.Sets))
	var x []int
	// region random
	for k := 0; k < tries; k++ {
		x = RandomColoring(s.N, rng)
		if float64(s.Disc(x)) <= bound {
			return x, true
		}
	}
	// endregion
	return x, false
}

// Sylvester returns the Sylvester matrix of order 2^k, with H_1 = (1) and H_2m = (H H; H -H). It returns nil for
// k < 0 or k > 12.
func Sylvester(k int) [][]int {
	if k < 0 || k > 12 {
		return nil
	}
	h := [][]int{{1}}
	for ; k > 0; k-- {
		m := len(h)
		g := make([][]int, 2*m)
		for i := range g {
			g[i] = make([]int, 2*m)
			for j := range g[i] {
				v := h[i%m][j%m]
				if i >= m && j >= m {
					v = -v
				}
				g[i][j] = v
			}
		}
		h = g
	}
	return h
}

// HadamardSystem returns the sets {j : H_ij = 1}, one for each row i of a square matrix of signs.
func HadamardSystem(h [][]int) *System {
	s := &System{N: len(h), Sets: make([][]int, len(h))}
	for i, row := range h {
		s.Sets[i] = []int{}
		for j, v := range row {
			if v == 1 {
				s.Sets[i] = append(s.Sets[i], j)
			}
		}
	}
	return s
}

// coloring returns the coloring of n points whose point j is +1 when bit j of c is 1.
func coloring(c uint32, n int) []int {
	x := make([]int, n)
	for j := range x {
		x[j] = int(c>>j&1)*2 - 1
	}
	return x
}

// ErrInvalid reports a system with N < 0 or with a point of a set outside 0, ..., N-1.
var ErrInvalid = errors.New("discrepancy: invalid system")

// Valid returns ErrInvalid when N < 0 or a set has a point outside 0, ..., N-1, and nil otherwise.
func (s *System) Valid() error {
	if s.N < 0 {
		return ErrInvalid
	}
	for _, set := range s.Sets {
		for _, j := range set {
			if j < 0 || j >= s.N {
				return ErrInvalid
			}
		}
	}
	return nil
}

// ErrTooLarge reports a system with too many points for an exhaustive search.
var ErrTooLarge = errors.New("discrepancy: too many points for an exhaustive search")

// ExactDisc returns the discrepancy of s and a coloring that attains it, by a search of all 2^N colorings. It
// returns ErrInvalid for an invalid system and ErrTooLarge for N > 24.
func ExactDisc(s *System) (int, []int, error) {
	if err := s.Valid(); err != nil {
		return 0, nil, err
	}
	if s.N > 24 {
		return 0, nil, ErrTooLarge
	}
	best, arg := math.MaxInt, []int(nil)
	for c := uint32(0); c < 1<<s.N; c++ {
		x := coloring(c, s.N)
		if d := s.Disc(x); d < best {
			best, arg = d, x
		}
	}
	return best, arg, nil
}

// PartialSearch follows the proof of thm:dsc-partial-coloring, as alg:dsc-partial-search does. It puts each of
// the 2^N colorings into the box of its set sums, with boxes of width 2 delta centered at the multiples of
// 2 delta. In a box with the most colorings it takes the first coloring and the coloring farthest from it in
// Hamming distance, and it returns their half difference, a partial coloring y with |y(S)| < delta for every set.
// With one coloring in that box (N = 0, or a box of one) y is 0. It returns ErrInvalid for an invalid system,
// ErrTooLarge for N > 20 and an error for delta <= 0.
func PartialSearch(s *System, delta float64) ([]int, error) {
	if err := s.Valid(); err != nil {
		return nil, err
	}
	if s.N > 20 {
		return nil, ErrTooLarge
	}
	if !(delta > 0) {
		return nil, errors.New("discrepancy: delta must be positive")
	}
	type key string
	boxes := make(map[key][]uint32)
	var bigK key
	// region partial
	for c := uint32(0); c < 1<<s.N; c++ {
		x := coloring(c, s.N)
		b := make([]byte, 0, 4*len(s.Sets))
		for _, set := range s.Sets {
			v := int32(math.Floor(float64(SetSum(set, x))/(2*delta) + 0.5))
			b = append(b, byte(v), byte(v>>8), byte(v>>16), byte(v>>24))
		}
		k := key(b)
		boxes[k] = append(boxes[k], c)
		if len(boxes[k]) > len(boxes[bigK]) {
			bigK = k
		}
	}
	box := boxes[bigK]
	c1, c2 := box[0], box[0]
	for _, c := range box {
		if dist(c, c1) > dist(c2, c1) {
			c2 = c
		}
	}
	// endregion
	x1, x2 := coloring(c1, s.N), coloring(c2, s.N)
	y := make([]int, s.N)
	for j := range y {
		y[j] = (x1[j] - x2[j]) / 2
	}
	return y, nil
}

func dist(a, b uint32) int {
	d := 0
	for c := a ^ b; c != 0; c &= c - 1 {
		d++
	}
	return d
}

// kernel returns a nonzero vector y of length p with a y = 0, for a matrix a with fewer than p rows of length p.
// It brings a copy of a to reduced row echelon form with partial pivoting, and sets the first free unknown to 1.
func kernel(a [][]float64, p int) []float64 {
	const eps = 1e-9
	r := make([][]float64, len(a))
	for i := range a {
		r[i] = append([]float64(nil), a[i]...)
	}
	pivotOf := make([]int, 0, len(r)) // the pivot column of each row of the echelon form
	isPivot := make([]bool, p)
	row := 0
	for col := 0; col < p && row < len(r); col++ {
		best := row
		for i := row + 1; i < len(r); i++ {
			if math.Abs(r[i][col]) > math.Abs(r[best][col]) {
				best = i
			}
		}
		if math.Abs(r[best][col]) < eps {
			continue
		}
		r[row], r[best] = r[best], r[row]
		piv := r[row][col]
		for k := range r[row] {
			r[row][k] /= piv
		}
		for i := range r {
			if i != row && r[i][col] != 0 {
				f := r[i][col]
				for k := range r[i] {
					r[i][k] -= f * r[row][k]
				}
			}
		}
		pivotOf = append(pivotOf, col)
		isPivot[col] = true
		row++
	}
	free := 0
	for isPivot[free] {
		free++
	}
	y := make([]float64, p)
	y[free] = 1
	for i, col := range pivotOf {
		y[col] = -r[i][free]
	}
	return y
}

// BeckFiala returns a coloring with every set sum at most 2t - 1, where t >= 1 is the largest number of sets that
// contain one point, by the floating coloring of thm:dsc-beck-fiala (alg:dsc-beck-fiala). A set is active while
// more than t of its points float. Each move goes along a vector of the kernel of the active sets, restricted to
// the floating points, until one more point reaches +1 or -1; so there are at most N moves. It panics with
// ErrInvalid for an invalid system.
func BeckFiala(s *System) []int {
	if err := s.Valid(); err != nil {
		panic(err)
	}
	n, t := s.N, s.MaxDegree()
	x := make([]float64, n)
	fixed := make([]bool, n)
	for left := n; left > 0; left-- {
		var fl []int // the floating points
		pos := make([]int, n)
		for j := 0; j < n; j++ {
			if !fixed[j] {
				pos[j] = len(fl)
				fl = append(fl, j)
			}
		}
		// region beckfiala
		var rows [][]float64
		for _, set := range s.Sets {
			row := make([]float64, len(fl))
			k := 0
			for _, j := range set {
				if !fixed[j] {
					row[pos[j]] = 1
					k++
				}
			}
			if k > t {
				rows = append(rows, row)
			}
		}
		y := kernel(rows, len(fl))
		step, hit := math.Inf(1), -1
		for k, j := range fl {
			if y[k] > 1e-12 && (1-x[j])/y[k] < step {
				step, hit = (1-x[j])/y[k], j
			} else if y[k] < -1e-12 && (-1-x[j])/y[k] < step {
				step, hit = (-1-x[j])/y[k], j
			}
		}
		for k, j := range fl {
			x[j] += step * y[k]
		}
		// endregion
		x[hit] = math.Copysign(1, x[hit])
		fixed[hit] = true
		for _, j := range fl {
			if !fixed[j] && math.Abs(x[j]) > 1-1e-9 {
				x[j] = math.Copysign(1, x[j])
				fixed[j] = true
				left--
			}
		}
	}
	out := make([]int, n)
	for j := range out {
		out[j] = 1
		if x[j] < 0 {
			out[j] = -1
		}
	}
	return out
}

// Greedy colors the points in the order 0, ..., N-1. Each point takes the color that makes the sum of the squares
// of the set sums smaller; for a tie it takes +1. It panics with ErrInvalid for an invalid system.
func Greedy(s *System) []int {
	if err := s.Valid(); err != nil {
		panic(err)
	}
	in := make([][]int, s.N) // the sets that contain each point
	for i, set := range s.Sets {
		for _, j := range set {
			in[j] = append(in[j], i)
		}
	}
	sums := make([]int, len(s.Sets))
	x := make([]int, s.N)
	for j := range x {
		score := 0
		for _, i := range in[j] {
			score += sums[i]
		}
		x[j] = 1
		if score > 0 {
			x[j] = -1
		}
		for _, i := range in[j] {
			sums[i] += x[j]
		}
	}
	return x
}

// Walk runs a simple form of the walk of Lovett and Meka (alg:dsc-walk). It starts at x = 0 and takes Gaussian
// steps of size gamma in the subspace orthogonal to the frozen points and to the tight sets. A point freezes when
// it reaches +1 or -1, and a set becomes tight when |x(S)| reaches its bound, which starts at delta. A step that
// would leave the polytope stops on its boundary. When the walk stops at a vertex of the polytope before every
// point is frozen, all bounds rise by delta and no set is tight. It returns the coloring, the last bound and
// true, or false when the system is invalid, delta or gamma is not positive, or maxSteps steps are not enough.
func Walk(s *System, delta, gamma float64, rng *rand.Rand, maxSteps int) ([]int, float64, bool) {
	if s.Valid() != nil || !(delta > 0) || !(gamma > 0) {
		return nil, 0, false
	}
	n, m := s.N, len(s.Sets)
	x := make([]float64, n)
	frozen := make([]bool, n)
	tight := make([]bool, m)
	bound := delta
	var basis [][]float64 // an orthonormal basis of the span of the constraints
	add := func(v []float64) {
		for pass := 0; pass < 2; pass++ {
			for _, q := range basis {
				d := dot(q, v)
				for k := range v {
					v[k] -= d * q[k]
				}
			}
		}
		if nv := math.Sqrt(dot(v, v)); nv > 1e-9 {
			for k := range v {
				v[k] /= nv
			}
			basis = append(basis, v)
		}
	}
	indicator := func(set []int) []float64 {
		v := make([]float64, n)
		for _, j := range set {
			v[j] = 1
		}
		return v
	}
	left := n
	for step := 0; step < maxSteps; step++ {
		if left == 0 {
			return signs(x), bound, true
		}
		if len(basis) == n { // a vertex: release the sets
			bound += delta
			clear(tight)
			basis = basis[:0]
			for j := range frozen {
				if frozen[j] {
					e := make([]float64, n)
					e[j] = 1
					add(e)
				}
			}
		}
		// region walk
		u := make([]float64, n)
		for k := range u {
			u[k] = rng.NormFloat64()
		}
		for _, q := range basis {
			d := dot(q, u)
			for k := range u {
				u[k] -= d * q[k]
			}
		}
		tau := 1.0
		for j := range u {
			u[j] *= gamma
			if !frozen[j] && u[j] != 0 {
				tau = min(tau, (math.Copysign(1, u[j])-x[j])/u[j])
			}
		}
		for i, set := range s.Sets {
			if d := sumF(set, u); !tight[i] && d != 0 {
				tau = min(tau, (math.Copysign(bound, d)-sumF(set, x))/d)
			}
		}
		for j := range x {
			x[j] += tau * u[j]
		}
		// endregion
		for j := range x {
			if !frozen[j] && math.Abs(x[j]) >= 1-1e-9 {
				x[j] = math.Copysign(1, x[j])
				frozen[j] = true
				left--
				e := make([]float64, n)
				e[j] = 1
				add(e)
			}
		}
		for i, set := range s.Sets {
			if !tight[i] && math.Abs(sumF(set, x)) >= bound-1e-9 {
				tight[i] = true
				add(indicator(set))
			}
		}
	}
	if left == 0 {
		return signs(x), bound, true
	}
	return signs(x), bound, false
}

func dot(a, b []float64) float64 {
	s := 0.0
	for k := range a {
		s += a[k] * b[k]
	}
	return s
}

func sumF(set []int, x []float64) float64 {
	s := 0.0
	for _, j := range set {
		s += x[j]
	}
	return s
}

func signs(x []float64) []int {
	out := make([]int, len(x))
	for j, v := range x {
		out[j] = 1
		if v < 0 {
			out[j] = -1
		}
	}
	return out
}

// Progressions returns the arithmetic progressions {a, a+d, ..., a+(k-1)d} in the points 0, ..., n-1, each as a
// set: the n one-point sets once, and every progression with k >= 2 points and step d >= 1.
func Progressions(n int) *System {
	s := &System{N: max(n, 0)}
	for a := 0; a < n; a++ {
		s.Sets = append(s.Sets, []int{a})
	}
	for d := 1; d < n; d++ {
		for a := 0; a+d < n; a++ {
			for last := a + d; last < n; last += d {
				var set []int
				for j := a; j <= last; j += d {
					set = append(set, j)
				}
				s.Sets = append(s.Sets, set)
			}
		}
	}
	return s
}

func abs(v int) int {
	if v < 0 {
		return -v
	}
	return v
}
