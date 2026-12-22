---
title: Một dự án nhỏ
source: content/F6-category-theory/13-mathlib/07-ctml-project.md
source_hash: "ae730505"
translator: agent
reviewed_by: ""
---

Mục này dựng một phần nhỏ của lý thuyết phạm trù trong Lean từ đầu. Nó lấy hai tập sắp thứ tự bộ phận hữu hạn, biến một ánh xạ đơn điệu thành một hàm tử, biến một liên thông Galois thành một phép liên hợp, và kiểm tra các đẳng thức tam giác.

## Hai tập sắp thứ tự bộ phận hữu hạn

Kiểu `Fin n` có các phần tử là các số $0, 1, \dots, n - 1$, sắp theo độ lớn. Theo @prop:ctml-preorder-thin, `Fin 4` và `Fin 8` là các phạm trù có một cấu xạ `i ⟶ j` cho mỗi cặp $i \le j$, nên chúng có $10$ và $36$ cấu xạ. Dự án dùng ánh xạ nhân đôi và ánh xạ chia đôi:
```lean
def dbl (i : Fin 4) : Fin 8 := ⟨2 * i.val, by omega⟩
def half (j : Fin 8) : Fin 4 := ⟨j.val / 2, by omega⟩
```
Một phần tử của `Fin n` là một số cùng với một chứng minh rằng nó nhỏ hơn $n$, và tactic `omega` chứng minh các cận $2i < 8$ và $\lfloor j/2 \rfloor < 4$. Phép chia `j.val / 2` của các số tự nhiên làm tròn xuống.

## Ánh xạ đơn điệu là hàm tử

Một hàm tử giữa các tiền thứ tự gửi mỗi cấu xạ `i ⟶ j` tới một cấu xạ `f i ⟶ f j`, nên nó cần `f i ≤ f j` mỗi khi `i ≤ j`. Hai tiên đề của một hàm tử là các đẳng thức giữa các cấu xạ của một tiền thứ tự, và chúng đúng theo @prop:ctml-preorder-thin.

::: proposition prop:ctml-functor-monotone (Ánh xạ đơn điệu là hàm tử)
Cho `α` và `β` là các tiền thứ tự, và cho `f : α → β` đơn điệu. Gọi `h` là một chứng minh rằng `f` đơn điệu. Khi đó `Monotone.functor h : α ⥤ β` là một hàm tử với `obj = f`, gửi cấu xạ `i ⟶ j` tới cấu xạ `f i ⟶ f j`.
:::

::: proof
Cấu xạ `i ⟶ j` cho `i ≤ j` qua `leOfHom`, nên `h` cho `f i ≤ f j`, và `homOfLE` cho cấu xạ `f i ⟶ f j`. Các tiên đề `map_id` và `map_comp` so sánh hai cấu xạ `f i ⟶ f k`, và hai cấu xạ bất kỳ như vậy đều bằng nhau.
:::

::: lean prop:ctml-functor-monotone
:::

Hàm số liền sau trên $\mathbb{N}$ là một ví dụ. Bổ đề `Nat.succ_le_succ` chuyển $m \le n$ thành $m + 1 \le n + 1$, nên nó chứng minh tính đơn điệu.
```lean
def succF : ℕ ⥤ ℕ := Monotone.functor (f := Nat.succ) (fun _ _ h => Nat.succ_le_succ h)
example : succF.obj 3 = 4 := rfl
```
Các ánh xạ `dbl` và `half` cũng đơn điệu, nên chúng cho các hàm tử `Fin 4 ⥤ Fin 8` và `Fin 8 ⥤ Fin 4`. Một ví dụ thứ ba là hàm phần nguyên $\mathbb{Q} \to \mathbb{Z}$, vốn đơn điệu.

## Liên thông Galois là phép liên hợp

Trong Mathlib, `GaloisConnection l u` nói rằng `l a ≤ b ↔ a ≤ u b` với mọi `a` và `b`, tức điều kiện @eq:adj-galois cho liên hợp dưới `l` và liên hợp trên `u`. Các chứng minh `gc.monotone_l` và `gc.monotone_u` cho thấy `l` và `u` đơn điệu, nên chúng là các hàm tử theo @prop:ctml-functor-monotone.

::: theorem thm:ctml-galois-adjunction (Liên thông Galois là phép liên hợp)
Cho `α` và `β` là các tiền thứ tự, và cho `gc : GaloisConnection l u`. Khi đó `gc.adjunction : gc.monotone_l.functor ⊣ gc.monotone_u.functor` là một phép liên hợp.
:::

::: proof
Theo @prop:ctml-preorder-thin, kiểu `l a ⟶ b` có một phần tử khi `l a ≤ b` và không có phần tử nào trong trường hợp ngược lại. Kiểu `a ⟶ u b` có một phần tử khi `a ≤ u b` và không có phần tử nào trong trường hợp ngược lại. Theo liên thông Galois, hai điều kiện này tương đương, nên có một song ánh giữa hai kiểu. Các phương trình về tính tự nhiên của `Adjunction.mkOfHomEquiv` so sánh hai cấu xạ của một tiền thứ tự có cùng nguồn và đích, nên chúng đúng. Mathlib dựng `gc.adjunction` theo cách này.
:::

