---
title: "Một thư viện nhỏ trong Lean 4"
source: content/F9-forcing/12-forcing-proof-assistant/08-fpax-library.md
source_hash: "b8fd7151"
translator: agent
reviewed_by: ""
---

Bạn có thể tự mình kiểm tra một phần của cuốn này. Mục này có bốn mẩu Lean 4 ngắn về các poset, các hàm hữu hạn, các hệ Δ và các tên. Cùng với các đoạn mã trong phần lời giải, chúng tạo thành một tệp. Lean 4 với Mathlib, phiên bản 4.36.0, đã chấp nhận tệp này, và với các định lý của tệp, `#print axioms` chỉ nêu tên ba tiên đề thường dùng của Lean. Sau mỗi mẩu có một câu hỏi cho bạn, và @chk:fpax-library tập hợp bốn câu hỏi đó.

Bạn có thể đọc các mẩu này mà không cần Lean. Trước hết hãy nhìn các phát biểu. Các dòng sau `by` là lệnh cho chương trình.

## Poset và bộ lọc generic

```lean
import Mathlib.Order.Ideal
import Mathlib.Order.Zorn
import Mathlib.Data.Set.Countable
import Mathlib.Data.Set.Pairwise.Lattice
import Mathlib.SetTheory.ZFC.Basic

namespace Forcing

section Posets

open Order OrderDual

variable {P : Type*} [Preorder P]

/-- Smaller conditions know more. -/
def IsDense (D : Set P) : Prop := ∀ p, ∃ d ∈ D, d ≤ p

structure IsFilter (G : Set P) : Prop where
  nonempty : G.Nonempty
  up : ∀ q ∈ G, ∀ r, q ≤ r → r ∈ G
  common : ∀ q ∈ G, ∀ r ∈ G, ∃ s ∈ G, s ≤ q ∧ s ≤ r

theorem exists_generic {ι : Type*} [Countable ι] (p : P) (D : ι → Set P)
    (hD : ∀ i, IsDense (D i)) :
    ∃ G : Set P, IsFilter G ∧ p ∈ G ∧ ∀ i, ∃ d ∈ D i, d ∈ G := by
  have := Encodable.ofCountable ι
  let C (i : ι) : Cofinal Pᵒᵈ := ⟨ofDual ⁻¹' D i, fun q => hD i (ofDual q)⟩
  let I := idealOfCofinals (toDual p) C
  have hp : toDual p ∈ I := mem_idealOfCofinals _ C
  refine ⟨toDual ⁻¹' I, ⟨⟨p, hp⟩, ?_, ?_⟩, hp, ?_⟩
  · exact fun q hq r hqr => I.lower (toDual_le_toDual.2 hqr) hq
  · exact fun q hq r hr => I.directed (toDual q) hq (toDual r) hr
  · exact fun i => cofinal_meets_idealOfCofinals _ C i

end Posets
```

Đây là @lem:fpos-rasiowa-sikorski. Họ các tập trù mật có một kiểu chỉ số đếm được `ι`, và `p` thuộc bộ lọc. Mathlib có bổ đề này trong ngôn ngữ của các iđêan, ở đó phần tử lớn hơn biết nhiều hơn, nên chứng minh đảo ngược thứ tự bằng `toDual`.

*Đến lượt bạn.* Hai tập trù mật không nhất thiết có phần tử chung. Hãy chứng minh trong Lean rằng `D ∩ E` trù mật nếu `D` và `E` trù mật và `D` mở, tức là đóng với việc lấy các điều kiện mạnh hơn.

## Hàm bộ phận hữu hạn

Một điều kiện là một tập hữu hạn các cặp, và tập này là một hàm. `Finset` của Mathlib làm cho tính “hữu hạn” trở thành một phần của kiểu.

