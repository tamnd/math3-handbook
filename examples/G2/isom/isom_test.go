package isom

import (
	"math/rand"
	"testing"
)

func mat(a, b, c, d int64) Mat { return Mat{{R(a, 1), R(b, 1)}, {R(c, 1), R(d, 1)}} }

// The five types, and x -> (-y + 1, x) of the exercises.
var cases = []struct {
	f    Isometry
	kind Kind
}{
	{Id(), Identity},
	{Isometry{mat(1, 0, 0, 1), V(1, 2)}, Translation},
	{Isometry{mat(0, -1, 1, 0), V(1, -1)}, Rotation},
	{Isometry{mat(0, -1, 1, 0), V(1, 0)}, Rotation},
	{Isometry{mat(0, 1, 1, 0), V(0, 0)}, Reflection},
	{Isometry{mat(-1, 0, 0, 1), V(4, 0)}, Reflection},
	{Isometry{mat(1, 0, 0, -1), V(1, 0)}, Glide},
	{Isometry{Mat{{R(3, 5), R(4, 5)}, {R(4, 5), R(-3, 5)}}, V(1, 1)}, Glide},
}

func check(t *testing.T, f Isometry) []Isometry {
	t.Helper()
	rs := Decompose(f)
	if len(rs) > 3 {
		t.Fatalf("%v: %d reflections", f, len(rs))
	}
	for _, r := range rs {
		if Classify(r) != Reflection {
			t.Fatalf("a factor of %v is a %v", f, Classify(r))
		}
	}
	if !Product(rs).Equal(f) {
		t.Fatalf("the product of the reflections is not %v", f)
	}
	if (len(rs)%2 == 0) != (f.A.Det().Sign() > 0) {
		t.Fatalf("%v: %d reflections, determinant %v", f, len(rs), f.A.Det())
	}
	return rs
}

func TestTypes(t *testing.T) {
	for _, c := range cases {
		if !c.f.A.IsOrthogonal() {
			t.Fatalf("%v is not orthogonal", c.f.A)
		}
		if got := Classify(c.f); got != c.kind {
			t.Errorf("Classify(%v) = %v, want %v", c.f, got, c.kind)
		}
		check(t, c.f)
	}
}

// Two reflections in parallel lines give a translation, in lines that meet a
// rotation; a glide needs three reflections.
func TestTwoReflections(t *testing.T) {
	l, m, k := Reflect(V(0, 0), V(1, 0)), Reflect(V(3, 0), V(1, 0)), Reflect(V(0, 0), V(1, 1))
	if got := Classify(Compose(m, l)); got != Translation {
		t.Errorf("parallel lines: %v", got)
	}
	if got := Compose(m, l).B; !got.Equal(V(6, 0)) {
		t.Errorf("translation vector %v, want (6, 0)", got)
	}
	if got := Classify(Compose(k, l)); got != Rotation {
		t.Errorf("meeting lines: %v", got)
	}
	g := Isometry{mat(1, 0, 0, -1), V(1, 0)}
	if n := len(check(t, g)); n != 3 {
		t.Errorf("a glide reflection used %d reflections", n)
	}
}

func TestRandomProducts(t *testing.T) {
	rnd := rand.New(rand.NewSource(1))
	small := func() int64 { return rnd.Int63n(7) - 3 }
	for i := 0; i < 200; i++ {
		f := Id()
		k := 1 + rnd.Intn(6)
		for j := 0; j < k; j++ {
			n := V(small(), small())
			if n.IsZero() {
				n = V(1, 0)
			}
			f = Compose(Reflect(V(small(), small()), n), f)
		}
		if !f.A.IsOrthogonal() {
			t.Fatalf("product %d is not orthogonal", i)
		}
		if (k%2 == 0) != (f.A.Det().Sign() > 0) {
			t.Fatalf("product %d of %d reflections has determinant %v", i, k, f.A.Det())
		}
		check(t, f)
	}
}
