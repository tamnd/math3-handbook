---
title: Bài tập
source: content/F7-type-theory/10-universes/exercises.md
source_hash: "b0eb4fcc"
translator: agent
reviewed_by: ""
---

::: exercise exr:univ-nat-prop {level=1}
Hãy tìm các vũ trụ của `ℕ → Prop` và của `ℕ → ℕ → Prop` bằng quy tắc của @def:univ-imax. Lean in ra vũ trụ nào cho `#check ℕ → Prop`?
:::

::: exercise exr:univ-poly-id {level=1}
Hãy tìm vũ trụ của `∀ α : Type, α → α`. Sau đó tìm vũ trụ của `∀ α : Sort u, α → α` dưới dạng một biểu thức cấp, và rút gọn nó bằng @prop:univ-imax-prop.
:::

::: exercise exr:univ-imax-1-0 {level=1}
Hãy tính $\mathrm{imax}\,1\,0$ và $\mathrm{imax}\,0\,1$. Với mỗi giá trị, hãy cho một kiểu Π của Lean mà vũ trụ của nó là `Sort` của cấp đó.
:::

::: exercise exr:univ-constraint-fails {level=2}
Hãy quyết định mỗi ràng buộc bằng @alg:univ-levels. Với mỗi ràng buộc không thỏa, hãy cho một phép gán tại đó nó không thỏa.

1. $2 \le \max\,1\,(u + 1)$.
2. $\max\,u\,(v + 1) \le \mathrm{imax}\,u\,(v + 1)$.
3. $\mathrm{imax}\,u\,(\mathrm{imax}\,v\,w) \le \mathrm{imax}\,(\mathrm{imax}\,u\,v)\,w$.
:::

::: exercise exr:univ-ulift {level=2}
Hãy cho các vũ trụ của `ULift.{2} Bool`, `ULift.{0} (Type 1)` và `PLift (2 + 2 = 4)`. Hãy viết các ánh xạ giữa `Bool` và `ULift.{2} Bool` theo cả hai chiều, và nói quy tắc nào làm cho mỗi vòng đi về đúng nhờ `rfl`.
:::

::: exercise exr:univ-or-large {level=2}
Cho `Ev : ℕ → Prop` có các hàm tạo `zero : Ev 0` và `add_two : (n : ℕ) → Ev n → Ev (n + 2)`, như trong Chương 8. Hãy giải thích vì sao chứng minh của @thm:univ-no-large-or không áp dụng được cho `Ev 4`. Lean có cho `Ev.rec` một động cơ vào `Sort u` không?
:::

::: exercise exr:univ-subsingleton-test {level=2}
Hãy áp dụng @def:univ-subsingleton-elim cho mỗi khai báo, và nêu lý do.

1. `inductive Box : Prop | mk : (p : Prop) → Box`
2. `inductive Wrap (a : Prop) : Prop | mk : (h : a) → Wrap a`
3. `inductive Pt (α : Type) : α → Prop | mk : (x : α) → Pt α x`
4. `inductive Sq (α : Type) : α → Prop | mk : (x : α) → (y : α) → Sq α x`
:::

::: exercise exr:univ-pand {level=2}
Hãy định nghĩa `POr (a b : Prop) : Prop` theo kiểu của `PAnd` trong @prop:univ-prop-impredicative, và chứng minh `POr a b ↔ a ∨ b`. Có thể dùng một chứng minh của `POr a b` để tính một `Bool` cho biết vế nào đúng không?
:::

::: exercise exr:univ-compute-levels {level=2 compute=true}
Các khai báo `def Arr.{w, z} (α : Type w) (β : Type z) : Type (max w z) := α → β`, `def Fam.{w} : Type (w + 1) := Type w → Type w` và `def Pred.{w} (α : Sort w) : Type := α → Prop` đều đòi hỏi vũ trụ của thân bằng vũ trụ đã khai báo. Hãy viết mỗi đòi hỏi thành một phương trình giữa các cấp, và chạy `univ -leq l -than m` theo cả hai chiều trên phương trình đó. Lean bác bỏ khai báo nào, và với cấp nào?
:::

