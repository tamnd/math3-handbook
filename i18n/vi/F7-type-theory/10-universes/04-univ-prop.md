---
title: "Prop phi vị từ"
source: content/F7-type-theory/10-universes/04-univ-prop.md
source_hash: "8146e3e8"
translator: agent
reviewed_by: ""
---

Theo @prop:univ-imax-prop, một kiểu Π vào `Prop` là một mệnh đề, bất kể miền của nó là gì. Như vậy `Prop` phá vỡ quy tắc của tháp rằng một lượng từ trên một vũ trụ đi lên một cấp. Mục này phát biểu quy tắc đó, cho thấy nó mang lại gì, và cho thấy cái giá: phần lớn các mệnh đề không được phân tích để cho ra dữ liệu.

## Một vũ trụ chứa các lượng từ của chính nó

Một vũ trụ $U$ là một **vũ trụ phi vị từ** nếu $\Pi x{:}A.\,B : U$ mỗi khi $B : U$ dưới $x : A$, với mọi kiểu $A$ của mọi vũ trụ. Loại $*$ của phép tính các cấu trúc là phi vị từ nhờ quy tắc $(\square, *)$ (@def:dept-coc), và `Prop` đảm nhận vị trí của nó trong Lean.

::: proposition prop:univ-prop-impredicative (Prop là phi vị từ)
Nếu $\Gamma \vdash A : \mathrm{Sort}\,u$ và $\Gamma, x : A \vdash B : \mathrm{Prop}$ thì $\Gamma \vdash \Pi x{:}A.\,B : \mathrm{Prop}$, với mọi cấp $u$. Đặc biệt, `∀ p : Prop, p → p` là một mệnh đề, và
```lean
def PAnd (a b : Prop) : Prop := ∀ c : Prop, (a → b → c) → c
```
cũng vậy, với `PAnd a b ↔ a ∧ b` cho mọi mệnh đề `a` và `b`.
:::

::: proof
Theo @def:univ-imax, kiểu Π nằm trong `Sort (imax u 0)`, và $\mathrm{imax}\,u\,0 = 0$, nên nó nằm trong `Prop`. Thân của `PAnd` là một kiểu Π trên `c : Prop` vào một mệnh đề, nên nó là một mệnh đề, dù `Prop : Type`. Về sự tương đương, một chứng minh `h` của `PAnd a b` cho `h (a ∧ b) And.intro : a ∧ b`. Ngược lại, từ `x : a` và `y : b`, hạng thức `fun c k => k x y` chứng minh `PAnd a b`.
:::

::: lean prop:univ-prop-impredicative
:::

@fig:univ-prop đặt hai kiểu lượng từ cạnh nhau.

::: figure fig:univ-prop {fig=f7-univ-prop width=1.0}
Nơi một kiểu Π rơi vào. Bên trái, `∀ α : Type, α → α` lượng hóa trên `Type` và rơi vào `Type 1`, cao hơn một cấp, được vẽ bằng một mũi tên đi lên tháp. Bên phải, `∀ α : Type, Nonempty α → Nonempty α` lấy biến của nó từ `Type` và rơi vào `Prop`, một mũi tên đi xuống, còn `∀ p : Prop, p → p` lấy biến của nó từ `Prop` và ở lại đó, một vòng lặp.
:::

## Cái được

Các phép mã hóa của Chương 5 hoạt động bên trong `Prop`. Các phép nối của @prop:sysf-connectives, với $A \wedge B = \forall X.\,(A \to B \to X) \to X$ và $\bot = \forall X.\,X$, trở thành các mệnh đề `PAnd a b` và `∀ c : Prop, c` của Lean, với cùng các chứng minh. Hệ F là hệ λ2 của khối lập phương, và λ2 nằm bên trong phép tính các cấu trúc, nên mỗi kiểu của Hệ F là một mệnh đề của `Prop`.

