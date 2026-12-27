---
title: "Lời giải"
source: content/F9-forcing/12-forcing-proof-assistant/solutions.md
source_hash: "a7284c6f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fpax-opening
1. Không. Tệp này đúng. Nó chứng minh rằng không thể suy dẫn CH khi không có tiên đề nào, tức là CH không phải là một chân lý của logic thuần túy. Điều này đúng và không nói gì về ZFC. Con người phải đọc định nghĩa của `ZFC`.
2. Có vô hạn tiên đề tách và vô hạn tiên đề thay thế. Tệp phải định nghĩa tập các tiên đề bằng một quy tắc nhận một công thức và cho một tiên đề.
3. Không. Định lý nói rằng ZFC không chứng minh được câu “ZFC phi mâu thuẫn”, nếu ZFC phi mâu thuẫn. Lý thuyết kiểu của Lean mạnh hơn ZFC.
:::

::: answer chk:fpax-sets
1. Có $2 \cdot 2 = 4$ cây, vì mỗi nhánh trong hai nhánh là một trong hai cây. Chúng cho ba tập: $\{0\}$, $\{\{0\}\}$ và $\{0, \{0\}\}$, trong đó tập cuối xuất hiện hai lần.
2. Không. Cây có hai nhánh rỗng và cây có một nhánh rỗng cho cùng một tập $\{0\}$, và hai cây này có số nhánh khác nhau.
3. Cây của tập lũy thừa của $(x_i)_{i : \alpha}$ có kiểu chỉ số `Set α`. Định nghĩa của một cây trên $\mathcal{U}$ đòi hỏi một kiểu chỉ số trong $\mathcal{U}$.
:::

::: answer chk:fpax-syntax
1. Đếm từ ngoài vào: $\exists\, \forall\, \neg\, 1 \in 0$. Đếm từ trong ra: $\exists\, \forall\, \neg\, 0 \in 1$.
2. Các công thức của ZFC là những văn bản hữu hạn. Với các danh sách vô hạn, một công thức có thể nói “mọi tiên đề của ZFC”, và số công thức sẽ là không đếm được. Định lý compact sẽ sai.
3. Ta sẽ suy dẫn được $\forall x\, x \in x$ từ $\{x \in x\}$. Giả thiết nói về một phần tử, còn kết luận nói về mọi phần tử. Để thấy bước này sai, hãy lấy một cấu trúc trong đó một phần tử thuộc chính nó và một phần tử khác không thuộc chính nó.
4. Đó là dòng `ax`, với $\Gamma = \{\varphi\}$. Dưới đây là toàn bộ văn bản. Văn bản này cũng có định lý về tính đúng đắn của Mục 12.5, cho mỗi cấu trúc `BModel` có đẳng thức và quan hệ thuộc nhận giá trị trong một đại số Boole đầy đủ. Định lý cuối cùng nói: nếu mọi công thức của $T$ có giá trị $1$ và $\varphi$ không có giá trị $1$, thì không thể suy dẫn $\varphi$ từ $T$.

```lean
import Mathlib.Data.Fin.VecNotation
import Mathlib.Order.CompleteBooleanAlgebra

inductive Fml : ℕ → Type
  | fls {n} : Fml n
  | mem {n} (i j : Fin n) : Fml n
  | eq {n} (i j : Fin n) : Fml n
  | imp {n} (φ ψ : Fml n) : Fml n
  | all {n} (φ : Fml (n + 1)) : Fml n

namespace Fml

def neg {n} (φ : Fml n) : Fml n := imp φ fls

def map : {n m : ℕ} → (Fin n → Fin m) → Fml n → Fml m
  | _, _, _, fls => fls
  | _, _, f, mem i j => mem (f i) (f j)
  | _, _, f, eq i j => eq (f i) (f j)
  | _, _, f, imp φ ψ => imp (φ.map f) (ψ.map f)
  | _, _, f, all φ => all (φ.map (Fin.cons 0 fun i => (f i).succ))

/-- The variable 0 becomes `i`, and each variable `k + 1` becomes `k`. -/
def inst {n} (φ : Fml (n + 1)) (i : Fin n) : Fml n := φ.map (Fin.cons i id)

end Fml

open Fml

inductive Prf : {n : ℕ} → Set (Fml n) → Fml n → Prop
  | ax {n} {Γ : Set (Fml n)} {φ} : φ ∈ Γ → Prf Γ φ
  | impI {n} {Γ : Set (Fml n)} {φ ψ} : Prf (insert φ Γ) ψ → Prf Γ (imp φ ψ)
  | impE {n} {Γ : Set (Fml n)} {φ ψ} : Prf Γ (imp φ ψ) → Prf Γ φ → Prf Γ ψ
  | raa {n} {Γ : Set (Fml n)} {φ} : Prf (insert (neg φ) Γ) fls → Prf Γ φ
  | allI {n} {Γ : Set (Fml n)} {φ} : Prf (map Fin.succ '' Γ) φ → Prf Γ (all φ)
  | allE {n} {Γ : Set (Fml n)} {φ} (i) : Prf Γ (all φ) → Prf Γ (inst φ i)
  | eqI {n} {Γ : Set (Fml n)} (i) : Prf Γ (eq i i)
  | eqE {n} {Γ : Set (Fml n)} {i j} (φ) :
      Prf Γ (eq i j) → Prf Γ (inst φ i) → Prf Γ (inst φ j)

def Independent (T : Set (Fml 0)) (φ : Fml 0) : Prop :=
  ¬ Prf T φ ∧ ¬ Prf T (neg φ)

/-- If no set is a member of itself, then no set contains all sets. -/
theorem no_universal_set :
    Prf (n := 0) {all (neg (mem 0 0))} (all (neg (all (mem 0 1)))) :=
  .allI (.impI (.impE
    (.allE (φ := neg (mem 0 0)) 0 (.ax (.inr ⟨_, rfl, rfl⟩)))
    (.allE (φ := mem 0 1) 0 (.ax (.inl rfl)))))

/-- A structure whose equality and membership have values in `B`. -/
structure BModel (B : Type*) [CompleteBooleanAlgebra B] where
  M : Type*
  E : M → M → B
  R : M → M → B
  refl : ∀ x, E x x = ⊤
  symm : ∀ x y, E x y ≤ E y x
  trans : ∀ x y z, E x y ⊓ E y z ≤ E x z
  left : ∀ x y z, E x y ⊓ R x z ≤ R y z
  right : ∀ x y z, E x y ⊓ R z x ≤ R z y

namespace BModel

variable {B : Type*} [CompleteBooleanAlgebra B] (V : BModel B)

def val : {n : ℕ} → Fml n → (Fin n → V.M) → B
  | _, fls, _ => ⊥
  | _, mem i j, v => V.R (v i) (v j)
  | _, eq i j, v => V.E (v i) (v j)
  | _, imp φ ψ, v => val φ v ⇨ val ψ v
  | _, all φ, v => ⨅ x, val φ (Fin.cons x v)

theorem val_map {n} (φ : Fml n) : ∀ {m} (f : Fin n → Fin m) (v : Fin m → V.M),
    V.val (φ.map f) v = V.val φ (v ∘ f) := by
  induction φ with
  | fls | mem | eq => intros; rfl
  | imp φ ψ h₁ h₂ => intro m f v; simp only [Fml.map, val, h₁, h₂]
  | all φ h =>
    intro m f v
    simp only [Fml.map, val, h]
    refine iInf_congr fun x => congrArg _ (funext fun i => ?_)
    refine Fin.cases rfl (fun i => rfl) i

theorem val_inst {n} (φ : Fml (n + 1)) (i : Fin n) (v : Fin n → V.M) :
    V.val (inst φ i) v = V.val φ (Fin.cons (v i) v) := by
  rw [inst, val_map]
  exact congrArg _ (funext fun k => Fin.cases rfl (fun _ => rfl) k)

theorem val_congr {n} (φ : Fml n) : ∀ (b : B) (v w : Fin n → V.M),
    (∀ i, b ≤ V.E (v i) (w i)) → b ≤ V.val φ v → b ≤ V.val φ w := by
  induction φ with
  | fls => exact fun _ _ _ _ h => h
  | mem i j =>
    intro b v w h hv
    exact (le_inf (h j) ((le_inf (h i) hv).trans (V.left _ _ _))).trans (V.right _ _ _)
  | eq i j =>
    intro b v w h hv
    exact (le_inf ((le_inf ((h i).trans (V.symm _ _)) hv).trans (V.trans _ _ _)) (h j)).trans
      (V.trans _ _ _)
  | imp φ ψ h₁ h₂ =>
    intro b v w h hv
    refine le_himp_iff.2 (h₂ _ v w (fun i => inf_le_left.trans (h i)) ?_)
    have := h₁ (b ⊓ V.val φ w) w v
      (fun i => inf_le_left.trans ((h i).trans (V.symm _ _))) inf_le_right
    exact (le_inf (inf_le_left.trans hv) this).trans himp_inf_le
  | all φ ih =>
    intro b v w h hv
    refine le_iInf fun x => ih b (Fin.cons x v) (Fin.cons x w) (fun i => ?_)
      (hv.trans (iInf_le _ x))
    exact Fin.cases (le_top.trans (V.refl x).ge) h i

theorem soundness {n} {Γ : Set (Fml n)} {φ} (h : Prf Γ φ) : ∀ (b : B) (v : Fin n → V.M),
    (∀ ψ ∈ Γ, b ≤ V.val ψ v) → b ≤ V.val φ v := by
  induction h with
  | ax h => exact fun b v H => H _ h
  | impI _ ih =>
    intro b v H
    refine le_himp_iff.2 (ih _ v fun ψ hψ => ?_)
    rcases hψ with rfl | hψ
    · exact inf_le_right
    · exact inf_le_left.trans (H ψ hψ)
  | impE _ _ h₁ h₂ =>
    exact fun b v H => (le_inf (h₁ b v H) (h₂ b v H)).trans himp_inf_le
  | @raa n Γ φ _ ih =>
    intro b v H
    have := ih (b ⊓ (V.val φ v)ᶜ) v fun ψ hψ => ?_
    · exact (disjoint_compl_right_iff.1 (disjoint_iff_inf_le.2 this))
    · rcases hψ with rfl | hψ
      · exact inf_le_right.trans (himp_bot _).ge
      · exact inf_le_left.trans (H ψ hψ)
  | allI _ ih =>
    intro b v H
    refine le_iInf fun x => ih b (Fin.cons x v) ?_
    rintro _ ⟨ψ, hψ, rfl⟩
    rw [val_map]
    exact H ψ hψ
  | allE i _ ih =>
    intro b v H
    rw [val_inst]
    exact (ih b v H).trans (iInf_le _ (v i))
  | eqI i => exact fun b v _ => le_top.trans (V.refl _).ge
  | @eqE n Γ i j φ _ _ h₁ h₂ =>
    intro b v H
    have := h₂ b v H
    rw [val_inst] at this ⊢
    refine V.val_congr φ b _ _ (fun k => ?_) this
    exact Fin.cases (h₁ b v H) (fun k => le_top.trans (V.refl _).ge) k

theorem independent {T : Set (Fml 0)} {φ : Fml 0} (hT : ∀ ψ ∈ T, V.val ψ ![] = ⊤)
    (h : V.val φ ![] ≠ ⊤) : ¬ Prf T φ := fun p =>
  h (top_le_iff.1 (V.soundness p ⊤ _ fun ψ hψ => (hT ψ hψ).ge))

end BModel
```
:::

