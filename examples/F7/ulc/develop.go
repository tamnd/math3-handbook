package ulc

// region develop
// Develop gives the complete development M* of m: it contracts every redex
// of m at once, from the inside out. x* = x, (λx.M)* = λx.M*,
// ((λx.M)N)* = M*[x := N*], and (MN)* = M* N* when M is not a λ.
func Develop(m *Term) *Term {
	switch m.Kind {
	case Lam:
		return &Term{Kind: Lam, Name: m.Name, Body: Develop(m.Body)}
	case App:
		if m.Fun.Kind == Lam {
			return Beta(Develop(m.Fun.Body), Develop(m.Arg))
		}
		return A(Develop(m.Fun), Develop(m.Arg))
	}
	return m
}

// endregion

// Parallel lists the terms n with m ⇒ n, where ⇒ is the parallel reduction:
// x ⇒ x; λx.M ⇒ λx.M' and M N ⇒ M' N' and (λx.M)N ⇒ M'[x := N'] when
// M ⇒ M' and N ⇒ N'. The list has no repeats. It is finite, since each
// step of ⇒ contracts a set of redexes of m.
func Parallel(m *Term) []*Term {
	var out []*Term
	seen := map[string]bool{}
	add := func(n *Term) {
		if k := Key(n); !seen[k] {
			seen[k] = true
			out = append(out, n)
		}
	}
	switch m.Kind {
	case Var, Free:
		add(m)
	case Lam:
		for _, b := range Parallel(m.Body) {
			add(&Term{Kind: Lam, Name: m.Name, Body: b})
		}
	case App:
		fs, as := Parallel(m.Fun), Parallel(m.Arg)
		for _, f := range fs {
			for _, a := range as {
				add(A(f, a))
			}
		}
		if m.Fun.Kind == Lam {
			for _, b := range Parallel(m.Fun.Body) {
				for _, a := range as {
					add(Beta(b, a))
				}
			}
		}
	}
	return out
}

// ParallelTo says whether m ⇒ n.
func ParallelTo(m, n *Term) bool {
	for _, k := range Parallel(m) {
		if Equal(k, n) {
			return true
		}
	}
	return false
}

// Terms lists all terms of the given size whose free variables are among
// the names given and whose indices are all bound. depth is the number of λs
// around the place of the term.
func Terms(size, depth int, free []string) []*Term {
	if size <= 0 {
		return nil
	}
	var out []*Term
	if size == 1 {
		for i := 0; i < depth; i++ {
			out = append(out, V(i))
		}
		for _, x := range free {
			out = append(out, F(x))
		}
		return out
	}
	for _, b := range Terms(size-1, depth+1, free) {
		out = append(out, L(b))
	}
	for k := 1; k < size-1; k++ {
		for _, f := range Terms(k, depth, free) {
			for _, a := range Terms(size-1-k, depth, free) {
				out = append(out, A(f, a))
			}
		}
	}
	return out
}

// TriangleCounterexample checks the triangle lemma, m ⇒ n gives n ⇒ m*, on
// all terms up to the given size with free variables among free. It gives
// the number of pairs (m, n) checked, and a pair where the lemma fails, if
// there is one.
func TriangleCounterexample(size int, free []string) (int, *Term, *Term) {
	count := 0
	for s := 1; s <= size; s++ {
		for _, m := range Terms(s, 0, free) {
			star := Develop(m)
			for _, n := range Parallel(m) {
				count++
				if !ParallelTo(n, star) {
					return count, m, n
				}
			}
		}
	}
	return count, nil, nil
}
