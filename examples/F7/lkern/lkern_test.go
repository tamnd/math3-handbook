package lkern_test

import (
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F7/lkern"
)

func name(parts ...string) lkern.Name {
	var n lkern.Name
	for _, s := range parts {
		n.Parts = append(n.Parts, lkern.Part{S: s})
	}
	return n
}

// The order of #print axioms for Classical.em is propext,
// Classical.choice, Quot.sound: a shorter name comes first.
func TestCmp(t *testing.T) {
	ns := []lkern.Name{name("propext"), name("Classical", "choice"), name("Quot", "sound")}
	for i := 0; i+1 < len(ns); i++ {
		if lkern.Cmp(ns[i], ns[i+1]) >= 0 {
			t.Errorf("Cmp(%v, %v) >= 0", ns[i], ns[i+1])
		}
	}
	num := lkern.Name{Parts: []lkern.Part{{S: "a"}, {N: 1, IsNum: true}}}
	if lkern.Cmp(num, name("a", "b")) >= 0 {
		t.Errorf("a number part must come before a string part")
	}
}

func TestReadErrors(t *testing.T) {
	bad := map[string]string{
		"forward": `{"app":{"arg":2,"fn":3},"ie":1}`,
		"json":    `{"ie":`,
		"twice": `{"in":1,"str":{"pre":0,"str":"a"}}
{"ie":0,"sort":0}
{"axiom":{"isUnsafe":false,"levelParams":[],"name":1,"type":0}}
{"axiom":{"isUnsafe":false,"levelParams":[],"name":1,"type":0}}`,
	}
	for k, s := range bad {
		if _, err := lkern.Read(strings.NewReader(s)); err == nil {
			t.Errorf("%s: no error", k)
		}
	}
}

func TestCheckStops(t *testing.T) {
	e := &lkern.Env{ByName: map[string]*lkern.Decl{}}
	e.Decls = append(e.Decls, &lkern.Decl{Kind: lkern.Inductive, Name: name("Or")})
	_, err := lkern.Check(e)
	if err == nil || !strings.Contains(err.Error(), "not in the fragment") {
		t.Errorf("Check: %v", err)
	}
}