::: answer chk:fpax-boolean
1. Ta có $\lVert \emptyset \in \sigma \rVert = a \wedge \lVert \emptyset = \emptyset \rVert = a$. Với giá trị thứ hai, $\lVert \check{1} \subseteq \tau \rVert = \lVert \emptyset \in \tau \rVert = 1$. Hơn nữa, $\lVert \tau \subseteq \check{1} \rVert = (1 \Rightarrow 1) \wedge (b \Rightarrow \lVert \check{1} \in \check{1} \rVert) = (b \Rightarrow 0) = a$. Vậy $\lVert \tau = \check{1} \rVert = a$.
2. Tên cần tìm là $\rho = \{(\emptyset, 0)\}$. Mục của nó có giá trị $0$, nên mục này không nói gì.
3. Một mục có giá trị $0$ không được tính. Vậy một tên đại diện cho tập gồm mọi tập ứng với các mục có giá trị $1$ của nó, theo đệ quy. Các tên là các cây của Mục 12.2 với một số nhánh vô ích.
4. Trong nửa thứ hai, ta đổi chỗ $\sigma$ và $\rho$. Khi đó tên đầu tiên của bộ ba nhỏ hơn đến từ $\rho$, và tầng của tên này không nhất thiết nhỏ hơn tầng của $\sigma$. Tầng lớn nhất trong ba tầng thì giảm trong cả hai nửa.
:::

::: answer chk:fpax-bvm-zfc
1. Đó là quy tắc raa: từ $z \wedge \neg v = 0$ ta đã kết luận $z \le v$, và bước này cần $\neg \neg v = v$. Với một đại số không có luật này, ví dụ các tập mở của một không gian, các quy tắc khác vẫn đúng đắn. Ta mất các chứng minh bằng phản chứng, và được một mô hình của logic trực giác.
2. Đó là các tên $\{(\emptyset, v)\}$ với $v = 0, a, b, 1$. Giá trị của $\chi \subseteq \sigma$ là $v \Rightarrow a$. Giá trị này là $1$ với $v = 0$ và với $v = a$.
3. Số thứ tự nhỏ nhất thì hoàn toàn xác định, nhưng có thể có nhiều tên ở tầng này với giá trị $v$, thậm chí vô hạn tên. Ta không cần chọn một trong các tên đó, vì ta lấy mọi tên cho đến một tầng nào đó.
4. Hệ quả có điều kiện “nếu ZFC phi mâu thuẫn”. ZFC chứng minh được $\lVert \bot \rVert = 0 \ne 1$, kể cả khi ZFC mâu thuẫn, vì khi đó nó chứng minh được mọi thứ. Với $\varphi = \bot$, hệ quả chỉ nói: nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được $\bot$.
:::

