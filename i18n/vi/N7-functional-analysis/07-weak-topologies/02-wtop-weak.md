---
title: Tôpô yếu
source: content/N7-functional-analysis/07-weak-topologies/02-wtop-weak.md
source_hash: "9e4629c5"
translator: agent
reviewed_by: ""
---

Tôpô chuẩn của một không gian định chuẩn $X$ làm cho mỗi $f \in X^*$ liên tục. Nhiều tôpô nhỏ hơn cũng làm được điều đó, và tôpô nhỏ nhất trong số chúng là tôpô yếu. Trong tôpô này, một dãy hội tụ khi mỗi phiếm hàm hội tụ dọc theo dãy đó.

::: definition def:wtop-weak (Tôpô yếu)
Cho $X$ là một không gian định chuẩn. **Tôpô yếu** của $X$ là tôpô đầu (@def:tmap-initial) của họ mọi $f \in X^*$. Đó là tôpô nhỏ nhất trên $X$ mà với nó mỗi $f \in X^*$ liên tục. Một tập là **mở yếu**, **đóng yếu** hay **compact yếu** nếu nó mở, đóng hay compact trong tôpô yếu. Một dãy $(x_n)$ là **hội tụ yếu** tới $x \in X$, ký hiệu $x_n \rightharpoonup x$, nếu nó hội tụ tới $x$ trong tôpô yếu.
:::

::: lean def:wtop-weak
:::

