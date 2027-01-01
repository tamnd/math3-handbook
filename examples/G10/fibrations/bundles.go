package fibrations

import (
	"fmt"
	"strings"
)

// A Space is a space of a bundle. If Sphere is m >= 1, the space is the
// sphere S^m, and pi_i(S^m) is 0 for i < m and Z for i = m (prop:hhgp-spheres
// and Section 3.5). Other spaces take their groups from a Known map.
type Space struct {
	Name   string
	Sphere int
}

// SphereSpace returns S^m.
func SphereSpace(m int) Space { return Space{Name: fmt.Sprintf("S^%d", m), Sphere: m} }

// Known maps the keys of Key to groups.
type Known map[string]Group

// Key returns the name "pi_i(X)".
func Key(i int, x Space) string { return fmt.Sprintf("pi_%d(%s)", i, x.Name) }

func term(i int, x Space, known Known) Term {
	name := Key(i, x)
	if g, ok := known[name]; ok {
		return KnownTerm(name, g)
	}
	if m := x.Sphere; m >= 1 {
		switch {
		case i < m:
			return KnownTerm(name, Zero)
		case i == m:
			return KnownTerm(name, Z)
		}
	}
	return UnknownTerm(name)
}

// A Bundle is F -> E -> B. FibreConnected says that F is path-connected,
// so that pi_1(E) -> pi_1(B) is onto.
type Bundle struct {
	F, E, B        Space
	FibreConnected bool
}

// BundleSequence returns the part
// pi_N(F) -> pi_N(E) -> pi_N(B) -> pi_{N-1}(F) -> ... -> pi_1(E) -> pi_1(B)
// of the sequence of thm:fibr-long-exact, followed by the term 0 when the
// fibre is path-connected. All the groups pi_1 in it must be abelian.
func BundleSequence(b Bundle, N int, known Known) []Term {
	// region sequence
	var seq []Term
	for i := N; i >= 1; i-- {
		seq = append(seq, term(i, b.F, known), term(i, b.E, known), term(i, b.B, known))
	}
	if b.FibreConnected {
		seq = append(seq, KnownTerm(Key(0, b.F), Zero))
	}
	// endregion
	return seq
}

// Record copies the known terms of seq into known.
func Record(seq []Term, known Known) {
	for _, t := range seq {
		if t.Known {
			known[t.Name] = t.G
		}
	}
}

// group returns the space G(n) of a family.
func group(family string, n int) Space {
	return Space{Name: fmt.Sprintf("%s(%d)", family, n)}
}

// sphereOf returns the base sphere of G(n) -> G(n+1) -> S.
func sphereOf(family string, n int) (Space, error) {
	switch family {
	case "SO":
		return SphereSpace(n), nil
	case "U", "SU":
		return SphereSpace(2*n + 1), nil
	case "Sp":
		return SphereSpace(4*n + 3), nil
	}
	return Space{}, fmt.Errorf("fibrations: unknown family %q", family)
}

// start returns the first group of a family with its groups pi_1, ..., pi_3,
// from facts outside the sequences: SO(1) and SU(1) are points, SO(2) and
// U(1) are circles, SO(3) is covered by S^3 (prop:covr-so3), and Sp(1) is S^3.
func start(family string, imax int, known Known) int {
	set := func(x Space, gs ...Group) {
		for i := 1; i <= imax && i <= len(gs); i++ {
			known[Key(i, x)] = gs[i-1]
		}
		for i := len(gs) + 1; i <= imax; i++ {
			delete(known, Key(i, x)) // not known
		}
	}
	switch family {
	case "SO":
		set(group("SO", 1), Zero, Zero, Zero)
		set(group("SO", 2), Z, Zero, Zero)
		set(group("SO", 3), Cyclic(2), Zero, Z)
		return 3
	case "U":
		set(group("U", 1), Z, Zero, Zero)
		return 1
	case "SU":
		set(group("SU", 1), Zero, Zero, Zero)
		return 1
	case "Sp":
		set(group("Sp", 1), Zero, Zero, Z)
		return 1
	}
	return 0
}

// Table fills in pi_i(G(n)) for 1 <= i <= imax <= 3 and n <= nmax, going up
// the bundles G(n) -> G(n+1) -> S with Solve, and returns the table as text.
// An unknown group is printed as "?".
func Table(family string, nmax, imax int) (string, error) {
	// region table
	if imax < 1 || imax > 3 {
		return "", fmt.Errorf("fibrations: degree %d outside 1..3", imax)
	}
	known := Known{}
	first := start(family, imax, known)
	if first == 0 {
		return "", fmt.Errorf("fibrations: unknown family %q", family)
	}
	for n := first; n < nmax; n++ {
		s, err := sphereOf(family, n)
		if err != nil {
			return "", err
		}
		b := Bundle{F: group(family, n), E: group(family, n+1), B: s, FibreConnected: true}
		seq, err := Solve(BundleSequence(b, imax+1, known))
		if err != nil {
			return "", err
		}
		Record(seq, known)
	}
	var sb strings.Builder
	sb.WriteString("G")
	for i := 1; i <= imax; i++ {
		fmt.Fprintf(&sb, "\tpi_%d", i)
	}
	sb.WriteString("\n")
	for n := 1; n <= nmax; n++ {
		x := group(family, n)
		sb.WriteString(x.Name)
		for i := 1; i <= imax; i++ {
			if g, ok := known[Key(i, x)]; ok {
				sb.WriteString("\t" + g.String())
			} else {
				sb.WriteString("\t?")
			}
		}
		sb.WriteString("\n")
	}
	// endregion
	return sb.String(), nil
}
