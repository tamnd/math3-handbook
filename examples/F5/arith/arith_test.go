package arith

import (
	"math/big"
	"testing"

	f2 "github.com/tamnd/math3-handbook/examples/F2/arith"
	"github.com/tamnd/math3-handbook/examples/F2/fol"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// The atom B(c, d, i, w) and its Δ₀ expansion agree with the remainder.
func TestBetaAtom(t *testing.T) {
	f := Expand(fol.R("B", fol.V("c"), fol.V("d"), fol.V("i"), fol.V("w")))
	if !f2.IsDeltaZero(f) {
		t.Fatal("expansion not Δ₀")
	}
	for c := uint64(0); c < 40; c++ {
		for d := uint64(0); d < 5; d++ {
			for i := uint64(0); i < 4; i++ {
				for w := uint64(0); w < 15; w++ {
					got, err := f2.Sat(f, map[string]uint64{"c": c, "d": d, "i": i, "w": w})
					if err != nil || got != (w == c%(1+(i+1)*d)) {
						t.Fatalf("B(%d,%d,%d,%d) = %v, %v", c, d, i, w, got, err)
					}
				}
			}
		}
	}
}

var programs = []struct {
	name string
	p    regm.Program
	f    func(x, y int) int
	// the atoms B of the formula, and on the input (2, 1) the last step t
	// and the digits of d and c, as in exr:ginc-compute
	atoms, t, dd, cd int
}{
	{"Add", regm.Add, func(x, y int) int { return x + y }, 76, 11, 81, 4891},
	{"Mult", regm.Mult, func(x, y int) int { return x * y }, 115, 21, 222, 29518},
	{"Monus", regm.Monus, func(x, y int) int { return max(x-y, 0) }, 78, 8, 55, 2505},
}

// The formula of each program is Σ₁, its witness from a run satisfies the
// matrix, and a wrong output fails.
func TestFormula(t *testing.T) {
	for _, pr := range programs {
		f := Formula(pr.p, 2)
		if !IsSigmaOne(f) || len(f.FreeVars()) != 3 {
			t.Fatalf("%s: not Σ₁ in x1, x2, y", pr.name)
		}
		_, body := Matrix(f)
		if Count(f) != pr.atoms {
			t.Fatalf("%s: %d atoms", pr.name, Count(f))
		}
		t.Logf("%s: %d instructions, %d atoms B, %d symbols, halting %v", pr.name, len(pr.p), Count(f),
			len([]rune(f.String())), Halting(pr.p))
		for x := 0; x <= 3; x++ {
			for y := 0; x+y <= 3; y++ {
				env, ok, err := Check(pr.p, 1000, x, y)
				if err != nil || !ok {
					t.Fatalf("%s(%d,%d): %v %v", pr.name, x, y, ok, err)
				}
				if env["y"].Int64() != int64(pr.f(x, y)) {
					t.Fatalf("%s(%d,%d) = %v", pr.name, x, y, env["y"])
				}
				env["y"] = new(big.Int).Add(env["y"], big.NewInt(1))
				if v, _ := Holds(body, env, 1001); v {
					t.Fatalf("%s(%d,%d): wrong y accepted", pr.name, x, y)
				}
				if x == 2 && y == 1 {
					got := []int{int(env["t"].Int64()), len(env["d"].String()), len(env["c"].String())}
					if got[0] != pr.t || got[1] != pr.dd || got[2] != pr.cd {
						t.Fatalf("%s(2, 1): t, digits of d and c %v", pr.name, got)
					}
				}
			}
		}
	}
}

// The example of the text: Add on (2, 1).
func TestAddExample(t *testing.T) {
	env, ok, err := Check(regm.Add, 100, 2, 1)
	if err != nil || !ok || env["y"].Int64() != 3 {
		t.Fatal(ok, err)
	}
	// 12 configurations of 5 entries: 60 entries, so d = 59!.
	d := new(big.Int).MulRange(1, 59)
	if env["t"].Int64() != 11 || env["d"].Cmp(d) != 0 {
		t.Fatalf("Add(2,1): t = %v, d = %v", env["t"], env["d"])
	}
}

func mul(a, b *fol.Term) *fol.Term { return fol.F("·", a, b) }

// Search finds witnesses of true Σ₁ sentences.
func TestSearch(t *testing.T) {
	x, y := fol.V("x"), fol.V("y")
	square := fol.Exists("x", fol.Equals(mul(x, x), Num(49)))
	w, z, ok := Search(square, 1000)
	if !ok || w[0] != 7 || z != 7 {
		t.Fatal(w, z, ok)
	}
	composite := fol.Exists("x", fol.Exists("y", fol.Conj(fol.Equals(mul(x, y), Num(91)),
		fol.Conj(fol.R("<", Num(1), x), fol.R("<", Num(1), y)))))
	w, z, ok = Search(composite, 10000)
	if !ok || w[0] != 13 || w[1] != 7 || z != 217 {
		t.Fatal(w, z, ok)
	}
	// exr:ginc-search: x + y = 3 and x·y = 2, first found at z = 7.
	pair := fol.Exists("x", fol.Exists("y", fol.Conj(fol.Equals(fol.F("+", x, y), Num(3)),
		fol.Equals(mul(x, y), Num(2)))))
	w, z, ok = Search(pair, 100)
	if !ok || w[0] != 2 || w[1] != 1 || z != 7 {
		t.Fatal(w, z, ok)
	}
	if _, _, ok := Search(fol.Exists("x", fol.Equals(mul(x, x), Num(50))), 1000); ok {
		t.Fatal("50 is not a square")
	}
}

// The race on the toy theory.
func TestRace(t *testing.T) {
	cases := []struct {
		p             regm.Program
		e             int
		winner, stage int
	}{
		{regm.Program{}, 0, 1, 0},
		{regm.Program{regm.I(0)}, 2, 0, 1},
		{regm.Loop, 22, -1, 50},
	}
	for _, c := range cases {
		e := regm.ProgramCode(c.p)
		proof, refute := Toy(e)
		winner, stage := Race(proof, refute, 50)
		if e != c.e || winner != c.winner || stage != c.stage {
			t.Fatalf("e = %d: winner %d at stage %d", e, winner, stage)
		}
	}
}
