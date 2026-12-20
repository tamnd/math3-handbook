---
title: Lời giải
source: content/F7-type-theory/10-universes/solutions.md
source_hash: "365b9ca9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:univ-why
1. $* \to *$ có kiểu $\square$, nhờ quy tắc $(\square, \square)$. $\Pi A{:}*.\,A$ có kiểu $*$, nhờ quy tắc $(\square, *)$. $\square \to *$ không có kiểu, vì $\square$ không có kiểu trong phép tính các cấu trúc.
2. `Type : Type 1`, nên `Type → Type` nằm trong `Sort (imax 2 2)`, tức là `Type 1`.
:::

::: answer chk:univ-hierarchy
1. `Bool : Type`, nên `ULift.{3} Bool : Type (max 0 3)`, tức là `Type 3`.
2. Một kiểu trong `Type`: `PLift : Sort u → Type u`, và với `u = 0` kết quả là `Type 0`. Lean in ra `PLift (1 = 1) : Type`.
:::

::: answer chk:univ-levels
1. $\mathrm{imax}\,3\,0 = 0$, $\mathrm{imax}\,0\,3 = 3$, và $\mathrm{imax}\,u\,(v + 1) \equiv \max\,u\,(v + 1)$, vì $v + 1 \ge 1$ với mọi giá trị của $v$.
2. Cả hai đều đúng. $\max\,u\,u = u$ với mỗi giá trị. Với $\mathrm{imax}\,u\,u$, giá trị là 0 khi $u = 0$ và là $\max\,u\,u = u$ khi $u \ge 1$. `univ -leq` xác nhận cả hai chiều trong mỗi trường hợp.
:::

::: answer chk:univ-prop
1. Trong `Prop`. `Nonempty α : Prop`, nên kiểu Π nằm trong `Sort (imax 5 0)`, tức là `Prop`, dù `Type 3 : Type 4`. Lean in ra `∀ (α : Type 3), Nonempty α : Prop`.
2. `def PExists {α : Sort u} (p : α → Prop) : Prop := ∀ c : Prop, (∀ x, p x → c) → c`.
:::

::: answer chk:univ-girard-paradox
1. $* : *$ và quy tắc $(*, *)$ cho $\Pi q{:}*.\,q : *$. Một hạng thức $t$ có kiểu này cho $t\,A : A$ với mỗi $A : *$, nhờ quy tắc áp dụng.
2. Quy tắc $(\triangle, \square)$. Kiểu $U = \Pi X{:}\square.\,\dots$ lượng hóa trên mọi kind, nên cần quy tắc này.
:::

::: answer chk:univ-irrelevance
1. Không. Hàm tạo `Nonempty.intro (val : α)` của nó có đối số `val`, là dữ liệu chứ không phải chỉ số, nên `Nonempty.rec` có động cơ vào `Prop`. Không hạng thức nào của Lean đọc ra một hạng thức của `α` từ một chứng minh của `Nonempty α`, và `Classical.choice` phải là một tiên đề.
2. Chúng bằng nhau theo định nghĩa: `⟨4, h₄⟩` và `⟨5, h₅⟩` là hai chứng minh của cùng một mệnh đề, nên `f ⟨4, h₄⟩ ≡ f ⟨5, h₅⟩`, và `rfl` chứng minh phương trình.
:::

::: answer chk:univ-sizes
1. Một. Kiểu này là một mệnh đề, và nó có một chứng minh `fun _ h => h`, nên tập hợp của nó là $\{\emptyset\}$.
2. `Type 0` chứa `ℕ`, mà tập hợp $\omega$ của nó là vô hạn. Mỗi phần tử của $V_\omega$ là hữu hạn, nên $\omega \notin V_\omega$.
:::

## Lời giải

::: solution exr:univ-nat-prop
`ℕ : Sort 1` và `Prop : Sort 1`, nên `ℕ → Prop` nằm trong `Sort (imax 1 1) = Sort 1`, tức là `Type`. Khi đó `ℕ → ℕ → Prop` là `ℕ → (ℕ → Prop)`, với cả hai phần trong `Sort 1`, nên nó cũng nằm trong `Type`. Lean in ra `ℕ → Prop : Type`. Một vị từ trên `ℕ` là dữ liệu, không phải một mệnh đề, vì đối miền `Prop` là một kiểu chứ không phải một mệnh đề.
:::

