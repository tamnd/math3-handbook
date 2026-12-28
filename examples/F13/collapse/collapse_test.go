package collapse

import (
	"errors"
	"math"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/veblen"
)

func must(t *testing.T, a Notation, err error) Notation {
	t.Helper()
	if err != nil {
		t.Fatal(err)
	}
	return a
}

func psiOf(t *testing.T, a Notation) Notation {
	t.Helper()
	p, err := Psi(a)
	return must(t, p, err)
}

func upTo(t *testing.T, size int) []Notation {
	t.Helper()
	var all []Notation
	for n := range size + 1 {
		list, err := All(n)
		if err != nil {
			t.Fatal(err)
		}
		all = append(all, list...)
	}
	slices.SortFunc(all, Compare)
	return all
}

// omegaPow returns Omega^e = w^(Omega*e) for a sum e of terms.
func omegaPow(e Notation) Notation {
	var x Notation
	for _, t := range e.terms { // Omega * w^d = w^(Omega + d)
		d := t.arg
		if t.kind != power {
			d = single(t)
		}
		x = Add(x, Pow(Add(Omega, d)))
	}
	return Pow(x)
}

// TestCount has the numbers of notations in Section 12.9.
func TestCount(t *testing.T) {
	for n, want := range []int{1, 3, 10, 38, 159, 693, 3148, 14654} {
		list, err := All(n)
		if err != nil || len(list) != want {
			t.Errorf("size %d: %d notations, error %v, want %d", n, len(list), err, want)
		}
		for _, a := range list {
			if a.Size() != n {
				t.Fatalf("%v has the size %d, want %d", a, a.Size(), n)
			}
		}
	}
}

// TestLinear sorts all 904 notations up to size 5 and compares each pair with the places in the sorted list. For all
// 18706 notations up to size 7 it compares each notation with the 60 before it and the 60 after it.
func TestLinear(t *testing.T) {
	check := func(all []Notation, width int) {
		for i, a := range all {
			for j := max(0, i-width); j < min(len(all), i+width+1); j++ {
				want := 0
				if i < j {
					want = -1
				} else if i > j {
					want = 1
				}
				if got := Compare(a, all[j]); got != want {
					t.Fatalf("Compare(%v, %v) = %d, want %d", a, all[j], got, want)
				}
			}
		}
	}
	five, seven := upTo(t, 5), upTo(t, 7)
	if len(five) != 904 || len(seven) != 18706 {
		t.Fatal(len(five), len(seven))
	}
	check(five, len(five))
	check(seven, 60)
}

// TestSizeTwo has the list of the first notations in Section 12.9.
func TestSizeTwo(t *testing.T) {
	var got []string
	for _, a := range upTo(t, 2) {
		got = append(got, a.String())
	}
	want := []string{"0", "1", "2", "w^(1)", "psi(0)", "psi(0)+1", "psi(0)*2", "psi(1)", "psi(psi(0))", "psi(O)", "O", "O+1", "O+psi(0)", "O*2"}
	if !slices.Equal(got, want) {
		t.Errorf("got %q", got)
	}
}

// TestLargest has the facts of exr:impd-list: the largest notations of each size, and Gamma_0.
func TestLargest(t *testing.T) {
	largest := []Notation{{}, Omega, Add(Omega, Omega)}
	for n := 3; n <= 7; n++ {
		largest = append(largest, Pow(largest[n-1]))
	}
	for n := 1; n <= 7; n++ {
		list, err := All(n)
		if err != nil {
			t.Fatal(err)
		}
		slices.SortFunc(list, Compare)
		if got := list[len(list)-1]; Compare(got, largest[n]) != 0 {
			t.Errorf("size %d: the largest is %v, want %v", n, got, largest[n])
		}
		i, _ := slices.BinarySearchFunc(list, Omega, Compare)
		if n == 3 && len(list)-i != 13 {
			t.Errorf("%d notations of size 3 from Omega on, want 13", len(list)-i)
		}
		if n >= 2 {
			if want := psiOf(t, largest[n-1]); Compare(list[i-1], want) != 0 {
				t.Errorf("size %d: the largest below Omega is %v, want %v", n, list[i-1], want)
			}
		}
	}
	if g := psiOf(t, omegaPow(Omega)); Compare(g, psiOf(t, largest[4])) != 0 || g.Size() != 5 {
		t.Errorf("Gamma_0 is %v of size %d", g, g.Size())
	}
}

