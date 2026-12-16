package projective

import "testing"

func TestCounts(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		pl := Plane{p}
		pts := pl.Points()
		if len(pts) != p*p+p+1 {
			t.Fatalf("p=%d: %d points", p, len(pts))
		}
		for _, l := range pl.Lines() {
			if n := len(pl.LineOf(l)); n != p+1 {
				t.Fatalf("p=%d: line %v has %d points", p, l, n)
			}
		}
		// Two distinct points lie on exactly one line, the cross product.
		for i, u := range pts {
			for _, v := range pts[i+1:] {
				l := pl.Cross(u, v)
				if pl.IsZero(l) || pl.Dot(l, u) != 0 || pl.Dot(l, v) != 0 {
					t.Fatalf("p=%d: join of %v and %v", p, u, v)
				}
			}
		}
	}
}

func TestFano(t *testing.T) {
	pl := Plane{2}
	want := map[Vec]int{}
	for _, l := range pl.Lines() {
		for _, x := range pl.LineOf(l) {
			want[x]++
		}
	}
	for x, k := range want {
		if k != 3 {
			t.Fatalf("point %v is on %d lines", x, k)
		}
	}
}

// off returns the points of the line l other than the point m.
func off(pl Plane, l, m Vec) []Vec {
	var out []Vec
	for _, x := range pl.LineOf(l) {
		if x != pl.Normalize(m) {
			out = append(out, x)
		}
	}
	return out
}

// triples returns the ordered triples of distinct elements of s.
func triples(s []Vec) [][3]Vec {
	var out [][3]Vec
	for i := range s {
		for j := range s {
			for k := range s {
				if i != j && j != k && i != k {
					out = append(out, [3]Vec{s[i], s[j], s[k]})
				}
			}
		}
	}
	return out
}

func checkPappus(t *testing.T, pl Plane, l, m Vec) int {
	o := pl.Cross(l, m)
	n := 0
	for _, a := range triples(off(pl, l, o)) {
		for _, b := range triples(off(pl, m, o)) {
			if !pl.Pappus(a, b) {
				t.Fatalf("p=%d: Pappus fails for %v, %v", pl.P, a, b)
			}
			n++
		}
	}
	return n
}

func TestPappus(t *testing.T) {
	for _, p := range []int{3, 5} {
		pl := Plane{p}
		ls := pl.Lines()
		n := 0
		for i, l := range ls {
			for _, m := range ls[i+1:] {
				n += checkPappus(t, pl, l, m)
			}
		}
		t.Logf("p=%d: %d Pappus configurations", p, n)
	}
	pl := Plane{7}
	n := checkPappus(t, pl, Vec{0, 0, 1}, Vec{0, 1, 0})
	t.Logf("p=7: %d Pappus configurations on two lines", n)
}

func TestDesargues(t *testing.T) {
	for _, p := range []int{3, 5} {
		pl := Plane{p}
		o := Vec{0, 0, 1}
		var through []Vec
		for _, l := range pl.Lines() {
			if pl.Dot(l, o) == 0 {
				through = append(through, l)
			}
		}
		n := 0
		for _, ls := range triples(through) {
			pa, pb, pc := off(pl, ls[0], o), off(pl, ls[1], o), off(pl, ls[2], o)
			for _, a0 := range pa {
				for _, a1 := range pb {
					for _, a2 := range pc {
						for _, b0 := range pa {
							for _, b1 := range pb {
								for _, b2 := range pc {
									if a0 == b0 || a1 == b1 || a2 == b2 ||
										pl.Collinear(a0, a1, a2) || pl.Collinear(b0, b1, b2) {
										continue
									}
									if !pl.Desargues([3]Vec{a0, a1, a2}, [3]Vec{b0, b1, b2}) {
										t.Fatalf("p=%d: Desargues fails", p)
									}
									n++
								}
							}
						}
					}
				}
			}
		}
		t.Logf("p=%d: %d Desargues configurations from one centre", p, n)
	}
}