::: solution exr:univ-poly-id
Trong ngữ cảnh `α : Type`, kiểu `α → α` nằm trong `Sort (imax 1 1) = Sort 1`. Miền `Type` nằm trong `Sort 2`, nên `∀ α : Type, α → α` nằm trong `Sort (imax 2 1) = Sort 2`, tức là `Type 1`. Với `α : Sort u`, kiểu `α → α` nằm trong `Sort (imax u u)`, và miền `Sort u` nằm trong `Sort (u + 1)`. Vậy cả kiểu nằm trong $\mathrm{imax}\,(u + 1)\,(\mathrm{imax}\,u\,u)$. Theo @prop:univ-imax-prop, $\mathrm{imax}\,u\,u \equiv u$, nên cấp là $\mathrm{imax}\,(u + 1)\,u$, và Lean in ra `Sort (imax (u + 1) u)`. Nó bằng 0 khi $u = 0$ và bằng $u + 1$ trong trường hợp còn lại.
:::

::: solution exr:univ-imax-1-0
$\mathrm{imax}\,1\,0 = 0$, vì đối số thứ hai là 0. Kiểu `∀ n : ℕ, n = n` có miền trong `Sort 1` và đối miền trong `Prop`, nên nó nằm trong `Prop`. $\mathrm{imax}\,0\,1 = \max\,0\,1 = 1$. Kiểu `1 = 1 → ℕ`, gồm các hàm từ các chứng minh của `1 = 1` tới các số, nằm trong `Type`, và Lean in ra `1 = 1 → ℕ : Type`. Lean cũng chứng minh `Sort (imax 1 0) = Prop` và `Sort (imax 0 1) = Type` bằng `rfl`.
:::

::: solution exr:univ-constraint-fails
1. Nó thất bại. Trong trường hợp $u \ge 1$, vế phải là $u + 1 \ge 2$, nhưng trong trường hợp $u = 0$ nó là 1. `univ` in ra `u≥1: 2 ≤ u+1 yes` và `u=0: 2 ≤ 1 no`.
2. Nó đúng. Đối số thứ hai $v + 1$ ít nhất là 1 với mọi giá trị, nên vế phải là $\max\,u\,(v + 1)$ trong mỗi trường hợp, và `univ` trả lời `true`.
3. Nó thất bại. Trong trường hợp $u \ge 1$, $v = 0$, $w \ge 1$, vế trái là $\mathrm{imax}\,u\,w = \max\,u\,w$, còn vế phải là $\mathrm{imax}\,0\,w = w$. `univ` in ra `u≥1 v=0 w≥1: max(u, w) ≤ w no`. Tại $u = 2$, $v = 0$, $w = 1$, các giá trị là 2 và 1.
:::

::: solution exr:univ-ulift
`Bool : Type`, nên `ULift.{2} Bool : Type (max 0 2)`, tức là `Type 2`. `Type 1 : Type 2`, nên `ULift.{0} (Type 1) : Type (max 2 0)`, tức là `Type 2`. `2 + 2 = 4 : Prop`, nên `PLift (2 + 2 = 4) : Type`. Lean in ra ba vũ trụ này. Các ánh xạ là `toU b := ULift.up b` và `ofU x := x.down`. Khi đó `ofU (toU b) ≡ b` nhờ quy tắc ι của phép chiếu, và `toU (ofU x) ≡ x` nhờ quy tắc η cho cấu trúc, như trong @prop:univ-ulift. Lean chấp nhận cả hai bằng `rfl`.
:::

