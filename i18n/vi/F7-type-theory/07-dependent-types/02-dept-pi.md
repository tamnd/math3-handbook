---
title: "Các kiểu Π"
source: content/F7-type-theory/07-dependent-types/02-dept-pi.md
source_hash: "1a53a24f"
translator: agent
reviewed_by: ""
---

Với các kiểu phụ thuộc, một kiểu có thể chứa biến, nên bên cạnh $\Gamma \vdash t : A$ (@def:stlc-typing) có một phán đoán $\Gamma \vdash A : \mathrm{Type}$ nói rằng $A$ là một kiểu trong ngữ cảnh $\Gamma$. Một ngữ cảnh $x_1 : A_1, \dots, x_n : A_n$ khai báo mỗi biến một lần, và mỗi $A_i$ là một kiểu trong ngữ cảnh đứng trước nó, nên $A_i$ có thể chứa $x_1, \dots, x_{i-1}$.

::: definition def:dept-pi (Kiểu Π)
Cho $\Gamma \vdash A : \mathrm{Type}$, và cho $B$ là một kiểu trong ngữ cảnh $\Gamma, x : A$. **Kiểu Π** $\Pi x{:}A.B$ là kiểu của các hàm gửi mỗi $a : A$ tới một hạng thức của $B[x := a]$. Các quy tắc hình thành, đưa vào và khử của nó là
$$ \begin{gathered} \dfrac{\Gamma \vdash A : \mathrm{Type} \quad \Gamma, x : A \vdash B : \mathrm{Type}}{\Gamma \vdash \Pi x{:}A.B : \mathrm{Type}}\ \Pi\mathrm{F} \qquad \dfrac{\Gamma, x : A \vdash b : B}{\Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B}\ \Pi\mathrm{I} \\[8pt] \dfrac{\Gamma \vdash f : \Pi x{:}A.B \quad \Gamma \vdash a : A}{\Gamma \vdash f\,a : B[x := a]}\ \Pi\mathrm{E} \end{gathered} $$
và quy tắc tính toán của nó là quy tắc β $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$. Biến $x$ bị buộc trong $B$ và trong $b$.
:::

::: lean def:dept-pi
:::

@fig:dept-pi đặt bốn quy tắc cạnh nhau. Trong $\Pi\mathrm{E}$ kiểu của $f\,a$ phụ thuộc vào đối số $a$, không chỉ vào kiểu của nó. Với $\mathrm{cons}$ và đối số $\mathrm{succ}\,\mathrm{zero}$, nó cho
$$ \mathrm{cons}\,(\mathrm{succ}\,\mathrm{zero}) : \mathrm{Nat} \to \mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero}) \to \mathrm{Vec}\,(\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero})). $$

::: figure fig:dept-pi {fig=f7-dept-pi width=1.0}
Các quy tắc hình thành, đưa vào, khử và tính toán của kiểu Π. Dải bên dưới cho thấy trường hợp $x$ không tự do trong $B$: kiểu Π là mũi tên, với các quy tắc của phép tính có kiểu đơn giản.
:::

Thứ tự của một ngữ cảnh là quan trọng: trong $n : \mathrm{Nat}, v : \mathrm{Vec}\,n$ các khai báo không thể đổi chỗ cho nhau. Cho tới khi @sec:dept-cube phát biểu quy tắc chuyển đổi, các kiểu bằng nhau sai khác phép tính toán được coi là cùng một kiểu.

::: proposition prop:dept-arrow (Mũi tên là một kiểu Π)
Cho $x$ là một biến không tự do trong $B$, và viết $A \to B$ thay cho $\Pi x{:}A.B$. Khi đó các quy tắc $\Pi\mathrm{F}$, $\Pi\mathrm{I}$ và $\Pi\mathrm{E}$ cho $A \to B$ là các quy tắc cho kiểu hàm, và các quy tắc $\to\mathrm{I}$ và $\to\mathrm{E}$ của phép tính có kiểu đơn giản là các trường hợp riêng của chúng.
:::