Các tập $f^{-1}(V)$ với $f \in X^*$ và $V$ mở trong $\mathbb{R}$ tạo thành một tiền cơ sở, nên các giao hữu hạn của các tập này tạo thành một cơ sở. Do đó một lân cận yếu của một điểm $x_0$ chứa một tập
$$ U(x_0; f_1, \dots, f_n; \varepsilon) = \{ x \in X : |f_i(x) - f_i(x_0)| < \varepsilon \text{ với } i = 1, \dots, n \} $$ {#eq:wtop-basic}
với $f_1, \dots, f_n \in X^*$ và $\varepsilon > 0$. Mỗi tập như vậy là mở yếu, và chúng tạo thành một cơ sở của các lân cận yếu của $x_0$. Suy ra một dãy, hay tổng quát hơn một lưới (@def:fil-net), hội tụ yếu tới $x$ khi và chỉ khi $f(x_\alpha) \to f(x)$ với mỗi $f \in X^*$. Nói riêng, $x_n \rightharpoonup x$ nghĩa là $f(x_n) \to f(x)$ với mỗi $f \in X^*$.

Mỗi $f \in X^*$ liên tục đối với chuẩn, nên mỗi tập mở yếu là mở theo chuẩn. Vậy tôpô yếu thô hơn tôpô chuẩn, và hội tụ theo chuẩn kéo theo hội tụ yếu. Tôpô yếu là Hausdorff. Nếu $x \ne y$, @cor:hahn-separates-points cho một $f \in X^*$ với $f(x) \ne f(y)$. Với $\varepsilon = \frac12 |f(x) - f(y)|$, các tập $U(x; f; \varepsilon)$ và $U(y; f; \varepsilon)$ rời nhau. Vậy giới hạn yếu là duy nhất.

Trong $\ell^2$, các vectơ đơn vị thỏa mãn $e_n \rightharpoonup 0$ theo @prop:wtop-orthonormal, và chúng không hội tụ theo chuẩn. Trong @ex:wtop-sin, $\sin(n x) \rightharpoonup 0$ trong $L^2[0, 2\pi]$. Các tổng $s_n$ của @eq:wtop-sums-c0 có $f(s_n)$ hội tụ với mỗi $f$, nhưng chúng không có giới hạn yếu trong $c_0$.

::: proposition prop:wtop-bounded (Các dãy hội tụ yếu thì bị chặn)
Cho $X$ là một không gian định chuẩn, và cho $x_n \rightharpoonup x$ trong $X$.

1. Dãy $(x_n)$ bị chặn.
2. Nếu $f_n, f \in X^*$ và $\lVert f_n - f \rVert \to 0$ thì $f_n(x_n) \to f(x)$.
:::

::: proof
Tập $\{ x_n \}$ bị chặn yếu, vì mỗi dãy số hội tụ $f(x_n)$ đều bị chặn. Vậy nó bị chặn theo @prop:omap-weakly-bounded. Đặt $M = \sup_n \lVert x_n \rVert$. Khi đó
$$ |f_n(x_n) - f(x)| \le |f_n(x_n) - f(x_n)| + |f(x_n) - f(x)| \le M \lVert f_n - f \rVert + |f(x_n) - f(x)| , $$
và cả hai số hạng đều dần tới $0$.
:::

::: lean prop:wtop-bounded
:::

Phần 2 cần sự hội tụ theo chuẩn của $(f_n)$. Trong $\ell^2$, $e_n \rightharpoonup 0$, và các phiếm hàm $f_n(x) = \langle e_n, x \rangle$ dần tới $0$ tại mỗi điểm theo @prop:wtop-orthonormal. Nhưng $f_n(e_n) = 1$ với mỗi $n$.

## Hữu hạn chiều và vô hạn chiều

::: proposition prop:wtop-finite-dim (Hữu hạn chiều)
Nếu $X$ là một không gian định chuẩn hữu hạn chiều thì tôpô yếu của $X$ chính là tôpô chuẩn của nó.
:::

::: proof
Cho $u_1, \dots, u_m$ là một cơ sở của $X$, và cho $f_i$ là các phiếm hàm tọa độ, với $x = \sum_i f_i(x) u_i$. Chúng tuyến tính, nên chúng bị chặn theo @cor:nsp-finite-dim, và $f_i \in X^*$. Đặt $C = \sum_i \lVert u_i \rVert$. Khi đó $\lVert x - x_0 \rVert \le C \max_i |f_i(x) - f_i(x_0)|$. Vậy hình cầu chuẩn bán kính $\varepsilon$ quanh $x_0$ chứa tập $U(x_0; f_1, \dots, f_m; \varepsilon/C)$ của @eq:wtop-basic. Do đó mỗi tập mở theo chuẩn là mở yếu. Chiều ngược lại đúng trong mọi không gian định chuẩn.
:::

::: lean prop:wtop-finite-dim
:::

Trong vô hạn chiều, hai tôpô khác nhau, và các lân cận yếu thì lớn. Đặt $U = U(0; f_1, \dots, f_n; \varepsilon)$. Ánh xạ $Q x = (f_1(x), \dots, f_n(x))$ từ $X$ vào $\mathbb{R}^n$ là tuyến tính. Nếu $\dim X > n$, hạt nhân $N$ của nó khác $\{0\}$, và $N \subseteq U$. Vậy $U$ chứa một đường thẳng qua $0$, và nó không bị chặn. @fig:wtop-neighbourhood vẽ $U$ với hai phiếm hàm trên $\mathbb{R}^3$.

::: figure fig:wtop-neighbourhood {fig=n7-wtop-neighbourhood width=0.55}
Tập $|f_1(x)| < \varepsilon$, $|f_2(x)| < \varepsilon$ trong $\mathbb{R}^3$, với hai phiếm hàm độc lập $f_1$ và $f_2$. Đó là một lăng trụ vô hạn quanh đường thẳng $f_1 = f_2 = 0$. Trong một không gian vô hạn chiều, mỗi lân cận cơ sở yếu của $0$ chứa một đường thẳng như vậy.
:::

::: proposition prop:wtop-sphere-dense (Mặt cầu trù mật yếu trong hình cầu)
Cho $X$ là một không gian định chuẩn vô hạn chiều, và đặt $S = \{ x \in X : \lVert x \rVert = 1 \}$. Bao đóng yếu của $S$ là $\overline{B}_X$. Nói riêng, hình cầu đơn vị mở $B_X$ không mở yếu.
:::

::: lean prop:wtop-sphere-dense
:::

@exr:wtop-sphere-l2 yêu cầu chứng minh mệnh đề này, bằng các đường thẳng trong các lân cận cơ sở. Trong $\ell^2$, bài tập đó cũng tìm các dãy trong $S$ dần yếu tới các điểm của hình cầu.

Vậy tôpô yếu của một không gian vô hạn chiều thô hơn thực sự tôpô chuẩn. Với các dãy, sự khác biệt có thể biến mất. Schur chứng minh rằng trong $\ell^1$, một dãy hội tụ yếu thì hội tụ theo chuẩn [@albiackalton2016, Chapter 2]. Vậy trong $\ell^1$, hai tôpô có cùng các dãy hội tụ, mặc dù chúng là hai tôpô khác nhau. Các dãy không mô tả được tôpô yếu, và các chứng minh của chương này dùng lưới.

::: check chk:wtop-weak
1. Cho $x_n \rightharpoonup x$ và $y_n \rightharpoonup y$ trong $X$, và cho $t \in \mathbb{R}$. Chứng minh rằng $x_n + t y_n \rightharpoonup x + t y$.
2. Cho $X = \ell^2$, $f_1(x) = x_1$ và $f_2(x) = x_2$. Hãy cho một vectơ khác không của $U(0; f_1, f_2; \varepsilon)$ có chuẩn $100$.
3. Trong $\ell^2$, dãy $\sqrt{n} \, e_n$ có hội tụ yếu không?
:::
