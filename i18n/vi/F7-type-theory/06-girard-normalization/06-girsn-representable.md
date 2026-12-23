---
title: "Hệ F tính được những gì"
source: content/F7-type-theory/06-girard-normalization/06-girsn-representable.md
source_hash: "f57476ad"
translator: agent
reviewed_by: ""
---

Một hạng thức đóng $F : \mathrm{Nat} \to \mathrm{Nat}$ của Hệ F định nghĩa một hàm trên các số tự nhiên: theo @thm:girsn-girard, @thm:sysf-subject-reduction và @thm:sysf-church-rosser, $F\,\overline{n}$ rút gọn về đúng một hạng thức chuẩn tắc đóng của $\mathrm{Nat}$, và @prop:sysf-booleans liệt kê các hạng thức này. Khi hạng thức này là một số $\overline{f(n)}$ với mỗi $n$, hạng thức $F$ định nghĩa một hàm $f$, và một hàm như vậy là toàn phần và tính được. Mục này hỏi đó là những hàm nào.

## Các hàm chứng minh được là toàn phần

Một hàm $f : \mathbb{N}^k \to \mathbb{N}$ là *định nghĩa được* trong Hệ F nếu một hạng thức đóng $F : \mathrm{Nat} \to \dots \to \mathrm{Nat}$ với $k$ đối số có $F\,\overline{n_1} \cdots \overline{n_k} =_\beta \overline{f(n_1, \dots, n_k)}$ với mọi đối số. Một hàm tính được là chứng minh được là toàn phần trong $\mathsf{PA}_2$ nếu có một chương trình cho nó mà $\mathsf{PA}_2$ chứng minh được là dừng trên mọi đầu vào.

::: theorem thm:girsn-representable (Girard) {lean="none: phát biểu cần tính toàn phần chứng minh được trong số học bậc hai, mà Lean không định nghĩa"}
Một hàm $f : \mathbb{N}^k \to \mathbb{N}$ định nghĩa được trong Hệ F khi và chỉ khi nó tính được và chứng minh được là toàn phần trong $\mathsf{PA}_2$.
:::

Định lý được phát biểu không kèm chứng minh [@girard1972; @girard1989]. Một chiều hình thức hóa trong $\mathsf{PA}_2$ tính chuẩn hóa của các hạng thức của Hệ F ở kiểu $\mathrm{Nat}$, việc này làm được cho từng hạng thức riêng rẽ, như @sec:girsn-consistency đã nói. Chiều kia là diễn giải của $\mathsf{PA}_2$ trong Hệ F đứng sau @thm:girsn-unprovable. Lớp hàm này lớn. Nó chứa mọi hàm mà số học Peano chứng minh được là toàn phần, và nhiều hơn thế, vì một hàm chéo hóa trên tính chuẩn hóa của mọi hạng thức của Hệ T là chứng minh được là toàn phần trong $\mathsf{PA}_2$ nhưng không trong $\mathsf{PA}$.

## Hàm Ackermann-Péter

Phép tính có kiểu đơn giản với các số ở một kiểu chỉ định nghĩa được các đa thức mở rộng (@thm:stlc-schwichtenberg). Hệ F lặp ở mọi kiểu, và một phép lặp ở kiểu $\mathrm{Nat} \to \mathrm{Nat}$ vượt ra ngoài đệ quy nguyên thủy. Cho
$$ \mathrm{ack} = \lambda m{:}\mathrm{Nat}.\,m\,[\mathrm{Nat} \to \mathrm{Nat}]\,G\,\mathrm{succ}, \qquad G = \lambda f{:}\mathrm{Nat} \to \mathrm{Nat}.\lambda n{:}\mathrm{Nat}.\,n\,[\mathrm{Nat}]\,f\,(f\,\overline{1}). $$

::: proposition prop:girsn-ackermann (Ackermann-Péter trong Hệ F) {lean="none: chỉ phép định kiểu và các phương trình là trong tầm tay; cận trên của số bước rút gọn cần một mô hình chi phí của phép rút gọn trong System F"}
1. Hạng thức $\mathrm{ack}$ có kiểu $\mathrm{Nat} \to \mathrm{Nat} \to \mathrm{Nat}$, và $\mathrm{ack}\,\overline{m}\,\overline{n} =_\beta \overline{A(m, n)}$ với hàm Ackermann-Péter $A$ của @def:prec-ackermann.
2. Số bước của mọi phép rút gọn bản xóa kiểu của $\mathrm{ack}\,\overline{m}\,\overline{m}$ về dạng chuẩn tắc của nó không bị chặn bởi hàm đệ quy nguyên thủy nào của $m$. Điều tương tự đúng cho chính hạng thức đó, vì các phép rút gọn của nó có ít nhất nhiều bước như các bản xóa kiểu của chúng.
:::