::: answer chk:fpax-cohen
1. Bước “có một $n$ sao cho $(\alpha, n)$ và $(\beta, n)$ không thuộc $\operatorname{dom}(p)$” không còn đúng. Tập các bảng có hàng $\alpha$ và hàng $\beta$ trùng nhau là mở, đóng và khác rỗng, nên $\lVert c_\alpha = c_\beta \rVert \ne 0$. Điều này phải xảy ra, vì tập $5$ chỉ có $32$ tập con.
2. Giá trị là $U_{\alpha, 0} \cup U_{\beta, 0}$. Tập này vừa mở vừa đóng, nên nó là cận trên nhỏ nhất. Một bảng với $x(\alpha, 0) = 0$ và $x(\beta, 0) = 1$ thuộc tập này.
3. Câu $2^{\aleph_0} \ge \aleph_5$ có giá trị $1$. Lấy một đơn ánh $h: \omega_5 \to \mathcal{P}(\omega)$ trong $\mathbf{V}$. Theo @lem:fpax-check, câu “$\check{h}$ là đơn ánh” có giá trị $1$, và các giá trị của hàm này là các tập con của $\check{\omega}$. Mọi bản số của $\mathbf{V}$ giữ giá trị $1$.
4. Bổ đề không còn đúng cho poset này là @lem:fpax-ccc: có $\omega_1$ điều kiện dạng $\{(0, \alpha)\}$, và chúng đôi một không tương thích. Hàm generic là một ánh xạ từ $\omega$ lên $\omega_1$, vì với mỗi $\alpha < \omega_1$, tập các điều kiện có $\alpha$ trong tập giá trị là trù mật. Vậy giá trị của “$\check{\omega}_1$ đếm được” là $1$.
:::

::: answer chk:fpax-ctm
1. Câu $\neg$CH nói về $\omega_2$. Chứng minh cần sự kiện rằng $\aleph_1$ và $\aleph_2$ tồn tại trong $M$ và trong $M[G]$, và rằng trong $M$, hợp của đếm được tập đếm được là đếm được. Tất cả những việc này dùng kiểu thứ tự.
2. Các giá trị Boole được tính trên toàn bộ kiểu của các tập. Kiểu này thỏa mãn tiên đề thay thế cho mọi hàm, nên chương trình không bao giờ đòi hỏi một thể hiện riêng lẻ nào.
3. Trong con đường phía dưới. Trong con đường phía trên có $\omega_2$, là $\omega_2$ của $\mathbf{V}$, và tên $\check{\omega}_2$ của nó. Câu “$\check{\omega}_2$ là bản số không đếm được thứ hai” có giá trị $1$.
:::

::: answer chk:fpax-library
1. Từ $p$ đi đến $d \in D$ với $d \le p$, rồi từ $d$ đi đến $e \in E$ với $e \le d$. Vì $D$ mở, ta có $e \in D$.

```lean
theorem IsDense.inter {P : Type*} [Preorder P] {D E : Set P} (hD : IsDense D) (hE : IsDense E)
    (open' : ∀ p ∈ D, ∀ q ≤ p, q ∈ D) : IsDense (D ∩ E) := fun p =>
  let ⟨d, hd, hdp⟩ := hD p
  let ⟨e, he, hed⟩ := hE d
  ⟨e, ⟨open' d hd e hed, he⟩, hed.trans hdp⟩
```

2. Miền xác định của $p$ hữu hạn và $I$ vô hạn. Vậy có một $i$ ở ngoài miền xác định này. Thêm cặp $(i, j)$ với $j \ne g(i)$. Định lý thứ hai dưới đây kết hợp điều này với `exists_generic`: với $I$ đếm được, có một hàm $g$ từ $I$ đến $J$ mà các mẩu hữu hạn của nó là các điều kiện của một bộ lọc.

```lean
namespace Fn

variable {I J : Type*}

open Classical in
theorem dense_differs [Infinite I] [Nontrivial J] (g : I → J) :
    IsDense {p : Fn I J | ∃ i j, (i, j) ∈ p.graph ∧ j ≠ g i} := by
  intro p
  obtain ⟨i, hi⟩ := Infinite.exists_notMem_finset (p.graph.image Prod.fst)
  obtain ⟨j, hj⟩ := exists_ne (g i)
  exact ⟨p.add i j fun k hk => hi (Finset.mem_image_of_mem Prod.fst hk),
    ⟨i, j, mem_add .., hj⟩, add_le ..⟩

theorem exists_generic_function [Countable I] [Nonempty J] (p : Fn I J) :
    ∃ g : I → J, ∃ G : Set (Fn I J), IsFilter G ∧ p ∈ G ∧
      ∀ i j, g i = j ↔ ∃ q ∈ G, (i, j) ∈ q.graph := by
  obtain ⟨G, hG, hp, h⟩ := exists_generic p _ (dense_dom (J := J))
  choose d hd hdG using h
  choose g hg using hd
  refine ⟨g, G, hG, hp, fun i j => ⟨?_, ?_⟩⟩
  · rintro rfl
    exact ⟨d i, hdG i, hg i⟩
  · rintro ⟨q, hq, hj⟩
    obtain ⟨s, -, hs, hs'⟩ := hG.common _ (hdG i) q hq
    exact s.func i _ _ (hs (hg i)) (hs' hj)

end Fn
```

3. Trước hết là chứng minh của bổ đề hệ Δ.

```lean
theorem delta_system_card {α : Type*} [DecidableEq α] (n : ℕ) :
    ∀ F : Set (Finset α), ¬ F.Countable → (∀ A ∈ F, A.card = n) →
      ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R := by
  induction n with
  | zero =>
    intro F hF hn
    exact absurd ((Set.countable_singleton ∅).mono fun A hA =>
      Finset.card_eq_zero.1 (hn A hA)) hF
  | succ n ih =>
    intro F hF hn
    by_cases h : ∃ x, ¬ {A ∈ F | x ∈ A}.Countable
    · -- Case 1: one point `x` is in uncountably many members.
      obtain ⟨x, hx⟩ := h
      have inj : Set.InjOn (fun A => A.erase x) {A ∈ F | x ∈ A} := fun A hA B hB e => by
        rw [← Finset.insert_erase hA.2, ← Finset.insert_erase hB.2]
        exact congrArg (insert x) e
      obtain ⟨R, D, hD, hDu, hR⟩ := ih ((fun A => A.erase x) '' {A ∈ F | x ∈ A})
        (fun hc => hx (Set.countable_of_injective_of_countable_image inj hc))
        (by rintro _ ⟨A, hA, rfl⟩; simp [Finset.card_erase_of_mem hA.2, hn A hA.1])
      have back : ∀ B ∈ D, x ∉ B ∧ insert x B ∈ F := fun B hB => by
        obtain ⟨A, hA, rfl⟩ := hD hB
        exact ⟨Finset.notMem_erase x A, by simpa [Finset.insert_erase hA.2] using hA.1⟩
      refine ⟨insert x R, insert x '' D, ?_, fun hc => hDu ?_, ?_⟩
      · rintro _ ⟨B, hB, rfl⟩
        exact (back B hB).2
      · refine Set.countable_of_injective_of_countable_image (fun A hA B hB e => ?_) hc
        rw [← Finset.erase_insert (back A hA).1, ← Finset.erase_insert (back B hB).1]
        exact congrArg (fun C => C.erase x) e
      · rintro _ ⟨A, hA, rfl⟩ _ ⟨B, hB, rfl⟩ hAB
        rw [← Finset.insert_inter_distrib, hR A hA B hB fun e => hAB (e ▸ rfl)]
    · -- Case 2: each point is in countably many members. Take a maximal disjoint family.
      have h : ∀ x, {A ∈ F | x ∈ A}.Countable := fun x => not_not.1 fun hx => h ⟨x, hx⟩
      obtain ⟨D, hD⟩ := zorn_subset {D | D ⊆ F ∧ D.PairwiseDisjoint id} fun c hc hch =>
        ⟨⋃₀ c, ⟨Set.sUnion_subset fun s hs => (hc hs).1,
          (Set.pairwiseDisjoint_sUnion hch.directedOn).2 fun s hs => (hc hs).2⟩,
          fun s => Set.subset_sUnion_of_mem⟩
      refine ⟨∅, D, hD.prop.1, fun hDc => ?_, fun A hA B hB hAB =>
        Finset.disjoint_iff_inter_eq_empty.1 (hD.prop.2 hA hB hAB)⟩
      have hU : (⋃ A ∈ D, ⋃ x ∈ A, {B ∈ F | x ∈ B}).Countable :=
        hDc.biUnion fun A _ => A.countable_toSet.biUnion fun x _ => h x
      obtain ⟨A, hA, hAU⟩ := Set.not_subset.1 fun hs => hF (hU.mono hs)
      have disj : ∀ B ∈ D, ∀ x ∈ B, x ∉ A := fun B hB x hxB hxA =>
        hAU (Set.mem_biUnion hB (Set.mem_biUnion hxB ⟨hA, hxA⟩))
      have hAD : A ∈ D := hD.le_of_ge ⟨Set.insert_subset hA hD.prop.1,
        hD.prop.2.insert fun B hB _ => Finset.disjoint_right.2 (disj B hB)⟩
        (Set.subset_insert A D) (Set.mem_insert A D)
      obtain ⟨x, hx⟩ := Finset.card_pos.1 (by rw [hn A hA]; exact n.succ_pos)
      exact disj A hAD x hx hx

theorem delta_system {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable) :
    ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R := by
  obtain ⟨n, hn⟩ : ∃ n : ℕ, ¬ {A ∈ F | A.card = n}.Countable := by
    by_contra! h
    exact hF ((Set.countable_iUnion h).mono fun A hA =>
      (Set.mem_iUnion (s := fun n => {A ∈ F | A.card = n})).2 ⟨A.card, hA, rfl⟩)
  obtain ⟨R, D, hD, h⟩ := delta_system_card n {A ∈ F | A.card = n} hn fun A hA => hA.2
  exact ⟨R, D, fun A hA => (hD hA).1, h⟩
```