::: solution exr:univ-or-large
Chứng minh của @thm:univ-no-large-or dùng hai chứng minh của cùng một mệnh đề được dựng bằng các hàm tạo khác nhau, `Or.inl trivial` và `Or.inr trivial` của `True ∨ True`. Tính không phân biệt chứng minh làm chúng bằng nhau, còn các quy tắc ι gửi chúng tới các giá trị khác nhau. Một chứng minh của `Ev 4` dựng bằng các hàm tạo không có sự lựa chọn như vậy. Hàm tạo `zero` chỉ cho `Ev 0`, nên một chứng minh của `Ev 4` là `add_two 2 h`. Khi đó `h : Ev 2` là `add_two 0 h'`, và `h' : Ev 0` là `zero`. Vậy `Ev 4` có đúng một chứng minh dựng bằng các hàm tạo, `add_two 2 (add_two 0 zero)`, và lập luận không áp dụng được. Lean vẫn cho `Ev.rec` động cơ `(a : ℕ) → Ev a → Prop`, vì @def:univ-subsingleton-elim đếm các hàm tạo, và `Ev` có hai hàm tạo.
:::

::: solution exr:univ-subsingleton-test
1. Chỉ `Prop`. Đối số `p` có kiểu `Prop`, là một kiểu chứ không phải một mệnh đề, nên `p` là dữ liệu, và `Box` không có chỉ số. Với phép khử lớn, một chứng minh của `Box` sẽ trả lại một mệnh đề.
2. Mọi loại. Đối số `h : a` là một chứng minh.
3. Mọi loại. Đối số `x` là chỉ số của kết quả `Pt α x`.
4. Chỉ `Prop`. Đối số `y` là dữ liệu, và chỉ số duy nhất của kết quả là `x`.

Lean cho `Box.rec` và `Sq.rec` các động cơ vào `Prop`, và cho `Wrap.rec` và `Pt.rec` các động cơ vào `Sort u_1`. `LargeElim` cho cùng các câu trả lời.
:::

::: solution exr:univ-pand
`def POr (a b : Prop) : Prop := ∀ c : Prop, (a → c) → (b → c) → c`. Nó là một mệnh đề theo @prop:univ-prop-impredicative. Từ `h : POr a b`, hạng thức `h (a ∨ b) Or.inl Or.inr` chứng minh `a ∨ b`. Ngược lại, từ `h : a ∨ b`, hạng thức `fun c f g => h.elim f g` chứng minh `POr a b`. Lean chấp nhận cả hai. Không chứng minh nào của `POr a b` tính ra một `Bool`. Lượng từ chạy trên `c : Prop`, và `Bool` không phải là một mệnh đề. Hơn nữa, `POr a b` là một mệnh đề, nên mỗi hàm từ nó tới `Bool` là hằng theo @prop:univ-exists-truncated, vì chứng minh của mệnh đề đó áp dụng cho mọi mệnh đề.
:::

::: solution exr:univ-compute-levels
Với `Arr`, thân `α → β` nằm trong `Sort (imax (w + 1) (z + 1))`, và kiểu đã khai báo là `Sort (max w z + 1)`, tức là $\max\,(w + 1)\,(z + 1)$. `univ -leq "imax (w+1) (z+1)" -than "max (w+1) (z+1)"` thành công trong cả bốn trường hợp, và chiều ngược lại cũng vậy. Với `Fam`, thân `Type w → Type w` nằm trong `Sort (imax (w + 2) (w + 2))`, và kiểu đã khai báo là `Sort (w + 2)`; cả hai chiều đều thành công. Với `Pred`, thân `α → Prop` nằm trong `Sort (imax w 1)`, và kiểu đã khai báo `Type` là `Sort 1`. Chiều $1 \le \mathrm{imax}\,w\,1$ đúng, nhưng `univ -leq "imax w 1" -than "1"` in ra `w≥1: w ≤ 1 no`, và tại $w = 2$ giá trị là 2. Lean chấp nhận `Arr` và `Fam`, và từ chối `Pred` với thông báo rằng `α → Prop` có kiểu `Sort (max 1 w)` trong khi cần `Type`. Khai báo với kết quả `Sort (max 1 w)` được chấp nhận.
:::

