// Package ringnf puts polynomial expressions with integer coefficients into
// a normal form: a sum of monomials with nonzero coefficients, sorted in a
// fixed order. Two expressions are equal in every commutative ring exactly
// when their normal forms are the same.
package ringnf

import (
	"fmt"
	"math/big"
	"sort"
	"strings"
)

// A Mono is a monomial such as a^2*b, kept as its sorted list of variables
// with repeats: [a a b]. Its key, "a*a*b", is used as a map key.
type Mono []string

func (m Mono) key() string { return strings.Join(m, "*") }

// A Poly maps the key of each monomial to its coefficient. A coefficient is
// never zero: a term whose coefficient becomes zero is deleted.
type Poly map[string]*big.Int

func constant(c int64) Poly {
	p := Poly{}
	if c != 0 {
		p[""] = big.NewInt(c)
	}
	return p
}

func variable(x string) Poly { return Poly{x: big.NewInt(1)} }

func (p Poly) addTerm(k string, c *big.Int) {
	s := new(big.Int).Set(c)
	if old, ok := p[k]; ok {
		s.Add(s, old)
	}
	if s.Sign() == 0 {
		delete(p, k)
	} else {
		p[k] = s
	}
}

// Add returns p + q.
func Add(p, q Poly) Poly {
	r := Poly{}
	for k, c := range p {
		r.addTerm(k, c)
	}
	for k, c := range q {
		r.addTerm(k, c)
	}
	return r
}

// Neg returns -p.
func Neg(p Poly) Poly {
	r := Poly{}
	for k, c := range p {
		r[k] = new(big.Int).Neg(c)
	}
	return r
}

// region mul
// Mul returns p * q. The product of two monomials joins their lists of
// variables and sorts the result; this is where commutativity is used.
func Mul(p, q Poly) Poly {
	r := Poly{}
	for k1, c1 := range p {
		for k2, c2 := range q {
			var vs []string
			if k1 != "" {
				vs = append(vs, strings.Split(k1, "*")...)
			}
			if k2 != "" {
				vs = append(vs, strings.Split(k2, "*")...)
			}
			sort.Strings(vs)
			r.addTerm(Mono(vs).key(), new(big.Int).Mul(c1, c2))
		}
	}
	return r
}

// endregion

// Pow returns p^n for n >= 0.
func Pow(p Poly, n int) Poly {
	r := constant(1)
	for range n {
		r = Mul(r, p)
	}
	return r
}

// region string
// String writes p with the terms of higher degree first, and terms of the
// same degree in the order of their keys. Equal polynomials give equal
// strings, so the string is a normal form.
func (p Poly) String() string {
	keys := make([]string, 0, len(p))
	for k := range p {
		keys = append(keys, k)
	}
	deg := func(k string) int {
		if k == "" {
			return 0
		}
		return strings.Count(k, "*") + 1
	}
	sort.Slice(keys, func(i, j int) bool {
		if deg(keys[i]) != deg(keys[j]) {
			return deg(keys[i]) > deg(keys[j])
		}
		return keys[i] < keys[j]
	})
	if len(keys) == 0 {
		return "0"
	}
	var b strings.Builder
	for i, k := range keys {
		c := p[k]
		switch {
		case i == 0 && c.Sign() < 0:
			b.WriteString("-")
		case i > 0 && c.Sign() < 0:
			b.WriteString(" - ")
		case i > 0:
			b.WriteString(" + ")
		}
		a := new(big.Int).Abs(c)
		switch {
		case k == "":
			b.WriteString(a.String())
		case a.Cmp(big.NewInt(1)) != 0:
			b.WriteString(a.String() + "*" + powers(k))
		default:
			b.WriteString(powers(k))
		}
	}
	return b.String()
}

// powers writes the key "a*a*b" as "a^2*b".
func powers(k string) string {
	vs := strings.Split(k, "*")
	var out []string
	for i := 0; i < len(vs); {
		j := i
		for j < len(vs) && vs[j] == vs[i] {
			j++
		}
		if j-i == 1 {
			out = append(out, vs[i])
		} else {
			out = append(out, fmt.Sprintf("%s^%d", vs[i], j-i))
		}
		i = j
	}
	return strings.Join(out, "*")
}

// endregion

// Parse reads an expression with integer constants, variables (letters),
// +, -, *, ^ with a constant exponent, and parentheses, and returns its
// polynomial.
func Parse(s string) (Poly, error) {
	ps := &parser{src: strings.ReplaceAll(s, " ", "")}
	p, err := ps.sum()
	if err != nil {
		return nil, err
	}
	if ps.pos != len(ps.src) {
		return nil, fmt.Errorf("unexpected %q at %d", ps.src[ps.pos:], ps.pos)
	}
	return p, nil
}

type parser struct {
	src string
	pos int
}

func (ps *parser) peek() byte {
	if ps.pos < len(ps.src) {
		return ps.src[ps.pos]
	}
	return 0
}

func (ps *parser) sum() (Poly, error) {
	neg := false
	if ps.peek() == '-' {
		neg = true
		ps.pos++
	}
	p, err := ps.product()
	if err != nil {
		return nil, err
	}
	if neg {
		p = Neg(p)
	}
	for ps.peek() == '+' || ps.peek() == '-' {
		op := ps.peek()
		ps.pos++
		q, err := ps.product()
		if err != nil {
			return nil, err
		}
		if op == '-' {
			q = Neg(q)
		}
		p = Add(p, q)
	}
	return p, nil
}

func (ps *parser) product() (Poly, error) {
	p, err := ps.power()
	if err != nil {
		return nil, err
	}
	for ps.peek() == '*' {
		ps.pos++
		q, err := ps.power()
		if err != nil {
			return nil, err
		}
		p = Mul(p, q)
	}
	return p, nil
}

func (ps *parser) power() (Poly, error) {
	p, err := ps.atom()
	if err != nil {
		return nil, err
	}
	if ps.peek() == '^' {
		ps.pos++
		start := ps.pos
		for ps.peek() >= '0' && ps.peek() <= '9' {
			ps.pos++
		}
		var n int
		if _, err := fmt.Sscan(ps.src[start:ps.pos], &n); err != nil {
			return nil, fmt.Errorf("bad exponent at %d", start)
		}
		p = Pow(p, n)
	}
	return p, nil
}

func (ps *parser) atom() (Poly, error) {
	c := ps.peek()
	switch {
	case c == '(':
		ps.pos++
		p, err := ps.sum()
		if err != nil {
			return nil, err
		}
		if ps.peek() != ')' {
			return nil, fmt.Errorf("missing ) at %d", ps.pos)
		}
		ps.pos++
		return p, nil
	case c >= '0' && c <= '9':
		start := ps.pos
		for ps.peek() >= '0' && ps.peek() <= '9' {
			ps.pos++
		}
		n, _ := new(big.Int).SetString(ps.src[start:ps.pos], 10)
		p := Poly{}
		p.addTerm("", n)
		return p, nil
	case c >= 'a' && c <= 'z' || c >= 'A' && c <= 'Z':
		start := ps.pos
		for ps.peek() >= 'a' && ps.peek() <= 'z' || ps.peek() >= 'A' && ps.peek() <= 'Z' {
			ps.pos++
		}
		return variable(ps.src[start:ps.pos]), nil
	}
	return nil, fmt.Errorf("unexpected %q at %d", string(c), ps.pos)
}