Một tập không đếm được $D$ là vô hạn, nên nó có ba phần tử khác nhau. Mọi giao đều là lõi.

```lean
example {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable) :
    ∃ A ∈ F, ∃ B ∈ F, ∃ C ∈ F, A ≠ B ∧ A ≠ C ∧ B ≠ C ∧ A ∩ B = A ∩ C := by
  obtain ⟨R, D, hD, hc, h⟩ := delta_system F hF
  have hinf : D.Infinite := fun hf => hc hf.countable
  obtain ⟨t, ht, h3⟩ := hinf.exists_subset_card_eq 3
  obtain ⟨A, B, C, hAB, hAC, hBC, rfl⟩ := Finset.card_eq_three.1 h3
  have hA := ht (show A ∈ _ by simp)
  have hB := ht (show B ∈ _ by simp)
  have hC := ht (show C ∈ _ by simp)
  exact ⟨A, hD hA, B, hD hB, C, hD hC, hAB, hAC, hBC, by rw [h A hA B hB hAB, h A hA C hC hAC]⟩
```

4. Trước hết là chứng minh rằng `same` trả lời đúng. Hai tên có cùng giá trị nếu mỗi mục được tính ở một bên có một mục tương ứng ở bên kia.

```lean
theorem Name.same_iff {P : Type} (G : P → Bool) :
    ∀ σ τ : Name P, σ.same G τ ↔ σ.value G = τ.value G
  | mk _ s p, mk _ t q => by
    simp only [same, value, decide_eq_true_eq, same_iff G (s _) (t _)]
    constructor
    · rintro ⟨h₁, h₂⟩
      ext z
      simp only [ZFSet.mem_range, Subtype.exists]
      constructor
      · rintro ⟨i, hi, rfl⟩
        obtain ⟨j, hj, e⟩ := h₁ i hi
        exact ⟨j, hj, e.symm⟩
      · rintro ⟨j, hj, rfl⟩
        obtain ⟨i, hi, e⟩ := h₂ j hj
        exact ⟨i, hi, e⟩
    · intro h
      simp only [ZFSet.ext_iff, ZFSet.mem_range, Subtype.exists] at h
      refine ⟨fun i hi => ?_, fun j hj => ?_⟩
      · obtain ⟨j, hj, e⟩ := (h _).1 ⟨i, hi, fun _ => .rfl⟩
        exact ⟨j, hj, ZFSet.ext fun z => (e z).symm⟩
      · obtain ⟨i, hi, e⟩ := (h _).2 ⟨j, hj, fun _ => .rfl⟩
        exact ⟨i, hi, ZFSet.ext e⟩
```

Tên $\sigma$ thuộc $\tau$ nếu một mục nào đó của $\tau$ có điều kiện thuộc `G` và có cùng giá trị với $\sigma$.

```lean
def Name.isIn {P : Type} (G : P → Bool) (σ : Name P) : Name P → Bool
  | mk _ t q => decide (∃ j, G (q j) ∧ σ.same G (t j))

theorem Name.isIn_iff {P : Type} (G : P → Bool) (σ : Name P) :
    ∀ τ : Name P, σ.isIn G τ ↔ σ.value G ∈ τ.value G
  | mk _ t q => by
    simp only [isIn, value, same_iff, decide_eq_true_eq, ZFSet.mem_range, Subtype.exists]
    exact ⟨fun ⟨j, hj, e⟩ => ⟨j, hj, e.symm⟩, fun ⟨j, hj, e⟩ => ⟨j, hj, e.symm⟩⟩

end Forcing
```
:::

::: answer chk:fpax-open
1. Không chứng minh được gì. Giả thiết `h` chính là kết luận. Nhân kiểm tra chấp nhận định lý này, vì “nếu A thì A” là đúng.
2. Câu này để bạn tự chọn. Với GCH trong $\mathbf{L}$, ta cần bổ đề cô đặc, và trước bổ đề này là quan hệ thỏa mãn cho các tầng $L_\alpha$, dưới dạng một hàm trên các tập. Với định lý Scott, ta cần siêu lũy thừa của một lớp, cùng với định lý Łoś dưới dạng một sơ đồ.
:::

## Bài tập

::: solution exr:fpax-tree-three
Các nhánh của cây của $n$ là các cây của $0, 1, \dots, n - 1$. Với $n = 3$, số điểm của ba nhánh là $1$, $2$, $4$, và cùng với gốc ta có $8$ điểm. Tổng quát, cây có $2^n$ điểm. Theo quy nạp, số điểm là $1 + 2^0 + 2^1 + \cdots + 2^{n-1} = 2^n$.
:::

::: solution exr:fpax-tree-one
Cho $e$ là cây không có nhánh nào. Cây thứ nhất có kiểu chỉ số `Unit`, với một phần tử và nhánh $e$. Cây thứ hai có kiểu chỉ số $\mathbb{N}$, với mọi nhánh là $e$. Mỗi nhánh của cây thứ nhất bằng nhánh $0$ của cây thứ hai như các tập hợp. Mỗi nhánh của cây thứ hai bằng nhánh duy nhất của cây thứ nhất như các tập hợp. Trong cả hai trường hợp, ta so sánh $e$ với $e$, và khi đó không có gì phải kiểm tra trong cả hai điều kiện, vì $e$ không có nhánh nào.
:::

::: solution exr:fpax-reflexive
Ta có $\lVert \emptyset \in \rho \rVert = (a \wedge 1) \vee (b \wedge \lVert \emptyset = \check{1} \rVert) = a \vee (b \wedge 0) = a$, và $\lVert \check{1} \in \rho \rVert = (a \wedge 0) \vee (b \wedge 1) = b$. Vậy $\lVert \rho \subseteq \rho \rVert = (a \Rightarrow a) \wedge (b \Rightarrow b) = 1$.

