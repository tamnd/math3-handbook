package rsa

import "testing"

func TestToyKey(t *testing.T) {
	k, err := NewKey(61, 53, 17)
	if err != nil {
		t.Fatal(err)
	}
	if k.N != 3233 || k.D != 2753 {
		t.Fatalf("key = %+v", k)
	}
	if c := k.Encrypt(65); c != 2790 {
		t.Fatalf("Encrypt(65) = %d", c)
	}
	for m := uint64(0); m < k.N; m++ {
		if got := k.Decrypt(k.Encrypt(m)); got != m {
			t.Fatalf("round trip of %d gives %d", m, got)
		}
	}
}

func TestBadExponent(t *testing.T) {
	if _, err := NewKey(61, 53, 15); err == nil {
		t.Fatal("15 shares the factor 5 with 3120")
	}
}
