package postquantum

import "testing"

// The sizes of prop:pqcs-slh-sizes, from Table 2 of FIPS 205.
func TestSLHSizes(t *testing.T) {
	want := map[string]int{
		"128s": 7856, "128f": 17088, "192s": 16224,
		"192f": 35664, "256s": 29792, "256f": 49856,
	}
	for _, p := range SLHSets {
		if p.H != p.D*p.HP {
			t.Errorf("%s: h = %d is not d h' = %d", p.Name, p.H, p.D*p.HP)
		}
		if got := SLHSize(p); got != want[p.Name] {
			t.Errorf("%s: size %d, want %d", p.Name, got, want[p.Name])
		}
	}
}

// The terms of ex:pqcs-slh-128s.
func TestSLH128sTerms(t *testing.T) {
	p := SLHSets[0]
	if WOTSLen(p.N) != 35 {
		t.Fatalf("len = %d", WOTSLen(p.N))
	}
	fors := p.K * (1 + p.A) * p.N
	ht := (p.H + p.D*WOTSLen(p.N)) * p.N
	if fors != 2912 || ht != 4928 || p.N+fors+ht != 7856 {
		t.Errorf("terms %d %d", fors, ht)
	}
	if WOTSLen(32)*32 != 2144 {
		t.Errorf("256s one-time signature")
	}
}

func TestFORS(t *testing.T) {
	const k, a = 5, 4
	key := NewFORSKey([]byte("lesson seed"), k, a)
	b := []int{3, 0, 15, 7, 8}
	sig := key.Sign(b)
	if !FORSVerify(key.Public, b, sig, a) {
		t.Fatal("an honest signature fails")
	}
	if len(sig.Value) != k || len(sig.Path[0]) != a {
		t.Fatal("wrong shape")
	}
	// The same signature does not check for another message.
	c := []int{3, 0, 15, 7, 9}
	if FORSVerify(key.Public, c, sig, a) {
		t.Fatal("a signature checks for another message")
	}
	// Two signatures show values that sign a third message whose numbers
	// are all among the shown ones: the few-time weakness.
	s2 := key.Sign([]int{4, 1, 14, 6, 9})
	third := []int{3, 1, 15, 6, 9}
	var forged FORSSig
	for i, bi := range third {
		src := sig
		if bi != b[i] {
			src = s2
		}
		forged.Value = append(forged.Value, src.Value[i])
		forged.Path = append(forged.Path, src.Path[i])
	}
	if !FORSVerify(key.Public, third, forged, a) {
		t.Fatal("the combined signature should check")
	}
}