Với mọi tên, đây là phần 1 của @prop:fpax-bvm-equality. Dưới đây là chứng minh trong Lean, cho kiểu `BSet` của Mục 12.4.

```lean
namespace BSet

variable {B : Type u} [CompleteBooleanAlgebra B]

theorem eq_refl : ∀ x : BSet B, x.eq x = ⊤
  | mk _ s p => by
    have h i : p i ≤ p i ⊓ (s i).eq (s i) := by rw [eq_refl (s i), inf_top_eq]
    refine top_le_iff.1 (le_inf (le_iInf fun i => ?_) (le_iInf fun i => ?_)) <;>
      exact le_himp_iff.2 (inf_le_right.trans ((h i).trans (le_iSup_of_le i le_rfl)))

end BSet
```
:::

::: solution exr:fpax-pairing-data
Đếm từ trong ra, các biến $w, z, y, x$ là $0, 1, 2, 3$. Vậy tiên đề là $\forall\, \forall\, \exists\, \forall\, (0 \in 1 \leftrightarrow 0 = 3 \vee 0 = 2)$. Khi không có $\exists$, tiên đề là $\forall\, \forall\, \neg \forall\, \neg \forall\, (0 \in 1 \leftrightarrow 0 = 3 \vee 0 = 2)$. Có bốn lượng từ. Ký hiệu $\neg$ không ràng buộc biến nào, nên các số giữ nguyên.
:::

::: solution exr:fpax-tree-ext
Trước hết, mỗi cây bằng chính nó như các tập hợp, theo quy nạp trên cây: với nhánh $x_i$, hãy chọn nhánh $x_i$. Vậy mỗi nhánh $x_i$ là một phần tử của $x$.

Cho $x = (x_i)_{i : \alpha}$ và $y = (y_j)_{j : \beta}$ có cùng các phần tử. Với $i : \alpha$, cây $x_i$ là một phần tử của $x$, nên nó là một phần tử của $y$. Điều này nói rằng có một $j$ sao cho $x_i$ và $y_j$ bằng nhau như các tập hợp. Tương tự, ta tìm được một $i$ cho mỗi $j$. Đây là hai điều kiện của @def:fpax-pset.
:::

::: solution exr:fpax-three-atoms
Ta có $\lVert \sigma = \emptyset \rVert = (\{1\} \Rightarrow 0) = \{2, 3\}$ và $\lVert \sigma = \sigma \rVert = \{1, 2, 3\}$. Vậy
$$ \lVert \sigma \in \tau \rVert = (\{1, 2\} \cap \{2, 3\}) \cup \{2, 3\} = \{2, 3\}, \qquad \lVert \emptyset \in \tau \rVert = \{1, 2\} \cup (\{2, 3\} \cap \{2, 3\}) = \{1, 2, 3\} . $$
Trong thế giới $1$, ta có $\sigma = \{\emptyset\}$ và $\tau = \{\emptyset\}$, nên $\sigma \notin \tau$. Trong thế giới $2$, ta có $\sigma = \emptyset$, và cả hai mục đều cho $\emptyset$ thuộc $\tau$. Trong thế giới $3$, ta có $\sigma = \emptyset$ và $\tau = \{\sigma\} = \{\emptyset\}$. Vậy $\emptyset \in \tau$ trong mọi thế giới, và $\sigma \in \tau$ trong các thế giới $2$ và $3$.
:::

::: solution exr:fpax-eight-names
Theo luật về các cận trên nhỏ nhất, ta có $\lVert \emptyset \in \sigma_T \rVert = \bar{T}$. Vậy $\lVert \sigma_S \subseteq \sigma_T \rVert = \bigwedge_{s \in S} (s \Rightarrow \bar{T}) = (\bar{S} \Rightarrow \bar{T})$, và từ đó ta có công thức cần chứng minh.

Phần 1: giá trị $x \Rightarrow x$ là $1$. Phần 2: công thức là đối xứng. Phần 3: cho $z$ là cận dưới lớn nhất của hai giá trị ứng với cặp $S, T$ và cặp $T, R$. Theo @eq:fpax-implies, $z \wedge \bar{S} \le \bar{T}$ và $z \wedge \bar{T} \le \bar{R}$. Vậy $z \wedge \bar{S} \le \bar{R}$, và tương tự $z \wedge \bar{R} \le \bar{S}$.

Giá trị là $1$ khi và chỉ khi $\bar{S} = \bar{T}$. Cận trên nhỏ nhất là $0$ với $\emptyset$, là $a$ với $\{a\}$, là $b$ với $\{b\}$, và là $1$ với năm tập còn lại. Vậy có $1 + 1 + 1 + 25 = 28$ cặp.
:::

::: solution exr:fpax-bounded
Công thức $\forall x \in \sigma\ \varphi(x)$ là $\neg \exists x \in \sigma\ \neg \varphi(x)$. Vậy giá trị của nó là
$$ \neg \bigvee_{(\pi, a) \in \sigma} a \wedge \neg \lVert \varphi(\pi) \rVert = \bigwedge_{(\pi, a) \in \sigma} \neg a \vee \lVert \varphi(\pi) \rVert . $$
Trong ví dụ, $\lVert \emptyset \in \sigma \rVert = a$ và $\lVert \check{1} \in \sigma \rVert = a \wedge \lVert \check{1} = \emptyset \rVert = 0$. Vậy giá trị là $(1 \Rightarrow a) \wedge (b \Rightarrow 0) = a$. Trong thế giới $a$, cả hai tên đều là $\{\emptyset\}$, còn trong thế giới $b$, tập $\tau$ không phải là tập con của $\sigma = \emptyset$.
:::