// value returns the code of Chapter 11 for a notation below Omega, as lem:impd-step gives it. It is not defined, and
// returns false, if an exponent of Omega in an argument of psi is Omega or larger, since the value can then be Gamma_0
// or larger.
func value(a Notation) (veblen.Code, bool) {
	sum := veblen.Zero
	for _, t := range a.terms {
		var v veblen.Code
		ok := t.kind != omega
		switch t.kind {
		case power:
			if v, ok = value(t.arg); ok {
				v = veblen.Phi(veblen.Zero, v)
			}
		case psi:
			v, ok = psiValue(t.arg)
		}
		if !ok {
			return veblen.Zero, false
		}
		sum = veblen.Add(sum, v)
	}
	return sum, true
}

// split writes the exponent x of a term w^x as Omega*g + b with b < Omega.
func split(x Notation) (g, b Notation) {
	for _, t := range x.terms {
		switch {
		case compareTerms(t, Omega.terms[0]) < 0:
			b = Add(b, single(t))
		case t.kind == omega: // Omega = Omega * w^0
			g = Add(g, One)
		default: // w^(Omega + d) = Omega * w^d
			d := t.arg
			if d.terms[0].kind == omega {
				d = Notation{d.terms[1:]}
			}
			g = Add(g, Pow(d))
		}
	}
	return g, b
}

// psiValue writes a to the base Omega and takes one step of lem:impd-step after the other.
func psiValue(a Notation) (veblen.Code, bool) {
	type block struct{ g, b Notation } // Omega^g * b
	var blocks []block
	for _, t := range a.terms {
		x := t.arg
		if t.kind != power {
			x = single(t)
		}
		g, b := split(x)
		if Compare(g, Omega) >= 0 {
			return veblen.Zero, false
		}
		if n := len(blocks); n > 0 && Compare(blocks[n-1].g, g) == 0 {
			blocks[n-1].b = Add(blocks[n-1].b, Pow(b))
		} else {
			blocks = append(blocks, block{g, Pow(b)})
		}
	}
	at := veblen.Epsilon0
	for i, bl := range blocks {
		g, ok1 := value(bl.g)
		b, ok2 := value(bl.b)
		if !ok1 || !ok2 {
			return veblen.Zero, false
		}
		index := veblen.Add(veblen.One, g)
		switch {
		case i > 0:
			at = veblen.Phi(index, veblen.Add(at, b))
		case len(bl.g.terms) == 0:
			at = veblen.Phi(index, b)
		default: // from epsilon_0 the first step leads to phi_index(0), so a finite b counts one less
			if ts := b.Terms(); veblen.Compare(b, veblen.Omega) < 0 {
				b, _ = veblen.FromTerms(ts[1:]...)
			}
			at = veblen.Phi(index, b)
		}
	}
	return at, true
}

// TestValues has the values of thm:impd-psi-values, as far as they have codes in Chapter 11, and the examples of the text.
func TestValues(t *testing.T) {
	two := Add(One, One)
	phi2 := func(n veblen.Code) veblen.Code { return veblen.Phi(veblen.Add(veblen.One, veblen.One), n) }
	vTwo := veblen.Add(veblen.One, veblen.One)
	k := psiOf(t, Omega)
	w := Pow(One)
	for _, c := range []struct {
		a    Notation
		want veblen.Code
	}{
		{Zero, veblen.Epsilon0},
		{One, veblen.Phi(veblen.One, veblen.One)},
		{w, veblen.Phi(veblen.One, veblen.Omega)},
		{psiOf(t, Zero), veblen.Phi(veblen.One, veblen.Epsilon0)},
		{Omega, phi2(veblen.Zero)},
		{Add(Omega, One), veblen.Phi(veblen.One, veblen.Add(phi2(veblen.Zero), veblen.One))},
		{Add(Omega, k), veblen.Phi(veblen.One, veblen.Add(phi2(veblen.Zero), phi2(veblen.Zero)))},
		{Add(Omega, Omega), phi2(veblen.One)},
		{omegaPow(two), veblen.Phi(veblen.Add(vTwo, veblen.One), veblen.Zero)},
		{Add(omegaPow(two), omegaPow(two)), veblen.Phi(veblen.Add(vTwo, veblen.One), veblen.One)},
		{omegaPow(w), veblen.Phi(veblen.Omega, veblen.Zero)},
		{omegaPow(k), veblen.Phi(phi2(veblen.Zero), veblen.Zero)},
	} {
		got, ok := psiValue(c.a)
		if !ok || !Normal(c.a) || veblen.Compare(got, c.want) != 0 {
			t.Errorf("psi(%v) = %v, %v, want %v", c.a, got, ok, c.want)
		}
	}
}

