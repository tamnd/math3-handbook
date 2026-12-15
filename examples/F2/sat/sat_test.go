package sat

import (
	"math/rand"
	"strconv"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

// random is a random formula with about size connectives in the variables p1, ..., pm.
func random(r *rand.Rand, size, m int) *formula.Formula {
	if size <= 0 {
		if r.Intn(20) == 0 {
			return formula.Falsum()
		}
		return formula.V("p" + strconv.Itoa(1+r.Intn(m)))
	}
	if r.Intn(5) == 0 {
		return formula.Neg(random(r, size-1, m))
	}
	k := r.Intn(size)
	kinds := []formula.Kind{formula.And, formula.Or, formula.Imp, formula.Iff}
	return formula.Binary(kinds[r.Intn(4)], random(r, k, m), random(r, size-1-k, m))
}

// assignment turns the values of the numbered variables into an assignment by names.
func assignment(vs *Vars, v []int) formula.Assignment {
	a := formula.Assignment{}
	for k, name := range vs.Names {
		a[name] = v[k+1]
	}
	return a
}

func TestCNFEquivalent(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		f := random(r, 1+r.Intn(10), 1+r.Intn(5))
		vs := &Vars{}
		c := ToCNF(f, vs)
		for _, x := range f.Vars() {
			vs.Lit(x, false)
		}
		n := len(vs.Names)
		for bits := 0; bits < 1<<n; bits++ {
			v := make([]int, n+1)
			for k := 1; k <= n; k++ {
				v[k] = bits >> (k - 1) & 1
			}
			if c.Eval(v) != f.Eval(assignment(vs, v)) {
				t.Fatalf("%v: the CNF %s has another value", f, c.String(vs))
			}
		}
	}
}

func TestCNFBlowup(t *testing.T) {
	for n := 1; n <= 10; n++ {
		f := formula.Conj(formula.V("p1"), formula.V("q1"))
		for i := 2; i <= n; i++ {
			s := strconv.Itoa(i)
			f = formula.Disj(f, formula.Conj(formula.V("p"+s), formula.V("q"+s)))
		}
		if got := len(ToCNF(f, &Vars{})); got != 1<<n {
			t.Errorf("n = %d: %d clauses, want %d", n, got, 1<<n)
		}
	}
}

func TestDPLLAgreesWithTable(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 400; trial++ {
		f := random(r, 1+r.Intn(24), 1+r.Intn(12))
		vs := &Vars{}
		c := ToCNF(f, vs)
		v, ok := DPLL(c, len(vs.Names), &Stats{})
		if ok != formula.Satisfiable(f) {
			t.Fatalf("%v: DPLL says %v", f, ok)
		}
		if ok && f.Eval(assignment(vs, v)) != 1 {
			t.Fatalf("%v: the assignment of DPLL does not satisfy it", f)
		}
	}
}

func TestTseitin(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 400; trial++ {
		f := random(r, 1+r.Intn(24), 1+r.Intn(12))
		vs := &Vars{}
		c := Tseitin(f, vs)
		if len(c) > 4*f.Size()+1 {
			t.Fatalf("%v: %d clauses for %d symbols", f, len(c), f.Size())
		}
		v, ok := DPLL(c, len(vs.Names), &Stats{})
		if ok != formula.Satisfiable(f) {
			t.Fatalf("%v: the Tseitin CNF is satisfiable: %v", f, ok)
		}
		if ok && f.Eval(assignment(vs, v)) != 1 {
			t.Fatalf("%v: the assignment of the Tseitin CNF does not satisfy it", f)
		}
	}
}

func TestHorn(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 2000; trial++ {
		n := 1 + r.Intn(8)
		var c CNF
		for i := 0; i < 1+r.Intn(10); i++ {
			cl := Clause{}
			for j := 0; j < r.Intn(4); j++ {
				cl = append(cl, -Lit(1+r.Intn(n)))
			}
			if r.Intn(4) != 0 {
				cl = append(cl, Lit(1+r.Intn(n)))
			}
			c = append(c, cl)
		}
		if !IsHorn(c) {
			t.Fatal("not a Horn CNF")
		}
		marked, ok := Horn(c, n)
		_, want := DPLL(c, n, &Stats{})
		if ok != want {
			t.Fatalf("%v: marking says %v, DPLL says %v", c, ok, want)
		}
		if ok {
			v := make([]int, n+1)
			for k := 1; k <= n; k++ {
				if marked[k] {
					v[k] = 1
				}
			}
			if c.Eval(v) != 1 {
				t.Fatalf("%v: the marked variables do not satisfy it", c)
			}
		}
	}
}

func TestPigeonhole(t *testing.T) {
	for n := 1; n <= 7; n++ {
		st := &Stats{}
		if _, ok := DPLL(Pigeonhole(n), n*(n+1), st); ok {
			t.Fatalf("n = %d: satisfiable", n)
		}
		t.Logf("pigeonhole n = %d: %d calls", n, st.Calls)
	}
}
