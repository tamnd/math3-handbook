package dedekind

import "testing"

// The numbers of A7, Chapter 10.

var (
	pp = Generated(-5, Elem{2, 0}, Elem{1, 1})  // P = (2, 1 + √-5)
	qq = Generated(-5, Elem{3, 0}, Elem{1, 1})  // Q = (3, 1 + √-5)
	qc = Generated(-5, Elem{3, 0}, Elem{1, -1}) // Q' = (3, 1 - √-5)
)

func principal(x, y int64) Ideal { return Generated(-5, Elem{x, y}) }

func TestHermite(t *testing.T) {
	for _, c := range []struct{ got, want Ideal }{
		{pp, Ideal{2, 1, 1, -5}},
		{qq, Ideal{3, 1, 1, -5}},
		{qc, Ideal{3, 2, 1, -5}},
		{principal(2, 0), Ideal{2, 0, 2, -5}},
		{principal(1, 0), Ideal{1, 0, 1, -5}},
	} {
		if c.got != c.want {
			t.Errorf("got %v, want %v", c.got, c.want)
		}
	}
}

func TestSix(t *testing.T) {
	for _, c := range []struct {
		name      string
		got, want Ideal
	}{
		{"P^2 = (2)", Mul(pp, pp), principal(2, 0)},
		{"QQ' = (3)", Mul(qq, qc), principal(3, 0)},
		{"PQ = (1 + √-5)", Mul(pp, qq), principal(1, 1)},
		{"PQ' = (1 - √-5)", Mul(pp, qc), principal(1, -1)},
		{"P^2QQ' = (6)", Mul(Mul(pp, pp), Mul(qq, qc)), principal(6, 0)},
		{"Q^2 = (2 - √-5)", Mul(qq, qq), principal(2, -1)},
	} {
		if c.got != c.want {
			t.Errorf("%s: got %v, want %v", c.name, c.got, c.want)
		}
	}
}

// TestProducts checks the norm and membership of products by brute force.
func TestProducts(t *testing.T) {
	ids := []Ideal{pp, qq, qc, principal(3, 1), Generated(-5, Elem{7, 0}, Elem{3, 1})}
	for _, i := range ids {
		for _, j := range ids {
			ij := Mul(i, j)
			if ij.Norm() != i.Norm()*j.Norm() {
				t.Errorf("the norm of %v%v is %d", i, j, ij.Norm())
			}
			for x := int64(-9); x < 10; x++ {
				for y := int64(-9); y < 10; y++ {
					if ij.Contains(Elem{x, y}) && (!i.Contains(Elem{x, y}) || !j.Contains(Elem{x, y})) {
						t.Errorf("%d + %d√-5 is in the product %v%v and not in both", x, y, i, j)
					}
				}
			}
		}
	}
}

func TestFactor(t *testing.T) {
	for _, d := range []int64{-5, -1, -2, 2, 3, -6, 6, 7, 10, -10} {
		for _, p := range []int64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41} {
			f, err := Factor(p, d)
			if err != nil {
				t.Fatal(err)
			}
			prod := f[0]
			if len(f) == 2 {
				prod = Mul(f[0], f[1])
				if f[0].Norm() != p || f[1].Norm() != p {
					t.Errorf("d = %d, p = %d: the norms are not p", d, p)
				}
				if ramified := mod(4*d, p) == 0; ramified != (f[0] == f[1]) {
					t.Errorf("d = %d, p = %d: factors %v", d, p, f)
				}
			}
			if prod != Generated(d, Elem{p, 0}) {
				t.Errorf("d = %d, p = %d: the product of %v is not (p)", d, p, f)
			}
		}
	}
	f, _ := Factor(2, -5)
	if f[0] != pp || f[1] != pp {
		t.Errorf("(2) = %v, want P^2", f)
	}
	f, _ = Factor(3, -5)
	if !(f[0] == qc && f[1] == qq) && !(f[0] == qq && f[1] == qc) {
		t.Errorf("(3) = %v, want QQ'", f)
	}
}

// TestNotDedekind checks that Factor refuses d = 1 mod 4, and why: for p = 2 the ideal I = (2, 1 + √d) has
// I^2 = 2I, which is not (2), although I is the only prime that contains 2.
func TestNotDedekind(t *testing.T) {
	for _, d := range []int64{-3, 5, -7, 13, 17} {
		if _, err := Factor(2, d); err == nil {
			t.Errorf("d = %d: want an error", d)
		}
		i := Generated(d, Elem{2, 0}, Elem{1, 1})
		two := Generated(d, Elem{2, 0})
		if Mul(i, i) != Mul(two, i) || Mul(i, i) == two {
			t.Errorf("d = %d: I^2 = %v", d, Mul(i, i))
		}
	}
	for _, d := range []int64{0, 1, 12, -4} {
		if _, err := Factor(3, d); err == nil {
			t.Errorf("d = %d: want an error", d)
		}
	}
}

// TestRefuses checks that Factor returns an error when p is not a prime number, and that Mul panics for ideals of
// different rings.
func TestRefuses(t *testing.T) {
	for _, p := range []int64{-3, 0, 1, 4, 6, 9, 25} {
		if f, err := Factor(p, -5); err == nil {
			t.Errorf("p = %d: got %v, want an error", p, f)
		}
	}
	defer func() {
		if recover() == nil {
			t.Error("Mul of ideals of different rings: want a panic")
		}
	}()
	Mul(pp, Generated(-6, Elem{2, 0}, Elem{0, 1}))
}

func TestPrincipal(t *testing.T) {
	want := map[int64][]Elem{2: nil, 3: nil, 5: {{0, 1}}, 7: nil, 23: nil, 29: {{3, 2}}}
	for _, p := range []int64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29} {
		f, err := Factor(p, -5)
		if err != nil {
			t.Fatal(err)
		}
		gen, ok := want[p]
		if (len(f) == 2) != ok {
			t.Errorf("p = %d: factors %v", p, f)
		}
		if len(f) != 2 {
			continue
		}
		e, principal := Generator(p)
		if principal != (gen != nil) {
			t.Errorf("p = %d: principal is %v", p, principal)
		}
		if principal {
			if e != gen[0] {
				t.Errorf("p = %d: generator %v, want %v", p, e, gen[0])
			}
			i := Generated(-5, e)
			if i != f[0] && i != f[1] {
				t.Errorf("p = %d: (%v) = %v is not one of %v", p, e, i, f)
			}
		}
	}
}
