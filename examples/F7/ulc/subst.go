package ulc

import "fmt"

// region shift
// Shift adds d to each index of m that is at least the cutoff c. Indices
// below c are bound inside m and stay as they are.
func Shift(d, c int, m *Term) *Term {
	switch m.Kind {
	case Var:
		if m.Index >= c {
			return &Term{Kind: Var, Index: m.Index + d, Name: m.Name}
		}
		return m
	case Lam:
		return &Term{Kind: Lam, Name: m.Name, Body: Shift(d, c+1, m.Body)}
	case App:
		return A(Shift(d, c, m.Fun), Shift(d, c, m.Arg))
	}
	return m
}

// endregion

// region subst
// Subst replaces the index j in m by n. Under a λ the index of the same
// variable is j+1, and the free indices of n go up by 1.
func Subst(j int, n, m *Term) *Term {
	switch m.Kind {
	case Var:
		if m.Index == j {
			return n
		}
		return m
	case Lam:
		return &Term{Kind: Lam, Name: m.Name, Body: Subst(j+1, Shift(1, 0, n), m.Body)}
	case App:
		return A(Subst(j, n, m.Fun), Subst(j, n, m.Arg))
	}
	return m
}

// Beta gives the result of applying λ.m to n: it puts n for the index 0 in
// the body m, and lowers the other free indices of the body by 1, since the λ
// is gone.
func Beta(m, n *Term) *Term {
	return Shift(-1, 0, Subst(0, Shift(1, 0, n), m))
}

// endregion

// SubstFree replaces the free variable x of m by n. The free indices of n go
// up by 1 under each λ.
func SubstFree(x string, n, m *Term) *Term {
	switch m.Kind {
	case Free:
		if m.Name == x {
			return n
		}
		return m
	case Lam:
		return &Term{Kind: Lam, Name: m.Name, Body: SubstFree(x, Shift(1, 0, n), m.Body)}
	case App:
		return A(SubstFree(x, n, m.Fun), SubstFree(x, n, m.Arg))
	}
	return m
}

// Loose says whether the index i occurs free in m, at depth 0.
func Loose(i int, m *Term) bool {
	switch m.Kind {
	case Var:
		return m.Index == i
	case Lam:
		return Loose(i+1, m.Body)
	case App:
		return Loose(i, m.Fun) || Loose(i, m.Arg)
	}
	return false
}

// Closed says whether m has no free index, so that every bound variable has
// its λ inside m.
func Closed(m *Term) bool { return maxLoose(m, 0) < 0 }

func maxLoose(m *Term, d int) int {
	switch m.Kind {
	case Var:
		return m.Index - d
	case Lam:
		return maxLoose(m.Body, d+1)
	case App:
		return max(maxLoose(m.Fun, d), maxLoose(m.Arg, d))
	}
	return -1
}

// region named
// SubstNamed is the substitution M[x := N] on named terms, after Curry. When
// M is λy.P and the λy would capture a free y of N, it first renames y to z,
// the first name of y with one, two, three, ... primes that is not x and is
// free in neither P nor N. The renamings are written to the log, when the log
// is not nil.
func SubstNamed(m *Named, x string, n *Named, log *[]string) *Named {
	switch m.Kind {
	case Var:
		if m.Name == x {
			return n
		}
		return m
	case App:
		return NApp(SubstNamed(m.Fun, x, n, log), SubstNamed(m.Arg, x, n, log))
	}
	y := m.Name
	if y == x || !contains(FreeNames(m), x) {
		return m // x is not free in m, so nothing changes
	}
	if !contains(FreeNames(n), y) {
		return NLam(y, SubstNamed(m.Body, x, n, log))
	}
	z := y + "'"
	for contains(FreeNames(m.Body), z) || contains(FreeNames(n), z) || z == x {
		z += "'"
	}
	if log != nil {
		*log = append(*log, fmt.Sprintf("rename λ%s to λ%s", y, z))
	}
	body := SubstNamed(m.Body, y, NVar(z), log)
	return NLam(z, SubstNamed(body, x, n, log))
}

// endregion

func contains(xs []string, x string) bool {
	for _, y := range xs {
		if y == x {
			return true
		}
	}
	return false
}
