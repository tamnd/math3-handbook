package checker

// An Item is a named term with its type, in the concrete syntax.
type Item struct{ Name, Type, Term string }

// region hlea-proofs
// Proofs holds twelve proofs of Chapters 1 to 3. Each may use the ones
// before it. The path p • q comes from induction on the second path.
var Proofs = []Item{
	{"sym", "Π(A : U). Π(x y : A). Id A x y → Id A y x",
		"λA x y p. J(z q. Id A z x, refl x, p)"},
	{"conc", "Π(A : U). Π(x y z : A). Id A x y → Id A y z → Id A x z",
		"λA x y z p q. J(w r. Id A x w, p, q)"},
	{"transport", "Π(A : U). Π(P : A → U). Π(x y : A). Id A x y → P x → P y",
		"λA P x y p u. J(z q. P z, u, p)"},
	{"ap", "Π(A B : U). Π(f : A → B). Π(x y : A). Id A x y → Id B (f x) (f y)",
		"λA B f x y p. J(z q. Id B (f x) (f z), refl (f x), p)"},
	{"based", "Π(A : U). Π(a : A). Π(C : Π(x : A). Id A a x → U). C a (refl a) → Π(x : A). Π(p : Id A a x). C x p",
		"λA a C c x p. J(z q. C z q, c, p)"},
	{"right-unit", "Π(A : U). Π(x y : A). Π(p : Id A x y). Id (Id A x y) (conc A x y y p (refl y)) p",
		"λA x y p. refl p"},
	{"left-unit", "Π(A : U). Π(x y : A). Π(p : Id A x y). Id (Id A x y) (conc A x x y (refl x) p) p",
		"λA x y p. J(z q. Id (Id A x z) (conc A x x z (refl x) q) q, refl (refl x), p)"},
	{"assoc", "Π(A : U). Π(w x y z : A). Π(p : Id A w x). Π(q : Id A x y). Π(r : Id A y z). Id (Id A w z) (conc A w x z p (conc A x y z q r)) (conc A w y z (conc A w x y p q) r)",
		"λA w x y z p q r. J(v s. Id (Id A w v) (conc A w x v p (conc A x y v q s)) (conc A w y v (conc A w x y p q) s), refl (conc A w x y p q), r)"},
	{"sigma-eta", "Π(A : U). Π(B : A → U). Π(z : Σ(x : A). B x). Id (Σ(x : A). B x) (split(w. Σ(x : A). B x, x y. (x, y), z)) z",
		"λA B z. split(w. Id (Σ(x : A). B x) (split(v. Σ(x : A). B x, x y. (x, y), w)) w, x y. refl (x, y), z)"},
	{"false-true", "Id Bool false true → Π(A : U). A",
		"λp A. J(b q. if(c. U, Nat, A, b), zero, p)"},
	{"zero-add", "Π(n : Nat). Id Nat (ind(k. Nat, zero, k r. succ r, n)) n",
		"λn. ind(m. Id Nat (ind(k. Nat, zero, k r. succ r, m)) m, refl zero, m r. ap Nat Nat (λk. succ k) (ind(k. Nat, zero, k s. succ s, m)) m r, n)"},
	{"singleton", "Π(A : U). Π(a : A). Π(z : Σ(x : A). Id A a x). Id (Σ(x : A). Id A a x) (a, refl a) z",
		"λA a z. split(w. Id (Σ(x : A). Id A a x) (a, refl a) w, x p. J(y q. Id (Σ(x : A). Id A a x) (a, refl a) (y, q), refl (a, refl a), p), z)"},
}

// endregion

// region hlea-wrong
// Wrong holds six terms that do not have the type beside them.
var Wrong = []Item{
	{"K", "Π(A : U). Π(a : A). Π(p : Id A a a). Id (Id A a a) p (refl a)",
		"λA a p. J(z q. Id (Id A a z) q (refl a), refl (refl a), p)"},
	{"wrong-end", "Π(A : U). Π(x y : A). Id A x y → Id A y x",
		"λA x y p. J(z q. Id A x z, refl x, p)"},
	{"left-unit-refl", "Π(A : U). Π(x y : A). Π(p : Id A x y). Id (Id A x y) (conc A x x y (refl x) p) p",
		"λA x y p. refl p"},
	{"sigma-eta-refl", "Π(A : U). Π(B : A → U). Π(z : Σ(x : A). B x). Id (Σ(x : A). B x) (split(w. Σ(x : A). B x, x y. (x, y), z)) z",
		"λA B z. refl z"},
	{"funext-refl", "Π(A B : U). Π(f g : A → B). (Π(x : A). Id B (f x) (g x)) → Id (A → B) f g",
		"λA B f g h. refl f"},
	{"universe", "Σ(A : U). A",
		"(U, Bool)"},
}

// endregion
