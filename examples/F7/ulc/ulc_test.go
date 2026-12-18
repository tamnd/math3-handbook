package ulc

import (
	"fmt"
	"strings"
	"testing"
)

func show(ts []*Term, normal bool) {
	fmt.Print(Trace(ts))
	fmt.Println("normal:", normal)
}

// The two reductions of the opening term (fig:ulc-opening, sec:ulc-strategies).
func ExampleReduce() {
	m := P("(λx.xx)((λy.y)z)")
	show(Reduce(NormalOrder, m, 20))
	show(Reduce(ApplicativeOrder, m, 20))
	// Output:
	// 0  (λx.xx)((λy.y)z)
	// 1  (λy.y)z((λy.y)z)
	// 2  z((λy.y)z)
	// 3  zz
	// normal: true
	// 0  (λx.xx)((λy.y)z)
	// 1  (λx.xx)z
	// 2  zz
	// normal: true
}

// The reduction graph of the opening term (fig:ulc-opening).
func ExampleReductionGraph() {
	g := ReductionGraph(P("(λx.xx)((λy.y)z)"), false, 100)
	for i, n := range g.Nodes {
		fmt.Println(i, Show(n))
	}
	fmt.Println(g.Edges, g.Complete)
	// Output:
	// 0 (λx.xx)((λy.y)z)
	// 1 (λy.y)z((λy.y)z)
	// 2 (λx.xx)z
	// 3 z((λy.y)z)
	// 4 (λy.y)zz
	// 5 zz
	// [[0 1] [0 2] [1 3] [1 4] [2 5] [3 5] [4 5]] true
}

// Curry's substitution renames a bound variable that would capture a free
// one (sec:ulc-substitution, fig:ulc-capture, exr:ulc-rename).
func ExampleSubstNamed() {
	for _, c := range [][3]string{
		{"λy.xy", "x", "y"},
		{"λy.λy'.xyy'", "x", "yy'"},
		{"λy.yx", "x", "z"},
		{"λx.yx", "x", "z"},
		{"λz.xz", "x", "y"},
	} {
		var log []string
		r := SubstNamed(MustParse(c[0]), c[1], MustParse(c[2]), &log)
		fmt.Printf("(%s)[%s := %s] = %s %v\n", c[0], c[1], c[2], r, log)
	}
	// Output:
	// (λy.xy)[x := y] = λy'.yy' [rename λy to λy']
	// (λy.λy'.xyy')[x := yy'] = λy''.λy'''.yy'y''y''' [rename λy to λy'' rename λy' to λy''']
	// (λy.yx)[x := z] = λy.yz []
	// (λx.yx)[x := z] = λx.yx []
	// (λz.xz)[x := y] = λz.yz []
}

// Terms with names and with indices (sec:ulc-de-bruijn, exr:ulc-indices).
func ExampleToIndex() {
	for _, s := range []string{
		"λx.x(λy.yx)z", "λx.λy.λz.xz(yz)", "λx.λy.x", "(λx.xx)(λx.xx)",
		"λf.(λx.f(xx))(λx.f(xx))", "λx.λy.yx", "λf.λx.f(fx)", "λx.x(λy.xy)y",
		"λx.λy.xy", "λy.λx.yx", "λx.λy.yx", "λx.(λy.y)x", "λy.(λx.x)y",
	} {
		m := P(s)
		fmt.Printf("%s = %s, back %s\n", s, m, Show(m))
	}
	// Output:
	// λx.x(λy.yx)z = λ.0 (λ.0 1) z, back λx.x(λy.yx)z
	// λx.λy.λz.xz(yz) = λ.λ.λ.2 0 (1 0), back λx.λy.λz.xz(yz)
	// λx.λy.x = λ.λ.1, back λx.λy.x
	// (λx.xx)(λx.xx) = (λ.0 0) (λ.0 0), back (λx.xx)(λx.xx)
	// λf.(λx.f(xx))(λx.f(xx)) = λ.(λ.1 (0 0)) (λ.1 (0 0)), back λf.(λx.f(xx))(λx.f(xx))
	// λx.λy.yx = λ.λ.0 1, back λx.λy.yx
	// λf.λx.f(fx) = λ.λ.1 (1 0), back λf.λx.f(fx)
	// λx.x(λy.xy)y = λ.0 (λ.1 0) y, back λx.x(λy.xy)y
	// λx.λy.xy = λ.λ.1 0, back λx.λy.xy
	// λy.λx.yx = λ.λ.1 0, back λy.λx.yx
	// λx.λy.yx = λ.λ.0 1, back λx.λy.yx
	// λx.(λy.y)x = λ.(λ.0) 0, back λx.(λy.y)x
	// λy.(λx.x)y = λ.(λ.0) 0, back λy.(λx.x)y
}

