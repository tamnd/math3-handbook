---
title: "Một môđun mà sl2 thấy là hữu hạn"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/01-ihwm-opening.md
source_hash: "c77601aa"
translator: agent
reviewed_by: ""
---

Ta tính bằng tay các vectơ đầu tiên của một môđun của $\widehat{\mathfrak{sl}}_2$. Mỗi bản sao trong hai bản sao của $\mathfrak{sl}_2$ trong nó tác động như trên một môđun có chiều hữu hạn.

Lấy $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ với các chỉ số $0$ và $1$, và đại số $\mathfrak{g}(A)$ của nó với cơ sở $\alpha_0^\vee, \alpha_1^\vee, d$ của $\mathfrak{h}$ từ @sec:ivbf-affine. Như trong Chương 4, ta viết $(a, b)$ thay cho $a\alpha_0 + b\alpha_1$, và $\delta = \alpha_0 + \alpha_1$. Trọng $\Lambda_0$ có $\langle \Lambda_0, \alpha_0^\vee \rangle = 1$, $\langle \Lambda_0, \alpha_1^\vee \rangle = 0$ và $\langle \Lambda_0, d \rangle = 0$.

Cho $V$ là một $\mathfrak{g}(A)$-môđun bất khả quy sinh bởi một vectơ $v \ne 0$ với
$$ e_0 v = e_1 v = 0, \qquad hv = \langle \Lambda_0, h \rangle v \quad (h \in \mathfrak{h}) . $$
@sec:ihwm-verma dựng một môđun như vậy, $L(\Lambda_0)$, và chứng minh rằng nó là duy nhất. Theo @lem:ivbf-generated, bao tuyến tính của các từ $f_{i_1} \cdots f_{i_k} v$ là $V$, và một từ có $a$ chữ $f_0$ và $b$ chữ $f_1$ có trọng $\Lambda_0 - (a, b)$.

## Một quy tắc và hai dây

Ta dùng một quy tắc nhiều lần. Cho $u \in V$ có một trọng $\mu \ne \Lambda_0$, với $e_0 u = e_1 u = 0$. Theo @lem:ivbf-generated, mọi trọng của $U(\mathfrak{g})u$ đều $\le \mu$, nên nó là một môđun con thực sự, và $u = 0$.

*Bản sao của $\mathfrak{sl}_2$ cho $\alpha_1$.* Ta có $e_1 f_1 v = f_1 e_1 v + \alpha_1^\vee v = 0$, vì $\langle \Lambda_0, \alpha_1^\vee \rangle = 0$, và $e_0 f_1 v = f_1 e_0 v = 0$. Theo quy tắc, $f_1 v = 0$. Vậy bản sao này tác động lên $\mathbb{C}v$ bằng $0$, như trên môđun tầm thường.

*Bản sao cho $\alpha_0$.* Ở đây $e_0 f_0 v = \alpha_0^\vee v = v$, nên $f_0 v \ne 0$. Theo @lem:sltw-commutation, $e_0 f_0^2 v = 2 f_0(\alpha_0^\vee - 1)v = 0$, và $e_1 f_0^2 v = f_0^2 e_1 v = 0$. Theo quy tắc, $f_0^2 v = 0$. Vậy bao tuyến tính của $v$ và $f_0 v$ là một môđun có chiều $2$ cho bản sao này.

## Các trọng tiếp theo

Vectơ $f_0 v$ có trọng $\Lambda_0 - \alpha_0$, và $\langle \Lambda_0 - \alpha_0, \alpha_1^\vee \rangle = 0 + 2 = 2$. Nó bị $e_1$ triệt tiêu, vì $e_1 f_0 v = f_0 e_1 v = 0$. Vậy nó mở đầu một dây $\alpha_1$. Lại theo @lem:sltw-commutation,
$$ e_1 f_1 f_0 v = 2 f_0 v, \qquad e_1 f_1^2 f_0 v = 2 f_1 (2 - 1) f_0 v = 2 f_1 f_0 v, \qquad e_1 f_1^3 f_0 v = 3 f_1^2 (2 - 2) f_0 v = 0 . $$
Ngoài ra $e_0 f_1^3 f_0 v = f_1^3 e_0 f_0 v = f_1^3 v = 0$. Theo quy tắc, $f_1^3 f_0 v = 0$, và hai công thức đầu chứng tỏ rằng $f_1 f_0 v$ và $f_1^2 f_0 v$ khác $0$. Vậy dây là $f_0 v, f_1 f_0 v, f_1^2 f_0 v$, có chiều $3$.

Các trọng $\Lambda_0 - (1, 0)$, $\Lambda_0 - (1, 1)$ và $\Lambda_0 - (1, 2)$ là
$$ \Lambda_0 + \alpha_1 - \delta, \qquad \Lambda_0 - \delta, \qquad \Lambda_0 - \alpha_1 - \delta . $$
Mỗi trọng có bội $1$: ở bậc $(1, 1)$ từ $f_0 f_1 v$ bằng $0$. Trong @sec:ihwm-weights ta chứng minh rằng các trọng đúng là các $\Lambda_0 + m\alpha_1 - n\delta$ với $n \ge m^2$ (@fig:ihwm-opening).

## Chương này chứng minh gì

Trong @sec:ihwm-dominant ta chứng minh rằng mỗi $e_i$ và mỗi $f_i$ tác động lũy linh địa phương trên môđun này, nên môđun này khả tích. Tổng quát, $L(\Lambda)$ khả tích khi và chỉ khi mọi $\langle \Lambda, \alpha_i^\vee \rangle$ là các số nguyên $\ge 0$. Các bội trên đường thẳng $m = 0$ bắt đầu bằng $1, 1, 2, 3, 5, 7$ (@sec:ihwm-examples), và Chương 7 giải thích chúng.

::: check chk:ihwm-opening

1. Chỉ ra rằng $f_0 f_1 f_0 v$ có trọng $\Lambda_0 - (2, 1) = \Lambda_0 + \alpha_1 - 2\delta$, và tính $e_0 f_0 f_1 f_0 v$.
2. Vì sao quy tắc không áp dụng được cho $u = v$?
:::