::: proof
Vì $x$ không tự do trong $B$, phép thế $B[x := a]$ là $B$. Vậy $\Pi\mathrm{E}$ suy ra $f\,a : B$ từ $f : A \to B$ và $a : A$, chính là $\to\mathrm{E}$. Quy tắc $\Pi\mathrm{I}$ suy ra $\lambda x{:}A.b : A \to B$ từ $\Gamma, x : A \vdash b : B$, chính là $\to\mathrm{I}$. Trong $\Pi\mathrm{F}$ kiểu $B$ không dùng $x$, nên tiền đề $\Gamma, x : A \vdash B : \mathrm{Type}$ đúng khi và chỉ khi $\Gamma \vdash B : \mathrm{Type}$ đúng. Điều này dùng phép làm yếu và phép làm mạnh, tức việc xóa một khai báo không dùng đến, hai phép đúng trong mọi hệ của chương này [@barendregt1992].
:::

::: lean prop:dept-arrow
:::

Trong Lean, `(x : A) → B x` là $\Pi x{:}A.B$, và `∀ n : Nat, P n` là cùng một hạng thức với `(n : Nat) → P n` (@sec:typ-dependent):

```lean
example : (∀ n : Nat, n + 0 = n) = ((n : Nat) → n + 0 = n) := rfl
example (P : Nat → Prop) (h : ∀ n, P n) : P 3 := h 3
```

Vậy theo mệnh đề là kiểu (@def:typ-propositions-as-types), lượng từ phổ dụng là một kiểu Π vào `Prop`.

::: proposition prop:dept-forall-rules (Các quy tắc cho ∀ là các quy tắc cho Π)
Cho $A$ là một kiểu, và cho $P$ là một họ mệnh đề trên $A$, sao cho $\Gamma, x : A \vdash P\,x : \mathrm{Prop}$. Đọc $\forall x{:}A.\,P\,x$ là $\Pi x{:}A.\,P\,x$, và một chứng minh là một hạng thức của mệnh đề. Khi đó quy tắc ${\forall}\mathrm{E}$ của @def:fnd-forall-rules là $\Pi\mathrm{E}$, và quy tắc ${\forall}\mathrm{I}$, cùng với điều kiện biến riêng của nó (@def:fnd-eigenvariable), là $\Pi\mathrm{I}$.
:::

::: proof
Với $f : \Pi x{:}A.\,P\,x$ và $a : A$, quy tắc $\Pi\mathrm{E}$ cho $f\,a : P\,a$, chính là ${\forall}\mathrm{E}$. Phép thế tránh bắt biến (@sec:ulc-substitution), nên hạng thức luôn thế được.

Với ${\forall}\mathrm{I}$, cho $b$ là một chứng minh của $P\,x$ trong ngữ cảnh $\Gamma, x : A$. Các giả thiết mở của nó là các biến chứng minh $h : C$ trong $\Gamma$, và $x$ đứng sau toàn bộ $\Gamma$, nên $x$ không tự do trong $C$ nào: đây là điều kiện biến riêng. Khi đó $\Pi\mathrm{I}$ cho $\lambda x{:}A.b : \Pi x{:}A.\,P\,x$. Ngược lại, nếu $x$ tự do trong một giả thiết mở $h : C$, thì $x$ được khai báo trước $h$, và $\Pi\mathrm{I}$ chỉ buộc biến cuối cùng của ngữ cảnh. Vậy quy tắc không thể buộc $x$, đúng như điều kiện biến riêng đòi hỏi.
:::

::: lean prop:dept-forall-rules
:::

::: check chk:dept-pi
1. Hãy cho kiểu của $\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}$, với mỗi lần dùng $\Pi\mathrm{E}$.
2. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n \to \mathrm{Nat}$ có phải là một kiểu mũi tên không?
3. Vì sao ngữ cảnh $v : \mathrm{Vec}\,n, n : \mathrm{Nat}$ không thể xuất hiện?
:::