// TestSameOrder checks for all notations below psi(Omega^Omega) up to size 7 that their order is the order of the codes of
// Chapter 11. For the larger ones value is not defined.
func TestSameOrder(t *testing.T) {
	gamma0 := psiOf(t, omegaPow(Omega))
	last, n, above := veblen.Code{}, 0, 0
	for _, a := range upTo(t, 7) {
		if Compare(a, Omega) >= 0 {
			break
		}
		v, ok := value(a)
		if ok != (Compare(a, gamma0) < 0) {
			t.Fatalf("%v: value defined: %v", a, ok)
		}
		if !ok {
			above++
			continue
		}
		if n > 0 && veblen.Compare(last, v) >= 0 {
			t.Fatalf("%v has the value %v, not above %v", a, v, last)
		}
		last = v
		n++
	}
	if n != 10985 || above != 145 {
		t.Errorf("%d notations below psi(Omega^Omega), %d from there to Omega", n, above)
	}
}

// TestGamma checks psi(Omega^Omega): it is above the notations of the ordinals 1, epsilon_0, phi(epsilon_0, 0), ... whose
// limit is Gamma_0 (prop:pdic-gamma-closed), and the next value for Omega^Omega*2 is above it.
func TestGamma(t *testing.T) {
	big := omegaPow(Omega)
	gamma0, gamma1 := psiOf(t, big), psiOf(t, Add(big, big))
	if gamma0.Size() != 5 || Compare(gamma0, gamma1) != -1 {
		t.Errorf("%v has the size %d", gamma0, gamma0.Size())
	}
	a, code := psiOf(t, Zero), veblen.Epsilon0
	for range 5 {
		if v, ok := value(a); !ok || veblen.Compare(v, code) != 0 || Compare(a, gamma0) != -1 {
			t.Fatalf("%v has the value %v, want %v", a, v, code)
		}
		a, code = psiOf(t, omegaPow(a)), veblen.Phi(code, veblen.Zero)
	}
}

// TestRefuse checks that wrong input is refused with the right error.
func TestRefuse(t *testing.T) {
	k := psiOf(t, Omega)
	if _, err := Psi(k); !errors.Is(err, ErrNotNormal) { // psi(psi(Omega)) of Section 12.4
		t.Errorf("psi(psi(O)): %v", err)
	}
	if _, err := Psi(Pow(Add(k, One))); !errors.Is(err, ErrNotNormal) {
		t.Errorf("a psi inside a power: %v", err)
	}
	if _, err := FromTerms(One.terms[0], Omega.terms[0]); !errors.Is(err, ErrOrder) {
		t.Errorf("1 + O: %v", err)
	}
	for _, n := range []int{-1, math.MinInt, MaxSize + 1, math.MaxInt} {
		if _, err := All(n); !errors.Is(err, ErrSize) {
			t.Errorf("All(%d): %v", n, err)
		}
	}
	if a, err := FromTerms(); err != nil || Compare(a, Zero) != 0 {
		t.Errorf("no terms: %v, %v", a, err)
	}
	if Compare(Pow(Omega), Omega) != 0 || Compare(Pow(k), k) != 0 {
		t.Error("w^e is not e for e = O or psi(O)")
	}
	if Compare(Add(One, Omega), Omega) != 0 {
		t.Error("1 + O is not O")
	}
}

// TestComparison has the two comparisons of Section 12.4.
func TestComparison(t *testing.T) {
	k := psiOf(t, Omega)
	a, b := psiOf(t, Add(Omega, k)), psiOf(t, Add(Omega, Omega))
	if Compare(a, b) != -1 {
		t.Errorf("%v is not below %v", a, b)
	}
	if Compare(a, Omega) != -1 {
		t.Errorf("%v is not below O", a)
	}
}