::: solution exr:univ-compute-hurkens
Lúc bắt đầu, hạng thức có 2553 nút. Cứ sau 1000 bước, các kích thước là 19175, 26083, 31383, 36695, 40151, 43847, 47311, 50503, 52583, 58331, 57883, 61883, 66203, 67035, 68507, 71415, 73371, 76763, 75715 và 79239, và lần chạy kết thúc với `no normal form within 20000 steps`. Kích thước không tăng ở mỗi lần báo cáo: nó giảm từ 58331 xuống 57883 và từ 76763 xuống 75715. Trong λC, chương trình báo rằng `Π(X : *). (((X → *) → *) → X) → (X → *) → *` không vừa với `*`. Đây là $U$, một kind của λC, và trong $\sigma = \lambda s{:}U.\,s\,U\,\tau$, hạng thức $s$ nhận một kiểu của `*` làm đối số đầu tiên, nên nó không thể nhận $U$.
:::

::: solution exr:univ-lean-prop
Lean chấp nhận ví dụ bằng `rfl`, vì hai vế là cùng một hạng thức. Ở đây `Eq` nhận hai vế của nó trong kiểu `Prop : Type`, nên phương trình là giữa hai mệnh đề, vốn là các hạng thức của `Prop`. Kiểu `∀ α : Type, α → α` lượng hóa trên `Type`, và `Type : Type 1`, nên nó nằm trong `Sort (imax 2 1)`, tức là `Type 1`. Lean in ra `(α : Type) → α → α : Type 1`. Nếu nó nằm trong `Type` thì `Type` sẽ chứa một kiểu lượng hóa trên toàn bộ `Type`, điều mà quy tắc của @def:univ-imax cấm với mọi vũ trụ khác `Prop`.
:::

::: solution exr:univ-lean-lift
`example (α : Type) : Type 1 := ULift.{1} α` được chấp nhận, vì `ULift.{1} α : Type (max 0 1)`. Hai chứng minh là `fun _ h₁ h₂ => proof_irrel h₁ h₂` và `fun _ _ _ => rfl`. Chứng minh thứ hai dùng tính không phân biệt chứng minh theo định nghĩa, như trong @prop:univ-irrelevance. Lean chấp nhận cả ba.
:::

::: solution exr:univ-imax-prop-proof
Chứng minh giống như trong bài. Nếu $b = 0$ thì $\mathrm{imax}\,a\,b = 0 \le \max\,a\,b$. Nếu $b \ge 1$ thì $\mathrm{imax}\,a\,b = \max\,a\,b \ge 1$. Vậy $\mathrm{imax}\,a\,b = 0$ đúng khi $b = 0$, và cả hai phần đều đúng. Về tính kết hợp, lấy $a = 2$, $b = 0$ và $c = 1$. Khi đó $\mathrm{imax}\,2\,(\mathrm{imax}\,0\,1) = \mathrm{imax}\,2\,1 = 2$, nhưng $\mathrm{imax}\,(\mathrm{imax}\,2\,0)\,1 = \mathrm{imax}\,0\,1 = 1$. Với đồng nhất thức cuối, nếu $b = c = 0$ thì cả hai vế bằng 0. Nếu $b \ge 1$ và $c \ge 1$ thì cả hai vế bằng $\max\,a\,b\,c$. Nếu $b \ge 1$ và $c = 0$ thì vế trái là $\max\,a\,b$, còn vế phải là $\max\,(\max\,a\,b)\,0 = \max\,a\,b$. Trường hợp $b = 0$, $c \ge 1$ cũng vậy.
:::