// Names come back with primes where a name would capture (sec:ulc-de-bruijn).
func ExampleToNamed() {
	for _, m := range []*Term{
		L(L(A(V(1), V(0)))),
		LN("y", A(F("y"), V(0))),
		LN("x", LN("x", A(V(1), V(0)))),
	} {
		fmt.Println(m, "=", Show(m))
	}
	// Output:
	// λ.λ.1 0 = λx.λx'.xx'
	// λ.y 0 = λy'.yy'
	// λ.λ.1 0 = λx.λx'.xx'
}

// β on indices: the contraction of (λx.λy.xy)y (sec:ulc-de-bruijn).
func ExampleBeta() {
	m := P("(λx.λy.xy)y")
	n := Beta(m.Fun.Body, m.Arg)
	fmt.Println(m, "->", n, "=", Show(n))
	fmt.Println(Shift(1, 0, P("λx.x(λy.yx)z").Body))
	fmt.Println(Subst(0, F("w"), P("λx.x(λy.yx)z").Body))
	// Output:
	// (λ.λ.1 0) y -> λ.y 0 = λy'.yy'
	// 1 (λ.0 2) z
	// w (λ.0 w) z
}

// Terms with no normal form, and terms with one and an infinite reduction
// (sec:ulc-beta-eta, fig:ulc-omega, prop:ulc-omega).
func ExampleReduce_omega() {
	for _, s := range []string{"Ω", "(λx.y)Ω", "K I Ω"} {
		g := ReductionGraph(P(s), false, 100)
		fmt.Println(s, len(g.Nodes), g.Edges, g.Complete)
		for i, n := range g.Nodes {
			fmt.Println(" ", i, Show(n))
		}
	}
	g := ReductionGraph(P("(λx.xxx)(λx.xxx)"), false, 5)
	for _, n := range g.Nodes {
		fmt.Println(Size(n), Show(n))
	}
	// Output:
	// Ω 1 [[0 0]] true
	//   0 (λx.xx)(λx.xx)
	// (λx.y)Ω 2 [[0 1] [0 0]] true
	//   0 (λx.y)((λx.xx)(λx.xx))
	//   1 y
	// K I Ω 3 [[0 1] [0 0] [1 2] [1 1]] true
	//   0 (λx.λy.x)(λx.x)((λx.xx)(λx.xx))
	//   1 (λy.λx.x)((λx.xx)(λx.xx))
	//   2 λx.x
	// 13 (λx.xxx)(λx.xxx)
	// 20 (λx.xxx)(λx.xxx)(λx.xxx)
	// 27 (λx.xxx)(λx.xxx)(λx.xxx)(λx.xxx)
	// 34 (λx.xxx)(λx.xxx)(λx.xxx)(λx.xxx)(λx.xxx)
	// 41 (λx.xxx)(λx.xxx)(λx.xxx)(λx.xxx)(λx.xxx)(λx.xxx)
}

// ν(M), the length of the longest reduction (exr:ulc-nu), and the size of the
// reduction graph.
func ExampleLongest() {
	for _, s := range []string{
		"(λx.xx)((λy.y)z)", "(λx.x((λy.y)x))((λz.z)w)", "S K K",
		"(λf.λx.f(fx))(λf.λx.f(fx))", "(λx.xx)(λy.(λz.z)y)",
	} {
		nu, ok := Longest(P(s), 1000)
		g := ReductionGraph(P(s), false, 1000)
		fmt.Println(s, len(g.Nodes), nu, ok)
	}
	_, ok := Longest(P("(λx.y)Ω"), 1000)
	fmt.Println(ok)
	// Output:
	// (λx.xx)((λy.y)z) 6 3 true
	// (λx.x((λy.y)x))((λz.z)w) 10 4 true
	// S K K 9 5 true
	// (λf.λx.f(fx))(λf.λx.f(fx)) 12 6 true
	// (λx.xx)(λy.(λz.z)y) 8 4 true
	// false
}

