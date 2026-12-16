// Package cof computes the cofinality of the ordinals below ε₀ and a cofinal sequence for each limit, and the
// diagonal point of König's theorem for finite families, for F3, Chapter 8.
package cof

import "github.com/tamnd/math3-handbook/examples/F3/cnf"

// region cof

// Cof returns the cofinality of a below ε₀: 0 for 0, 1 for a successor and ω for a limit.
func Cof(a cnf.Ord) cnf.Ord {
	switch {
	case a.IsZero():
		return cnf.Nat(0)
	case a.IsSucc():
		return cnf.Nat(1)
	default:
		return cnf.Omega()
	}
}

// Seq returns term n of a cofinal sequence of the limit a. Write a = β + ω^γ. Then term n is β + ω^δ·n when
// γ = δ + 1, and β + ω^(γ[n]) when γ is a limit, where γ[n] is term n of the sequence of γ.
func Seq(a cnf.Ord, n uint64) cnf.Ord {
	last := a[len(a)-1]
	beta := append(cnf.Ord{}, a[:len(a)-1]...)
	if last.Coef > 1 {
		beta = append(beta, cnf.Term{Exp: last.Exp, Coef: last.Coef - 1})
	}
	g := last.Exp
	if g.IsSucc() {
		if n == 0 {
			return beta
		}
		return cnf.Add(beta, cnf.Ord{{Exp: pred(g), Coef: n}})
	}
	return cnf.Add(beta, cnf.OmegaPow(Seq(g, n)))
}

// pred returns δ for a successor γ = δ + 1.
func pred(g cnf.Ord) cnf.Ord {
	d := append(cnf.Ord{}, g[:len(g)-1]...)
	if c := g[len(g)-1].Coef; c > 1 {
		d = append(d, cnf.Term{Coef: c - 1})
	}
	return d
}

// endregion cof

// region konig

// Diagonal takes sizes kappa[i] < lambda[i] and a map f from the disjoint sum of the kappa[i] to the product of
// the lambda[i]: for j < kappa[i], f(i, j) is a tuple whose entry k is below lambda[k]. It returns a tuple of the
// product that f misses: entry i avoids entry i of each of the kappa[i] tuples f(i, j).
func Diagonal(kappa, lambda []int, f func(i, j int) []int) []int {
	d := make([]int, len(kappa))
	for i := range kappa {
		used := make([]bool, lambda[i])
		for j := 0; j < kappa[i]; j++ {
			used[f(i, j)[i]] = true
		}
		v := 0
		for used[v] { // stops below lambda[i], since at most kappa[i] values are used
			v++
		}
		d[i] = v
	}
	return d
}

// endregion konig
