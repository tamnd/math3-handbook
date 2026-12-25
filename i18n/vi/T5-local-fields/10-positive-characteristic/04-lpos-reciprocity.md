---
title: "Luật thuận nghịch cho đa thức"
source: content/T5-local-fields/10-positive-characteristic/04-lpos-reciprocity.md
source_hash: "842fb625"
translator: agent
reviewed_by: ""
---

Theo @prop:lpos-quadratic, dáng điệu của $P$ trong $F(\sqrt g)$ phụ thuộc vào một câu hỏi: $g$ có phải là một bình phương modulo $P$ không? Với một $g$ cố định và nhiều $P$, có vẻ như ta cần nhiều phép tính riêng biệt. Một luật thuận nghịch biến chúng thành một phép tính modulo $g$. Trong mục này, $q$ là số lẻ.

## Ký hiệu bậc hai

::: definition def:lpos-symbol (Ký hiệu bậc hai cho đa thức)
Cho $a \in A$, và cho $P$ là một đa thức bất khả quy monic. Ta đặt $\left(\frac aP\right) = 0$ nếu $P \mid a$. Nếu không, ký hiệu này bằng $1$ khi $a$ là một bình phương modulo $P$, và bằng $-1$ khi $a$ không phải là bình phương. Với một đa thức monic $b = P_1 \cdots P_r$ có các nhân tử bất khả quy monic, trong đó các nhân tử có thể bằng nhau, ta đặt
$$ \left(\frac ab\right) = \prod_{i = 1}^r \left(\frac a{P_i}\right) , \qquad \left(\frac a1\right) = 1 . $$ {#eq:lpos-jacobi}
:::

::: lean def:lpos-symbol
:::

Nhóm $(A/P)^\times$ là nhóm cyclic cấp $\lvert P \rvert - 1$. Vậy ta có tiêu chuẩn Euler
$$ \left(\frac aP\right) \equiv a^{(\lvert P \rvert - 1)/2} \pmod P , $$ {#eq:lpos-euler}
và ký hiệu có tính nhân theo $a$. Theo định nghĩa, nó cũng có tính nhân theo $b$, và nó chỉ phụ thuộc vào lớp của $a$ modulo $b$. Với $c \in \mathbb{F}_q^\times$, đặt $\chi(c) = 1$ nếu $c$ là một bình phương trong $\mathbb{F}_q$, và $\chi(c) = -1$ nếu không.

Điều tương tự với luật bổ sung cho $-1$ nói về các hằng số. Với $d = \deg P$, ta có $\frac{q^d - 1}2 = \frac{q - 1}2(1 + q + \dots + q^{d - 1})$ và $c^q = c$. Vậy
$$ \left(\frac cb\right) = \chi(c)^{\deg b} \qquad (c \in \mathbb{F}_q^\times) , $$ {#eq:lpos-constant}
trước hết với $b = P$, rồi với mọi đa thức monic $b$. Mỗi hằng số là một bình phương modulo mọi $P$ có bậc chẵn. Không có gì tương tự với luật bổ sung cho $2$.

## Luật thuận nghịch

::: theorem thm:lpos-reciprocity (Luật thuận nghịch cho đa thức) {lean="none: Mathlib chỉ có luật thuận nghịch bậc hai cho các số nguyên"}
Cho $q$ lẻ, và cho $P$ và $Q$ là hai đa thức bất khả quy monic khác nhau trong $\mathbb{F}_q[t]$. Khi đó
$$ \left(\frac PQ\right)\left(\frac QP\right) = (-1)^{\frac{q - 1}2\deg P\deg Q} . $$ {#eq:lpos-reciprocity}
:::

::: proof
Ý tưởng là viết ký hiệu thành một lũy thừa của [[resultant|kết thức]] $\operatorname{Res}(P, Q)$. Khi ta đổi chỗ hai đối số, kết thức chỉ có thể thay đổi về dấu.

Đặt $d = \deg P$, và cho $\beta$ là một nghiệm của $P$ trong một bao đóng đại số của $\mathbb{F}_q$. Khi đó $A/(P) \cong \mathbb{F}_q(\beta)$, và lớp của $Q$ ứng với $Q(\beta)$. Các nghiệm của $P$ là $\beta, \beta^q, \dots, \beta^{q^{d - 1}}$, và $Q(\beta)^{q^i} = Q(\beta^{q^i})$ vì $Q$ có các hệ số trong $\mathbb{F}_q$. Vậy trong trường này, tiêu chuẩn Euler cho
$$ \left(\frac QP\right) = Q(\beta)^{\frac{q^d - 1}2} = \Bigl( \prod_{i = 0}^{d - 1} Q(\beta^{q^i}) \Bigr)^{\frac{q - 1}2} = \operatorname{Res}(P, Q)^{\frac{q - 1}2} . $$ {#eq:lpos-resultant}
Bước cuối cùng là @def:splf-resultant với $P$ monic. Tương tự, $\left(\frac PQ\right) = \operatorname{Res}(Q, P)^{\frac{q - 1}2}$. Công thức tích của kết thức cho thấy
$$ \operatorname{Res}(P, Q) = \prod_{P(\beta) = 0}\ \prod_{Q(\gamma) = 0} (\beta - \gamma) = (-1)^{\deg P\deg Q}\operatorname{Res}(Q, P) . $$
Vậy hai ký hiệu sai khác nhau một thừa số $(-1)^{\frac{q - 1}2\deg P\deg Q}$. Đẳng thức này đúng trong $\mathbb{F}_q$, và ở đó $1 \neq -1$.
:::

Ta gọi kết quả này là **luật thuận nghịch cho đa thức**. Trong $\mathbb{Z}$, dấu là $(-1)^{\frac{p - 1}2 \cdot \frac{\ell - 1}2}$ (@thm:rcp-reciprocity). Số $\frac{p - 1}2$ được thay bằng $\frac{q - 1}2\deg P$, và modulo $2$ số này bằng $\frac{\lvert P \rvert - 1}2$. Vậy hai luật có cùng một dạng, nhưng không có chứng minh nào cho $\mathbb{Z}$ ngắn như vậy.

::: corollary cor:lpos-jacobi (Luật thuận nghịch cho mọi đa thức monic) {lean="none: chứng minh cần luật thuận nghịch cho đa thức, mà thư viện này chưa phát biểu"}
Cho $a, b \in A$ là hai đa thức monic không có nhân tử chung. Khi đó $\left(\frac ab\right)\left(\frac ba\right) = (-1)^{\frac{q - 1}2\deg a\deg b}$.
:::

::: proof
Cả hai vế đều có tính nhân theo $a$ và theo $b$, vì bậc của một tích bằng tổng các bậc. Với $a$ và $b$ bất khả quy, đây chính là định lý trên.
:::

::: example ex:lpos-symbols (Tính hai ký hiệu bằng tay)
Cho $q = 3$, khi đó $\frac{q - 1}2 = 1$ và $\chi(-1) = -1$.

1. Modulo $t + 1$, ta có $t \equiv -1$, nên $\left(\frac t{t + 1}\right) = \chi(-1) = -1$. Modulo $t$, ta có $t + 1 \equiv 1$, nên $\left(\frac{t + 1}t\right) = 1$. Tích là $-1 = (-1)^{1 \cdot 1 \cdot 1}$.
2. Ta tính $\left(\frac{t^2 + 1}{t^3 - t + 1}\right)$ giống như tính một ước chung lớn nhất. Các bậc $2$ và $3$ cho dấu $+$. Modulo $t^2 + 1$, đa thức $t^3 - t + 1$ là $t + 1$. Các bậc $2$ và $1$ cũng cho dấu $+$, và $t^2 + 1$ có giá trị $2 = -1$ tại $t = -1$. Vậy
$$ \left(\frac{t^2 + 1}{t^3 - t + 1}\right) = \left(\frac{t^3 - t + 1}{t^2 + 1}\right) = \left(\frac{t + 1}{t^2 + 1}\right) = \left(\frac{t^2 + 1}{t + 1}\right) = \chi(-1) = -1 . $$
Kết quả này phù hợp với @ex:lpos-two-cubics, trong đó $t^2 + 1$ trơ.
:::

Bảng trong @fig:lpos-reciprocity ghi các ký hiệu của mọi cặp đa thức bậc nhỏ trên $\mathbb{F}_3$.

::: figure fig:lpos-reciprocity {fig=t5-lpos-reciprocity width=0.8}
Các ký hiệu $\left(\frac PQ\right)$ trên $\mathbb{F}_3$ của các đa thức bất khả quy monic bậc $1$ và bậc $2$. Đa thức $P$ cho hàng và $Q$ cho cột. Bảng này đối xứng, trừ khối ứng với các bậc $1$ và $1$. Ở đó, dấu thay đổi khi ta lấy đối xứng qua đường chéo.
:::

::: pitfall pit:lpos-jacobi (Ký hiệu bằng 1 không có nghĩa là bình phương)
Cũng như với ký hiệu Jacobi trong $\mathbb{Z}$, nếu $b$ khả quy thì $\left(\frac ab\right) = 1$ không kéo theo rằng $a$ là một bình phương modulo $b$. Lấy $q = 3$, $a = -1$ và $b = t(t + 1)$. Ký hiệu bằng $(-1)(-1) = 1$. Nhưng $-1$ không phải là bình phương modulo $t$.
:::

::: check chk:lpos-reciprocity
1. Cho $q \equiv 1 \pmod 4$. Định lý nói gì trong trường hợp này?
2. Hãy tính $\left(\frac{t^2 + t + 1}{t}\right)$ và $\left(\frac t{t^2 + t + 1}\right)$ trên $\mathbb{F}_5$. Đa thức $t^2 + t + 1$ có bất khả quy không?
3. Với những $P$ nào trên $\mathbb{F}_3$ thì $t$ là một bình phương modulo $P$? Hãy trả lời theo $P(0)$ và $\deg P$.
:::
