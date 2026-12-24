// Package spectrum computes values of the Lagrange spectrum from periodic
// continued fractions, the tree of the Markov triples, the arcs between the
// first multiples of a rotation and the least bound of the partial quotients
// for each denominator, for Chapter 2 of T8.
package spectrum

// region constant

// Constant returns d and s with 1/k(x) = sqrt(d)/s for each x whose partial
// quotients have the period c from some place on. Here d = t^2 - 4(-1)^len(c)
// with the trace t of the matrix of the period, and s is the least lower left
// entry of the matrices of the shifted periods.
func Constant(c []int64) (d, s int64) {
	for i := range c {
		// p, p1 and q, q1 are the rows of the product of the matrices.
		var p, p1, q, q1 int64 = 1, 0, 0, 1
		for j := range c {
			a := c[(i+j)%len(c)]
			p, p1, q, q1 = a*p+p1, p, a*q+q1, q
		}
		if i == 0 || q < s {
			s = q
		}
		d = (p + q1) * (p + q1)
	}
	if len(c)%2 == 0 {
		return d - 4, s
	}
	return d + 4, s
}

// endregion

// region tree

// Triple is a solution x <= y <= z of x^2 + y^2 + z^2 = 3xyz.
type Triple struct{ X, Y, Z int64 }

// Children returns the two neighbors of t with a larger largest entry. The
// triple t must be (1, 2, 5) or a triple above it in the tree.
func (t Triple) Children() [2]Triple {
	return [2]Triple{
		{t.X, t.Z, 3*t.X*t.Z - t.Y},
		{t.Y, t.Z, 3*t.Y*t.Z - t.X},
	}
}

// Triples returns the triples with largest entry at most bound, each once.
func Triples(bound int64) []Triple {
	var out []Triple
	for _, t := range []Triple{{1, 1, 1}, {1, 1, 2}} {
		if t.Z <= bound {
			out = append(out, t)
		}
	}
	stack := []Triple{{1, 2, 5}}
	for len(stack) > 0 {
		t := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if t.Z > bound {
			continue
		}
		c := t.Children()
		out, stack = append(out, t), append(stack, c[0], c[1])
	}
	return out
}

// endregion

// region arcs

// Arc is a length, in units of 1/Q, with the number of arcs of this length.
type Arc struct{ Length, Count int64 }

// Arcs returns the arcs between the points k*P/Q modulo 1 for 0 <= k < n, in
// the order of the table of the three-distance theorem. It needs 2 <= n <= Q
// and P/Q in lowest terms.
func Arcs(P, Q, n int64) [3]Arc {
	r, s := int64(1), int64(1)
	for m := int64(2); m < n; m++ {
		if m*P%Q < r*P%Q {
			r = m
		}
		if m*P%Q > s*P%Q {
			s = m
		}
	}
	alpha, beta := r*P%Q, Q-s*P%Q
	return [3]Arc{{alpha, n - r}, {beta, n - s}, {alpha + beta, r + s - n}}
}

// endregion

// region zaremba

// Bound returns the least number b such that some fraction a/q in lowest terms
// with 0 < a < q has all partial quotients after a_0 at most b. The last
// partial quotient is at least 2. It needs q >= 2.
func Bound(q int64) int64 {
	best := q
	for a := int64(1); a < q; a++ {
		x, y, top := q, a, int64(0)
		for y > 0 {
			top = max(top, x/y)
			x, y = y, x%y
		}
		if x == 1 && top < best {
			best = top
		}
	}
	return best
}

// endregion