Quy tắc này cũng cho phép một phát biểu lượng hóa trên mọi phát biểu. Luật bài trung, `∀ p : Prop, p ∨ ¬p`, là một mệnh đề, nên nó có thể là một tiên đề hay một giả thiết như mọi mệnh đề khác.

## Cái giá

Reynolds đã chỉ ra rằng các kiểu của Hệ F không có mô hình nào trong đó mỗi kiểu là một tập hợp gồm mọi giá trị của nó (@thm:sysf-reynolds). Với `Prop`, Lean tránh được vấn đề này: các chứng minh không mang thông tin, và một mô hình có thể đọc mỗi mệnh đề như một tập hợp có nhiều nhất một phần tử. Một tích của các tập hợp như vậy có nhiều nhất một phần tử, nên quy tắc phi vị từ là vô hại ở đó. Cách đọc này cấm một điều: một hàm gửi các chứng minh của một mệnh đề tới dữ liệu và phân biệt được hai chứng minh.

Hàm đệ quy nguyên thủy của một kiểu quy nạp gửi các hạng thức của kiểu đó tới một động cơ. Với một kiểu trong `Prop`, một động cơ vào `Sort u` với $u \ge 1$ sẽ gửi các chứng minh tới dữ liệu. Một phép khử của một mệnh đề quy nạp vào một vũ trụ khác `Prop` là một **phép khử lớn**. Lean chỉ cho phép nó với các mệnh đề của @sec:univ-irrelevance. Với các mệnh đề khác, động cơ của hàm đệ quy nguyên thủy phải rơi vào `Prop`: kiểu của `@Or.rec` mà Lean in ra bắt đầu bằng `∀ {a b : Prop} {motive : a ∨ b → Prop}`.

::: theorem thm:univ-no-large-or (Không có phép khử lớn cho Or)
Hãy thêm vào Lean một hàm đệ quy nguyên thủy cho `Or` với một động cơ vào mọi loại, cùng với hai quy tắc ι của nó. Khi đó `true ≡ false` trong `Bool`, và mọi kiểu đều có một hạng thức.
:::

::: proof
Gọi `f : True ∨ True → Bool` là hàm đệ quy nguyên thủy với động cơ `fun _ => Bool` và các trường hợp `fun _ => true` và `fun _ => false`. Theo các quy tắc ι, `f (Or.inl trivial) ≡ true` và `f (Or.inr trivial) ≡ false`. Hai chứng minh `Or.inl trivial` và `Or.inr trivial` có cùng một kiểu, là một mệnh đề, nên chúng bằng nhau theo định nghĩa nhờ tính không phân biệt chứng minh (@sec:univ-irrelevance). Vậy `true ≡ f (Or.inl trivial) ≡ f (Or.inr trivial) ≡ false`. Khi đó `rfl : true = false`, và hàm `Bool.rec False True : Bool → Prop`, với động cơ `fun _ => Prop`, gửi `true` tới `True` và `false` tới `False`, nên nó biến một chứng minh của `True` thành một chứng minh của `False`. Từ `False`, `False.rec` cho một hạng thức của mọi kiểu.
:::

::: lean thm:univ-no-large-or
:::

Chứng minh chỉ dùng tính không phân biệt chứng minh và hai chứng minh đóng phân biệt. Chỉ với tính không phân biệt chứng minh mệnh đề (@prop:typ-proof-irrelevance), nó cho `true = false` bằng `congrArg f`, và kết luận vẫn như vậy. Chương 8 đã gặp cùng lập luận này cho `Or` vào `Type` (@exr:indt-paulinmohring1993). Vậy Lean phải chọn: hoặc các chứng minh không phân biệt được, hoặc các mệnh đề có hai hàm tạo được khử vào `Type`. Nó giữ tính không phân biệt chứng minh.

::: check chk:univ-prop
1. `∀ α : Type 3, Nonempty α` nằm trong vũ trụ nào?
2. Hãy viết `∃ x, p x` dưới dạng một mệnh đề phi vị từ, theo kiểu của `PAnd`.
:::