```lean
structure Fn (I J : Type*) where
  graph : Finset (I × J)
  func : ∀ i j k, (i, j) ∈ graph → (i, k) ∈ graph → j = k

namespace Fn

variable {I J : Type*}

instance : Preorder (Fn I J) where
  le q p := p.graph ⊆ q.graph
  le_refl _ := Finset.Subset.refl _
  le_trans _ _ _ h₁ h₂ := Finset.Subset.trans h₂ h₁

open Classical in
/-- The condition `p` with one more pair `(i, j)`, for a new `i`. -/
noncomputable def add (p : Fn I J) (i : I) (j : J) (h : ∀ k, (i, k) ∉ p.graph) : Fn I J where
  graph := insert (i, j) p.graph
  func a b c hb hc := by
    simp only [Finset.mem_insert, Prod.mk.injEq] at hb hc
    rcases hb with ⟨rfl, rfl⟩ | hb <;> rcases hc with ⟨h', rfl⟩ | hc
    · rfl
    · exact absurd hc (h c)
    · exact absurd (h' ▸ hb) (h b)
    · exact p.func a b c hb hc

theorem mem_add (p : Fn I J) (i : I) (j : J) (h) : (i, j) ∈ (p.add i j h).graph := by
  simp [add]

open Classical in
theorem add_le (p : Fn I J) (i : I) (j : J) (h) : p.add i j h ≤ p :=
  Finset.subset_insert _ _

theorem dense_dom [Nonempty J] (i : I) :
    IsDense {p : Fn I J | ∃ j, (i, j) ∈ p.graph} := by
  intro p
  by_cases h : ∃ j, (i, j) ∈ p.graph
  · exact ⟨p, h, le_refl p⟩
  · obtain ⟨j⟩ := ‹Nonempty J›
    exact ⟨p.add i j (not_exists.1 h), ⟨j, mem_add ..⟩, add_le ..⟩

end Fn
```

Định nghĩa `add` chứa một chứng minh, vì khi có thêm một cặp, điều kiện vẫn phải là một hàm. Bốn dòng có dấu chấm là bốn trường hợp. Trên giấy, đây là nửa câu “vì $i \notin \operatorname{dom}(p)$”. Định lý cuối cùng là tính trù mật trong @prop:fpos-generic-function. Nếu $I$ đếm được, thì `exists_generic` cho một bộ lọc gặp mọi tập này, nên hợp của bộ lọc là một hàm từ toàn bộ $I$ đến $J$.

*Đến lượt bạn.* Cho $I$ vô hạn, cho $J$ có hai phần tử, và cho $g: I \to J$ là một hàm. Chứng minh rằng tập các điều kiện khác với $g$ tại một vị trí nào đó là trù mật.

## Các hệ Δ

Phát biểu `delta_system` nằm trong @ex:fpax-three-languages. Chứng minh của nó trong Lean dài khoảng 60 dòng, và bạn tìm thấy chúng trong phần lời giải. Các bước là các bước của một chứng minh trên giấy. Có một số $n$ là số phần tử của không đếm được thành viên của họ, nên ta có thể giả sử rằng mọi thành viên có $n$ phần tử. Sau đó ta dùng quy nạp theo $n$.

1. Có một điểm $x$ thuộc không đếm được thành viên. Lấy các thành viên này, và bỏ $x$ ra khỏi mỗi tập. Theo giả thiết quy nạp cho $n - 1$, ta có một hệ Δ với lõi $R$. Đặt $x$ trở lại. Lõi mới là $R \cup \{x\}$.
2. Mỗi điểm chỉ thuộc đếm được thành viên. Theo bổ đề Zorn, có một họ tối đại $D$ gồm các thành viên đôi một rời nhau. Nếu $D$ đếm được, thì chỉ có đếm được thành viên có giao khác rỗng với một thành viên nào đó của $D$. Vậy sẽ có một thành viên rời với mọi thành viên của $D$, và $D$ không tối đại. Do đó $D$ không đếm được, với lõi $\emptyset$.