::: lean thm:ctml-galois-adjunction
:::

Với `dbl` và `half`, liên thông Galois nói rằng $2i \le j$ khi và chỉ khi $i \le \lfloor j/2 \rfloor$. Tactic `omega` chứng minh điều này sau khi các định nghĩa được mở ra.
```lean
theorem gc : GaloisConnection dbl half := by
  intro i j
  simp only [dbl, half, Fin.le_iff_val_le_val]
  omega

def adjDH : gc.monotone_l.functor ⊣ gc.monotone_u.functor := gc.adjunction
```
Bổ đề `Fin.le_iff_val_le_val` biến `i ≤ j` trong `Fin n` thành cùng bất đẳng thức đó giữa các số tự nhiên. Hai liên thông Galois khác của Mathlib cho các phép liên hợp theo cùng cách. Liên thông thứ nhất là `Int.gc_coe_floor`: với một số hữu tỉ $x$ và một số nguyên $n$, $n \le x$ khi và chỉ khi $n \le \lfloor x \rfloor$. Liên thông thứ hai là `Set.image_preimage`: với một ánh xạ $f$, ảnh $f(A)$ nằm trong $B$ khi và chỉ khi $A$ nằm trong $f^{-1}(B)$.

## Các đẳng thức tam giác

Đơn vị của `adjDH` tại $i$ là cấu xạ $i \to \lfloor 2i/2 \rfloor = i$, và đối đơn vị tại $j$ là cấu xạ $2 \lfloor j/2 \rfloor \to j$. Đơn vị là một cấu xạ đồng nhất, và đối đơn vị là cấu xạ đồng nhất khi và chỉ khi $j$ chẵn. @fig:ctml-project vẽ hai hàm tử.

::: figure fig:ctml-project {fig=f6-ctml-project width=0.95}
Dự án của mục này. Trái: các tập sắp thứ tự bộ phận `Fin 4` và `Fin 8` như hai xích, với `dbl` gửi $i$ tới $2i$ và `half` gửi $j$ tới $\lfloor j/2 \rfloor$. Phải: đối đơn vị $2 \lfloor j/2 \rfloor \le j$, là cấu xạ đồng nhất với $4$ giá trị chẵn của $j$ và là một bất đẳng thức ngặt với $4$ giá trị lẻ của $j$. Chương trình kiểm tra rằng $2i \le j$ khi và chỉ khi $i \le \lfloor j/2 \rfloor$, với cả $32$ cặp.
:::

Một đẳng thức tam giác là một đẳng thức giữa hai cấu xạ của một tiền thứ tự có cùng nguồn và đích, nên nó đúng theo @prop:ctml-preorder-thin. Trong Lean, `Subsingleton.elim` chứng minh nó.
```lean
example (j : Fin 8) : adjDH.unit.app (half j) ≫ (gc.monotone_u.functor).map (adjDH.counit.app j)
    = 𝟙 (half j) := Subsingleton.elim _ _

example (i : Fin 4) : half (dbl i) = i := by
  ext
  simp only [dbl, half]
  omega
```
Ví dụ thứ hai là sự kiện đứng sau đơn vị: chia đôi sau khi nhân đôi cho lại $i$. Vậy đơn vị là một đẳng cấu, và `dbl` nhúng `Fin 4` vào `Fin 8` thành các số chẵn. Đối đơn vị tại $j$ chọn số chẵn lớn nhất không vượt quá $j$.

## Cấu trúc và lớp {#sec:ctml-link-f4 link=F4}

Mục này liên kết chương với F4, và phần còn lại của cuốn sách không phụ thuộc vào nó. F4 dạy về cấu trúc, lớp và thể hiện trong Lean, và gọi một khái niệm là [[bundled-structure|đóng gói]] khi một cấu trúc chứa cả dữ liệu lẫn các chứng minh (@def:cls-bundled). Các phạm trù của @sec:ctml-bundled áp dụng ý tưởng này hai lần. Một cấu xạ của `GrpCat` chứa một đồng cấu `A →* B`, mà F4 gọi là đóng gói, và một vật của `GrpCat` chứa một kiểu cùng với thể hiện của lớp `Group` trên kiểu đó. Các phép ép kiểu của F4 là các phép chuyển đổi của @sec:ctml-bundled, từ một vật tới kiểu nền của nó và từ một cấu xạ tới hàm của nó. Lớp `Category` là một lớp theo nghĩa của F4, và Lean tìm các thể hiện của nó bằng phép tìm kiếm của F4.

::: check chk:ctml-project
1. Các cấu xạ đối đơn vị của `adjDH` tại $j = 5$ và tại $j = 6$ là gì?
2. `half` có phải cũng là liên hợp dưới của một ánh xạ `Fin 4 → Fin 8` nào đó không?
3. Tại sao `Subsingleton.elim` chứng minh được mọi đẳng thức tam giác của `adjDH`?
:::