// The diamond fails for β (prop:ulc-diamond-fails, fig:ulc-diamond).
func ExampleReducts() {
	m := P("(λx.xx)((λy.y)z)")
	for _, n := range Reducts(m, false) {
		var rs []string
		for _, k := range Reducts(n, false) {
			rs = append(rs, Show(k))
		}
		fmt.Println(Show(n), "->", strings.Join(rs, ", "))
	}
	// Output:
	// (λy.y)z((λy.y)z) -> z((λy.y)z), (λy.y)zz
	// (λx.xx)z -> zz
}

// η-steps (prop:ulc-eta-confluent, exr:ulc-eta).
func ExampleReducts_eta() {
	for _, s := range []string{"λx.(λy.fy)x", "λx.(λy.y)x", "λx.λy.fxy", "λx.xx"} {
		var rs []string
		for _, k := range Reducts(P(s), true) {
			rs = append(rs, Show(k))
		}
		fmt.Println(s, "->", strings.Join(rs, ", "))
	}
	// Output:
	// λx.(λy.fy)x -> λy.fy
	// λx.(λy.y)x -> λy.y
	// λx.λy.fxy -> λx.fx
	// λx.xx ->
}

// Complete developments and parallel reducts (fig:ulc-development,
// fig:ulc-triangle, exr:ulc-develop).
func ExampleDevelop() {
	for _, s := range []string{
		"(λx.x((λy.y)x))((λz.z)w)", "(λx.xx)((λy.y)z)", "(λx.xx)(λy.(λz.z)y)", "S K K",
	} {
		m := P(s)
		fmt.Println(s, "* =", Show(Develop(m)), "redexes", len(Redexes(m, false)))
		for _, n := range Parallel(m) {
			fmt.Println("  =>", Show(n), ParallelTo(n, Develop(m)))
		}
	}
	// Output:
	// (λx.x((λy.y)x))((λz.z)w) * = ww redexes 3
	//   => (λx.x((λy.y)x))((λz.z)w) true
	//   => (λx.x((λy.y)x))w true
	//   => (λx.xx)((λz.z)w) true
	//   => (λx.xx)w true
	//   => (λz.z)w((λy.y)((λz.z)w)) true
	//   => w((λy.y)w) true
	//   => (λz.z)w((λz.z)w) true
	//   => ww true
	// (λx.xx)((λy.y)z) * = zz redexes 2
	//   => (λx.xx)((λy.y)z) true
	//   => (λx.xx)z true
	//   => (λy.y)z((λy.y)z) true
	//   => zz true
	// (λx.xx)(λy.(λz.z)y) * = (λy.y)(λy.y) redexes 2
	//   => (λx.xx)(λy.(λz.z)y) true
	//   => (λx.xx)(λy.y) true
	//   => (λy.(λz.z)y)(λy.(λz.z)y) true
	//   => (λy.y)(λy.y) true
	// S K K * = (λy.λz.(λx.λy.x)z(yz))(λx.λy.x) redexes 1
	//   => (λx.λy.λz.xz(yz))(λx.λy.x)(λx.λy.x) true
	//   => (λy.λz.(λx.λy.x)z(yz))(λx.λy.x) true
}

// The development inside out, one redex at a time (fig:ulc-development).
func ExampleContract() {
	m := P("(λx.x((λy.y)x))((λz.z)w)")
	for _, p := range []Path{"fba", "a", ""} {
		m = Contract(m, p)
		fmt.Println(p, Show(m))
	}
	// Output:
	// fba (λx.xx)((λz.z)w)
	// a (λx.xx)w
	//  ww
}

// The triangle lemma on all terms up to size 8 with the free variable z
// (sec:ulc-confluence).
func ExampleTriangleCounterexample() {
	for n := 1; n <= 8; n++ {
		c, m, k := TriangleCounterexample(n, []string{"z"})
		fmt.Println(n, len(Terms(n, 0, []string{"z"})), c, m == nil && k == nil)
	}
	// Output:
	// 1 1 1 true
	// 2 2 3 true
	// 3 4 7 true
	// 4 12 21 true
	// 5 38 72 true
	// 6 127 254 true
	// 7 464 973 true
	// 8 1763 3949 true
}

