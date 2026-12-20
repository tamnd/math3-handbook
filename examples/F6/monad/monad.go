// Package monad computes with monads on finite sets, as in Chapter 8 of
// F6. A monad T is given by tables: the size of T(X) for a set X with n
// elements, the unit, the multiplication and the action of T on maps. The
// package checks the monad laws, composes Kleisli arrows, lists the
// algebras of a monad on a fixed finite set and the list algebras on a
// finite set, and lists the ultrafilters of a finite set. It also has a
// state monad, written as Go functions.
package monad

import "fmt"

// Monad is a monad on the finite sets {0, ..., n-1}. Size(n) is the size
// of T(X) when X has n elements, so T(T(X)) has Size(Size(n)) elements.
// Unit(n) is the table of the unit X → T(X). Mult(n) is the table of the
// multiplication T(T(X)) → T(X). Map(f, m) is the table of T(f) for a map
// f from {0, ..., len(f)-1} to {0, ..., m-1}.
type Monad interface {
	Size(n int) int
	Unit(n int) []int
	Mult(n int) []int
	Map(f []int, m int) []int
}

// Maybe is the monad X ↦ X + 1. The element n of T(X) is the new point,
// "nothing".
type Maybe struct{}

// Size returns n + 1.
func (Maybe) Size(n int) int { return n + 1 }

// Unit sends x to x.
func (Maybe) Unit(n int) []int { return identity(n) }

// Mult keeps the points of X and sends both new points to the new point.
func (Maybe) Mult(n int) []int {
	m := identity(n + 2)
	m[n+1] = n
	return m
}

// Map applies f to the points of X and keeps the new point.
func (Maybe) Map(f []int, m int) []int {
	g := append(append([]int{}, f...), m)
	return g
}

// Power is the power set monad. A subset of {0, ..., n-1} is a bit mask.
type Power struct{}

// Size returns 2 to the power n.
func (Power) Size(n int) int { return 1 << n }

// Unit sends x to the singleton {x}.
func (Power) Unit(n int) []int {
	u := make([]int, n)
	for x := range u {
		u[x] = 1 << x
	}
	return u
}

// Mult sends a set of subsets to their union.
func (Power) Mult(n int) []int {
	m := make([]int, 1<<(1<<n))
	for s := range m {
		for a := 0; a < 1<<n; a++ {
			if s>>a&1 == 1 {
				m[s] |= a
			}
		}
	}
	return m
}

// Map sends a subset to its image under f.
func (Power) Map(f []int, m int) []int {
	g := make([]int, 1<<len(f))
	for s := range g {
		for x, y := range f {
			if s>>x&1 == 1 {
				g[s] |= 1 << y
			}
		}
	}
	return g
}

// Action is the monad X ↦ G × X for a finite group G with the table Mul
// and the identity E. The pair (g, x) is the number g·n + x.
type Action struct {
	Mul [][]int
	E   int
}

// Size returns |G|·n.
func (A Action) Size(n int) int { return len(A.Mul) * n }

// Unit sends x to (e, x).
func (A Action) Unit(n int) []int {
	u := make([]int, n)
	for x := range u {
		u[x] = A.E*n + x
	}
	return u
}

// Mult sends (h, (g, x)) to (hg, x).
func (A Action) Mult(n int) []int {
	k := len(A.Mul)
	m := make([]int, k*k*n)
	for h := 0; h < k; h++ {
		for g := 0; g < k; g++ {
			for x := 0; x < n; x++ {
				m[h*k*n+g*n+x] = A.Mul[h][g]*n + x
			}
		}
	}
	return m
}

// Map sends (g, x) to (g, f(x)).
func (A Action) Map(f []int, m int) []int {
	n := len(f)
	g := make([]int, len(A.Mul)*n)
	for i := range g {
		g[i] = i/n*m + f[i%n]
	}
	return g
}

func identity(n int) []int {
	id := make([]int, n)
	for i := range id {
		id[i] = i
	}
	return id
}

// then returns the table of g ∘ f.
func then(f, g []int) []int {
	h := make([]int, len(f))
	for x, y := range f {
		h[x] = g[y]
	}
	return h
}

func equal(f, g []int) bool {
	if len(f) != len(g) {
		return false
	}
	for i := range f {
		if f[i] != g[i] {
			return false
		}
	}
	return true
}

