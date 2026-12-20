package dioph

// Equation is a polynomial equation p(a, x_1, ..., x_k) = 0 with integer
// coefficients and unknowns in N, given by k and a test of p = 0.
type Equation struct {
	Vars int
	Zero func(a int, x []int) bool
}

// Composites is a = (x_1 + 2)(x_2 + 2).
var Composites = Equation{2, func(a int, x []int) bool { return a == (x[0]+2)*(x[1]+2) }}

// NonSquares is (a - x_1^2 - x_2 - 1)^2 + ((x_1 + 1)^2 - a - x_3 - 1)^2 = 0.
var NonSquares = Equation{3, func(a int, x []int) bool {
	p := a - x[0]*x[0] - x[1] - 1
	q := (x[0]+1)*(x[0]+1) - a - x[2] - 1
	return p*p+q*q == 0
}}

// Search lists the a for which p(a, x) = 0 has a solution with all of a,
// x_1, ..., x_k at most h, for h = 0, 1, ..., H in turn, each a once, in the
// order found (alg:mrdp-search). With H unbounded it lists the whole set.
func Search(e Equation, H int) []int {
	seen := map[int]bool{}
	var out []int
	v := make([]int, e.Vars+1) // v[0] = a, v[1:] = x
	// region search
	for h := 0; h <= H; h++ {
		forTuples(v, h, 0, false, func() { // max(a, x) = h
			if !seen[v[0]] && e.Zero(v[0], v[1:]) {
				seen[v[0]] = true
				out = append(out, v[0])
			}
		})
	}
	// endregion search
	return out
}

// forTuples calls f on every tuple v with entries at most h and some entry
// equal to h, filling v from position i on.
func forTuples(v []int, h, i int, hit bool, f func()) {
	if i == len(v) {
		if hit {
			f()
		}
		return
	}
	for c := 0; c <= h; c++ {
		v[i] = c
		forTuples(v, h, i+1, hit || c == h, f)
	}
}