::: solution exr:univ-level-decidable-proof
Cố định một trường hợp $Z$ và một phép gán $\rho$ của trường hợp đó, với $\rho(u) = 0$ cho $u \in Z$ và $\rho(u) \ge 1$ cho các biến còn lại. Ta chứng minh bằng quy nạp trên $l$ rằng dạng $F(l)$ ở bước 2 có giá trị $[\![l]\!]_\rho$. Với $0$, dạng là $0$. Với một biến thuộc $Z$, dạng là $0$, chính là giá trị của nó. Với một biến $u$ ngoài $Z$, dạng là $u + 0$. Với $l + 1$, việc cộng 1 vào mỗi phần và vào hằng cộng 1 vào giá trị lớn nhất. Với $\max\,l\,m$, các phần của cả hai dạng được giữ lại, với độ dời lớn hơn cho mỗi biến và hằng lớn hơn, và điều này cho giá trị lớn hơn trong hai giá trị. Với $\mathrm{imax}\,l\,m$: nếu $F(m)$ là $0$ thì $[\![m]\!]_\rho = 0$ và giá trị là 0. Trong trường hợp ngược lại, $F(m)$ có một hằng $c \ge 1$ hoặc một phần $u + k$ với $\rho(u) \ge 1$, nên $[\![m]\!]_\rho \ge 1$, và giá trị là $\max$ của hai giá trị. Việc bỏ $c$ giữ nguyên giá trị khi có một phần $u + k$ với $k + 1 \ge c$, vì $\rho(u) + k \ge k + 1 \ge c$.

Nếu bước 3 thành công trong một trường hợp thì mỗi phần của $F(l)$ không lớn hơn một phần của $F(m)$ tại mỗi $\rho$ của trường hợp đó: $u + k \le u + k'$, và $c \le d$ hoặc $c \le k' + 1 \le \rho(v) + k'$. Vậy $[\![l]\!]_\rho \le [\![m]\!]_\rho$. Nếu bước 3 thất bại vì một phần $u + k$, gọi $K$ là một cận của hằng và các độ dời của $F(m)$. Đặt $\rho(u) = N$ với $N > K + 1$, các biến khác ngoài $Z$ bằng 1, và các biến thuộc $Z$ bằng 0. Khi đó $[\![l]\!]_\rho \ge N + k$, nhưng mỗi phần của $F(m)$ nhiều nhất là $K + 1 < N$, hoặc là $N + k'$ với $k' < k$. Nếu bước 3 thất bại vì $c$, đặt mọi biến ngoài $Z$ bằng 1. Khi đó $[\![l]\!]_\rho \ge c$, nhưng $F(m)$ có giá trị $\max\,(d, k'_1 + 1, \dots) < c$. Vậy $l \le m$ đúng khi và chỉ khi bước 3 thành công trong mỗi trường hợp của $2^n$ trường hợp, và $l \equiv m$ là hai phép kiểm tra như vậy.
:::

::: solution exr:univ-subsingleton-proof
Chứng minh là chứng minh của @thm:univ-subsingleton. Viết $c : \Pi \vec{x}.\,T\,\vec{p}\,\vec{\imath}(\vec{x})$, và giả sử $c\,\vec{a}$ và $c\,\vec{b}$ có cùng một kiểu. Bằng quy nạp trên $k$, $a_j \equiv b_j$ với $j < k$, nên các đối số thứ $k$ có cùng kiểu. Nếu kiểu đó là một mệnh đề thì $a_k \equiv b_k$ nhờ tính không phân biệt chứng minh. Nếu không, đối số thứ $k$ là một chỉ số $\imath_j$ của kết quả, và hai kiểu $T\,\vec{p}\,\vec{\imath}(\vec{a})$ và $T\,\vec{p}\,\vec{\imath}(\vec{b})$ bằng nhau, nên $a_k \equiv b_k$. Các kết quả rút gọn ι được dựng từ cùng các mảnh, nên chúng bằng nhau. Về phép vận chuyển, `h ▸ x` là `Eq.rec` với động cơ `fun b _ => C b`, giá trị `x` và chứng minh `h`. Vì `h : a = a` và `Eq.refl a : a = a`, tính không phân biệt chứng minh cho `h ≡ Eq.refl a`. Quy tắc ι của `Eq` rút gọn `Eq.rec x (Eq.refl a)` thành `x`. Hai quy tắc được dùng là tính không phân biệt chứng minh theo định nghĩa và quy tắc ι. Lean chấp nhận `(h ▸ x : C a) = x := rfl`.
:::

