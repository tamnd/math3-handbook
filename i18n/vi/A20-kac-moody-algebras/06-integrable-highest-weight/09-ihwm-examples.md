---
title: "Ba môđun của sl2 afin"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/09-ihwm-examples.md
source_hash: "57eac2fc"
translator: agent
reviewed_by: ""
---

Ta tính các không gian trọng đầu tiên của $L(\Lambda_0)$, $L(2\Lambda_0)$ và $L(\Lambda_0 + \Lambda_1)$ cho $\widehat{\mathfrak{sl}}_2$: một vài không gian bằng tay, và nhiều hơn bằng một chương trình.

Như trong @sec:ihwm-opening, $A$ có các chỉ số $0, 1$, và $\Lambda_1 = \Lambda_0 + \tfrac12\alpha_1$. Bậc $(a, b)$ của $L(\Lambda)$ là không gian trọng $\Lambda - a\alpha_0 - b\alpha_1$ của nó. Với $\Lambda$ ở mức $k$, trọng này là $\Lambda + (a - b)\alpha_1 - a\delta$.

## Phương pháp

Chương trình `examples/A20/hwmodule` dựng $L(\Lambda)$ theo từng bậc, theo thứ tự của chiều cao $a + b$. Nó dùng quy tắc của @sec:ihwm-opening: một vectơ có trọng $\lambda \ne \Lambda$ bằng $0$ khi và chỉ khi mọi $e_i$ triệt tiêu nó (@prop:ihwm-schur). Vậy nó lưu một vectơ bằng các vectơ $e_0 u$ và $e_1 u$, ở bậc cao hơn một bậc. Theo @lem:ivbf-generated, bậc $(a, b)$ là bao tuyến tính của các $f_0 u$ với $u$ ở bậc $(a - 1, b)$ và các $f_1 u$ với $u$ ở bậc $(a, b - 1)$. Quy tắc $e_i f_j = f_j e_i + \delta_{ij}\alpha_i^\vee$ cho các ảnh của chúng, và đại số tuyến tính trên $\mathbb{Q}$ cho một cơ sở. Cùng các dữ liệu đó cho dạng $H$ của @prop:ihwm-contravariant, qua $H(f_j u, w) = H(u, e_j w)$. Các phép kiểm thử kiểm tra các bảng dưới đây, tính đối xứng của @cor:ihwm-dominant-orbit, và việc mọi ma trận Gram đều xác định dương, như @thm:ihwm-unitary khẳng định.

## Môđun của trọng Lambda không

Các trọng là các $\Lambda_0 + m\alpha_1 - n\delta$ với $n \ge m^2$ (@ex:ihwm-weights-affine). Chương trình cho các bội sau:

| $n$ | $m = -2$ | $m = -1$ | $m = 0$ | $m = 1$ | $m = 2$ |
|---|---|---|---|---|---|
| 0 | | | 1 | | |
| 1 | | 1 | 1 | 1 | |
| 2 | | 1 | 2 | 1 | |
| 3 | | 2 | 3 | 2 | |
| 4 | 1 | 3 | 5 | 3 | 1 |

Các hàng đối xứng dưới $m \mapsto -m$, tức là $r_1$. Các giá trị với $n \le 1$ đã được tìm bằng tay trong @sec:ihwm-opening.

::: example ex:ihwm-gram (Trọng nằm thấp hơn hai hàng)
Ta tìm $L(\Lambda_0)_{\Lambda_0 - 2\delta}$, bậc $(2, 2)$, bằng tay. Nhắc lại $f_1 v = 0$ và $f_0^2 v = 0$. Vậy một từ khác không có bậc $(2, 2)$ kết thúc bằng $f_1 f_0 v$, và có hai từ như vậy:
$$ u_1 = f_0 f_1 f_1 f_0 v, \qquad u_2 = f_1 f_0 f_1 f_0 v . $$
Với $z = f_1^2 f_0 v$ và $x = f_0 f_1 f_0 v$, quy tắc giao hoán và các giá trị $\langle \Lambda_0 - \alpha_0 - 2\alpha_1, \alpha_0^\vee \rangle = 3$ và $\langle \Lambda_0 - 2\alpha_0 - \alpha_1, \alpha_1^\vee \rangle = 2$ cho
$$ e_0 u_1 = 3z, \quad e_1 u_1 = 2x, \quad e_0 u_2 = z, \quad e_1 u_2 = 2x . $$
Từ @sec:ihwm-opening, $H(z, z) = 2 H(f_1 f_0 v, f_1 f_0 v) = 4$, và tương tự $H(x, x) = 2$. Với $H(f_j u, w) = H(u, e_j w)$ ta được $H(u_1, u_1) = 3H(z, z) = 12$, $H(u_1, u_2) = H(z, z) = 4$ và $H(u_2, u_2) = 2H(x, x) = 4$. Vậy ma trận Gram là
$$ \begin{pmatrix} 12 & 4 \\ 4 & 4 \end{pmatrix}, \qquad \det = 32 > 0 . $$
Dạng không suy biến trên bao tuyến tính của $u_1, u_2$, nên chúng độc lập tuyến tính, và bội bằng $2$. Ở đây dạng xác định dương, như @thm:ihwm-unitary khẳng định.
:::