// Normal order and applicative order on twenty terms (sec:ulc-strategies,
// exr:ulc-twenty).
var twenty = []string{
	"(λx.xx)((λy.y)z)", "(λx.x((λy.y)x))((λz.z)w)", "(λx.y)Ω", "Ω", "S K K",
	"K I Ω", "(λx.λy.x)ab", "λx.(λy.y)x", "(λf.λx.f(fx))(λf.λx.f(fx))",
	"(λx.xxx)(λx.xxx)", "λz.(λx.λy.x)z", "(λx.λy.xy)y", "(λx.xx)(λy.(λz.z)y)",
	"S I I a", "B f g x", "Y f", "(λx.λy.yx)a(λz.z)", "(λx.λy.y)Ω",
	"(λn.λf.λx.f(nfx))(λf.λx.fx)", "(λx.xx)(λx.λy.y)",
}

func steps(s Strategy, m *Term) string {
	ts, ok := Reduce(s, m, 50)
	if !ok {
		return "-"
	}
	return fmt.Sprint(len(ts) - 1)
}

func ExampleReduce_twenty() {
	for i, s := range twenty {
		m := P(s)
		nf := "-"
		if ts, ok := Reduce(NormalOrder, m, 50); ok {
			nf = Show(ts[len(ts)-1])
		}
		fmt.Printf("%d | %s | %s | %s | %s\n", i+1, s, steps(NormalOrder, m), steps(ApplicativeOrder, m), nf)
	}
	// Output:
	// 1 | (λx.xx)((λy.y)z) | 3 | 2 | zz
	// 2 | (λx.x((λy.y)x))((λz.z)w) | 4 | 3 | ww
	// 3 | (λx.y)Ω | 1 | - | y
	// 4 | Ω | - | - | -
	// 5 | S K K | 4 | 4 | λz.z
	// 6 | K I Ω | 2 | - | λx.x
	// 7 | (λx.λy.x)ab | 2 | 2 | a
	// 8 | λx.(λy.y)x | 1 | 1 | λx.x
	// 9 | (λf.λx.f(fx))(λf.λx.f(fx)) | 6 | 5 | λx.λx'.x(x(x(xx')))
	// 10 | (λx.xxx)(λx.xxx) | - | - | -
	// 11 | λz.(λx.λy.x)z | 1 | 1 | λz.λy.z
	// 12 | (λx.λy.xy)y | 1 | 1 | λy'.yy'
	// 13 | (λx.xx)(λy.(λz.z)y) | 4 | 3 | λy.y
	// 14 | S I I a | 5 | 5 | aa
	// 15 | B f g x | 3 | 3 | f(gx)
	// 16 | Y f | - | - | -
	// 17 | (λx.λy.yx)a(λz.z) | 3 | 3 | a
	// 18 | (λx.λy.y)Ω | 1 | - | λy.y
	// 19 | (λn.λf.λx.f(nfx))(λf.λx.fx) | 3 | 3 | λf.λx.f(fx)
	// 20 | (λx.xx)(λx.λy.y) | 2 | 2 | λy.y
}

