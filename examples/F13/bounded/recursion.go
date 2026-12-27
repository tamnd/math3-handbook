// Package bounded evaluates functions that are defined by bounded recursion
// on notation, and counts the steps. It also has two witness functions that
// come from proofs with polynomial induction, for the square root and for the
// greatest common divisor, and it finds the class of a bounded formula.
package bounded

import (
	"fmt"
	"math/big"
)

// N is a natural number of any size. The functions do not change their
// arguments. A value can be the same pointer as an argument, so do not change
// a value either.
type N = *big.Int

// Meter counts what a run costs. A step is one digit that is read or written
// by a basic function or by the comparison with a bound. The operations in
// witness.go pay as many steps as the methods from school. A round is one turn
// of the loop of a recursion, and a cut is a round in which the bound acts.
type Meter struct {
	Steps, Rounds, Cuts int
	limit               int
}

// NewMeter makes a meter that stops a run after limit steps.
func NewMeter(limit int) *Meter {
	must(limit > 0, "the limit %d is not positive", limit)
	return &Meter{limit: limit}
}

// pay adds n steps and one more. A basic function pays twice, for reading and
// for writing.
func (m *Meter) pay(n int) {
	must(n >= 0 && n < m.limit-m.Steps, "more than %d steps", m.limit)
	m.Steps += n + 1
}

// Fn is a function of Args numbers.
type Fn struct {
	Args int
	do   func(m *Meter, x []N) N
}

// At gives the value of f for the arguments x.
func (f Fn) At(m *Meter, x ...N) N {
	must(f.do != nil && m != nil, "no function or no meter")
	must(len(x) == f.Args, "%d arguments for a function of %d", len(x), f.Args)
	for _, a := range x {
		must(a != nil && a.Sign() >= 0, "%v is not a natural number", a)
	}
	return f.do(m, x)
}

// basic makes a function that reads its arguments and writes its value.
func basic(args int, do func(x []N) N) Fn {
	return Fn{args, func(m *Meter, x []N) N {
		n := 0
		for _, a := range x {
			n += a.BitLen()
		}
		m.pay(n)
		v := do(x)
		m.pay(v.BitLen())
		return v
	}}
}

// The basic functions, with the projections and the function 0.
var (
	Succ   = basic(1, func(x []N) N { return new(big.Int).Add(x[0], big.NewInt(1)) })
	Double = basic(1, func(x []N) N { return new(big.Int).Lsh(x[0], 1) })
	Half   = basic(1, func(x []N) N { return new(big.Int).Rsh(x[0], 1) })
	Last   = basic(1, func(x []N) N { return big.NewInt(int64(x[0].Bit(0))) })
	Choice = basic(3, func(x []N) N {
		if x[0].Sign() == 0 {
			return x[1]
		}
		return x[2]
	})
	// Smash pays before it writes, since its value can be long.
	Smash = Fn{2, func(m *Meter, x []N) N {
		a, b := x[0].BitLen(), x[1].BitLen()
		m.pay(a + b)
		m.pay(a*b + 1)
		return new(big.Int).Lsh(big.NewInt(1), uint(a*b))
	}}
)

// Proj is the function of n numbers that gives number i, from 0 on.
func Proj(i, n int) Fn {
	must(0 <= i && i < n, "no argument %d of %d", i, n)
	return basic(n, func(x []N) N { return x[i] })
}

// Zero is the function of n numbers with the value 0.
func Zero(n int) Fn {
	must(n >= 0, "%d arguments", n)
	return basic(n, func([]N) N { return new(big.Int) })
}

// Comp is the function h(g1(x), g2(x), ...).
func Comp(h Fn, g ...Fn) Fn {
	must(len(g) > 0 && len(g) == h.Args, "%d functions for %d arguments", len(g), h.Args)
	for _, f := range g {
		must(f.Args == g[0].Args, "functions of %d and of %d numbers", g[0].Args, f.Args)
	}
	g = append([]Fn(nil), g...) // a later change of the slice does nothing
	return Fn{g[0].Args, func(m *Meter, x []N) N {
		y := make([]N, len(g))
		for i, f := range g {
			y[i] = f.At(m, x...)
		}
		return h.At(m, y...)
	}}
}

// region rec

// Rec is the function f with f(x, 0) = g(x) and, for z > 0,
// f(x, z) = min(h(x, z, f(x, z/2)), k(x, z)).
func Rec(g, h, k Fn) Fn {
	n := g.Args
	must(h.Args == n+2 && k.Args == n+1, "wrong number of arguments")
	return Fn{n + 1, func(m *Meter, x []N) N {
		x, z := x[:n:n], x[n]
		v := g.At(m, x...)
		for j := z.BitLen() - 1; j >= 0; j-- {
			zj := new(big.Int).Rsh(z, uint(j)) // z without its last j digits
			next := h.At(m, append(x, zj, v)...)
			bound := k.At(m, append(x, zj)...)
			m.pay(zj.BitLen() + next.BitLen() + bound.BitLen())
			m.Rounds++
			if next.Cmp(bound) > 0 {
				next = bound
				m.Cuts++
			}
			v = next
		}
		return v
	}}
}

// endregion

func must(ok bool, format string, args ...any) {
	if !ok {
		panic("bounded: " + fmt.Sprintf(format, args...))
	}
}
