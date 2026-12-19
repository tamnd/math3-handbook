---
title: Cột mốc trong Lean
source: content/F3-set-theory/11-sets-in-lean/06-stl-milestone.md
source_hash: "232cb559"
translator: agent
reviewed_by: ""
---

Cột mốc của tập sách này là định lý $2^{\aleph_0} \ne \aleph_\omega$ (@cor:cof-continuum-not-aleph-omega). Nó dựa trên hai kết quả của các chương trước: $\kappa \cdot \kappa = \kappa$ với $\kappa$ vô hạn (@thm:crd-hessenberg), và định lý König (@thm:cof-konig). Mathlib chứng minh cả ba.

::: theorem thm:stl-milestone (Cột mốc trong Mathlib)
Mathlib chứng minh ba định lý sau.

1. Với mỗi bản số vô hạn $\kappa$, $\kappa \cdot \kappa = \kappa$.
2. Nếu $\kappa_i < \mu_i$ với mỗi $i \in I$, thì $\sum_{i \in I} \kappa_i < \prod_{i \in I} \mu_i$.
3. $2^{\aleph_0} \ne \aleph_\omega$.
:::

::: proof
Các đoạn mã của mục này cho các chứng minh: hai định lý đầu là các định lý Mathlib `Cardinal.mul_eq_self` và `Cardinal.sum_lt_prod`, và định lý thứ ba là định lý `continuum_ne_aleph_omega` ở bên dưới.
:::

::: lean thm:stl-milestone
:::

## Tích của một bản số với chính nó

```lean
open Cardinal Ordinal

example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ * κ = κ := mul_eq_self h
example (a b : Cardinal) (ha : ℵ₀ ≤ a) (hb : ℵ₀ ≤ b) : a * b = max a b := mul_eq_max ha hb
example (a b : Cardinal) (ha : ℵ₀ ≤ a) : a + b = max a b := add_eq_max ha
```

Ví dụ đầu là phần 1 của @thm:stl-milestone. Mathlib chứng minh nó như Chương 6 đã làm, với một thứ tự tốt trên các cặp, và hai ví dụ còn lại là hệ quả của chương đó (@prop:crd-max).

## Định lý König

```lean
example {ι : Type} (κ μ : ι → Cardinal) (h : ∀ i, κ i < μ i) :
    Cardinal.sum κ < Cardinal.prod μ := sum_lt_prod κ μ h
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ < ((2 : Cardinal) ^ κ).ord.cof :=
  lt_cof_ord_power h one_lt_two
```

Ví dụ đầu là phần 2 của @thm:stl-milestone. Ví dụ thứ hai là hệ quả của nó cho các lũy thừa của hai (@cor:cof-cof-power): độ đồng cuối của $2^\kappa$ lớn hơn $\kappa$. Mathlib lấy độ đồng cuối của số thứ tự đầu `(2 ^ κ).ord`, vì `cof` được định nghĩa trên các số thứ tự.

## Độ đồng cuối của aleph omega

```lean
theorem cof_aleph_omega : (ℵ_ ω).ord.cof = ℵ₀ := by
  rw [ord_aleph, cof_omega isSuccLimit_omega0, cof_omega0]
```

Đây là @prop:cof-aleph-omega. Chứng minh viết lại ba lần. Trước hết, `ord_aleph` biến số thứ tự đầu của $\aleph_\omega$ thành $\omega_\omega$. Tiếp theo, `cof_omega` nói rằng $\operatorname{cf} \omega_\alpha = \operatorname{cf} \alpha$ với $\alpha$ là số thứ tự giới hạn, và `isSuccLimit_omega0` nói rằng $\omega$ là một số thứ tự giới hạn. Cuối cùng, `cof_omega0` nói rằng $\operatorname{cf} \omega = \aleph_0$.

## Continuum không phải là aleph omega

```lean
theorem continuum_ne_aleph_omega : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ ω := by
  intro h
  have key := lt_cof_ord_power (a := ℵ₀) (b := 2) le_rfl one_lt_two
  rw [h, cof_aleph_omega] at key
  exact lt_irrefl _ key

#print axioms continuum_ne_aleph_omega
```

Đây là phần 3 của @thm:stl-milestone, và @fig:stl-milestone-proof cho thấy các bước của nó. Chứng minh này chính là chứng minh của Chương 8, từng dòng một.

::: figure fig:stl-milestone-proof {fig=f3-stl-milestone-proof width=0.75}
Chuỗi các bổ đề Mathlib chứng minh $2^{\aleph_0} \ne \aleph_\omega$. Mỗi mũi tên là một bước của chứng minh, được ghi nhãn bằng bổ đề hoặc giả thiết cho bước đó. Bước cuối đi tới một mâu thuẫn.
:::

1. `intro h` giả thiết $2^{\aleph_0} = \aleph_\omega$, với tên `h`, và để lại mục tiêu `False`.
2. Dòng `have key` áp dụng hệ quả của định lý König với $\kappa = \aleph_0$. Nó cho $\aleph_0 < \operatorname{cf}(2^{\aleph_0})$. Đối số `le_rfl` chứng minh $\aleph_0 \le \aleph_0$, và `one_lt_two` chứng minh $1 < 2$.
3. Phép viết lại với `h` biến $2^{\aleph_0}$ thành $\aleph_\omega$, và phép viết lại với `cof_aleph_omega` biến $\operatorname{cf}(\aleph_\omega)$ thành $\aleph_0$. Bây giờ `key` nói rằng $\aleph_0 < \aleph_0$.
4. `lt_irrefl` nói rằng không bản số nào nhỏ hơn chính nó, điều này đóng mục tiêu.

Dòng cuối hỏi chứng minh dùng những tiên đề nào. Lean liệt kê `propext`, `Classical.choice` và `Quot.sound`. Chứng minh dùng tiên đề chọn, như chứng minh của Chương 8 đã dùng thông qua định lý König.

::: check chk:stl-milestone
1. Mục tiêu sau `intro h` trong `continuum_ne_aleph_omega` là gì?
2. Bổ đề nào của chứng minh sẽ thay đổi nếu bạn thay $\aleph_\omega$ bằng $\aleph_{\omega_1}$, và khi đó chứng minh cần gì thay vào?
3. Vì sao chứng minh của `cof_aleph_omega` cần sự kiện rằng $\omega$ là một số thứ tự giới hạn?
:::
