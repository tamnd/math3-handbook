---
title: "Định lý Grothendieck, Riemann và Roch"
source: content/G14-cohomology-of-schemes/13-chern-classes/05-chrn-riemann-roch.md
source_hash: "1a1cecb6"
translator: agent
reviewed_by: ""
---

## Hai chuỗi lũy thừa

Các đặc trưng Euler có tính cộng trong các dãy khớp, còn $c$ có tính nhân. Vậy ta cần các đa thức khác theo các lớp Chern. Trong mục này, các nhóm Chow có hệ số hữu tỉ.

Cho $\mathcal{E}$ là một phân thớ hạng $r$ với các nghiệm Chern $x_1, \dots, x_r$ và $c_i = c_i(\mathcal{E})$. *Đặc trưng Chern* và *lớp Todd* của $\mathcal{E}$ là
$$ \begin{aligned} \operatorname{ch}(\mathcal{E}) &= \sum_je^{x_j} = r + c_1 + \tfrac{1}{2}(c_1^2 - 2c_2) + \cdots , \\ \operatorname{td}(\mathcal{E}) &= \prod_j\frac{x_j}{1 - e^{-x_j}} = 1 + \tfrac{1}{2}c_1 + \tfrac{1}{12}(c_1^2 + c_2) + \tfrac{1}{24}c_1c_2 + \cdots . \end{aligned} $$ {#eq:chrn-todd}
Mỗi phần là một đa thức đối xứng theo các $x_j$, nên nó là một đa thức theo các $c_i$. Theo nguyên lý chẻ, $\operatorname{ch}(\mathcal{E}) = \operatorname{ch}(\mathcal{E}') + \operatorname{ch}(\mathcal{E}'')$ và $\operatorname{td}(\mathcal{E}) = \operatorname{td}(\mathcal{E}')\operatorname{td}(\mathcal{E}'')$ với một dãy khớp như trong @thm:chrn-whitney. Ta cũng có $\operatorname{ch}(\mathcal{E} \otimes \mathcal{F}) = \operatorname{ch}(\mathcal{E})\operatorname{ch}(\mathcal{F})$. Ta viết $\int_X\gamma$ cho bậc của phần của $\gamma \cap [X]$ trong $A_0(X)$.

::: theorem thm:chrn-riemann-roch (Định lý Riemann-Roch cho các phân thớ) {lean="none: được phát biểu ở đây, không được chứng minh"}
Cho $K$ đóng đại số và $X$ là một đa tạp xạ ảnh trơn trên $K$. Với mỗi phân thớ $\mathcal{E}$ trên $X$, ta có
$$ \chi(X, \mathcal{E}) = \int_X\operatorname{ch}(\mathcal{E})\operatorname{td}(\mathcal{T}_X) . $$ {#eq:chrn-riemann-roch}
:::

Ta không chứng minh định lý này. Nó là một trường hợp của **định lý Grothendieck-Riemann-Roch** trong Mục 7 của [@borelserre1958, tr. 113]. Định lý đó xét một cấu xạ riêng $f : Y \to X$ giữa các đa tạp tựa xạ ảnh trơn và một bó mạch lạc $\mathcal{F}$ trên $Y$. Nó nói rằng
$$ f_\ast\bigl(\operatorname{ch}(\mathcal{F})\operatorname{td}(\mathcal{T}_Y)\bigr) = \operatorname{ch}\Bigl(\sum_i(-1)^iR^if_\ast\mathcal{F}\Bigr)\operatorname{td}(\mathcal{T}_X) . $$ {#eq:chrn-grr}
Ở đây $\operatorname{ch}$ của một bó mạch lạc là tổng đan dấu của $\operatorname{ch}$ trên một giải thức hữu hạn gồm các phân thớ. Nếu $X$ là một điểm thì đây là @eq:chrn-riemann-roch.

## Các phép kiểm tra

::: example ex:chrn-rr-projective (Không gian xạ ảnh)
Dãy Euler cho ta $\operatorname{td}(\mathcal{T}_{\mathbb{P}^n}) = \bigl(h/(1 - e^{-h})\bigr)^{n+1}$. Vậy định lý nói rằng $\chi(\mathcal{O}(d))$ là hệ số của $h^n$ trong $e^{dh}\bigl(h/(1 - e^{-h})\bigr)^{n+1}$. Đây là hệ số của $h^{-1}$ trong $e^{dh}(1 - e^{-h})^{-n-1}$.

Đặt $u = 1 - e^{-h}$, nên $dh = du/(1 - u)$. Một phép thế $u = h + \cdots$ không thay đổi hệ số của lũy thừa $-1$ của một vi phân. Thật vậy, $u^mdu$ với $m \neq -1$ là đạo hàm của $u^{m+1}/(m + 1)$, và $du/u = dh/h + \cdots$. Vậy ta cần hệ số của $u^n$ trong $(1 - u)^{-d-1}$. Nó là $\binom{n+d}{n}$, và theo @cor:cpsp-numbers, đây là $\chi(\mathcal{O}(d))$ với mọi $d \in \mathbb{Z}$.
:::

::: example ex:chrn-rr-curves (Các đường cong và các mặt)
Cho $X$ là một đường cong có giống $g$. Khi đó $c_1(\mathcal{T}_X) \cap [X] = -[K_X]$ có bậc $2 - 2g$. Vậy định lý nói rằng $\chi(\mathcal{E}) = \deg\mathcal{E} + \operatorname{rk}\mathcal{E}\,(1 - g)$, đúng như @thm:rrcv-riemann-roch.

Cho $X$ là một mặt, $D$ là một ước và $K_X$ là một ước chính tắc. Ta viết $c_2(X) = \int_Xc_2(\mathcal{T}_X)$. Áp dụng cho $\mathcal{O}_X$ và cho $\mathcal{O}_X(D)$, định lý nói rằng
$$ \chi(\mathcal{O}_X) = \tfrac{1}{12}\bigl(K_X^2 + c_2(X)\bigr) , \qquad \chi(D) = \tfrac{1}{2}D \cdot (D - K_X) + \chi(\mathcal{O}_X) . $$ {#eq:chrn-noether}
Công thức thứ hai là @thm:rrsf-riemann-roch, và công thức thứ nhất là công thức Noether (@thm:rrsf-noether) nếu $c_2(X) = e(X)$.
:::

Từ định lý ta cũng suy ra phương trình $c_2(X) = e(X)$. Cho $n = \dim X$, và cho $x_1, \dots, x_n$ là các nghiệm của $\mathcal{T}_X$. Các nghiệm của $\Omega^p_X$ là các tổng $-x_{j_1} - \dots - x_{j_p}$ với $j_1 < \dots < j_p$. Vậy $\sum_p(-1)^p\operatorname{ch}(\Omega^p_X) = \prod_j(1 - e^{-x_j})$. Tích của nó với $\operatorname{td}(\mathcal{T}_X)$ là $\prod_jx_j$. Do đó
$$ \sum_{p=0}^{n}(-1)^p\chi(X, \Omega^p_X) = \int_Xc_n(\mathcal{T}_X) . $$ {#eq:chrn-euler}
Với $n = 2$, vế trái là $e(X)$ theo @eq:rrsf-hodge-sum.

::: example ex:chrn-hypersurfaces (Các siêu mặt)
Cho $X \subset \mathbb{P}^{n+1}$ là một siêu mặt trơn có bậc $d$, và $h = c_1(\mathcal{O}_X(1))$. Đối ngẫu của dãy trong @thm:smo-adjunction là $0 \to \mathcal{T}_X \to \mathcal{T}_{\mathbb{P}^{n+1}}|_X \to \mathcal{O}_X(d) \to 0$. Vậy $c(\mathcal{T}_X) = (1 + h)^{n+2}/(1 + dh)$, và $\int_Xh^n = d$.

*Các mặt.* Ở đây $c_1 = (4 - d)h$ và $c_2 = (d^2 - 4d + 6)h^2$. Vậy $c_2(X) = d(d^2 - 4d + 6)$. Đây là $e(X)$ trong @eq:rrsf-space-euler.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $K_X^2 = d(d - 4)^2$ | 9 | 8 | 3 | 0 | 5 | 24 | 63 |
| $c_2(X)$ | 3 | 4 | 9 | 24 | 55 | 108 | 189 |
| $(K_X^2 + c_2(X))/12$ | 1 | 1 | 1 | 2 | 5 | 11 | 21 |

Hàng cuối là $\chi(\mathcal{O}_X) = 1 - \chi(\mathcal{O}(-d)) = 1 + \binom{d-1}{3}$.

*Một đa tạp ba chiều bậc năm.* Với $n = 3$ và $d = 5$, ta được $c_1 = 0$, $c_2 = 10h^2$ và $c_3 = -40h^3$. Vậy $\int_Xc_3 = -200$, và $\chi(\mathcal{O}_X) = \int_X\tfrac{1}{24}c_1c_2 = 0$.
:::

## Những lớp nào là các chu trình?

Trên một đa tạp xạ ảnh trơn trên $\mathbb{C}$, mỗi chu trình có một lớp trong đối đồng điều kỳ dị. Giả thuyết Hodge nói rằng các lớp hữu tỉ có kiểu $(p, p)$ chính là các lớp của các chu trình với hệ số hữu tỉ. Tháng 12 năm 2026, giả thuyết này còn mở. Một bản thảo ngày 6 tháng 10 năm 2026 khẳng định giả thuyết này cho các đa tạp abel có phép nhân phức, và bản thảo này chưa qua phản biện [@openai2026hodgecm].

::: check chk:chrn-riemann-roch

1. Tính $\operatorname{ch}(\mathcal{T}_{\mathbb{P}^2})$ và $\chi(\mathcal{T}_{\mathbb{P}^2})$.
2. Tính $\int_X c_2(\mathcal{T}_X)$ với một mặt abel $X$, trong đó $\mathcal{T}_X$ tự do. Với một ước $D$, đặc trưng $\chi(\mathcal{O}_X(D))$ là gì?
3. Cho $X$ là một đa tạp ba chiều bậc năm trơn. Tính $\chi(\mathcal{O}_X(m))$ từ định lý.
:::
