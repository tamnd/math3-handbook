package mapping_class

import (
	"strings"
	"testing"
)

// The surface of genus 3 with one hole has the free fundamental group with the letters a, b (handle 1), c, d (handle 2)
// and e, f (handle 3). The boundary is the product of the commutators abAB cdCD efEF. The curve c_1 is B(cdC), and c_2 is
// D(efE).
const letters3 = "abcdef"

var genus3 = map[string]map[byte]string{
	"a1": Rule(letters3, map[byte]string{'b': "ba"}),
	"b1": Rule(letters3, map[byte]string{'a': "aB"}),
	"a2": Rule(letters3, map[byte]string{'d': "dc"}),
	"b2": Rule(letters3, map[byte]string{'c': "cD"}),
	"a3": Rule(letters3, map[byte]string{'f': "fe"}),
	"b3": Rule(letters3, map[byte]string{'e': "eF"}),
	"c1": Rule(letters3, map[byte]string{'a': "aBcdC", 'b': "cDCbbBcdC", 'c': "cDCbc"}),
	"c2": Rule(letters3, map[byte]string{'c': "cDefE", 'd': "eFEddDefE", 'e': "eFEde"}),
}

var curves3 = map[string]string{"a1": "a", "b1": "b", "a2": "c", "b2": "d", "a3": "e", "b3": "f", "c1": "BcdC", "c2": "DefE"}

// cyclic returns a normal form of a curve without direction.
func cyclic(w string) string {
	best := ""
	for _, v := range []string{w, Inverse(w)} {
		for i := range len(v) {
			if r := v[i:] + v[:i]; best == "" || r < best {
				best = r
			}
		}
	}
	return best
}

func same(p, q map[byte]string) bool {
	for c := range p {
		if p[c] != q[c] {
			return false
		}
	}
	return len(p) == len(q)
}

func TestGenus3Relations(t *testing.T) {
	const boundary = "abABcdCDefEF"
	cross := map[string]bool{"a1b1": true, "a2b2": true, "a3b3": true, "a1c1": true, "a2c1": true, "a2c2": true, "a3c2": true}
	class := func(w string) []int {
		v := make([]int, 6)
		for i := range len(w) {
			if k := strings.IndexByte(letters3, w[i]); k >= 0 {
				v[k]++
			} else {
				v[strings.IndexByte(letters3, w[i]^32)]--
			}
		}
		return v
	}
	for x, tx := range genus3 {
		if got := Substitute(tx, boundary); got != boundary {
			t.Errorf("%s moves the boundary to %s", x, got)
		}
		if got := Apply(tx, curves3[x]); cyclic(got) != cyclic(curves3[x]) {
			t.Errorf("%s moves its own curve to %s", x, got)
		}
		m := Twist(class(curves3[x]))
		for j := range letters3 {
			v := class(tx[letters3[j]])
			for i := range v {
				if v[i] != m[i][j] {
					t.Errorf("%s has another matrix than the transvection", x)
				}
			}
		}
		for y, ty := range genus3 {
			if x >= y {
				continue
			}
			if cross[x+y] {
				if !same(Compose(tx, ty, tx), Compose(ty, tx, ty)) {
					t.Errorf("no braid relation for %s, %s", x, y)
				}
			} else if !same(Compose(tx, ty), Compose(ty, tx)) {
				t.Errorf("%s and %s do not commute", x, y)
			}
		}
	}
}

// The product h of 16 twists about curves of Humphries sends b_1 to b_3.
func TestHumphries(t *testing.T) {
	h := strings.Fields("a3 c2 a2 b2 c1 a1 a2 c1 c2 a2 a3 c2 b2 a2 c1 a1")
	want := map[int]string{8: "AE", 0: "F"}
	w := curves3["b1"]
	for i := len(h) - 1; i >= 0; i-- {
		w = cyclic(Apply(genus3[h[i]], w))
		t.Log(h[i], w)
		if v, ok := want[i]; ok && w != v {
			t.Errorf("got %s after %d twists, want %s", w, len(h)-i, v)
		}
	}
	// the same with the whole maps
	maps := make([]map[byte]string, len(h))
	for i, x := range h {
		maps[i] = genus3[x]
	}
	p := Compose(maps...)
	if !same(Compose(p, genus3["b1"]), Compose(genus3["b3"], p)) {
		t.Error("h T_b1 is not T_b3 h")
	}
}
