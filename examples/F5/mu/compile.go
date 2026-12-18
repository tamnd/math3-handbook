package mu

import "github.com/tamnd/math3-handbook/examples/F5/regm"

// region compile
// Macro returns the macro program of Chapter 1 that computes t, with the
// arguments in R1, ..., Rk and the value in R0 (alg:murec-compile). Each
// part of t is compiled first and called with a line R := f[...]; the
// registers past Rk hold the values of the parts, the counter of a
// recursion and the candidate y of a search.
func Macro(t *Term) regm.MacroProgram {
	k := t.Arity()
	L, H, I, D := regm.L, regm.H, regm.I, regm.D
	args := func(n int) []int { // the registers 1, ..., n
		a := make([]int, n)
		for i := range a {
			a[i] = i + 1
		}
		return a
	}
	switch t.Kind {
	case KZero: // R0 is 0 at the start
		return regm.MacroProgram{L(H())}
	case KSucc:
		return regm.MacroProgram{regm.CopyL(1, 0), L(I(0)), L(H())}
	case KProj:
		return regm.MacroProgram{regm.CopyL(t.I, 0), L(H())}
	case KComp: // R(k+j) := f_j(x), then R0 := g(R(k+1), ..., R(k+l))
		var m regm.MacroProgram
		var ys []int
		for j, f := range t.Sub[1:] {
			m = append(m, regm.CallL(k+1+j, Compile(f), args(k)...))
			ys = append(ys, k+1+j)
		}
		return append(m, regm.CallL(0, Compile(t.Sub[0]), ys...), L(H()))
	case KRec: // y in R(k), the counter c in R(k+1), h in R(k+2)
		c, h := k+1, k+2
		step := append(args(k-1), c, h)
		return regm.MacroProgram{
			regm.CallL(h, Compile(t.Sub[0]), args(k-1)...), // 1: h := f(x)
			L(D(k, 6)), // 2: if y = 0 go to 6, else y := y - 1
			regm.CallL(h, Compile(t.Sub[1]), step...), // 3: h := g(x, c, h)
			L(I(c)),          // 4: c := c + 1
			regm.GotoL(2),    // 5
			regm.CopyL(h, 0), // 6: R0 := h
			L(H()),           // 7
		}
	default: // KMu: the candidate y in R(k+1), the value v in R(k+2)
		y, v := k+1, k+2
		return regm.MacroProgram{
			regm.CallL(v, Compile(t.Sub[0]), append(args(k), y)...), // 1: v := f(x, y)
			L(D(v, 5)),       // 2: if v = 0 go to 5
			L(I(y)),          // 3: y := y + 1
			regm.GotoL(1),    // 4
			regm.CopyL(y, 0), // 5: R0 := y
			L(H()),           // 6
		}
	}
}

// Compile returns the register program of t: the expansion of Macro(t),
// with the fresh registers after the k arguments of t.
func Compile(t *Term) regm.Program {
	return regm.ExpandK(Macro(t), t.Arity())
}

// endregion compile