Đây là phần đầu của trường hợp 2 trong Lean. Giả thiết `h` nói rằng mỗi điểm chỉ thuộc đếm được thành viên.

```lean
      obtain ⟨D, hD⟩ := zorn_subset {D | D ⊆ F ∧ D.PairwiseDisjoint id} fun c hc hch =>
        ⟨⋃₀ c, ⟨Set.sUnion_subset fun s hs => (hc hs).1,
          (Set.pairwiseDisjoint_sUnion hch.directedOn).2 fun s hs => (hc hs).2⟩,
          fun s => Set.subset_sUnion_of_mem⟩
```

Trên giấy, ta viết “theo bổ đề Zorn”. Ở đây ta phải chỉ ra rằng hợp của một xích là một họ con của `F` gồm các thành viên đôi một rời nhau.

*Đến lượt bạn.* Dùng `delta_system` để chỉ ra rằng một họ không đếm được gồm các tập hữu hạn có ba thành viên khác nhau $A, B, C$ với $A \cap B = A \cap C$.

## Các tên và giá trị của chúng

Ở đây một tên có hữu hạn mục, và `G` cho biết những điều kiện nào thuộc bộ lọc.

```lean
/-- A name with finitely many entries `(name i, cond i)`. -/
inductive Name (P : Type) : Type
  | mk (n : ℕ) (name : Fin n → Name P) (cond : Fin n → P)

namespace Name

variable {P : Type}

noncomputable def value (G : P → Bool) : Name P → ZFSet.{0}
  | mk _ s p => ZFSet.range fun i : {i // G (p i)} => (s i.1).value G

def same (G : P → Bool) : Name P → Name P → Bool
  | mk _ s p, mk _ t q =>
    decide ((∀ i, G (p i) → ∃ j, G (q j) ∧ (s i).same G (t j)) ∧
      ∀ j, G (q j) → ∃ i, G (p i) ∧ (s i).same G (t j))

end Name
```

Định nghĩa `value` là định nghĩa trong @def:fnam-value, và kết quả của nó là một tập theo nghĩa của Mục 12.2. Ta không thể in ra một tập như vậy. Hàm `same` cho `true` hoặc `false`, và định lý sau nói rằng câu trả lời của hàm này là đúng. Chứng minh, bằng quy nạp theo cả hai tên, nằm trong phần lời giải.

```lean
theorem Name.same_iff {P : Type} (G : P → Bool) :
    ∀ σ τ : Name P, σ.same G τ ↔ σ.value G = τ.value G
```

Vậy ta có thể chứng minh một đẳng thức giữa các tập bằng một phép tính.

```lean
inductive Cond
  | one | a | b

def Ga : Cond → Bool
  | .b => false
  | _ => true

def zero : Name Cond := ⟨0, Fin.elim0, Fin.elim0⟩

def ofConds {n : ℕ} (p : Fin n → Cond) : Name Cond := ⟨n, fun _ => zero, p⟩

example : (ofConds ![.a, .b]).value Ga = (ofConds ![.one]).value Ga :=
  (Name.same_iff _ _ _).1 (by decide)
```

Poset ở đây là poset của Mục 5.1, bộ lọc chứa các điều kiện $\mathbb{1}$ và $a$, và hai tên là $\{(\emptyset, a), (\emptyset, b)\}$ và $\{(\emptyset, \mathbb{1})\}$.

*Đến lượt bạn.* Viết một hàm `isIn` cho $\sigma \in \tau$, và chứng minh rằng hàm đó trả lời đúng.

::: check chk:fpax-library
1. Chứng minh `IsDense (D ∩ E)` với `D` mở. Trước hết hãy làm trên giấy: từ $p$ đi đến $d \in D$, rồi đi đâu?
2. Chứng minh rằng tập các điều kiện khác với `g` là trù mật.
3. Tìm ba thành viên `A`, `B` và `C`.
4. Viết `isIn`, và chứng minh phát biểu `isIn_iff`.
:::
