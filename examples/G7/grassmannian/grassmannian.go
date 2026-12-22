// Package grassmannian computes with the lines of projective space over a prime
// field: Plücker coordinates, and the lines that meet four given lines. It goes
// with Chapter 10 of volume G7, Algebraic Varieties.
package grassmannian

import "math/rand/v2"

// A Vec is a vector in F_p^4. If it is not 0, it is a point of space.
type Vec [4]int

// A Plucker is a vector of the numbers p01, p02, p03, p12, p13, p23.
type Plucker [6]int

// pairs lists the index pairs of the coordinates of a Plucker.
var pairs = [6][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}

// sign holds the signs in the form Q: coordinate n stands with coordinate 5-n.
var sign = [6]int{1, -1, 1, 1, -1, 1}

// mod returns the residue of a modulo p in 0, ..., p-1.
func mod(a, p int) int { return (a%p + p) % p }

// inverse returns the inverse of a modulo the prime p, for a not 0 modulo p.
func inverse(a, p int) int {
	r, e := 1, p-2
	for a = mod(a, p); e > 0; e /= 2 {
		if e%2 == 1 {
			r = r * a % p
		}
		a = a * a % p
	}
	return r
}

// Join returns the Plücker coordinates of the pair u, v. They are all 0 if u
// and v are linearly dependent.
func Join(u, v Vec, p int) Plucker {
	var q Plucker
	for n, ij := range pairs {
		q[n] = mod(u[ij[0]]*v[ij[1]]-u[ij[1]]*v[ij[0]], p)
	}
	return q
}

// B returns the bilinear form of the Klein quadric. It is 0 for two lines if
// and only if they meet or are equal.
func B(a, b Plucker, p int) int {
	s := 0
	for n := range a {
		s += sign[n] * a[n] * b[5-n]
	}
	return mod(s, p)
}

// Q returns the value of the Plücker relation p01p23 - p02p13 + p03p12.
func Q(a Plucker, p int) int {
	return mod(a[0]*a[5]-a[1]*a[4]+a[2]*a[3], p)
}

// at returns p_ij for all i and j, with p_ji = -p_ij and p_ii = 0.
func at(q Plucker, i, j int) int {
	for n, ab := range pairs {
		switch ab {
		case [2]int{i, j}:
			return q[n]
		case [2]int{j, i}:
			return -q[n]
		}
	}
	return 0
}

// Line returns two points that span the line with the coordinates q. The
// result ok is false if there is no such line.
func Line(q Plucker, p int) (u, v Vec, ok bool) {
	// region line
	if Q(q, p) != 0 {
		return u, v, false
	}
	for n, ab := range pairs {
		if q[n] == 0 {
			continue
		}
		for i := range 4 {
			u[i] = mod(at(q, ab[0], i), p)
			v[i] = mod(at(q, ab[1], i), p)
		}
		return u, v, true
	}
	return u, v, false // all six numbers are 0
	// endregion
}

// Normalize scales q so that its first coordinate that is not 0 becomes 1.
func Normalize(q Plucker, p int) Plucker {
	for _, a := range q {
		if a != 0 {
			c := inverse(a, p)
			for n := range q {
				q[n] = q[n] * c % p
			}
			return q
		}
	}
	return q
}

// Transversals returns the lines over F_p that meet the four lines ls. The
// result infinite is true if there are infinitely many over an algebraic
// closure of F_p, and then no lines are returned.
func Transversals(ls [4]Plucker, p int) (lines []Plucker, infinite bool) {
	ker := orthogonal(ls[:], p)
	if len(ker) > 2 {
		return nil, true
	}
	m, n := ker[0], ker[1]
	a, b, c := Q(m, p), B(m, n, p), Q(n, p)
	if a == 0 && b == 0 && c == 0 {
		return nil, true
	}
	if a == 0 { // the point [1 : 0]
		lines = append(lines, Normalize(m, p))
	}
	for s := range p { // the points [s : 1]
		if (a*s*s+b*s+c)%p == 0 {
			var q Plucker
			for i := range q {
				q[i] = (s*m[i] + n[i]) % p
			}
			lines = append(lines, Normalize(q, p))
		}
	}
	return lines, false
}

