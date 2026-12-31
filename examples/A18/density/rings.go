package density

import "fmt"

// Ring is a finite ring with elements 0, ..., Size()-1.
type Ring interface {
	Name() string
	Size() int
	Add(a, b int) int
	Mul(a, b int) int
	One() int
}

// field is the field F_q with q = p^e, its elements written as polynomials of degree < e over F_p, and coded in
// base p. mod is a monic irreducible polynomial of degree e, given by its coefficients below the top one.
type field struct {
	p, e int
	mod  []int
}

// GF returns the field with q elements for q in {2, 3, 4, 5, 7, 8, 9, 11, 13, 16}.
func GF(q int) Ring {
	switch q {
	case 2, 3, 5, 7, 11, 13:
		return field{p: q, e: 1, mod: []int{0}}
	case 4:
		return field{p: 2, e: 2, mod: []int{1, 1}} // t^2 = t + 1
	case 8:
		return field{p: 2, e: 3, mod: []int{1, 1, 0}} // t^3 = t + 1
	case 9:
		return field{p: 3, e: 2, mod: []int{1, 0}} // t^2 = -1, written t^2 + 1 = 0
	case 16:
		return field{p: 2, e: 4, mod: []int{1, 1, 0, 0}} // t^4 = t + 1
	}
	panic(fmt.Sprint("no field with ", q, " elements here"))
}

func (f field) Name() string { return fmt.Sprintf("F_%d", f.Size()) }

func (f field) Size() int {
	n := 1
	for i := 0; i < f.e; i++ {
		n *= f.p
	}
	return n
}

func (f field) digits(a int) []int {
	d := make([]int, f.e)
	for i := range d {
		d[i] = a % f.p
		a /= f.p
	}
	return d
}

func (f field) code(d []int) int {
	a := 0
	for i := len(d) - 1; i >= 0; i-- {
		a = a*f.p + ((d[i]%f.p)+f.p)%f.p
	}
	return a
}

func (f field) Add(a, b int) int {
	x, y := f.digits(a), f.digits(b)
	for i := range x {
		x[i] += y[i]
	}
	return f.code(x)
}

func (f field) Mul(a, b int) int {
	x, y := f.digits(a), f.digits(b)
	prod := make([]int, 2*f.e)
	for i := range x {
		for j := range y {
			prod[i+j] += x[i] * y[j]
		}
	}
	// t^e = -(the sign of mod is chosen so that t^e = sum mod[i] t^i, except for F_9 where t^2 = -1)
	for k := 2*f.e - 1; k >= f.e; k-- {
		c := prod[k] % f.p
		prod[k] = 0
		if c == 0 {
			continue
		}
		if f.p == 3 && f.e == 2 {
			prod[k-2] -= c
			continue
		}
		for i, m := range f.mod {
			prod[k-f.e+i] += c * m
		}
	}
	return f.code(prod[:f.e])
}

func (f field) One() int { return 1 }

// zmod is Z/n.
type zmod int

// Zmod returns Z/n.
func Zmod(n int) Ring           { return zmod(n) }
func (z zmod) Name() string     { return fmt.Sprintf("Z/%d", int(z)) }
func (z zmod) Size() int        { return int(z) }
func (z zmod) Add(a, b int) int { return (a + b) % int(z) }
func (z zmod) Mul(a, b int) int { return a * b % int(z) }
func (z zmod) One() int         { return 1 % int(z) }

// truncated is F_2[t]/(t^k), an element coded by its k bits.
type truncated int

// Truncated returns F_2[t]/(t^k).
func Truncated(k int) Ring           { return truncated(k) }
func (t truncated) Name() string     { return fmt.Sprintf("F_2[t]/(t^%d)", int(t)) }
func (t truncated) Size() int        { return 1 << int(t) }
func (t truncated) Add(a, b int) int { return a ^ b }
func (t truncated) One() int         { return 1 }
func (t truncated) Mul(a, b int) int {
	r := 0
	for i := 0; i < int(t); i++ {
		if a>>i&1 == 1 {
			r ^= b << i
		}
	}
	return r & (1<<int(t) - 1)
}

// mat2 is M_2(F_2), or with upper = true the upper triangular matrices over F_2. A matrix [[a, b], [c, d]] is coded
// by the bits a + 2b + 4c + 8d.
type mat2 struct{ upper bool }

// M2F2 returns M_2(F_2) and T2F2 the upper triangular 2 by 2 matrices over F_2.
func M2F2() Ring { return mat2{} }
func T2F2() Ring { return mat2{upper: true} }

func (m mat2) Name() string {
	if m.upper {
		return "T_2(F_2)"
	}
	return "M_2(F_2)"
}

