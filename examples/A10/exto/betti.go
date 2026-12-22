package exto

import "math/bits"

// Mono is a monomial in at most 8 variables of degree at most 15. The
// exponent of the variable i is in the bits 4i to 4i+3, so a product of
// monomials is a sum of numbers.
type Mono = uint64

// Vector is a sparse vector over F_p. Its keys are monomials, or pairs of a
// set S of variables and a monomial, with S in the bits 32 to 39.
type Vector map[Mono]int64

// Var returns the variable i.
func Var(i int) Mono { return 1 << (4 * i) }

func degree(m Mono) int {
	d := 0
	for ; m > 0; m >>= 4 {
		d += int(m & 15)
	}
	return d
}

// monomials lists the monomials of degree d in n variables.
func monomials(n, d int) []Mono {
	if n == 1 {
		return []Mono{Mono(d)}
	}
	var out []Mono
	for a := 0; a <= d; a++ {
		for _, m := range monomials(n-1, d-a) {
			out = append(out, m<<4|Mono(a))
		}
	}
	return out
}

func inverse(a, p int64) int64 {
	r, e := int64(1), p-2
	for a %= p; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * a % p
		}
		a = a * a % p
	}
	return r
}

// echelon is a set of vectors with leading entry 1, listed by the largest
// key of each. No two of them have the same largest key.
type echelon struct {
	p    int64
	rows map[Mono]Vector
}

// lead returns the largest key of v.
func lead(v Vector) Mono {
	var m Mono
	for k := range v {
		m = max(m, k)
	}
	return m
}

// eliminate subtracts c times the row from v.
func (e echelon) eliminate(v, row Vector, c int64) {
	for k, x := range row {
		if y := ((v[k]-c*x)%e.p + e.p) % e.p; y == 0 {
			delete(v, k)
		} else {
			v[k] = y
		}
	}
}

// reduce returns the normal form of v: no key of it is a pivot. It uses v up.
func (e echelon) reduce(v Vector) Vector {
	r := Vector{}
	for len(v) > 0 {
		m := lead(v)
		if row, ok := e.rows[m]; ok {
			e.eliminate(v, row, v[m])
		} else {
			r[m] = v[m]
			delete(v, m)
		}
	}
	return r
}

// add puts v into the echelon form, if it is not in the span of the rows.
func (e echelon) add(v Vector) {
	for len(v) > 0 {
		m := lead(v)
		row, ok := e.rows[m]
		if !ok {
			c := inverse(v[m], e.p)
			for k := range v {
				v[k] = v[k] * c % e.p
			}
			e.rows[m] = v
			return
		}
		e.eliminate(v, row, v[m])
	}
}

// Quotient is S/I in the degrees up to D, for S = F_p[x_0, ..., x_{n-1}].
type Quotient struct {
	n     int
	ideal []echelon
	basis [][]Mono
}

// NewQuotient returns S/I for the ideal with the given homogeneous
// generators, whose coefficients are between 0 and p-1.
func NewQuotient(p int64, n, D int, gens []Vector) Quotient {
	q := Quotient{n: n}
	for d := 0; d <= D; d++ {
		e := echelon{p, map[Mono]Vector{}}
		for _, g := range gens {
			for m := range g {
				if a := degree(m); a <= d {
					for _, c := range monomials(n, d-a) {
						v := Vector{}
						for k, x := range g {
							v[k+c] = x
						}
						e.add(v)
					}
				}
				break // all monomials of g have the same degree
			}
		}
		var b []Mono
		for _, m := range monomials(n, d) {
			if _, ok := e.rows[m]; !ok {
				b = append(b, m)
			}
		}
		q.ideal, q.basis = append(q.ideal, e), append(q.basis, b)
	}
	return q
}

// rank returns the rank of the Koszul differential of S/I that starts at
// the exterior power i, in the internal degree j.
func (q Quotient) rank(i, j int) int {
	if i < 1 || i > min(q.n, j) {
		return 0
	}
	target, p := q.ideal[j-i+1], q.ideal[0].p
	image := echelon{p, map[Mono]Vector{}}
	for S := range uint(1) << q.n {
		if bits.OnesCount(S) != i {
			continue
		}
		for _, b := range q.basis[j-i] {
			v, sign := Vector{}, int64(1)
			for s := range q.n {
				if S>>s&1 == 1 {
					rest := Mono(S&^(1<<s)) << 32
					for m, c := range target.reduce(Vector{b + Var(s): sign}) {
						v[rest|m] = c
					}
					sign = p - sign
				}
			}
			image.add(v)
		}
	}
	return len(image.rows)
}

// region betti
// Betti returns the numbers beta(i, j) of the summands S(-j) in the terms
// i = 0, ..., n of the minimal graded resolution of S/I.
func (q Quotient) Betti(j int) []int {
	beta := make([]int, q.n+1)
	r := 0 // the rank of the map that starts at i
	for i := 0; i <= min(q.n, j); i++ {
		next := q.rank(i+1, j)
		beta[i] = binomial(q.n, i)*len(q.basis[j-i]) - r - next
		r = next
	}
	return beta
}

// endregion

func binomial(n, k int) int {
	b := 1
	for i := range k {
		b = b * (n - i) / (i + 1)
	}
	return b
}

// EdgeIdeal returns the generators x_i x_{i+1} for a cycle with n vertices.
func EdgeIdeal(n int) []Vector {
	var g []Vector
	for i := range n {
		g = append(g, Vector{Var(i) + Var((i+1)%n): 1})
	}
	return g
}
