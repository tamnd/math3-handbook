---
title: "Viết bằng Lean"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/01-hlea-opening.md
source_hash: "0d46b20a"
translator: agent
reviewed_by: ""
---

Đường tròn của Chương 6 là một kiểu có một điểm và một vòng. Lean không thể thêm một đường làm hàm tạo, nhưng nó có thể nói về mọi kiểu có một điểm và một vòng. Ta đặt ba dữ liệu này vào một cấu trúc.

```lean
structure Space where
  C : Type
  base : C
  loop : base = base
```

Trong lý thuyết kiểu của cuốn sách này, đường tròn cho một phần tử $(S^1, \mathrm{base}, \mathrm{loop})$ của kiểu Σ tương ứng, và vòng của nó không phải là $\mathrm{refl}$ (@prop:hits-loop-nontrivial). Vậy ta hãy yêu cầu Lean cho một `Space` có vòng không phải là `rfl`. Ta thử, ta thất bại, rồi ta thử chứng minh điều ngược lại. Việc này thành công ngay.

```lean
theorem loop_is_rfl (S : Space) : S.loop = rfl := rfl
```

Hãy đọc kỹ phát biểu này. Nó nói về mọi kiểu của `Type` có một điểm và một vòng, chứ không nói về một kiểu mà ta đã dựng sai. Không có cách chọn `C`, `base` và `loop` nào cho một vòng khác `rfl`. Chứng minh là `rfl`, nên nhân kiểm tra của Lean không thấy gì cần chứng minh.

Bước khác biệt nằm ở đâu? Nó không phải là quy nạp đường. Lean có quy nạp đường dưới tên `Eq.rec`, dạng có gốc của @thm:mltt-based-induction. Quy nạp đường cũng không chứng minh được phát biểu này. Để dùng nó cho một vòng $p : a = a$, ta cần một họ trên mọi đường $q : a = z$ với một đầu tự do $z$, và $q = \mathrm{refl}_a$ không có nghĩa với một $q$ như vậy. Đây là vật cản của F7 đứng sau @thm:idty-k-uip, và bộ kiểm tra của @sec:hlea-checker báo vật cản này cho đúng họ này. Chứng minh trong Lean không hề dùng `Eq.rec`. Vậy một quy tắc khác phải đang hoạt động, và mục sau nêu tên nó.

::: check chk:hlea-opening

1. `loop_is_rfl` nói gì về một kiểu chỉ có một vòng tại `base`?
2. Phần tử nào của kiểu Σ $\sum_{C : \mathcal{U}_0} \sum_{b : C} (b = b)$ cho thấy cùng phát biểu đó sai trong lý thuyết kiểu của cuốn sách này?
3. Vì sao họ $q \mapsto (q = \mathrm{refl}_a)$ không phải là một động cơ cho quy nạp đường trên $p : a = a$?
:::