::: exercise exr:univ-compute-hurkens {level=2 compute=true}
Hãy chạy `univ -hurkens 20000 -every 1000`. Hãy báo cáo kích thước của hạng thức lúc bắt đầu và tại mỗi bước thứ một nghìn. Kích thước có tăng tại mỗi lần báo cáo không? Kết quả in ra nói gì về hạng thức trong λC, và vì sao?
:::

::: exercise exr:univ-lean-prop {level=2 lean=true}
Hãy kiểm tra `example : (∀ p : Prop, p → p) = (∀ p : Prop, p → p) := rfl` và `#check (∀ α : Type, α → α)` trong Lean. Hãy giải thích vì sao phát biểu thứ nhất là một phương trình giữa các hạng thức của `Prop`, và vì sao kiểu trong phát biểu thứ hai không nằm trong `Type`.
:::

::: lean exr:univ-lean-prop
:::

::: exercise exr:univ-lean-lift {level=2 lean=true}
Trong Lean, `example (α : Type) : Type 1 := α` thất bại. Hãy sửa nó bằng `ULift`, và chứng minh `∀ (p : Prop) (h₁ h₂ : p), h₁ = h₂` một lần bằng `proof_irrel` và một lần bằng `rfl`.
:::

::: lean exr:univ-lean-lift
:::

::: exercise exr:univ-imax-prop-proof {level=3}
Hãy chứng minh @prop:univ-imax-prop. Sau đó chứng tỏ rằng $\mathrm{imax}$ không có tính kết hợp: hãy tìm các số tự nhiên $a$, $b$ và $c$ với $\mathrm{imax}\,a\,(\mathrm{imax}\,b\,c) \ne \mathrm{imax}\,(\mathrm{imax}\,a\,b)\,c$. Hãy chứng tỏ thêm rằng $\mathrm{imax}\,a\,(\max\,b\,c) = \max\,(\mathrm{imax}\,a\,b)\,(\mathrm{imax}\,a\,c)$ với mọi $a$, $b$ và $c$.
:::

::: exercise exr:univ-level-decidable-proof {level=3}
Hãy chứng minh @thm:univ-level-decidable một cách đầy đủ. Hãy chứng tỏ bằng quy nạp theo $l$ rằng trong một trường hợp $Z$, dạng ở bước 2 của @alg:univ-levels có giá trị của $l$ tại mỗi phép gán của trường hợp đó. Sau đó hãy cho phép gán bác bỏ $l \le m$ khi bước 3 thất bại.
:::

::: exercise exr:univ-subsingleton-proof {level=3}
Hãy chứng minh @thm:univ-subsingleton. Sau đó chứng tỏ rằng với `h : a = a` và `x : C a`, phép vận chuyển `h ▸ x` bằng `x` theo định nghĩa, và nêu tên hai quy tắc mà chứng minh dùng đến.
:::

::: exercise exr:univ-hurkens-steps {level=3}
Hãy theo dõi @thm:univ-hurkens từng bước một. Hãy kiểm tra bốn bước β đứng sau @eq:univ-sigma-tau, và cho kiểu của mỗi hạng thức con của $\ell_1$. Quy tắc nào của λU⁻ định kiểu cho $U$, và quy tắc nào định kiểu cho $\mathcal{P}\mathcal{P}U \to U$?
:::

::: exercise exr:univ-girard1972 {level=4 source=girard1972}
Luận án năm 1972 của Girard hình thức hóa nghịch lý Burali-Forti trong hệ U của ông, hệ có các loại, các tiên đề và các quy tắc của λU⁻ cùng một quy tắc nữa, $(\triangle, *)$. Hãy đọc phần của luận án nói về nghịch lý, và cho biết nó chỉ ra thứ tự nào nhỏ hơn chính nó. Vì sao hạng thức của Hurkens không cần quy tắc $(\triangle, *)$?
:::

::: exercise exr:univ-hurkens1995 {level=4 source=hurkens1995}
Bài báo năm 1995 của Hurkens dựng một vũ trụ $U$ với các ánh xạ $\sigma$ và $\tau$ thỏa một phương trình, rồi chứng minh và bác bỏ việc một điểm của $U$ bị chặn dưới tốt. Hãy phát biểu phương trình đó bằng ký hiệu của tập hợp, và chứng tỏ rằng các hạng thức của @eq:univ-hurkens-defs thỏa nó theo nghĩa β-bằng nhau.
:::