Trên đường thẳng $m = 0$ chương trình tìm ra các bội
$$ 1, 1, 2, 3, 5, 7, 11, 15 \qquad (n = 0, 1, \dots, 7) . $$
Đây là số cách viết $n$ thành một tổng của các số nguyên dương, không kể thứ tự. Không có gì trong chương này giải thích điều đó. Chương 7 chứng minh công thức đặc trưng cho ra dãy số này. Với $A_2^{(1)}$, cùng chương trình đó cho $1, 2, 5, 10$ trên dây của $\Lambda_0$.

## Hai môđun ở mức hai

Với $2\Lambda_0$ các trọng cực đại trội là $2\Lambda_0$ và $2\Lambda_1 - \delta$ (@ex:ihwm-weights-affine). Với $\Lambda_0 + \Lambda_1$ chỉ có một trọng như vậy, $\Lambda_0 + \Lambda_1$. Mỗi trọng trội nằm trên một dây dưới một trọng cực đại trội. Vậy theo phần 1 của @cor:ihwm-dominant-orbit các dây này cho mọi bội. Chương trình tìm ra:

| dây | $n = 0$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $\Lambda_0 - n\delta$ | 1 | 1 | 2 | 3 | 5 | 7 |
| $2\Lambda_0 - n\delta$ | 1 | 1 | 3 | 5 | 10 | 16 |
| $2\Lambda_1 - \delta - n\delta$ | 1 | 2 | 4 | 7 | 13 | 21 |
| $\Lambda_0 + \Lambda_1 - n\delta$ | 1 | 2 | 4 | 8 | 14 | 24 |

Giá trị thứ hai của hàng thứ ba là bậc $(2, 1)$ của $L(2\Lambda_0)$. Giá trị thứ hai của hàng cuối là bậc $(1, 1)$ của $L(\Lambda_0 + \Lambda_1)$. Ở đó $f_0 v$ và $f_1 v$ đều khác không, và $f_0 f_1 v$, $f_1 f_0 v$ có ma trận Gram với các hàng $(3, 1)$ và $(1, 3)$, có định thức $8$. @fig:ihwm-levels cho thấy ba môđun.

::: figure fig:ihwm-levels {fig=a20-ihwm-levels width=0.95}
Các trọng $\Lambda + x\alpha_1 - n\delta$ với $n \le 4$, tại các điểm $(x, -n)$, cùng với các bội của chúng. Bên trái: $L(\Lambda_0)$, mức $1$. Ở giữa: $L(2\Lambda_0)$, mức $2$. Bên phải: $L(\Lambda_0 + \Lambda_1)$, mức $2$, đối xứng dưới $x \mapsto -1 - x$, tức là $r_1$. Đường cong là biên $|\lambda|^2 = |\Lambda|^2$ của @prop:ihwm-weights.
:::

Ở mức $2$ miền các trọng rộng hơn: điều kiện $|\lambda|^2 \le |\Lambda|^2$ trở thành $n \ge x^2/2$ với $2\Lambda_0$, theo @eq:ivbf-light-cone. Các bội cũng tăng nhanh hơn so với ở mức $1$.

::: check chk:ihwm-examples

1. Tính $\dim L(2\Lambda_0)$ ở các bậc $(1, 0)$, $(2, 0)$ và $(1, 1)$ bằng tay.
2. Bậc $(a, b)$ nào của $L(\Lambda_0 + \Lambda_1)$ là trọng $\Lambda_0 + \Lambda_1 - \alpha_1 - \delta$, và vì sao nó là một trọng?
:::
