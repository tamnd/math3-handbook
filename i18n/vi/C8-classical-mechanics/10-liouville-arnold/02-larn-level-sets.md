---
title: "Các tập mức chung"
source: content/C8-classical-mechanics/10-liouville-arnold/02-larn-level-sets.md
source_hash: "2f76d98e"
translator: agent
reviewed_by: ""
---

Cho $F = (F_1, \dots, F_n) \colon N \to \mathbb{R}^n$ là các tích phân đầu giao hoán Poisson của $H$. Với $f \in \mathbb{R}^n$ đặt
$$ M_f = F^{-1}(f) = \{x \in N \mid F_1(x) = f_1, \dots, F_n(x) = f_n\} . $$ {#eq:larn-level-set}
Mọi chuyển động xuất phát trong $M_f$ đều ở lại trong $M_f$.

## Các thành phần chính quy

Một tập mức có thể có nhiều thành phần liên thông, và một số thành phần có thể chứa những điểm không chính quy. Ta làm việc với từng thành phần một.

::: definition def:larn-regular-component (Thành phần chính quy) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Một thành phần chính quy của $M_f$ là một thành phần liên thông $\mathcal{T}$ của $M_f$ sao cho $dF_1, \dots, dF_n$ độc lập tại mỗi điểm của $\mathcal{T}$.
:::

::: lemma lem:larn-regular-component (Các thành phần chính quy là các đa tạp) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Một thành phần chính quy $\mathcal{T}$ của $M_f$ là một đa tạp con nhúng liên thông của $N$ có số chiều $n$. Nó vừa mở vừa đóng trong $M_f$, và $T_x\mathcal{T} = \ker dF_x$.
:::

::: proof
Cho $V \subseteq N$ là tập mở các điểm chính quy. Khi đó $f$ là một giá trị chính quy của $F|_V$. Theo @thm:sie-regular-level-set tập $M_f \cap V$ là một đa tạp con nhúng có số chiều $n$ với các không gian tiếp xúc $\ker dF_x$. Một đa tạp thì liên thông địa phương. Vậy mỗi $x \in \mathcal{T}$ có một lân cận liên thông trong $M_f \cap V$, và lân cận này nằm trong thành phần $\mathcal{T}$. Vậy $\mathcal{T}$ mở trong $M_f$, và nó là đa tạp con nhúng. Các thành phần liên thông luôn đóng.
:::

::: example ex:larn-pendulum-levels (Các mức của con lắc)
Cho $H = \frac12p^2 - \cos q$ trên mặt trụ $T^*S^1$. Với $-1 < E < 1$ tập mức là một đường cong kín, một dao động. Với $E > 1$ nó có hai thành phần, các chuyển động quay với $p > 0$ và với $p < 0$. Với $E = 1$ nó liên thông, và nó chứa điểm tới hạn $(\pi, 0)$. Vậy nó không phải là một thành phần chính quy.
:::

Với hai dao động tử có $\nu_1 = \nu_2 = 1$ tập $M_f$ là tích của hai đường tròn $p_i^2 + (q^i)^2 = 2f_i$. Đây là một xuyến trong $\mathbb{R}^4$, nằm trên một mặt cầu. @fig:larn-level-set cho thấy nó sau một phép chiếu xuống $\mathbb{R}^3$.

::: figure fig:larn-level-set {fig=c8-larn-level-set width=0.95}
Tập mức $F_1 = \frac14$, $F_2 = \frac14$ của hai dao động tử, nhìn trong $\mathbb{R}^3$ qua phép chiếu nổi của mặt cầu đơn vị trong $\mathbb{R}^4$. (a) Xuyến với hai quỹ đạo kín của $F_1$ và $F_2$ qua một điểm. (b) Một chuyển động của $H = F_1 + 2F_2$, với các tần số $1$ và $2$. Nó khép lại trên xuyến.
:::

## Các trường giao hoán

::: proposition prop:larn-commuting (Các trường của các tích phân đầu) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $\mathcal{T}$ là một thành phần chính quy của $M_f$.

1. Các trường $X_{F_1}, \dots, X_{F_n}$ tiếp xúc với $\mathcal{T}$, và tại mỗi điểm chúng tạo thành một cơ sở của không gian tiếp xúc của nó.
2. $[X_{F_i}, X_{F_j}] = 0$ trên $N$ với mọi $i, j$.
3. Nếu $\mathcal{T}$ compact, thì các hạn chế của các trường này xuống $\mathcal{T}$ là đầy đủ, và các dòng của chúng giao hoán.
4. Trên $\mathcal{T}$ ta có $X_H = \sum_ia_iX_{F_i}$ với các hằng số $a_1, \dots, a_n$.
:::

Bạn chứng minh điều này trong @exr:larn-commuting. Khẳng định thứ ba cần @thm:vff-compact-complete trước @thm:vff-commuting-flows, vì định lý thứ hai là một phát biểu về các trường đầy đủ. Trên toàn bộ $N$ các dòng không nhất thiết đầy đủ. Với $F_1 = H$ các hằng số trong khẳng định 4 là $1, 0, \dots, 0$. Với các dao động tử có $H = \sum F_i$ chúng là $1, \dots, 1$.

::: pitfall pit:larn-constant-bracket (Một móc hằng số là chưa đủ)
Nếu $\{F_i, F_j\}$ là một hằng số $c \ne 0$, thì ta vẫn có $[X_{F_i}, X_{F_j}] = -X_c = 0$, và các dòng giao hoán. Nhưng $F_i$ không phải là không đổi dọc theo dòng của $F_j$, nên $X_{F_j}$ không tiếp xúc với các tập mức. Các hàm $q$ và $p$ trên $\mathbb{R}^2$ là một ví dụ: các dòng của chúng là các phép tịnh tiến, còn các tập mức là các điểm.
:::

::: check chk:larn-level-sets
1. Mô tả các thành phần của các tập mức của $F_1 = p_1$, $F_2 = p_2^2$ trên $T^*\mathbb{R}^2$. Những thành phần nào là chính quy?
2. Cho $H = \frac12p^2 + \frac14(q^2 - 1)^2$. Mức $H = E$ có bao nhiêu thành phần? Với những $E$ nào chúng là chính quy?
3. Vì sao một thành phần chính quy compact không thể chứa một điểm cân bằng của $H$ nếu $F_1 = H$?
:::