// maps calls visit on each map from {0, ..., n-1} to {0, ..., m-1}.
func maps(n, m int, visit func(f []int)) {
	f := make([]int, n)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			visit(f)
			return
		}
		for y := 0; y < m; y++ {
			f[i] = y
			rec(i + 1)
		}
	}
	if n == 0 || m > 0 {
		rec(0)
	}
}

// CheckLaws returns nil when T satisfies the monad laws on the sets with
// n elements, and the naturality of the unit and the multiplication for
// all maps between sets with at most n elements.
func CheckLaws(T Monad, n int) error {
	// region laws
	t := T.Size(n)
	mu, eta := T.Mult(n), T.Unit(n)
	if !equal(then(T.Unit(t), mu), identity(t)) { // μ ∘ η_T = 1
		return fmt.Errorf("monad: the left unit law fails on %d points", n)
	}
	if !equal(then(T.Map(eta, t), mu), identity(t)) { // μ ∘ T(η) = 1
		return fmt.Errorf("monad: the right unit law fails on %d points", n)
	}
	left := then(T.Map(mu, t), mu) // μ ∘ T(μ) on T(T(T(X)))
	right := then(T.Mult(t), mu)   // μ ∘ μ_T on T(T(T(X)))
	if !equal(left, right) {
		return fmt.Errorf("monad: the associative law fails on %d points", n)
	}
	// endregion
	for a := 0; a <= n; a++ {
		for b := 0; b <= n; b++ {
			var err error
			maps(a, b, func(f []int) {
				if err != nil {
					return
				}
				Tf := T.Map(f, b)
				if !equal(then(T.Unit(a), Tf), then(f, T.Unit(b))) {
					err = fmt.Errorf("monad: the unit is not natural at %v", f)
				}
				TTf := T.Map(Tf, T.Size(b))
				if !equal(then(T.Mult(a), Tf), then(TTf, T.Mult(b))) {
					err = fmt.Errorf("monad: the multiplication is not natural at %v", f)
				}
			})
			if err != nil {
				return err
			}
		}
	}
	return nil
}

// Kleisli returns the Kleisli composite μ ∘ T(g) ∘ f of f: X → T(Y) and
// g: Y → T(Z), where Z has k elements.
func Kleisli(T Monad, k int, f, g []int) []int {
	// region kleisli
	Tg := T.Map(g, T.Size(k)) // T(g): T(Y) → T(T(Z))
	mu := T.Mult(k)           // μ: T(T(Z)) → T(Z)
	h := make([]int, len(f))
	for x, y := range f {
		h[x] = mu[Tg[y]]
	}
	// endregion
	return h
}

// ComposePartial returns g ∘ f for two partial maps, where -1 means that
// a map is not defined at a point.
func ComposePartial(f, g []int) []int {
	h := make([]int, len(f))
	for x, y := range f {
		h[x] = -1
		if y >= 0 {
			h[x] = g[y]
		}
	}
	return h
}

// ListKleisli returns the Kleisli composite of two maps into lists: the
// list of x is the concatenation of the lists g(y) for y in f(x).
func ListKleisli(f, g func(int) []int) func(int) []int {
	return func(x int) []int {
		var out []int
		for _, y := range f(x) {
			out = append(out, g(y)...)
		}
		return out
	}
}

// Algebras returns the structure maps a: T(X) → X of the algebras of T on
// the set X = {0, ..., n-1}, as tables.
func Algebras(T Monad, n int) [][]int {
	t := T.Size(n)
	eta, mu := T.Unit(n), T.Mult(n)
	fixed := make([]int, t)
	for i := range fixed {
		fixed[i] = -1
	}
	for x, i := range eta {
		fixed[i] = x // a ∘ η = 1 fixes a on the image of η
	}
	var out [][]int
	a := make([]int, t)
	var rec func(i int)
	rec = func(i int) {
		if i == t {
			// region algebras
			Ta := T.Map(a, n) // T(a): T(T(X)) → T(X)
			for s := range mu {
				if a[mu[s]] != a[Ta[s]] { // a ∘ μ = a ∘ T(a)
					return
				}
			}
			out = append(out, append([]int{}, a...))
			// endregion
			return
		}
		if fixed[i] >= 0 {
			a[i] = fixed[i]
			rec(i + 1)
			return
		}
		for x := 0; x < n; x++ {
			a[i] = x
			rec(i + 1)
		}
	}
	rec(0)
	return out
}

