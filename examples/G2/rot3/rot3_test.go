package rot3

import (
	"reflect"
	"testing"
)

func group(t *testing.T, name string, gens []Mat, order int, classes []string) []Mat {
	t.Helper()
	g := Generate(gens)
	if len(g) != order {
		t.Fatalf("%s: %d elements, want %d", name, len(g), order)
	}
	for _, x := range g {
		if !x.IsRotation() {
			t.Fatalf("%s: %v is not a rotation", name, x.Key())
		}
	}
	if got := ClassSummary(g); !reflect.DeepEqual(got, classes) {
		t.Fatalf("%s: classes %v, want %v", name, got, classes)
	}
	return g
}

func TestTetrahedral(t *testing.T) {
	group(t, "T", []Mat{C, Half}, 12, []string{"1:3", "3:-1", "4:0", "4:0"})
}

func TestOctahedral(t *testing.T) {
	group(t, "O", []Mat{C, Quad}, 24, []string{"1:3", "3:-1", "6:-1", "6:1", "8:0"})
}

// The 12 rotations by 2 pi/5 and 4 pi/5 have the traces phi and 1 - phi.
func TestIcosahedral(t *testing.T) {
	want := []string{"12:1/2+-1/2s5", "12:1/2+1/2s5", "15:-1", "1:3", "20:0"}
	g := group(t, "I", []Mat{C, Half, Five()}, 60, want)
	group(t, "I from two generators", []Mat{C, Five()}, 60, want)

	// Each element maps the 12 vertices of the icosahedron and the 20
	// vertices of the dodecahedron onto themselves.
	for _, solid := range [][]Vec{icosahedron(), dodecahedron()} {
		set := map[string]bool{}
		for _, v := range solid {
			set[key(v)] = true
		}
		for _, x := range g {
			for _, v := range solid {
				if !set[key(x.Apply(v))] {
					t.Fatalf("%v moves %v off the solid", x.Key(), key(v))
				}
			}
		}
	}
}

func TestFive(t *testing.T) {
	r := Five()
	if !r.IsRotation() || !r.Trace().Equal(Phi()) {
		t.Fatalf("Five is not a rotation with trace phi: %v", r.Key())
	}
	p := Identity()
	for k := 1; k <= 5; k++ {
		p = p.Mul(r)
		if (k == 5) != p.Equal(Identity()) {
			t.Fatalf("Five has the wrong order: power %d", k)
		}
	}
	a := Vec{Q(0, 1), Q(1, 1), Phi()}
	if key(r.Apply(a)) != key(a) {
		t.Fatalf("Five does not fix (0, 1, phi)")
	}
}

// AxisAngle and Rotation are inverse to each other on the rotations with
// angle less than pi, and AxisAngle finds a fixed vector for each rotation.
func TestAxisAngle(t *testing.T) {
	for _, x := range Generate([]Mat{C, Half, Five()}) {
		w, c := AxisAngle(x)
		if x.Equal(Identity()) {
			continue
		}
		if key(x.Apply(w)) != key(w) {
			t.Fatalf("%v does not fix its axis vector", x.Key())
		}
		if c.Equal(Q(-1, 1)) {
			continue
		}
		if !Rotation(w, c).Equal(x) {
			t.Fatalf("Rotation(AxisAngle(x)) != x for %v", x.Key())
		}
	}
	w, c := AxisAngle(C)
	if key(w) != key(Vec{Q(1, 2), Q(1, 2), Q(1, 2)}) || !c.Equal(Q(-1, 2)) {
		t.Fatalf("AxisAngle(C) = %v, %v", key(w), c)
	}
}

func TestNum(t *testing.T) {
	p := Phi()
	if !p.Mul(p).Equal(p.Add(Q(1, 1))) {
		t.Fatal("phi^2 != phi + 1")
	}
	if !p.Mul(p.Inv()).Equal(Q(1, 1)) {
		t.Fatal("phi/phi != 1")
	}
	if f := p.Float(); f < 1.618 || f > 1.6181 {
		t.Fatalf("phi = %v", f)
	}
}

func key(v Vec) string { return v[0].String() + " " + v[1].String() + " " + v[2].String() }

func signs(v Vec) []Vec {
	out := []Vec{v}
	for i := 0; i < 3; i++ {
		var next []Vec
		for _, w := range out {
			next = append(next, w)
			if !w[i].IsZero() {
				u := w
				u[i] = w[i].Neg()
				next = append(next, u)
			}
		}
		out = next
	}
	return out
}

func shifts(vs []Vec) []Vec {
	var out []Vec
	for _, v := range vs {
		out = append(out, v, Vec{v[2], v[0], v[1]}, Vec{v[1], v[2], v[0]})
	}
	return out
}

func icosahedron() []Vec { return shifts(signs(Vec{Q(0, 1), Q(1, 1), Phi()})) }

func dodecahedron() []Vec {
	vs := signs(Vec{Q(1, 1), Q(1, 1), Q(1, 1)})
	return append(vs, shifts(signs(Vec{Q(0, 1), Phi(), Phi().Inv()}))...)
}
