---
title: Độ đồng cuối trong Lean
source: content/F3-set-theory/08-cofinality-konig/07-cof-lean.md
source_hash: "5968a6d5"
translator: agent
reviewed_by: ""
---

Mathlib định nghĩa độ đồng cuối của một số thứ tự, các bản số chính quy và các bản số giới hạn mạnh, và chứng minh định lý König cùng các hệ quả của nó. Mục này phát biểu các kết quả của chương trong Mathlib, và kết thúc bằng một chứng minh của @cor:cof-continuum-not-aleph-omega trong năm dòng. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

## Độ đồng cuối của một số thứ tự

```lean
open Cardinal Ordinal

example : Ordinal.cof 0 = 0 := cof_zero
example (α : Ordinal) : (α + 1).cof = 1 := cof_add_one α
example : Ordinal.cof ω = ℵ₀ := cof_omega0
example (α : Ordinal) : α.cof ≤ α.card := cof_le_card α

theorem cof_aleph_omega : (ℵ_ ω).ord.cof = ℵ₀ := by
  rw [ord_aleph, cof_omega isSuccLimit_omega0, cof_omega0]
```

Trong Mathlib, `Ordinal.cof α` là một bản số, không phải một số thứ tự: nó là lực lượng nhỏ nhất của một tập con đồng cuối của `α`. Điều đó giống với @def:cof-cofinality, theo @prop:cof-cof-cof. Bốn ví dụ cho độ đồng cuối của $0$, của một số thứ tự kế tiếp và của $\omega$, và chặn $\operatorname{cf} \alpha \le |\alpha|$. Trong định lý, `ord_aleph` biến `(ℵ_ ω).ord` thành số thứ tự đầu $\omega_\omega$, và `cof_omega` nói rằng $\operatorname{cf} \omega_\alpha = \operatorname{cf} \alpha$ với $\alpha$ giới hạn. Đây là @prop:cof-aleph-omega.

## Bản số chính quy

```lean
open Cardinal

example : Cardinal.IsRegular ℵ₀ := isRegular_aleph0
example : (ℵ_ 1).IsRegular := isRegular_aleph_one
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : (Order.succ κ).IsRegular :=
  isRegular_succ h
```

`Cardinal.IsRegular κ` nói rằng $\kappa$ vô hạn và $\kappa \le \operatorname{cf} \kappa$, như trong @def:cof-regular. Ví dụ thứ ba là @thm:cof-successor-regular: `Order.succ κ` là bản số nhỏ nhất lớn hơn $\kappa$, tức bản số kế tiếp $\kappa^+$.

## Định lý König

```lean
open Cardinal

example {ι : Type} (κ μ : ι → Cardinal) (h : ∀ i, κ i < μ i) :
    Cardinal.sum κ < Cardinal.prod μ :=
  sum_lt_prod κ μ h

example (κ : Cardinal) : κ < 2 ^ κ := cantor κ
```

Ví dụ thứ nhất là @thm:cof-konig, với `Cardinal.sum` và `Cardinal.prod` là tổng và tích của một họ bản số (@def:crd-family-sum). Ví dụ thứ hai là định lý Cantor, mà @prop:cof-cantor-special suy ra từ định lý König.

## Các hệ quả

```lean
open Cardinal

example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ < κ ^ κ.ord.cof :=
  lt_power_cof_ord h

example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ < ((2 : Cardinal) ^ κ).ord.cof :=
  lt_cof_ord_power h one_lt_two
```

Ví dụ thứ nhất là @thm:cof-power-cof. Mathlib lấy độ đồng cuối của số thứ tự đầu `κ.ord`, vì `cof` được định nghĩa trên các số thứ tự. Ví dụ thứ hai là @cor:cof-cof-power cho $2^\kappa$: độ đồng cuối của $2^\kappa$ lớn hơn $\kappa$.

## Continuum không phải là aleph omega

```lean
open Cardinal

theorem continuum_ne_aleph_omega : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ ω := by
  intro h
  have key := lt_cof_ord_power (a := ℵ₀) (b := 2) le_rfl one_lt_two
  rw [h, cof_aleph_omega] at key
  exact lt_irrefl _ key
```

Đây là @cor:cof-continuum-not-aleph-omega, và chứng minh là chứng minh của Mục 8.4. Giả sử $2^{\aleph_0} = \aleph_\omega$. Hệ quả của định lý König cho $\aleph_0 < \operatorname{cf} 2^{\aleph_0}$. Phép viết lại biến vế phải thành $\operatorname{cf} \aleph_\omega$ rồi thành $\aleph_0$, nhờ định lý `cof_aleph_omega` của đoạn mã đầu tiên. Vậy $\aleph_0 < \aleph_0$, điều này sai.