// Lists returns the lists of elements of {0, ..., n-1} of length at most
// k, shortest first.
func Lists(n, k int) [][]int {
	out := [][]int{{}}
	level := [][]int{{}}
	for l := 1; l <= k; l++ {
		var next [][]int
		for _, w := range level {
			for x := 0; x < n; x++ {
				next = append(next, append(append([]int{}, w...), x))
			}
		}
		out = append(out, next...)
		level = next
	}
	return out
}

func key(w []int) string { return fmt.Sprint(w) }

// ListAlgebras returns the maps a from the lists of length at most k on
// {0, ..., n-1} to {0, ..., n-1} with a([x]) = x and a(concat(L)) =
// a(a(L)) for each list of lists L with at most k entries in all and at
// most k members. Each map is a table indexed by Lists(n, k).
func ListAlgebras(n, k int) [][]int {
	words := Lists(n, k)
	index := map[string]int{}
	for i, w := range words {
		index[key(w)] = i
	}
	// The lists of lists with at most k members and k entries in all.
	var lol [][][]int
	var rec func(cur [][]int, total int)
	rec = func(cur [][]int, total int) {
		lol = append(lol, append([][]int{}, cur...))
		if len(cur) == k {
			return
		}
		for _, w := range words {
			if total+len(w) <= k {
				rec(append(cur, w), total+len(w))
			}
		}
	}
	rec(nil, 0)
	var out [][]int
	a := make([]int, len(words))
	var fill func(i int)
	fill = func(i int) {
		if i == len(words) {
			for _, L := range lol {
				var flat, inner []int
				for _, w := range L {
					flat = append(flat, w...)
					inner = append(inner, a[index[key(w)]])
				}
				if a[index[key(flat)]] != a[index[key(inner)]] {
					return
				}
			}
			out = append(out, append([]int{}, a...))
			return
		}
		if len(words[i]) == 1 {
			a[i] = words[i][0]
			fill(i + 1)
			return
		}
		for x := 0; x < n; x++ {
			a[i] = x
			fill(i + 1)
		}
	}
	fill(0)
	return out
}

// Ultrafilters returns the ultrafilters on {0, ..., n-1}. A family of
// subsets is a bit mask over the 2^n subsets.
func Ultrafilters(n int) []uint64 {
	full := 1<<n - 1
	var out []uint64
	for F := uint64(0); F < 1<<(1<<n); F++ {
		in := func(a int) bool { return F>>a&1 == 1 }
		// region ultrafilter
		ok := !in(0) && in(full)
		for a := 0; a <= full && ok; a++ {
			if in(a) == in(full&^a) { // exactly one of A and X \ A
				ok = false
			}
			for b := 0; b <= full && ok; b++ {
				if in(a) && a&b == a && !in(b) { // upward closed
					ok = false
				}
				if in(a) && in(b) && !in(a&b) { // closed under ∩
					ok = false
				}
			}
		}
		// endregion
		if ok {
			out = append(out, F)
		}
	}
	return out
}

// Principal returns the ultrafilter of the subsets of {0, ..., n-1} that
// contain x.
func Principal(n, x int) uint64 {
	var F uint64
	for a := 0; a < 1<<n; a++ {
		if a>>x&1 == 1 {
			F |= 1 << a
		}
	}
	return F
}

// region state

// State is a program that reads a state of type S and returns a value of
// type A and a new state.
type State[S, A any] func(S) (A, S)

// Return is the unit: it returns a and keeps the state.
func Return[S, A any](a A) State[S, A] {
	return func(s S) (A, S) { return a, s }
}

// Bind runs p, then runs k on its value: the Kleisli composite.
func Bind[S, A, B any](p State[S, A], k func(A) State[S, B]) State[S, B] {
	return func(s S) (B, S) {
		a, s1 := p(s)
		return k(a)(s1)
	}
}

// Tick returns the counter and adds one to it.
func Tick() State[int, int] {
	return func(n int) (int, int) { return n, n + 1 }
}

// endregion

// Label numbers the members of a list from the state, with Tick.
func Label(xs []string) State[int, []string] {
	if len(xs) == 0 {
		return Return[int]([]string{})
	}
	return Bind(Tick(), func(i int) State[int, []string] {
		return Bind(Label(xs[1:]), func(rest []string) State[int, []string] {
			return Return[int](append([]string{fmt.Sprintf("%d:%s", i, xs[0])}, rest...))
		})
	})
}