// The traces of sec:ulc-strategies.
func ExampleReduce_strategies() {
	for _, s := range []string{"(λx.y)Ω", "S K K", "(λf.λx.f(fx))(λf.λx.f(fx))"} {
		ts, ok := Reduce(NormalOrder, P(s), 3)
		if s != "(λx.y)Ω" {
			ts, ok = Reduce(NormalOrder, P(s), 50)
		}
		show(ts, ok)
		ts, ok = Reduce(ApplicativeOrder, P(s), 3)
		if s != "(λx.y)Ω" {
			ts, ok = Reduce(ApplicativeOrder, P(s), 50)
		}
		show(ts, ok)
	}
	// Output:
	// 0  (λx.y)((λx.xx)(λx.xx))
	// 1  y
	// normal: true
	// 0  (λx.y)((λx.xx)(λx.xx))
	// 1  (λx.y)((λx.xx)(λx.xx))
	// 2  (λx.y)((λx.xx)(λx.xx))
	// 3  (λx.y)((λx.xx)(λx.xx))
	// normal: false
	// 0  (λx.λy.λz.xz(yz))(λx.λy.x)(λx.λy.x)
	// 1  (λy.λz.(λx.λy.x)z(yz))(λx.λy.x)
	// 2  λz.(λx.λy.x)z((λx.λy.x)z)
	// 3  λz.(λy.z)((λx.λy.x)z)
	// 4  λz.z
	// normal: true
	// 0  (λx.λy.λz.xz(yz))(λx.λy.x)(λx.λy.x)
	// 1  (λy.λz.(λx.λy.x)z(yz))(λx.λy.x)
	// 2  (λy.λz.(λy.z)(yz))(λx.λy.x)
	// 3  (λy.λz.z)(λx.λy.x)
	// 4  λz.z
	// normal: true
	// 0  (λf.λx.f(fx))(λf.λx.f(fx))
	// 1  λx.(λf.λx.f(fx))((λf.λx.f(fx))x)
	// 2  λx.λx'.(λf.λx.f(fx))x((λf.λx.f(fx))xx')
	// 3  λx.λx'.(λx'.x(xx'))((λf.λx.f(fx))xx')
	// 4  λx.λx'.x(x((λf.λx.f(fx))xx'))
	// 5  λx.λx'.x(x((λx'.x(xx'))x'))
	// 6  λx.λx'.x(x(x(xx')))
	// normal: true
	// 0  (λf.λx.f(fx))(λf.λx.f(fx))
	// 1  λx.(λf.λx.f(fx))((λf.λx.f(fx))x)
	// 2  λx.(λf.λx.f(fx))(λx'.x(xx'))
	// 3  λx.λx'.(λx'.x(xx'))((λx'.x(xx'))x')
	// 4  λx.λx'.(λx'.x(xx'))(x(xx'))
	// 5  λx.λx'.x(x(x(xx')))
	// normal: true
}

// Parsing and printing keep a term (alg:ulc-parse).
func TestRoundTrip(t *testing.T) {
	for _, s := range twenty {
		m := MustParse(s)
		if n := MustParse(m.String()); n.String() != m.String() {
			t.Errorf("%s: printed %s, read back %s", s, m, n)
		}
		if k := ToIndex(ToNamed(ToIndex(m))); !Equal(k, ToIndex(m)) {
			t.Errorf("%s: indices %s, back %s", s, ToIndex(m), k)
		}
	}
}

// The substitution lemma on all terms up to size 5 with free x, y, z, and
// two small terms for N and L (thm:ulc-substitution-lemma): with indices,
// M[x := N][y := L] = M[y := L][x := N[y := L]] when x is not free in L.
func TestSubstitutionLemma(t *testing.T) {
	ns := []*Term{P("y"), P("λu.uy"), P("zz")}
	ls := []*Term{P("z"), P("λv.v")}
	n := 0
	for s := 1; s <= 5; s++ {
		for _, m := range Terms(s, 0, []string{"x", "y", "z"}) {
			for _, nn := range ns {
				for _, l := range ls {
					a := SubstFree("y", l, SubstFree("x", nn, m))
					b := SubstFree("x", SubstFree("y", l, nn), SubstFree("y", l, m))
					if !Equal(a, b) {
						t.Fatalf("M = %s, N = %s, L = %s: %s and %s", Show(m), Show(nn), Show(l), Show(a), Show(b))
					}
					n++
				}
			}
		}
	}
	t.Log(n, "cases")
}

// Named substitution agrees with substitution on indices (thm:ulc-de-bruijn).
func TestSubstNamedAgrees(t *testing.T) {
	ns := []*Named{MustParse("y"), MustParse("yy'"), MustParse("λy.y"), MustParse("y'")}
	for s := 1; s <= 5; s++ {
		for _, m := range Terms(s, 0, []string{"x", "y"}) {
			nm := ToNamed(m)
			for _, n := range ns {
				a := ToIndex(SubstNamed(nm, "x", n, nil))
				b := SubstFree("x", ToIndex(n), m)
				if !Equal(a, b) {
					t.Fatalf("%s [x := %s]: %s and %s", nm, n, a, b)
				}
			}
		}
	}
}