::: proof
1. Kiểu suy ra từ các quy tắc: $n\,[\mathrm{Nat}]\,f\,(f\,\overline{1})$ có kiểu $\mathrm{Nat}$ khi $f : \mathrm{Nat} \to \mathrm{Nat}$, nên $G : (\mathrm{Nat} \to \mathrm{Nat}) \to \mathrm{Nat} \to \mathrm{Nat}$. Ta nói một hạng thức $h$ biểu diễn một hàm $g : \mathbb{N} \to \mathbb{N}$ nếu $h\,\overline{k} =_\beta \overline{g(k)}$ với mọi $k$. Ta có $\mathrm{ack}\,\overline{m} =_\beta G^m\,\mathrm{succ}$, với $m$ bản sao của $G$, và ta chứng tỏ bằng quy nạp theo $m$ rằng $G^m\,\mathrm{succ}$ biểu diễn $A(m, \cdot)$. Với $m = 0$, $\mathrm{succ}$ biểu diễn $n \mapsto n + 1$ (@prop:sysf-numerals). Cho $h$ biểu diễn $g = A(m, \cdot)$. Khi đó $G\,h\,\overline{n} =_\beta \overline{n}\,[\mathrm{Nat}]\,h\,(h\,\overline{1}) =_\beta h^{n+1}\,\overline{1} =_\beta \overline{g^{n+1}(1)}$. Bằng quy nạp theo $n$, $A(m + 1, n) = g^{n+1}(1)$: với $n = 0$ cả hai vế là $A(m, 1)$, và $A(m + 1, n + 1) = g(A(m + 1, n)) = g(g^{n+1}(1))$. Vậy $G\,h$ biểu diễn $A(m + 1, \cdot)$.
2. Kích thước của một hạng thức là số biến, phép trừu tượng hóa và phép áp dụng của nó. Một bước $(\lambda x.P)\,Q \to_\beta P[x := Q]$ bên trong một hạng thức có kích thước $s$ cho một hạng thức có kích thước nhiều nhất $s^2$. Lý do là số bản sao của $x$ trong $P$ nhiều nhất bằng kích thước của $P$, và mỗi bản sao được thay bằng một hạng thức có kích thước của $Q$. Vậy $k$ bước từ một hạng thức có kích thước $s_0$ cho một kích thước nhiều nhất $s_0^{2^k}$. Hạng thức đã xóa kiểu $\mathrm{ack}\,\overline{m}\,\overline{m}$ có kích thước $s_0 \le c\,(m + 1)$ với một hằng số $c$, và dạng chuẩn tắc của nó là số Church của $A(m, m)$, có kích thước lớn hơn $A(m, m)$. Nếu số bước nhiều nhất là $p(m)$ với một hàm đệ quy nguyên thủy $p$, thì $A(m, m) < (c\,(m + 1))^{2^{p(m)}}$, với vế phải $q(m)$ là đệ quy nguyên thủy. Theo @thm:prec-ackermann-dominates có một $m_0$ với $q(m) < A(m_0, m)$ với mọi $m$, và $A(m_0, m) \le A(m, m)$ với $m \ge m_0$ theo @prop:prec-ackermann-monotone. Vậy $A(m, m) < A(m, m)$ với $m \ge m_0$, điều này sai.
:::

Chương trình viết $\mathrm{ack}$ theo cú pháp của bộ kiểm tra ở @sec:sysf-encodings:

```go file=examples/F7/girsn/ack.go region=girsn-ack
// Ack is the Ackermann function in System F. The step from row m to row
// m + 1 takes f to the function n ↦ f^(n+1)(1), by an iteration at Nat.
const Ack = "λm:Nat.m [Nat → Nat] (λf:Nat → Nat.λn:Nat.n [Nat] f (f 1)) succ"
```

`ExampleAckF` kiểm tra kiểu của nó, và `AckF` chuẩn hóa hạng thức đã xóa kiểu $\mathrm{ack}\,\overline{m}\,\overline{n}$ theo thứ tự chuẩn. Các giá trị khớp với phép đệ quy của @def:prec-ackermann, và số bước tăng cùng các giá trị:

```text
ack : Nat → Nat → Nat
A(m,n)/steps      n=0      n=1      n=2      n=3
m=0               1/6      2/6      3/6      4/6
m=1              2/10     3/13     4/16     5/19
m=2              3/17     5/33     7/55     9/83
m=3              5/37   13/191   29/881  61/3795
```

Cùng phép lặp đó ở một kiểu cao hơn làm được trong Hệ T của Gödel, nên hàm Ackermann-Péter không tách Hệ F khỏi Hệ T. Điều tách chúng là @thm:girsn-representable: Hệ T định nghĩa được các hàm mà số học Peano chứng minh được là toàn phần, còn Hệ F định nghĩa được các hàm mà $\mathsf{PA}_2$ chứng minh được là toàn phần.