::: solution exr:fpax-supremum
Từ chứng minh của @thm:fpos-completion, ta biết ba sự kiện. Nếu $q \le p$, thì $e(q) \le e(p)$. Ta có $p \perp q$ khi và chỉ khi $e(p) \wedge e(q) = 0$. Mỗi $c \in \mathbb{B}$ là cận trên nhỏ nhất của mọi $e(p) \le c$. Vậy với $c \ne 0$ có một $p$ với $e(p) \le c$. Nếu hơn nữa $c \le e(p')$, thì $p$ và $p'$ tương thích, và có một $r \le p, p'$ với $e(r) \le c$. Ta gọi sự kiện này là (∗).

*Khẳng định 1.* Giả sử $e(p) \le \bigvee S$, và cho $q \le p$. Khi đó $0 \ne e(q) = \bigvee_{s \in S} e(q) \wedge s$. Vậy có một $e(q) \wedge s \ne 0$, và (∗) cho một $r \le q$ với $e(r) \le s$. Ngược lại, giả sử tập đang xét trù mật dưới $p$, và giả sử $c = e(p) \wedge \neg \bigvee S \ne 0$. Theo (∗), có một $r \le p$ với $e(r) \le c$. Có một $q \le r$ với $e(q) \le s \le \bigvee S$, trong đó $s \in S$. Nhưng $e(q) \le e(r) \le \neg \bigvee S$, mâu thuẫn.

*Khẳng định 2.* Nếu $e(p) \le (v \Rightarrow w)$, $q \le p$ và $e(q) \le v$, thì $e(q) \le e(p) \wedge v \le w$. Ngược lại, giả sử $c = e(p) \wedge v \wedge \neg w \ne 0$. Theo (∗), có một $q \le p$ với $e(q) \le c$. Vậy $e(q) \le v$, và giả thiết cho $e(q) \le w$. Nhưng $e(q) \le \neg w$, mâu thuẫn.

*Phần 1 cho $\in$ và $=$.* Ta dùng phép quy nạp của @def:fnam-star. Giá trị của $\pi^e \in \tau^e$ là cận trên nhỏ nhất của các $e(r) \wedge \lVert \pi^e = \rho^e \rVert$ với $(\rho, r) \in \tau$. Theo khẳng định 1 và giả thiết quy nạp, $e(p)$ không vượt quá giá trị này khi và chỉ khi tập mọi $q$ sao cho $e(q) \le e(r)$ và $q \Vdash^* \pi = \rho$, với một $(\rho, r) \in \tau$ nào đó, trù mật dưới $p$. Trong điều khoản của $\Vdash^*$, ở vị trí của $e(q) \le e(r)$ là $q \le r$. Sự khác nhau này không ảnh hưởng đến tính trù mật: nếu $e(q) \le e(r)$, thì $q$ và $r$ tương thích, và ta đi đến một điều kiện ở dưới cả hai.

Với $\sigma = \tau$, trước hết ta chỉ ra rằng
$$ \lVert \sigma^e = \tau^e \rVert = \bigwedge_{\pi} \bigl( \lVert \pi^e \in \sigma^e \rVert \Leftrightarrow \lVert \pi^e \in \tau^e \rVert \bigr) , $$
trong đó $\pi$ chạy trên $\operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$ và $v \Leftrightarrow w$ là $(v \Rightarrow w) \wedge (w \Rightarrow v)$. Ở đây “$\le$” là phần 5 của @prop:fpax-bvm-equality, và “$\ge$” đúng vì $e(r) \le \lVert \pi^e \in \sigma^e \rVert$ với $(\pi, r) \in \sigma$. Theo khẳng định 2 và giả thiết quy nạp, $e(p)$ không vượt quá vế phải khi và chỉ khi với mọi $\pi$ và mọi $q \le p$, ta có: $q \Vdash^* \pi \in \sigma$ khi và chỉ khi $q \Vdash^* \pi \in \tau$. Đây chính là điều khoản đó.

*Phần 1 cho các công thức.* Với $\wedge$, khẳng định được suy ra trực tiếp. Với $\neg$, dùng khẳng định 2 với $w = 0$: không có $q$ nào có $e(q) \le 0$. Với $\forall x\, \varphi(x)$, điều khoản xét mọi $\mathbb{P}$-tên $\rho$, còn giá trị là một cận dưới lớn nhất trên mọi $\mathbb{B}$-tên. Vậy ta phải chỉ ra rằng mỗi $\mathbb{B}$-tên $\rho$ thỏa mãn $\lVert \rho = (\rho_-)^e \rVert = 1$. Ta dùng quy nạp. Cho $(\pi, a) \in \rho$. Với mỗi $p$ có $e(p) \le a$, cặp $((\pi_-)^e, e(p))$ thuộc $(\rho_-)^e$. Cận trên nhỏ nhất của các $e(p)$ này là $a$, nên $a \le \lVert (\pi_-)^e \in (\rho_-)^e \rVert = \lVert \pi \in (\rho_-)^e \rVert$, theo giả thiết quy nạp cho $\pi$. Ngược lại, $e(p) \le a \le \lVert \pi \in \rho \rVert = \lVert (\pi_-)^e \in \rho \rVert$. Vậy cả hai bao hàm thức có giá trị $1$, và theo phần 6 của mệnh đề, cận dưới lớn nhất trên các tên $\rho^e$, với $\rho$ là các $\mathbb{P}$-tên, bằng cận dưới lớn nhất trên mọi $\mathbb{B}$-tên.

*Phần 2.* Giá trị này là cận trên nhỏ nhất của mọi $e(p)$ không vượt quá nó, và theo phần 1, đó là các $e(p)$ với $p \Vdash^* \varphi(\sigma)$.
:::

::: solution exr:fpax-union
Đặt $\upsilon = \{(\rho, a \wedge b) : (\pi, a) \in \sigma,\ (\rho, b) \in \pi\}$. Theo @lem:fpax-bounded và luật $a \wedge \bigvee S = \bigvee \{a \wedge s : s \in S\}$,
$$ \lVert \exists y \in \sigma\ \xi \in y \rVert = \bigvee_{(\pi, a) \in \sigma} a \wedge \bigvee_{(\rho, b) \in \pi} b \wedge \lVert \xi = \rho \rVert = \bigvee_{(\pi, a) \in \sigma} \bigvee_{(\rho, b) \in \pi} a \wedge b \wedge \lVert \xi = \rho \rVert = \lVert \xi \in \upsilon \rVert . $$
Điều này đúng với mỗi tên $\xi$, nên câu “$\upsilon$ là hợp của $\sigma$” có giá trị $1$.
:::

::: solution exr:fpax-maximum
Các giá trị $\lVert \varphi(\tau) \rVert$ tạo thành một tập con của $\mathbb{B}$. Theo tiên đề chọn, ta viết tập con này thành $(v_\xi)_{\xi < \lambda}$. Với mỗi $\xi$, chọn một tên $\tau_\xi$ có tầng nhỏ nhất với giá trị $v_\xi$. Đặt $v = \bigvee_\xi v_\xi = \lVert \exists x\, \varphi(x) \rVert$, và cho $a_\xi$ như trong gợi ý.

Với $\eta < \xi$, ta có $a_\eta \wedge a_\xi \le v_\eta \wedge \neg v_\eta = 0$. Cận trên nhỏ nhất của các $a_\xi$ là $v$. Nếu không, đặt $c = v \wedge \neg \bigvee_\xi a_\xi \ne 0$, và cho $\xi$ là chỉ số nhỏ nhất với $c \wedge v_\xi \ne 0$. Khi đó $c \wedge v_\xi \le a_\xi$, và $c \wedge a_\xi = 0$, mâu thuẫn.

Đặt $\tau = \{(\pi, a_\xi \wedge b) : \xi < \lambda,\ (\pi, b) \in \tau_\xi\}$. Ta khẳng định rằng $a_\xi \le \lVert \tau = \tau_\xi \rVert$. Với $(\pi, b) \in \tau_\xi$, ta có $a_\xi \wedge b \le \lVert \pi \in \tau \rVert$, nên $a_\xi \le \lVert \tau_\xi \subseteq \tau \rVert$. Bây giờ lấy một mục $(\pi, a_\eta \wedge b)$ của $\tau$. Nếu $\eta \ne \xi$, thì $a_\xi \wedge a_\eta \wedge b = 0$. Nếu $\eta = \xi$, thì $a_\xi \wedge b \le \lVert \pi \in \tau_\xi \rVert$. Vậy $a_\xi \le \lVert \tau \subseteq \tau_\xi \rVert$.

Theo phần 6 của @prop:fpax-bvm-equality, $a_\xi = a_\xi \wedge v_\xi \le \lVert \varphi(\tau) \rVert$ với mỗi $\xi$. Vậy $v \le \lVert \varphi(\tau) \rVert \le v$.
:::

::: solution exr:fpax-con
Kiểu `ZFSet.{0}` nằm trong `Type 1`. Chứng minh dùng vũ trụ này. Theo @thm:inc-second, ZFC không chứng minh được tính phi mâu thuẫn của ZFC, nếu ZFC phi mâu thuẫn. Định lý này không nói gì về các lý thuyết mạnh hơn, và Lean với các vũ trụ của nó mạnh hơn. Cũng như vậy, ZFC với một bản số không đạt tới được $\kappa$ chứng minh rằng ZFC phi mâu thuẫn, bằng mô hình $V_\kappa$.

Định lý này cũng đúng cho chính Lean: nếu Lean phi mâu thuẫn, thì Lean không chứng minh được tính phi mâu thuẫn của chính nó. Mỗi chứng minh trong Lean dùng hữu hạn vũ trụ, và một lý thuyết có thêm một vũ trụ có thể chỉ ra rằng phần này phi mâu thuẫn. Vậy với mỗi $n$, ta có thể xử lý $n$ vũ trụ đầu tiên, nhưng không thể xử lý mọi vũ trụ cùng một lúc.
:::

::: solution exr:fpax-atomic
Với các tập con của $I$, ta có: $i \in \bigvee S$ khi và chỉ khi $i$ thuộc một phần tử nào đó của $S$, và $i \in (v \Rightarrow w)$ khi và chỉ khi $i \in v$ kéo theo $i \in w$. Quy tắc tương ứng cũng đúng cho các cận dưới lớn nhất.

*Các công thức nguyên tử.* Theo quy nạp trên các tầng, $i \in \lVert \pi \in \tau \rVert$ khi và chỉ khi có $(\rho, B) \in \tau$ với $i \in B$ và $\pi_i = \rho_i$, tức là khi và chỉ khi $\pi_i \in \tau_i$. Tiếp theo, $i \in \lVert \sigma \subseteq \tau \rVert$ khi và chỉ khi với mỗi $(\pi, A) \in \sigma$ có $i \in A$, ta có $\pi_i \in \tau_i$, tức là khi và chỉ khi $\sigma_i \subseteq \tau_i$.

*Các công thức.* Với $\to$, dùng quy tắc ở trên. Với $\forall x\, \varphi(x)$, phần tử $i$ thuộc giá trị khi và chỉ khi $\varphi(\rho_i)$ đúng với mỗi tên $\rho$. Mỗi tập $x$ có dạng $\rho_i$, với $\rho = \check{x}$. Vậy điều này nói rằng $\varphi(x)$ đúng với mọi tập $x$. Đây là một sơ đồ, một định lý cho mỗi $\varphi$.

Vậy một câu không chứa tên có giá trị $I = 1$ nếu nó đúng trong $\mathbf{V}$, và có giá trị $\emptyset = 0$ nếu không. Nói riêng, điều này đúng cho CH. Một đại số như vậy cho $\lvert I \rvert$ bản sao của $\mathbf{V}$ đặt cạnh nhau, và không bản sao nào cho thêm một câu đúng mới.
:::

::: solution exr:fpax-foundation
Tiên đề nói rằng mỗi tập khác rỗng $x$ có một phần tử $y$ mà không phần tử nào của $y$ thuộc $x$. Cho $\sigma$ là một tên, và cho $c$ là giá trị của phát biểu “$\sigma$ có một phần tử, và với mỗi $y \in \sigma$ có một $z \in y$ với $z \in \sigma$”. Ta chỉ ra rằng $c = 0$.

Giả sử $c \ne 0$. Ta có $c \le \bigvee_\pi \lVert \pi \in \sigma \rVert$, nên có một tên $\pi$ với $c \wedge \lVert \pi \in \sigma \rVert \ne 0$. Lấy $\pi$ có tầng nhỏ nhất, và đặt $d = c \wedge \lVert \pi \in \sigma \rVert$. Theo phần thứ hai của phát biểu và theo @lem:fpax-bounded,
$$ d \le \lVert \exists z \in \pi\ z \in \sigma \rVert = \bigvee_{(\rho, b) \in \pi} b \wedge \lVert \rho \in \sigma \rVert . $$
Vậy có một $\rho \in \operatorname{dom}(\pi)$ với $d \wedge \lVert \rho \in \sigma \rVert \ne 0$. Khi đó $c \wedge \lVert \rho \in \sigma \rVert \ne 0$, và tầng của $\rho$ nhỏ hơn tầng của $\pi$. Đây là một mâu thuẫn. Chứng minh dùng tiên đề chính quy trong $\mathbf{V}$, ở dạng sau: mỗi lớp khác rỗng các số thứ tự có một phần tử nhỏ nhất, và mỗi tên có một tầng.
:::

::: solution exr:fpax-ultrafilter
Theo @prop:fpax-bvm-equality, $\sim$ là một quan hệ tương đương, và $E$ không thay đổi nếu ta thay các tên bằng các tên tương đương. Vậy $\sim$ có thể đóng vai trò của đẳng thức.

Ta chỉ ra cho mỗi công thức: $\varphi(\sigma)$ đúng trong cấu trúc khi và chỉ khi $\lVert \varphi(\sigma) \rVert \in U$. Với các công thức nguyên tử, đây là định nghĩa. Một siêu lọc chứa đúng một trong hai phần tử $v$ và $\neg v$, và nó chứa $v \wedge w$ khi và chỉ khi nó chứa cả hai phần tử $v$ và $w$. Từ đó ta có các bước cho $\neg$ và $\wedge$. Với $\exists x\, \varphi(x)$, giả sử giá trị $v$ của công thức này thuộc $U$. Theo nguyên lý cực đại, có một tên $\tau$ với $\lVert \varphi(\tau) \rVert = v \in U$, nên phát biểu đúng trong cấu trúc. Ở đây ta cần nguyên lý đó, vì khi $U$ chứa cận trên nhỏ nhất của một họ, $U$ không nhất thiết chứa một phần tử của họ. Ngược lại, giá trị $\lVert \varphi(\tau) \rVert \in U$ không vượt quá giá trị của $\exists x\, \varphi(x)$.

Vậy mọi tiên đề của ZFC đúng trong cấu trúc, và CH sai trong cấu trúc đối với đại số của Mục 12.6. Đây lại là một sơ đồ.

Quan hệ $E$ không nhất thiết bị chặn dưới tốt. Cho $(a_n)_{n \in \omega}$ là các phần tử khác $0$, đôi một rời nhau, với cận trên nhỏ nhất $1$, và cho $U$ không chứa $a_n$ nào. Có một $U$ như vậy, vì cận dưới lớn nhất của hữu hạn phần tử $\neg a_n$ khác $0$. Với $j \in \omega$, đặt $\nu_j = \{(\check{k}, \bigvee_{n > k + j} a_n) : k \in \omega\}$. Với $n \ge j$, ta có $a_n \le \lVert \nu_j = \check{m} \rVert$, trong đó $m = n - j$. Vậy với $n > j$, ta có $a_n \le \lVert \nu_{j+1} \in \nu_j \rVert$. Cận trên nhỏ nhất của các $a_n$ này là $\neg (a_0 \vee \cdots \vee a_j) \in U$. Do đó $\nu_{j+1} \mathrel{E} \nu_j$ với mọi $j$, và đây là một dãy giảm vô hạn.
:::

::: solution exr:fpax-replacement
1. Lấy cây $(F(x_i))_{i : \alpha}$. Cây này có kiểu chỉ số $\alpha$, nên nó là một cây trên $\mathcal{U}$. Cho $u$ là một phần tử của $x$. Khi đó $u$ là tập của một $x_i$ nào đó, và $f(u)$ là tập của $F(x_i)$. Nếu $u$ cũng là tập của một cây khác $t$, thì $t$ và $x_i$ bằng nhau như các tập hợp, và $F(t)$ và $F(x_i)$ cũng vậy. Vậy tập của cây mới có đúng các phần tử $f(u)$ với $u \in x$. Ta không phải chọn gì cả.
2. Với $i : \alpha$, cho $T_i$ là kiểu của mọi cây có tập là $f(u)$, trong đó $u$ là tập của $x_i$. Mỗi $T_i$ khác rỗng. Theo tiên đề chọn, có một hàm cho một cây $y_i$ trong $T_i$ với mỗi $i$. Cây $(y_i)_{i : \alpha}$ có tập là ảnh của $x$.
3. Ta vẫn biết rằng với mỗi $i$ có một cây trong $T_i$. Nhưng một cây với kiểu chỉ số $\alpha$ là một *hàm* trên $\alpha$. Trong Lean, phát biểu “với mỗi $i$ có một $y$” không chứa một hàm như vậy, vì mọi chứng minh của cùng một phát biểu được coi là bằng nhau. Trong lý thuyết kiểu ở công trình của Aczel [@aczel1978], một chứng minh của “với mỗi $i$ có một $y$” là một hàm có các $y$ đó làm giá trị. Ở đó, phép chọn cho các kiểu chỉ số là một định lý. Werner [@werner1997] thêm các tiên đề chọn vào lý thuyết kiểu của Coq cho mô hình của ông.
4. Một câu trả lời là tiên đề sau. Cho $\alpha$ là một kiểu trong $\mathcal{U}$, và cho các kiểu $T_i$ khác rỗng. Khi đó có một kiểu $\beta$ trong $\mathcal{U}$, một hàm $g$ từ $\beta$ lên $\alpha$, và một hàm cho một $y_j$ trong $T_{g(j)}$ với mỗi $j : \beta$. Khi đó cây $(y_j)_{j : \beta}$ có tập là ảnh của $x$, vì mỗi $i$ là một $g(j)$ nào đó. Tiên đề này có thể lấy nhiều hơn một phần tử từ cùng một $T_i$. Vậy tiên đề này không phải quyết định lấy phần tử nào, và nó chỉ đòi hỏi rằng họ các phần tử được lấy vẫn ở trong $\mathcal{U}$. Nó gần với tiên đề thu thập trong lý thuyết tập hợp.
:::

::: solution exr:fpax-table
Có $256^2 = 65536$ cặp. Các giá trị $0$, $a$, $b$ và $1$ xuất hiện lần lượt $24336$, $15600$, $15600$ và $10000$ lần. Các phép thử trong `examples/F9/boolean` tính bảng này. Có $16$ lớp.

*Vì sao.* Các tập của một tên trong hai thế giới $a$ và $b$ xác định tên đó, nếu ta không phân biệt hai tên khi đẳng thức của chúng có giá trị $1$. Trong mỗi thế giới, tập này là một trong bốn tập con của $\{\emptyset, 1\}$. Vậy có $4 \cdot 4 = 16$ lớp. Trong thế giới $a$, tên $\{(\emptyset, v)\}$ là $1$ với $v = a, 1$, và là $\emptyset$ với $v = 0, b$. Vậy trong thế giới này, một hàm $N_1 \to \mathbb{B}$ cho bốn tập con trong $1$, $3$, $3$ và $9$ trường hợp của $16$ trường hợp. Hai tên bằng nhau trong thế giới này với $1 + 9 + 9 + 81 = 100$ cặp trong $256$ cặp trường hợp. Hai thế giới độc lập với nhau. Vậy giá trị $1$ xuất hiện $100 \cdot 100$ lần, mỗi giá trị $a$ và $b$ xuất hiện $100 \cdot 156$ lần, và $0$ xuất hiện $156 \cdot 156$ lần.
:::

::: solution exr:fpax-delta-pairs
*Trường hợp 1.* Có một điểm $x$ thuộc không đếm được thành viên. Cho $D$ là họ các thành viên này. Nếu hai tập khác nhau đều có hai phần tử và đều chứa $x$, thì giao của chúng là $\{x\}$. Vậy $D$ là một hệ Δ với lõi $\{x\}$.

*Trường hợp 2.* Mỗi điểm chỉ thuộc đếm được thành viên. Theo bổ đề Zorn, lấy một họ tối đại $D$ gồm các thành viên đôi một rời nhau. Nếu $D$ đếm được, thì hợp của $D$ sẽ đếm được, và chỉ có đếm được thành viên có giao khác rỗng với hợp này. Vậy sẽ có một thành viên $A$ rời với mọi thành viên của $D$, và $D \cup \{A\}$ sẽ là một họ lớn hơn. Do đó $D$ không đếm được, và lõi của nó là $\emptyset$.

```lean
import Mathlib.Order.Zorn
import Mathlib.Data.Set.Countable
import Mathlib.Data.Set.Pairwise.Lattice

theorem delta_pairs {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable)
    (h2 : ∀ A ∈ F, A.card = 2) :
    ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R := by
  by_cases h : ∃ x, ¬ {A ∈ F | x ∈ A}.Countable
  · obtain ⟨x, hx⟩ := h
    refine ⟨{x}, {A ∈ F | x ∈ A}, fun A hA => hA.1, hx, fun A hA B hB hAB => ?_⟩
    have hsub : {x} ⊆ A ∩ B := by simp [hA.2, hB.2]
    refine (Finset.eq_of_subset_of_card_le hsub ?_).symm
    by_contra! hc
    have hA2 := h2 A hA.1
    have hB2 := h2 B hB.1
    have e₁ := Finset.eq_of_subset_of_card_le (Finset.inter_subset_left (s₁ := A) (s₂ := B))
      (by simp at hc; omega)
    have e₂ := Finset.eq_of_subset_of_card_le (Finset.inter_subset_right (s₁ := A) (s₂ := B))
      (by simp at hc; omega)
    exact hAB (e₁.symm.trans e₂)
  · have h : ∀ x, {A ∈ F | x ∈ A}.Countable := fun x => not_not.1 fun hx => h ⟨x, hx⟩
    obtain ⟨D, hD⟩ := zorn_subset {D | D ⊆ F ∧ D.PairwiseDisjoint id} fun c hc hch =>
      ⟨⋃₀ c, ⟨Set.sUnion_subset fun s hs => (hc hs).1,
        (Set.pairwiseDisjoint_sUnion hch.directedOn).2 fun s hs => (hc hs).2⟩,
        fun s => Set.subset_sUnion_of_mem⟩
    refine ⟨∅, D, hD.prop.1, fun hDc => ?_, fun A hA B hB hAB =>
      Finset.disjoint_iff_inter_eq_empty.1 (hD.prop.2 hA hB hAB)⟩
    have hU : (⋃ A ∈ D, ⋃ x ∈ A, {B ∈ F | x ∈ B}).Countable :=
      hDc.biUnion fun A _ => A.countable_toSet.biUnion fun x _ => h x
    obtain ⟨A, hA, hAU⟩ := Set.not_subset.1 fun hs => hF (hU.mono hs)
    have disj : ∀ B ∈ D, ∀ x ∈ B, x ∉ A := fun B hB x hxB hxA =>
      hAU (Set.mem_biUnion hB (Set.mem_biUnion hxB ⟨hA, hxA⟩))
    have hAD : A ∈ D := hD.le_of_ge ⟨Set.insert_subset hA hD.prop.1,
      hD.prop.2.insert fun B hB _ => Finset.disjoint_right.2 (disj B hB)⟩
      (Set.subset_insert A D) (Set.mem_insert A D)
    obtain ⟨x, hx⟩ := Finset.card_pos.1 (by rw [h2 A hA]; exact Nat.two_pos)
    exact disj A hAD x hx hx
```
:::