::: solution exr:univ-hurkens-steps
Mở $\sigma$ và $\tau$. Khi đó $\sigma\,(\tau\,t) \to \tau\,t\,U\,\tau$, và ba đối số $t$, $U$ và $\tau$ của $\tau$ đi vào, mỗi đối số trong một bước β, cho $\lambda p{:}\mathcal{P}U.\,t\,(\lambda x{:}U.\,p\,(\tau\,(x\,U\,\tau)))$. Hạng thức $x\,U\,\tau$ là kết quả rút gọn của $\sigma\,x$, nên @eq:univ-sigma-tau đúng sai khác β.

Trong $\ell_1$, $p : \mathcal{P}U$ và $h_1 : \Pi x{:}U.\,\sigma\,x\,p \to p\,x$. Khi đó $h_1\,\Omega : \sigma\,\Omega\,p \to p\,\Omega$. Với $t_0 = \lambda p{:}\mathcal{P}U.\,\Pi x{:}U.\,(\sigma\,x\,p \to p\,x)$, ta có $\Omega = \tau\,t_0$, và $\sigma\,\Omega\,p =_\beta t_0\,p' =_\beta \Pi x{:}U.\,\sigma\,x\,p' \to p'\,x$. Tiếp theo, $h_1\,(\tau\,(\sigma\,x)) : \sigma\,(\tau\,(\sigma\,x))\,p \to p\,(\tau\,(\sigma\,x))$, bằng nhau theo β với $\sigma\,x\,p' \to p'\,x$. Vậy $\lambda x{:}U.\,h_1\,(\tau\,(\sigma\,x))$ có kiểu $\sigma\,\Omega\,p$ nhờ chuyển đổi, và $\ell_1\,p\,h_1 : p\,\Omega$.

Quy tắc $(\triangle, \square)$ định kiểu $U$: $X : \square$ với $\square : \triangle$, và thân $(\mathcal{P}\mathcal{P}X \to X) \to \mathcal{P}\mathcal{P}X$ là một kind nhờ quy tắc $(\square, \square)$. Kiểu $\mathcal{P}\mathcal{P}U \to U$ là một kiểu Π từ một kind tới một kind, nên quy tắc $(\square, \square)$ định kiểu nó.
:::

::: solution exr:univ-girard1972
Luận án đi theo nghịch lý Burali-Forti (@thm:wo-burali-forti). Trong hệ U, nó lập kiểu của mọi thứ tự bị chặn dưới tốt, được sắp theo kích thước, và chỉ ra rằng chính thứ tự này bị chặn dưới tốt, nên nó là một thứ tự của kiểu đó và nhỏ hơn chính nó. Quy tắc $(\triangle, *)$ lập các mệnh đề lượng hóa trên mọi kind. Hạng thức của Hurkens không có mệnh đề nào như vậy. Lượng từ duy nhất của nó có miền $\square$ nằm trong $U = \Pi X{:}\square.\,\dots$, mà thân là một kind, nên nó dùng quy tắc $(\triangle, \square)$. Các mệnh đề của nó lượng hóa trên các điểm và các lớp của $U$, nhờ các quy tắc $(\square, *)$ và $(*, *)$. Vậy λU⁻ là đủ.
:::

::: solution exr:univ-hurkens1995
Trong ký hiệu tập hợp, phương trình là $\sigma(\tau(t)) = \{p \mid \{y \mid \tau(\sigma(y)) \in p\} \in t\}$ với mỗi $t$ thuộc $\mathcal{P}\mathcal{P}U$: một lớp $p$ thuộc $\sigma(\tau(t))$ khi lớp các điểm $y$ với $\tau(\sigma(y)) \in p$ thuộc $t$. Theo các hạng thức của @eq:univ-hurkens-defs, quan hệ thuộc là phép áp dụng, và lớp $\{y \mid \tau(\sigma(y)) \in p\}$ là $p' = \lambda y{:}U.\,p\,(\tau\,(\sigma\,y))$. Vậy phương trình nói rằng $\sigma\,(\tau\,t)\,p =_\beta t\,p'$, chính là @eq:univ-sigma-tau, đã được kiểm tra trong @exr:univ-hurkens-steps. Điểm được chứng minh là bị chặn dưới tốt và cũng bị bác bỏ là bị chặn dưới tốt chính là $\Omega$.
:::
