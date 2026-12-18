package stlc

import (
	"fmt"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

func TestTypeRoundTrip(t *testing.T) {
	for _, s := range []string{"o", "o → o", "(o → o) → o → o", "o × o → o + o", "(α → β → γ) → (α → β) → α → γ", "(o + o) × o", "o × (o × o)"} {
		if got := MustType(s).String(); got != s {
			t.Errorf("%s printed as %s", s, got)
		}
	}
}

func ExampleCheck() {
	d, err := Check(nil, MustParse("λf:o→o.λx:o.f(fx)"))
	fmt.Print(d, err, "\n")
	_, err = Check(nil, MustParse("λx:o.xx"))
	fmt.Println(err)
	_, err = Check(nil, MustParse("λx:o→o.xx"))
	fmt.Println(err)
	// Output:
	// (→I) ⊢ λf:o → o.λx:o.f(fx) : (o → o) → o → o
	//   (→I) f:o → o ⊢ λx:o.f(fx) : o → o
	//     (→E) f:o → o, x:o ⊢ f(fx) : o
	//       (var) f:o → o, x:o ⊢ f : o → o
	//       (→E) f:o → o, x:o ⊢ fx : o
	//         (var) f:o → o, x:o ⊢ f : o → o
	//         (var) f:o → o, x:o ⊢ x : o
	//  <nil>
	// (→E) x has type o, not a function type
	// (→E) x needs an argument of type o, but x has type o → o
}

func ExampleCheck_s() {
	d, err := Check(nil, MustParse("λx:o→o→o.λy:o→o.λz:o.xz(yz)"))
	fmt.Print(d, err, "\n")
	fmt.Println(d.Height())
	// Output:
	// (→I) ⊢ λx:o → o → o.λy:o → o.λz:o.xz(yz) : (o → o → o) → (o → o) → o → o
	//   (→I) x:o → o → o ⊢ λy:o → o.λz:o.xz(yz) : (o → o) → o → o
	//     (→I) x:o → o → o, y:o → o ⊢ λz:o.xz(yz) : o → o
	//       (→E) x:o → o → o, y:o → o, z:o ⊢ xz(yz) : o
	//         (→E) x:o → o → o, y:o → o, z:o ⊢ xz : o → o
	//           (var) x:o → o → o, y:o → o, z:o ⊢ x : o → o → o
	//           (var) x:o → o → o, y:o → o, z:o ⊢ z : o
	//         (→E) x:o → o → o, y:o → o, z:o ⊢ yz : o
	//           (var) x:o → o → o, y:o → o, z:o ⊢ y : o → o
	//           (var) x:o → o → o, y:o → o, z:o ⊢ z : o
	//  <nil>
	// 6
}

func ExampleReport() {
	for _, s := range []string{"I", "K", "S", "SKK", "λf.λx.f(fx)", "λx.xx", "B"} {
		fmt.Print(Report(s))
	}
	// Output:
	// λx.x
	//   type α → α
	// λx.λy.x
	//   type α → β → α
	// λx.λy.λz.xz(yz)
	//   equation t1 = t3 → t4
	//   equation t2 = t3 → t5
	//   equation t4 = t5 → t6
	//   put t3 → t4 for t1
	//   put t3 → t5 for t2
	//   put t5 → t6 for t4
	//   type (α → β → γ) → (α → β) → α → γ
	// (λx.λy.λz.xz(yz))(λx.λy.x)(λx.λy.x)
	//   equation t1 = t3 → t4
	//   equation t2 = t3 → t5
	//   equation t4 = t5 → t6
	//   equation t1 → t2 → t3 → t6 = (t7 → t8 → t7) → t9
	//   equation t9 = (t10 → t11 → t10) → t12
	//   put t3 → t4 for t1
	//   put t3 → t5 for t2
	//   put t5 → t6 for t4
	//   split (t3 → t5 → t6) → (t3 → t5) → t3 → t6 = (t7 → t8 → t7) → t9
	//   split t3 → t5 → t6 = t7 → t8 → t7
	//   put t7 for t3
	//   split t5 → t6 = t8 → t7
	//   put t8 for t5
	//   put t7 for t6
	//   put (t7 → t8) → t7 → t7 for t9
	//   split (t7 → t8) → t7 → t7 = (t10 → t11 → t10) → t12
	//   split t7 → t8 = t10 → t11 → t10
	//   put t10 for t7
	//   put t11 → t10 for t8
	//   put t10 → t10 for t12
	//   type α → α
	// λf.λx.f(fx)
	//   equation t1 = t2 → t3
	//   equation t1 = t3 → t4
	//   put t2 → t3 for t1
	//   split t2 → t3 = t3 → t4
	//   put t3 for t2
	//   put t4 for t3
	//   type (α → α) → α → α
	// λx.xx
	//   equation t1 = t1 → t2
	//   fail t1 = t1 → t2: t1 occurs in t1 → t2
	//   no solution: t1 occurs in t1 → t2
	// λx.λy.λz.x(yz)
	//   equation t2 = t3 → t4
	//   equation t1 = t4 → t5
	//   put t3 → t4 for t2
	//   put t4 → t5 for t1
	//   type (α → β) → (γ → α) → γ → β
}

// Each closed Church-style term of the examples has a type that is an
// instance of the principal type of its erasure.
func TestChurchCurry(t *testing.T) {
	for _, s := range []string{"λf:o→o.λx:o.f(fx)", "λx:o→o→o.λy:o→o.λz:o.xz(yz)", "λx:o.λy:o→o.x", "λx:(o→o)→o.λy:o→o.x y"} {
		m := MustParse(s)
		d, err := Check(nil, m)
		if err != nil {
			t.Fatal(err)
		}
		p, _, _, err := Principal(Forget(m))
		if err != nil || !Instance(d.Type, p) {
			t.Errorf("%s : %s is not an instance of %v (%v)", s, d.Type, p, err)
		}
	}
}

// region stlc-subject-test
// closedTerms lists the closed terms of sizes 1 to n. Each λ gets a name
// by its depth: x, y, z, u, v, w, and then primes.
func closedTerms(n int) []*ulc.Term {
	var out []*ulc.Term
	for s := 1; s <= n; s++ {
		for _, m := range ulc.Terms(s, 0, nil) {
			out = append(out, name(m, 0))
		}
	}
	return out
}

func name(m *ulc.Term, depth int) *ulc.Term {
	switch m.Kind {
	case ulc.Lam:
		return ulc.LN(fmt.Sprint(string("xyzuvw"[depth%6]), strings.Repeat("'", depth/6)), name(m.Body, depth+1))
	case ulc.App:
		return ulc.A(name(m.Fun, depth), name(m.Arg, depth))
	}
	return m
}

// ExampleTypable checks subject reduction on all closed terms up to size 10:
// for each typable term M and each one-step reduct N, N is typable and the
// principal type of M is an instance of that of N. It counts the terms,
// the typable ones, the pairs checked, and the pairs where the principal
// type of N is strictly more general.
func ExampleTypable() {
	all, typable, pairs, wider := 0, 0, 0, 0
	var first [2]*ulc.Term
	for _, m := range closedTerms(10) {
		all++
		a := Typable(m)
		if a == nil {
			continue
		}
		typable++
		for _, n := range ulc.Reducts(m, false) {
			pairs++
			b := Typable(n)
			if b == nil || !Instance(a, b) {
				fmt.Println("subject reduction fails:", ulc.Show(m), ulc.Show(n))
			}
			if !Instance(b, a) {
				wider++
				if first[0] == nil {
					first = [2]*ulc.Term{m, n}
				}
			}
		}
	}
	fmt.Println(all, typable, pairs, wider)
	m, n := first[0], first[1]
	fmt.Println(ulc.Show(m), ":", Typable(m))
	fmt.Println(ulc.Show(n), ":", Typable(n))
	// Output:
	// 10180 6376 5417 301
	// λx.λy.(λz.y)(yx) : α → (α → β) → α → β
	// λx.λy.y : α → β → β
}

// endregion

// ExampleTypable_expansion finds the smallest closed terms M that have no
// type but have a typable one-step reduct.
func ExampleTypable_expansion() {
	for _, m := range closedTerms(10) {
		if Typable(m) != nil {
			continue
		}
		for _, n := range ulc.Reducts(m, false) {
			if b := Typable(n); b != nil {
				fmt.Println(ulc.Show(m), "→", ulc.Show(n), ":", b)
				return
			}
		}
	}
	// Output:
	// λx.(λy.x)(xx) → λx.x : α → α
}

// ExampleLongest_typed checks strong normalization on all typable closed
// terms up to size 10: each has a finite reduction graph with no cycle. It
// prints the number of terms and the largest ν with a term that has it.
func ExampleLongest_typed() {
	count, best := 0, -1
	var arg *ulc.Term
	for _, m := range closedTerms(10) {
		if Typable(m) == nil {
			continue
		}
		count++
		nu, ok := ulc.Longest(m, 5000)
		if !ok {
			fmt.Println("not strongly normalizing?", ulc.Show(m))
		}
		if nu > best {
			best, arg = nu, m
		}
	}
	fmt.Println(count, best, ulc.Show(arg), Typable(arg))
	// Output:
	// 6376 3 λx.(λy.y(yx))(λy.y) α → α
}

func ExampleWeakNormalize() {
	m, _ := Index(Twos(2))
	steps, ok := WeakNormalize(nil, m, 100)
	fmt.Print(TraceWeak(steps))
	fmt.Println(ok)
	for k := 1; k <= 3; k++ {
		m, _ := Index(Twos(k))
		d, _ := Check(nil, Twos(k))
		steps, ok := WeakNormalize(nil, m, 2000)
		no, ok2 := ulc.Reduce(ulc.NormalOrder, Erase(m), 2000)
		last := Erase(steps[len(steps)-1].Term)
		n, _ := ReadNumeral(last)
		fmt.Println(k, d.Type, ulc.Size(Erase(m)), steps[0].D, len(steps)-1, ok, len(no)-1, ok2, ulc.Size(last), n)
	}
	// Output:
	// 0   (4,1)  contract degree 4 at ""  (λf.λx.f(fx))(λf.λx.f(fx))
	// 1   (3,2)  contract degree 3 at "ba"  λx.(λf.λx.f(fx))((λf.λx.f(fx))x)
	// 2   (3,1)  contract degree 3 at "b"  λx.(λf.λx.f(fx))(λx'.x(xx'))
	// 3   (2,2)  contract degree 2 at "bba"  λx.λx'.(λx'.x(xx'))((λx'.x(xx'))x')
	// 4   (2,1)  contract degree 2 at "bb"  λx.λx'.(λx'.x(xx'))(x(xx'))
	// 5   (0,0)  normal  λx.λx'.x(x(x(xx')))
	// true
	// 1 (o → o) → o → o 7 0 0 true 0 true 7 2
	// 2 (o → o) → o → o 15 4 5 true 6 true 11 4
	// 3 (o → o) → o → o 23 5 24 true 42 true 35 16
}

func ExampleTwos() {
	fmt.Println(Twos(3))
	// Output:
	// (λf:((o → o) → o → o) → (o → o) → o → o.λx:(o → o) → o → o.f(fx))(λf:(o → o) → o → o.λx:o → o.f(fx))(λf:o → o.λx:o.f(fx))
}

func ExampleParse() {
	for _, s := range []string{"λp:o×o.⟨snd p, fst p⟩", "λs:o+o.case s of inl x ⇒ inr[o] x | inr y ⇒ inl[o] y"} {
		d, err := Check(nil, MustParse(s))
		fmt.Println(d.Term, ":", d.Type, err)
	}
	// Output:
	// λp:o × o.⟨snd p, fst p⟩ : o × o → o × o <nil>
	// λs:o + o.case s of inl x ⇒ inr[o] x | inr y ⇒ inl[o] y : o + o → o + o <nil>
}

// region stlc-numerals-test
// ExampleValue computes three typed terms on the numerals 0 to 3, with
// N = (o → o) → o → o: one row for each first argument.
func ExampleValue() {
	terms := []struct {
		src   string
		arity int
	}{
		{"λm:N.λn:N.λf:o→o.λx:o.m f (n f x)", 2},
		{"λm:N.λn:N.λf:o→o.m (n f)", 2},
		{"λn:N.λf:o→o.λx:o.n (λy:o.x) (f x)", 1},
	}
	for _, t := range terms {
		m := MustParse(t.src)
		d, err := Check(nil, m)
		fmt.Println(t.src, TEqual(d.Type, MustType(strings.Repeat("N → ", t.arity)+"N")), err)
		u := ulc.ToIndex(Forget(m))
		row := func(args ...int) string {
			v, ok := Value(u, 1000, args...)
			if !ok {
				return "?"
			}
			return fmt.Sprint(v)
		}
		for a := 0; a <= 3; a++ {
			if t.arity == 1 {
				fmt.Print(row(a), " ")
				continue
			}
			fmt.Println(row(a, 0), row(a, 1), row(a, 2), row(a, 3))
		}
		if t.arity == 1 {
			fmt.Println()
		}
	}
	// Output:
	// λm:N.λn:N.λf:o→o.λx:o.m f (n f x) true <nil>
	// 0 1 2 3
	// 1 2 3 4
	// 2 3 4 5
	// 3 4 5 6
	// λm:N.λn:N.λf:o→o.m (n f) true <nil>
	// 0 0 0 0
	// 0 1 2 3
	// 0 2 4 6
	// 0 3 6 9
	// λn:N.λf:o→o.λx:o.n (λy:o.x) (f x) true <nil>
	// 1 0 0 0
}

// endregion
