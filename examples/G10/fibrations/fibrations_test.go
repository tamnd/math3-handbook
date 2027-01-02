package fibrations

import (
	"errors"
	"strings"
	"testing"
)

func TestNewGroup(t *testing.T) {
	cases := []struct {
		g    Group
		want string
	}{
		{NewGroup(0), "0"},
		{NewGroup(0, 1, 1), "0"},
		{NewGroup(0, 2, 3), "Z/6"},
		{NewGroup(0, 2, 2), "Z/2 x Z/2"},
		{NewGroup(0, 4, 6), "Z/2 x Z/12"},
		{NewGroup(2, 12, 18), "Z^2 x Z/6 x Z/36"},
		{Product(Z, Cyclic(2)), "Z x Z/2"},
	}
	for _, c := range cases {
		if got := c.g.String(); got != c.want {
			t.Errorf("got %s, want %s", got, c.want)
		}
	}
	if NewGroup(0, 6).Order() != 6 || !NewGroup(0, 6).Equal(NewGroup(0, 3, 2)) {
		t.Error("Z/6 is Z/2 x Z/3 of order 6")
	}
}

func seqOf(ts ...Term) []Term { return ts }

func k(g Group) Term     { return KnownTerm("", g) }
func u(name string) Term { return UnknownTerm(name) }

func TestRules(t *testing.T) {
	// (a) 0 -> X -> 0.
	out, err := Solve(seqOf(k(Z), k(Zero), u("X"), k(Zero), k(Z)))
	if err != nil || !out[2].Known || !out[2].G.IsZero() {
		t.Fatalf("rule (a): %v %v", out, err)
	}
	// (b) 0 -> Z/4 -> X -> 0, and 0 -> X -> Z x Z/2 -> 0.
	out, err = Solve(seqOf(k(Zero), k(Cyclic(4)), u("X"), k(Zero)))
	if err != nil || !out[2].G.Equal(Cyclic(4)) {
		t.Fatalf("rule (b): %v %v", out, err)
	}
	out, err = Solve(seqOf(k(Zero), u("X"), k(Product(Z, Cyclic(2))), k(Zero)))
	if err != nil || out[1].G.String() != "Z x Z/2" {
		t.Fatalf("rule (b) backwards: %v %v", out, err)
	}
	// (c) 0 -> Z/2 -> X -> Z -> 0 splits.
	out, err = Solve(seqOf(k(Zero), k(Cyclic(2)), u("X"), k(Z), k(Zero)))
	if err != nil || out[2].G.String() != "Z x Z/2" {
		t.Fatalf("rule (c): %v %v", out, err)
	}
	// (d) 0 -> X -> Z/6 -> Z/2 -> 0 gives |X| = 3.
	out, err = Solve(seqOf(k(Zero), u("X"), k(Cyclic(6)), k(Cyclic(2)), k(Zero)))
	if err != nil || !out[1].G.Equal(Cyclic(3)) {
		t.Fatalf("rule (d) prime: %v %v", out, err)
	}
	// (d) 0 -> Z/2 -> X -> Z/3 -> 0 gives the order 6 and no group.
	out, err = Solve(seqOf(k(Zero), k(Cyclic(2)), u("X"), k(Cyclic(3)), k(Zero)))
	if err != nil || out[2].Known || !out[2].OrderKnown || out[2].Order != 6 || out[2].Rank != 0 {
		t.Fatalf("rule (d) order 6: %v %v", out, err)
	}
	// (d) 0 -> Z^2 -> Z -> X -> Z^3 -> 0 gives the rank 2.
	out, err = Solve(seqOf(k(Zero), k(NewGroup(2)), k(Z), u("X"), k(NewGroup(3)), k(Zero)))
	if err != nil || out[3].Known || !out[3].RankKnown || out[3].Rank != 2 {
		t.Fatalf("rule (d) rank: %v %v", out, err)
	}
}

func TestInconsistent(t *testing.T) {
	bad := [][]Term{
		seqOf(k(Zero), k(Cyclic(2)), k(Zero)),
		seqOf(k(Zero), k(Z), k(Cyclic(2)), k(Zero)),
		seqOf(k(Zero), u("X"), k(Cyclic(2)), k(Z), k(Zero)),
		seqOf(k(Zero), u("X"), k(Cyclic(2)), k(Cyclic(4)), k(Zero)),
	}
	for i, s := range bad {
		if _, err := Solve(s); !errors.Is(err, ErrInconsistent) {
			t.Errorf("case %d: got %v, want ErrInconsistent", i, err)
		}
	}
}

// The table of prop:fibr-low-degrees and the degree 3 entries of
// prop:fibr-pi3 that the rules can reach.
func TestTable(t *testing.T) {
	want := map[string]string{
		"SO": "G\tpi_1\tpi_2\tpi_3\nSO(1)\t0\t0\t0\nSO(2)\tZ\t0\t0\nSO(3)\tZ/2\t0\tZ\nSO(4)\tZ/2\t0\t?\nSO(5)\tZ/2\t0\t?\nSO(6)\tZ/2\t0\t?\n",
		"U":  "G\tpi_1\tpi_2\tpi_3\nU(1)\tZ\t0\t0\nU(2)\tZ\t0\tZ\nU(3)\tZ\t0\tZ\nU(4)\tZ\t0\tZ\nU(5)\tZ\t0\tZ\nU(6)\tZ\t0\tZ\n",
		"SU": "G\tpi_1\tpi_2\tpi_3\nSU(1)\t0\t0\t0\nSU(2)\t0\t0\tZ\nSU(3)\t0\t0\tZ\nSU(4)\t0\t0\tZ\nSU(5)\t0\t0\tZ\nSU(6)\t0\t0\tZ\n",
		"Sp": "G\tpi_1\tpi_2\tpi_3\nSp(1)\t0\t0\tZ\nSp(2)\t0\t0\tZ\nSp(3)\t0\t0\tZ\nSp(4)\t0\t0\tZ\nSp(5)\t0\t0\tZ\nSp(6)\t0\t0\tZ\n",
	}
	for fam, w := range want {
		got, err := Table(fam, 6, 3)
		if err != nil {
			t.Fatal(err)
		}
		if got != w {
			t.Errorf("%s:\n%s\nwant\n%s", fam, got, w)
		}
	}
	if _, err := Table("G2", 3, 2); err == nil {
		t.Error("unknown family accepted")
	}
}