// orthogonal returns a basis of the vectors x with B(l, x) = 0 for all l in ls.
func orthogonal(ls []Plucker, p int) []Plucker {
	var rows []Plucker // the coefficients of the forms B(l, x)
	for _, l := range ls {
		var r Plucker
		for n := range r {
			r[n] = mod(sign[n]*l[5-n], p)
		}
		rows = append(rows, r)
	}
	var pivots []int
	for col := range 6 {
		k := len(pivots)
		i := k
		for i < len(rows) && rows[i][col] == 0 {
			i++
		}
		if i == len(rows) {
			continue
		}
		rows[k], rows[i] = rows[i], rows[k]
		c := inverse(rows[k][col], p)
		for j := range 6 {
			rows[k][j] = rows[k][j] * c % p
		}
		for i := range rows {
			if f := rows[i][col]; i != k && f != 0 {
				for j := range 6 {
					rows[i][j] = mod(rows[i][j]-f*rows[k][j], p)
				}
			}
		}
		pivots = append(pivots, col)
	}
	var basis []Plucker
	for col := range 6 {
		var x Plucker
		x[col] = 1
		for k, c := range pivots {
			if c == col {
				x[col] = 0 // a pivot column gives no basis vector
				break
			}
			x[c] = mod(-rows[k][col], p)
		}
		if x[col] == 1 {
			basis = append(basis, x)
		}
	}
	return basis
}

// Points returns the points of space over F_p, scaled so that the first
// coordinate that is not 0 is 1.
func Points(p int) []Vec {
	var out []Vec
	for n := range p * p * p * p {
		x := Vec{n / (p * p * p), n / (p * p) % p, n / p % p, n % p}
		for _, a := range x {
			if a != 0 {
				if a == 1 {
					out = append(out, x)
				}
				break
			}
		}
	}
	return out
}

// Lines returns all lines of space over F_p. It joins all pairs of points.
func Lines(p int) []Plucker {
	seen := map[Plucker]bool{}
	var out []Plucker
	pts := Points(p)
	for i, u := range pts {
		for _, v := range pts[:i] {
			if q := Normalize(Join(u, v, p), p); !seen[q] {
				seen[q] = true
				out = append(out, q)
			}
		}
	}
	return out
}

// Model returns the lines u = 0, v = 0, u = v and u = Av, where A has the rows
// (a, b) and (c, d).
func Model(a, b, c, d, p int) [4]Plucker {
	return [4]Plucker{
		Join(Vec{0, 0, 1, 0}, Vec{0, 0, 0, 1}, p),
		Join(Vec{1, 0, 0, 0}, Vec{0, 1, 0, 0}, p),
		Join(Vec{1, 0, 1, 0}, Vec{0, 1, 0, 1}, p),
		Join(Vec{a, c, 1, 0}, Vec{b, d, 0, 1}, p),
	}
}

// A Tally counts problems with four lines by the number of the common
// transversals over F_p.
type Tally struct{ None, One, Two, Infinite int }

// Add solves the problem ls and counts it.
func (t *Tally) Add(ls [4]Plucker, p int) {
	// region tally
	lines, infinite := Transversals(ls, p)
	switch {
	case infinite:
		t.Infinite++
	case len(lines) == 0:
		t.None++
	case len(lines) == 1:
		t.One++
	default:
		t.Two++
	}
	// endregion
}

// AllModels solves the problem of the model for all matrices A over F_p.
func AllModels(p int) Tally {
	var t Tally
	for n := range p * p * p * p {
		t.Add(Model(n/(p*p*p), n/(p*p)%p, n/p%p, n%p, p), p)
	}
	return t
}

// Random solves the problem for the given number of random lists of four lines.
func Random(trials, p int, rng *rand.Rand) Tally {
	var t Tally
	for range trials {
		var ls [4]Plucker
		for i := range ls {
			for ls[i] == (Plucker{}) { // two dependent vectors: try again
				var u, v Vec
				for j := range 4 {
					u[j], v[j] = rng.IntN(p), rng.IntN(p)
				}
				ls[i] = Join(u, v, p)
			}
		}
		t.Add(ls, p)
	}
	return t
}