func (m mat2) Size() int {
	if m.upper {
		return 8
	}
	return 16
}

// the upper triangular ring uses the codes of the matrices with c = 0: a + 2b + 8d, renumbered as a + 2b + 4d.
func (m mat2) full(x int) int {
	if m.upper {
		return x&3 | (x>>2&1)<<3
	}
	return x
}

func (m mat2) back(x int) int {
	if m.upper {
		return x&3 | (x>>3&1)<<2
	}
	return x
}

func (m mat2) Add(a, b int) int { return m.back(m.full(a) ^ m.full(b)) }

func (m mat2) Mul(x, y int) int {
	a := m.full(x)
	b := m.full(y)
	e := func(v, i int) int { return v >> i & 1 }
	r00 := e(a, 0)&e(b, 0) ^ e(a, 1)&e(b, 2)
	r01 := e(a, 0)&e(b, 1) ^ e(a, 1)&e(b, 3)
	r10 := e(a, 2)&e(b, 0) ^ e(a, 3)&e(b, 2)
	r11 := e(a, 2)&e(b, 1) ^ e(a, 3)&e(b, 3)
	return m.back(r00 | r01<<1 | r10<<2 | r11<<3)
}

func (m mat2) One() int { return m.back(9) }

// prod is the product ring R x S, the pair (r, s) coded as r + |R| s.
type prod struct{ r, s Ring }

// Prod returns the product of the rings.
func Prod(rs ...Ring) Ring {
	out := rs[0]
	for _, s := range rs[1:] {
		out = prod{out, s}
	}
	return out
}

func (p prod) Name() string { return p.r.Name() + " x " + p.s.Name() }
func (p prod) Size() int    { return p.r.Size() * p.s.Size() }
func (p prod) split(a int) (int, int) {
	return a % p.r.Size(), a / p.r.Size()
}
func (p prod) Add(a, b int) int {
	a1, a2 := p.split(a)
	b1, b2 := p.split(b)
	return p.r.Add(a1, b1) + p.r.Size()*p.s.Add(a2, b2)
}
func (p prod) Mul(a, b int) int {
	a1, a2 := p.split(a)
	b1, b2 := p.split(b)
	return p.r.Mul(a1, b1) + p.r.Size()*p.s.Mul(a2, b2)
}
func (p prod) One() int { return p.r.One() + p.r.Size()*p.s.One() }

// PowerReturns reports whether x^n = x for some n > 1. The powers x, x^2, ... of an element of a finite ring repeat
// after at most Size() steps, so it is enough to try n up to Size() + 1.
func PowerReturns(R Ring, x int) bool {
	y := x
	for n := 2; n <= R.Size()+1; n++ {
		y = R.Mul(y, x)
		if y == x {
			return true
		}
	}
	return false
}

// Potent reports whether every element x of R has x^n = x for some n > 1, and gives an element without it.
func Potent(R Ring) (bool, int) {
	for x := 0; x < R.Size(); x++ {
		if !PowerReturns(R, x) {
			return false, x
		}
	}
	return true, -1
}

// Commutative reports whether R is commutative.
func Commutative(R Ring) bool {
	for a := 0; a < R.Size(); a++ {
		for b := 0; b < a; b++ {
			if R.Mul(a, b) != R.Mul(b, a) {
				return false
			}
		}
	}
	return true
}

// Blocks are the rings from which SmallRings builds products: the fields with at most 16 elements, the local
// rings Z/4, Z/8, Z/9, Z/16, F_2[t]/(t^2), F_2[t]/(t^3), F_2[t]/(t^4), and the rings M_2(F_2) and T_2(F_2) that do
// not commute.
func Blocks() []Ring {
	var out []Ring
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 11, 13, 16} {
		out = append(out, GF(q))
	}
	out = append(out, Zmod(4), Zmod(8), Zmod(9), Zmod(16), Truncated(2), Truncated(3), Truncated(4), M2F2(), T2F2())
	return out
}

// SmallRings lists the products of blocks with at most 16 elements, each set of factors once.
func SmallRings() []Ring {
	b := Blocks()
	var out []Ring
	var rec func(start, size int, cur []Ring)
	rec = func(start, size int, cur []Ring) {
		if len(cur) > 0 {
			out = append(out, Prod(cur...))
		}
		for i := start; i < len(b); i++ {
			if size*b[i].Size() <= 16 {
				rec(i, size*b[i].Size(), append(append([]Ring{}, cur...), b[i]))
			}
		}
	}
	rec(0, 1, nil)
	return out
}

// Delta is the map b -> ab - ba of M_2(F_2), with the codes of mat2.
func Delta(a, b int) int {
	m := mat2{}
	return m.Add(m.Mul(a, b), m.Mul(b, a))
}