// The three parts of ex:fibr-solver.
func TestSolverExample(t *testing.T) {
	// 1. SO(3) -> SO(4) -> S^3 in degree 1.
	known := Known{}
	start("SO", 3, known)
	b := Bundle{F: group("SO", 3), E: group("SO", 4), B: SphereSpace(3), FibreConnected: true}
	out, err := Solve(BundleSequence(b, 2, known))
	if err != nil {
		t.Fatal(err)
	}
	if g := out[len(out)-3]; !g.Known || !g.G.Equal(Cyclic(2)) {
		t.Fatalf("pi_1(SO(4)): %v", g)
	}
	// 2. SO(2) -> SO(3) -> S^2 with pi_2(SO(3)) = 0 and pi_1(SO(3)) forgotten.
	known = Known{}
	start("SO", 3, known)
	delete(known, Key(1, group("SO", 3)))
	b = Bundle{F: group("SO", 2), E: group("SO", 3), B: SphereSpace(2), FibreConnected: true}
	out, err = Solve(BundleSequence(b, 2, known))
	if err != nil {
		t.Fatal(err)
	}
	x := out[len(out)-3]
	if x.Known || !x.RankKnown || x.Rank != 0 || x.OrderKnown {
		t.Fatalf("pi_1(SO(3)) from the groups: %v", x)
	}
	// 3. SO(3) -> SO(4) -> S^3 in degree 3: pi_4(S^3) is unknown.
	known = Known{}
	start("SO", 3, known)
	b = Bundle{F: group("SO", 3), E: group("SO", 4), B: SphereSpace(3), FibreConnected: true}
	out, err = Solve(BundleSequence(b, 4, known))
	if err != nil {
		t.Fatal(err)
	}
	for _, tm := range out {
		if tm.Name == Key(3, group("SO", 4)) && (tm.Known || tm.RankKnown) {
			t.Fatalf("pi_3(SO(4)) found by the rules: %v", tm)
		}
	}
}

// The Hopf bundles S^1 -> S^(2n+1) -> CP^n and S^3 -> S^(4n+3) -> HP^n
// (cor:fibr-cpn and exr:fibr-hpn).
func TestHopf(t *testing.T) {
	for n := 1; n <= 4; n++ {
		cp := Space{Name: "CP^n"}
		known := Known{}
		for i := 2; i <= 2*n+2; i++ {
			known[Key(i, SphereSpace(1))] = Zero // the covering by R
		}
		b := Bundle{F: SphereSpace(1), E: SphereSpace(2*n + 1), B: cp, FibreConnected: true}
		out, err := Solve(BundleSequence(b, 2*n+1, known))
		if err != nil {
			t.Fatal(err)
		}
		Record(out, known)
		for i := 1; i <= 2*n+1; i++ {
			want := Zero
			if i == 2 || i == 2*n+1 {
				want = Z
			}
			if g, ok := known[Key(i, cp)]; !ok || !g.Equal(want) {
				t.Errorf("n=%d: pi_%d(CP^n) = %v, want %v", n, i, g, want)
			}
		}

		hp := Space{Name: "HP^n"}
		known = Known{}
		b = Bundle{F: SphereSpace(3), E: SphereSpace(4*n + 3), B: hp, FibreConnected: true}
		out, err = Solve(BundleSequence(b, 4*n+2, known))
		if err != nil {
			t.Fatal(err)
		}
		Record(out, known)
		for i := 1; i <= 4; i++ {
			want := Zero
			if i == 4 {
				want = Z
			}
			if g, ok := known[Key(i, hp)]; !ok || !g.Equal(want) {
				t.Errorf("n=%d: pi_%d(HP^n) = %v, want %v", n, i, g, want)
			}
		}
		if _, ok := known[Key(5, hp)]; ok {
			t.Errorf("n=%d: pi_5(HP^n) found, but pi_4(S^3) is not given", n)
		}
	}
}

func TestTermString(t *testing.T) {
	x := Term{Name: "X", RankKnown: true, OrderKnown: true, Order: 6}
	if s := x.String(); !strings.Contains(s, "order 6") {
		t.Error(s)
	}
}

// region so5
func TestSO5(t *testing.T) {
	known := Known{}
	start("SO", 3, known)
	so := func(n int) Space { return group("SO", n) }
	seq, err := Solve(BundleSequence(Bundle{F: so(3), E: so(4), B: SphereSpace(3), FibreConnected: true}, 4, known))
	if err != nil {
		t.Fatal(err)
	}
	Record(seq, known)
	known["pi_3(SO(4))"] = NewGroup(2)
	seq, err = Solve(BundleSequence(Bundle{F: so(4), E: so(5), B: SphereSpace(4), FibreConnected: true}, 4, known))
	if err != nil {
		t.Fatal(err)
	}
	for _, x := range seq {
		t.Log(x)
	}
}

// endregion
