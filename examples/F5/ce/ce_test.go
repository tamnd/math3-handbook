package ce

import (
	"fmt"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// The members of K listed in the stages 0 to 30, as in fig:cenum-opening.
func TestEnumerateK(t *testing.T) {
	got := fmt.Sprint(EnumerateK(30))
	want := "[0 1 2 3 4 5 6 7 8 10 9 11 12 13 14 15 16 17 18 19 21 20 23 24 25 26 28 27 29]"
	if got != want {
		t.Fatalf("EnumerateK(30) = %s", got)
	}
	// Each listed x is in K, and 22 is not: P_22 is dec(0, 1).
	for _, x := range EnumerateK(30) {
		if !regm.Run(regm.ProgramOf(x), 100, x).Halted {
			t.Fatalf("%d listed but not in K", x)
		}
	}
	if regm.Run(regm.ProgramOf(22), 1000, 22).Halted {
		t.Fatal("P_22 halts on 22")
	}
}

func TestEnumerate(t *testing.T) {
	if got := fmt.Sprint(Enumerate(regm.HaltsIfEven, 11)); got != "[0 2 4]" {
		t.Fatalf("evens: %s", got)
	}
	if got := fmt.Sprint(Enumerate(HaltsIfOdd, 14)); got != "[1 3 5]" {
		t.Fatalf("odds: %s", got)
	}
}

// ListerOf gives the finds of Enumerate stage by stage.
func TestListerOf(t *testing.T) {
	for _, p := range []regm.Program{regm.HaltsIfEven, HaltsIfOdd} {
		var all []int
		for s := 0; s <= 40; s++ {
			all = append(all, ListerOf(p)(s)...)
		}
		if fmt.Sprint(all) != fmt.Sprint(Enumerate(p, 40)) {
			t.Fatalf("%v: %v", p, all)
		}
	}
}

// The stages of fig:cenum-two-listers: 2i is listed at 5i + 1 and 2i + 1
// at 5i + 3.
func TestDecide(t *testing.T) {
	even, odd := ListerOf(regm.HaltsIfEven), ListerOf(HaltsIfOdd)
	for x := 0; x < 30; x++ {
		member, stage, ok := Decide(even, odd, x, 100)
		want := 5*(x/2) + 1 + 2*(x%2)
		if !ok || member != (x%2 == 0) || stage != want {
			t.Fatalf("x = %d: %v %d %v", x, member, stage, ok)
		}
	}
	if _, _, ok := Decide(even, odd, 7, 17); ok {
		t.Fatal("7 decided before stage 18")
	}
}

// The quine prints its own file, byte for byte.
func TestQuine(t *testing.T) {
	src, err := os.ReadFile("quine.go")
	if err != nil {
		t.Fatal(err)
	}
	if Quine() != string(src) {
		t.Fatalf("Quine() differs from quine.go:\n%s", Quine())
	}
}

// fact is the transformer of the factorial: f(p) on n is 1 if n = 0 and
// n p(n - 1) otherwise.
func fact(p *Prog) *Prog {
	return &Prog{Name: "fact", Run: func(x Val, fuel *int) (Val, bool) {
		n := x.(int)
		if n == 0 {
			return 1, true
		}
		r, ok := p.Call(n-1, fuel)
		if !ok {
			return nil, false
		}
		return n * r.(int), true
	}}
}

func TestFixedPointFactorial(t *testing.T) {
	e := FixedPoint(fact)
	for n, want := range []int{1, 1, 2, 6, 24, 120, 720} {
		fuel := 1000
		got, ok := e.Call(n, &fuel)
		fuel2 := 1000
		got2, ok2 := fact(e).Call(n, &fuel2)
		if !ok || got != want || !ok2 || got2 != want {
			t.Fatalf("e(%d) = %v, f(e)(%d) = %v", n, got, n, got2)
		}
	}
}

// For f(p) = p + 1 the fixed point is the empty function: phi_e = phi_e + 1
// has no other solution. Its run spends all the fuel.
func TestFixedPointEmpty(t *testing.T) {
	succ := func(p *Prog) *Prog {
		return &Prog{Name: "succ", Run: func(x Val, fuel *int) (Val, bool) {
			r, ok := p.Call(x, fuel)
			if !ok {
				return nil, false
			}
			return r.(int) + 1, true
		}}
	}
	e := FixedPoint(succ)
	fuel := 10000
	if _, ok := e.Call(0, &fuel); ok || fuel != 0 {
		t.Fatalf("e(0) halted, fuel %d", fuel)
	}
}

// For the constant transformer f(p) = (y -> p) the fixed point outputs a
// program with its own name: a quine of the model.
func TestFixedPointQuine(t *testing.T) {
	konst := func(p *Prog) *Prog {
		return &Prog{Name: "const", Run: func(Val, *int) (Val, bool) { return p, true }}
	}
	e := FixedPoint(konst)
	fuel := 100
	out, ok := e.Call(7, &fuel)
	if !ok || out.(*Prog).Name != e.Name || e.Name != "d(v)" {
		t.Fatalf("e(7) = %v", out)
	}
}

// The answers of exr:cenum-compute: 61 stages list 56 members of K, and
// the fixed point of the transformer of the Fibonacci numbers.
func TestComputeExercise(t *testing.T) {
	k := EnumerateK(60)
	seen := map[int]bool{}
	for _, x := range k {
		seen[x] = true
	}
	var missing []int
	for x := 0; x <= 60; x++ {
		if !seen[x] {
			missing = append(missing, x)
		}
	}
	if len(k) != 56 || fmt.Sprint(missing) != "[22 30 39 49 60]" {
		t.Fatalf("%d listed, missing %v", len(k), missing)
	}
	fib := func(p *Prog) *Prog {
		return &Prog{Name: "fib", Run: func(x Val, fuel *int) (Val, bool) {
			n := x.(int)
			if n < 2 {
				return n, true
			}
			a, ok := p.Call(n-1, fuel)
			if !ok {
				return nil, false
			}
			b, ok := p.Call(n-2, fuel)
			if !ok {
				return nil, false
			}
			return a.(int) + b.(int), true
		}}
	}
	e := FixedPoint(fib)
	fuel := 1 << 20
	if got, ok := e.Call(20, &fuel); !ok || got != 6765 {
		t.Fatalf("e(20) = %v", got)
	}
	fuel = 1000
	if _, ok := e.Call(20, &fuel); ok {
		t.Fatal("e(20) within 1000 units of fuel")
	}
}
