package onan

import (
	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// A Named group is a permutation group with its name.
type Named struct {
	Name string
	Gens []perm.Perm
}

func parse(n int, cycles ...string) (gens []perm.Perm) {
	for _, c := range cycles {
		gens = append(gens, perm.MustParse(c, n))
	}
	return gens
}

func fromMap(n int, f func(int) int) perm.Perm {
	p := make(perm.Perm, n)
	for x := range p {
		p[x] = f(x)
	}
	return p
}

// Alternating returns generators of A_n, and Symmetric of S_n.
func Alternating(n int) (gens []perm.Perm) {
	for i := 2; i < n; i++ {
		gens = append(gens, fromMap(n, func(x int) int {
			switch x {
			case 0:
				return 1
			case 1:
				return i
			case i:
				return 0
			}
			return x
		}))
	}
	return gens
}

// Symmetric returns generators of S_n.
func Symmetric(n int) []perm.Perm {
	return []perm.Perm{
		fromMap(n, func(x int) int { return (x + 1) % n }),
		fromMap(n, func(x int) int {
			if x < 2 {
				return 1 - x
			}
			return x
		}),
	}
}

// line returns x -> ax+b on Z/p.
func line(p, a, b int) perm.Perm {
	return fromMap(p, func(x int) int { return (a*x + b) % p })
}

// vectors returns the map v -> Mv+c on the vectors of length d over F_p. The
// matrix is given by rows, and the vector (v_1, ..., v_d) has the number with
// these digits.
func vectors(p, d int, rows []int, c int) perm.Perm {
	return fromMap(power(p, d), func(x int) int {
		v, w := digits(x, p, d), digits(c, p, d)
		for i := range w {
			for j := range v {
				w[i] = (w[i] + rows[i*d+j]*v[j]) % p
			}
		}
		return number(w, p)
	})
}

// Small returns the primitive groups of degree n up to equivalence, for n
// from 5 to 12.
func Small(n int) []Named {
	a := func(rows ...int) perm.Perm { return vectors(3, 2, rows, 0) }
	b := func(rows ...int) perm.Perm { return vectors(2, 3, rows, 0) }
	giant := []Named{{"A", Alternating(n)}, {"S", Symmetric(n)}}
	switch n {
	case 5, 7:
		var out []Named
		for m := 1; m < n; m++ {
			if (n-1)%m == 0 {
				for g := 1; g < n; g++ { // the first g of order m
					if e := line(n, g, 0); e.Order() == m {
						out = append(out, Named{"AGL(1) part", []perm.Perm{line(n, 1, 1), e}})
						break
					}
				}
			}
		}
		if n == 7 {
			out = append(out, Named{"GL(3,2)", parse(7, "(1 2 3 4 5 6 7)", "(2 3)(4 7)")})
		}
		return append(out, giant...)
	case 6:
		p := permgroup.PGL2(5)
		return append([]Named{{"PSL(2,5)", square(p)}, {"PGL(2,5)", p}}, giant...)
	case 8:
		one := vectors(2, 3, []int{1, 0, 0, 0, 1, 0, 0, 0, 1}, 1)
		singer := b(0, 0, 1, 1, 0, 1, 0, 1, 0) // the companion matrix of x^3+x+1
		frob := b(1, 0, 0, 0, 0, 1, 0, 1, 1)   // x -> x^2 in the basis 1, x, x^2
		shear := b(1, 1, 0, 0, 1, 0, 0, 0, 1)
		p := permgroup.PGL2(7)
		return append([]Named{
			{"AGL(1,8)", []perm.Perm{one, singer}},
			{"AGammaL(1,8)", []perm.Perm{one, singer, frob}},
			{"AGL(3,2)", []perm.Perm{one, singer, shear}},
			{"PSL(2,7)", square(p)}, {"PGL(2,7)", p},
		}, giant...)
	case 9:
		t := []perm.Perm{vectors(3, 2, []int{1, 0, 0, 1}, 1), vectors(3, 2, []int{1, 0, 0, 1}, 3)}
		with := func(ms ...perm.Perm) []perm.Perm { return append(append([]perm.Perm{}, t...), ms...) }
		i, j := a(0, 2, 1, 0), a(1, 1, 1, 2) // they generate Q_8
		z := a(1, 1, 2, 1)                   // of order 8
		f := a(1, 0, 0, 2)
		u := a(1, 1, 0, 1)
		return append([]Named{
			{"3^2:4", with(i)}, {"3^2:D4", with(i, f)}, {"3^2:Q8", with(i, j)},
			{"AGL(1,9)", with(z)}, {"AGammaL(1,9)", with(z, f)},
			{"ASL(2,3)", with(i, j, u)}, {"AGL(2,3)", with(i, j, u, f)},
			{"PSL(2,8)", eight(false)}, {"PGammaL(2,8)", eight(true)},
		}, giant...)
	case 10:
		pair := func(gens []perm.Perm) (out []perm.Perm) {
			for _, g := range gens {
				out = append(out, permgroup.OnPairs(g))
			}
			return out
		}
		s, d, f := nine()
		return append([]Named{
			{"A5", pair(Alternating(5))}, {"S5", pair(Symmetric(5))},
			{"PSL(2,9)", s}, {"PGL(2,9)", append(s, d)}, {"S6", append(s, f)},
			{"M10", append(s, perm.Mul(d, f))}, {"PGammaL(2,9)", append(s, d, f)},
		}, giant...)
	case 11:
		var out []Named
		for _, e := range [][2]int{{1, 1}, {2, 10}, {5, 3}, {10, 2}} {
			out = append(out, Named{"AGL(1) part", []perm.Perm{line(11, 1, 1), line(11, e[1], 0)}})
		}
		return append(append(out,
			Named{"PSL(2,11)", parse(11, "(1 8 11 5 7 2 3 10 4 9 6)", "(1 3)(2 10)(6 7)(9 11)")},
			Named{"M11", parse(11, "(1 4 9 5 11 10 3 6 7 2 8)", "(1 8 2)(3 4 10)(6 9 7)")}), giant...)
	case 12:
		p := permgroup.PGL2(11)
		return append([]Named{{"PSL(2,11)", square(p)}, {"PGL(2,11)", p},
			{"M11", parse(12, "(2 12 3 7 8 11 4 9 6 5 10)", "(1 10 11 2)(3 7 9 8)(4 5)(6 12)")},
			{"M12", permgroup.Shuffles()}}, giant...)
	}
	panic("onan: no list for this degree")
}

// square returns generators of PSL_2(p) from those of permgroup.PGL2(p): the
// maps x -> x+1, x -> a^2x and x -> -1/x.
func square(pgl []perm.Perm) []perm.Perm {
	last := len(pgl) - 1
	out := []perm.Perm{pgl[0], perm.Mul(pgl[last-1], pgl[last])}
	for _, g := range pgl[1:last] {
		out = append(out, perm.Mul(g, g))
	}
	return out
}

// A field with 8 or 9 elements, given by its tables. The element 0 has the
// number 0 and the element 1 the number 1.
type field struct{ add, mul [][]int }

func newField(p, d int, reduce []int) field {
	q := power(p, d)
	f := field{make([][]int, q), make([][]int, q)}
	for a := range q {
		f.add[a], f.mul[a] = make([]int, q), make([]int, q)
		for b := range q {
			x, y := digits(a, p, d), digits(b, p, d) // the last digit is the constant
			sum, product := make([]int, d), make([]int, 2*d-1)
			for i := range d {
				sum[i] = (x[i] + y[i]) % p
				for j := range d {
					product[i+j] = (product[i+j] + x[i]*y[j]) % p
				}
			}
			for i := range d - 1 { // replace the highest power by reduce
				for j, c := range reduce {
					product[i+1+j] = (product[i+1+j] + product[i]*c) % p
				}
				product[i] = 0
			}
			f.add[a][b], f.mul[a][b] = number(sum, p), number(product[d-1:], p)
		}
	}
	return f
}

// lineMaps returns the maps x -> x+a for all a, x -> cx, x -> -1/x and
// x -> x^p on the q+1 points of the projective line.
func (f field) lineMaps(p, c int) (shifts []perm.Perm, scale, turn, frob perm.Perm) {
	q := len(f.add)
	fix := func(g func(int) int) perm.Perm {
		return fromMap(q+1, func(x int) int {
			if x == q {
				return q
			}
			return g(x)
		})
	}
	for a := 1; a < q; a++ {
		shifts = append(shifts, fix(func(x int) int { return f.add[x][a] }))
	}
	scale = fix(func(x int) int { return f.mul[c][x] })
	turn = fromMap(q+1, func(x int) int {
		switch x {
		case 0:
			return q
		case q:
			return 0
		}
		for y := range q {
			if f.add[f.mul[x][y]][1] == 0 {
				return y
			}
		}
		panic("no inverse")
	})
	frob = fix(func(x int) int {
		y := 1
		for range p {
			y = f.mul[y][x]
		}
		return y
	})
	return
}

// eight returns PSL_2(8) on 9 points, or its extension by x -> x^2.
func eight(extend bool) []perm.Perm {
	shifts, scale, turn, frob := newField(2, 3, []int{0, 1, 1}).lineMaps(2, 2)
	gens := append(shifts, scale, turn)
	if extend {
		gens = append(gens, frob)
	}
	return gens
}

// nine returns generators of PSL_2(9) on 10 points, a map x -> cx where c is
// no square, and x -> x^3.
func nine() (psl []perm.Perm, scale, frob perm.Perm) {
	shifts, scale, turn, frob := newField(3, 2, []int{0, 2}).lineMaps(3, 4)
	return append(shifts, perm.Mul(scale, scale), turn), scale, frob
}
