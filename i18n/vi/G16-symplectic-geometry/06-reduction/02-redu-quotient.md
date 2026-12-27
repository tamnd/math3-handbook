---
title: "Thương theo các tác động tự do"
source: content/G16-symplectic-geometry/06-reduction/02-redu-quotient.md
source_hash: "577475f0"
translator: agent
reviewed_by: ""
---

Cho một nhóm Lie $G$ tác động trơn lên một đa tạp $P$. Mọi tác động đều từ bên trái, như trong Chương 5, và ta viết $gx$ cho $g \cdot x$ và $\theta_g$ cho ánh xạ $x \mapsto gx$. Tập các quỹ đạo là $P/G$, với [[quotient-topology|tôpô thương]], và $\pi \colon P \to P/G$ là phép chiếu. Tác động là *tự do* nếu $gx = x$ với một điểm $x$ kéo theo $g = e$. Trong mục này ta cho $P/G$ các bản đồ và quyết định những dạng nào đi xuống nó.

## Các lát

::: theorem thm:redu-quotient (Thương theo các tác động tự do) {lean="none: Mathlib has no quotient manifolds of Lie group actions"}
Cho một nhóm Lie compact $G$ tác động trơn và tự do lên một đa tạp khác rỗng $P$. Khi đó $P/G$ có đúng một cấu trúc trơn mà với nó $\pi \colon P \to P/G$ là một [[submersion|phép ngập]]. Số chiều của nó là $\dim P - \dim G$. Mỗi điểm của $P/G$ có một lân cận mở $V$ và một vi phôi
$$ \Phi \colon G \times V \to \pi^{-1}(V) , \qquad \pi(\Phi(g, v)) = v , \quad \Phi(hg, v) = h\,\Phi(g, v) . $$ {#eq:redu-local-product}
:::

Nhóm không nhất thiết phải liên thông. Một nhóm hữu hạn là trường hợp $\dim G = 0$.

Chứng minh dựng các bản đồ từ các mảnh nhỏ cắt ngang các quỹ đạo. Một *lát* (slice) tại $x$ là một đa tạp con nhúng $S \ni x$ sao cho ánh xạ $F \colon G \times S \to P$, $F(g, s) = gs$, là một vi phôi lên một tập mở. Vậy $S$ gặp mỗi quỹ đạo tại nhiều nhất một điểm. @fig:redu-slice cho thấy một lát.

::: figure fig:redu-slice {fig=g16-redu-slice width=0.85}
(a) Quỹ đạo của $x$ với một lát $S$. Tập $GS$ là một lân cận của toàn bộ quỹ đạo. Mỗi quỹ đạo trong nó gặp $S$ tại một điểm. (b) Thương ở gần $\pi(x)$. Phép chiếu đưa $S$ lên một tập mở $V$, và $S$ là một bản đồ của thương.
:::

::: proof
*Bước 1: một lát tại mỗi điểm.* Cho $x \in P$. Nếu $\xi_P(x) = 0$ với một $\xi \in \mathfrak{g}$ nào đó, thì đường cong tích phân $\exp(t\xi)x$ của $\xi_P$ là hằng. Tác động là tự do, nên $\exp(t\xi) = e$ với mọi $t$, và $\xi = 0$. Vậy các vectơ $\xi_P(x)$ tạo thành một không gian có số chiều $\dim G$. Trong một bản đồ tại $x$, lấy một mảnh $S_0$ của một không gian con afin qua $x$ mà các hướng của nó là một phần bù của không gian này. Đạo hàm của $F(g, s) = gs$ tại $(e, x)$ là $(\xi, v) \mapsto \xi_P(x) + v$, một đẳng cấu.

Các điểm $s \in S_0$ mà $dF_{(e,s)}$ là một đẳng cấu tạo thành một tập mở $S_1 \ni x$. Vì $F(hg, s) = \theta_h(F(g, s))$, đạo hàm là một đẳng cấu trên toàn bộ $G \times S_1$. Vậy ở đó $F$ là một vi phôi địa phương (@thm:tgt-inverse-function).

Ta khẳng định rằng $F$ đơn ánh trên $G \times S$ với một lân cận $S \subseteq S_1$ của $x$. Nếu không, có các điểm $s_k \to x$ và $s_k' \to x$ trong $S_1$ và các phần tử của nhóm với $g_ks_k = g_k's_k'$ và $(g_k, s_k) \ne (g_k', s_k')$. Cho $h_k = (g_k')^{-1}g_k$. Khi đó $h_ks_k = s_k'$ và $h_k \ne e$. Vì $G$ compact, ta có thể giả sử $h_k \to h$. Trong giới hạn $hx = x$, nên $h = e$. Bây giờ $(h_k, s_k)$ và $(e, s_k')$ là các điểm khác nhau ở gần $(e, x)$ có cùng ảnh. Điều này mâu thuẫn với định lý hàm ngược tại $(e, x)$. Vậy $F$ là một vi phôi địa phương đơn ánh trên $G \times S$, và do đó là một vi phôi lên ảnh mở của nó.

*Bước 2: tôpô.* Nếu $W \subseteq P$ mở, thì $\pi^{-1}(\pi(W))$ là hợp của các tập mở $gW$, nên $\pi(W)$ mở. Vậy $\pi$ là một ánh xạ mở, và các ảnh của một cơ sở đếm được của $P$ là một cơ sở đếm được của $P/G$. Thương là Hausdorff. Nếu hai quỹ đạo $Gx \ne Gy$ không có các lân cận rời nhau, thì sẽ có $x_k \to x$, $y_k \to y$ và $g_k \in G$ với $g_kx_k = y_k$. Với một dãy con $g_k \to g$, và $gx = y$. Đây là một mâu thuẫn.

*Bước 3: các bản đồ.* Cho $S$ là một lát. Nếu $s$ và $s'$ trong $S$ nằm trong cùng một quỹ đạo, thì $F(g, s) = F(e, s')$ với một $g$ nào đó, và $s = s'$. Vậy $\pi|_S$ đơn ánh. Nó là ánh xạ mở: với $T \subseteq S$ mở trong $S$, tập $GT = F(G \times T)$ mở và $\pi(T) = \pi(GT)$. Vậy $\pi|_S$ là một phép đồng phôi lên một tập mở $V$. Cho $\sigma \colon V \to S$ là nghịch đảo của nó. Ta lấy $\sigma$ làm một bản đồ. Với một lát thứ hai $S'$ có ánh xạ $F'$ và nghịch đảo $\sigma'$, phép đổi bản đồ $\sigma' \circ \pi|_S$ là $(F')^{-1}$, tiếp theo là phép chiếu đến $S'$. Vậy nó trơn.

Trong các bản đồ này $\pi$ là $F^{-1}$, tiếp theo là phép chiếu đến $S$, nên nó là một phép ngập. Ánh xạ $\Phi(g, v) = g\,\sigma(v)$ có các tính chất @eq:redu-local-product.

*Tính duy nhất.* Với hai cấu trúc như vậy, ánh xạ đồng nhất của $P/G$ trơn theo cả hai chiều, theo @cor:sie-characteristic.
:::

Tính compact được dùng hai lần, và cả hai lần nó đều cho một giới hạn của các phần tử của nhóm. Với tác động tự do của $\mathbb{R}$ lên mặt xuyến bởi một đường trù mật thì không có giới hạn như vậy.

::: example ex:redu-hopf-quotient (Các mặt cầu và các không gian xạ ảnh)
Đường tròn $\mathbb{R}/\mathbb{Z}$ tác động tự do lên mặt cầu đơn vị $S^{2n+1} \subset \mathbb{C}^{n+1}$ bởi $t \cdot z = e^{-2\pi it}z$. Các quỹ đạo là các thớ của phép chiếu $S^{2n+1} \to \mathbb{C}P^n$, vốn là một phép ngập. Theo tính duy nhất, thương là $\mathbb{C}P^n$ với các bản đồ thông thường của nó. Với $n = 1$, [[hopf-map|ánh xạ Hopf]] $S^3 \to S^2$ là một phép ngập với cùng các thớ đó (@prop:sie-hopf-map). Vậy $\mathbb{C}P^1$ và $S^2$ vi phôi với nhau. Nhóm $\{1, -1\}$ tác động tự do lên $S^n$, và thương của nó là không gian xạ ảnh thực.
:::

## Các dạng đi xuống được

Với một dạng $\beta$ trên $P/G$, dạng kéo lùi $\pi^*\beta$ là một dạng trên $P$. Những dạng nào trên $P$ có được theo cách này? Một dạng kéo lùi không thay đổi dọc theo các quỹ đạo, và nó không thấy các hướng của các quỹ đạo. Hai điều kiện này là đủ.

::: lemma lem:redu-basic-forms (Các dạng cơ sở) {lean="none: Mathlib has no quotient manifolds of Lie group actions"}
Cho $G$, $P$ và $\pi$ như trong @thm:redu-quotient. Một $k$-dạng $\alpha$ trên $P$ là $\pi^*\beta$ với một $k$-dạng $\beta$ trên $P/G$ khi và chỉ khi

1. $\theta_g^*\alpha = \alpha$ với mỗi $g \in G$, và
2. $\alpha(\xi_P, \cdot, \dots, \cdot) = 0$ với mỗi $\xi \in \mathfrak{g}$.

Khi đó $\beta$ là duy nhất, và $d\alpha = \pi^*d\beta$. Nói riêng, $\alpha$ đóng khi và chỉ khi $\beta$ đóng.
:::

Một dạng có hai tính chất này được gọi là *cơ sở* (basic). Với $k = 0$ điều kiện 2 là rỗng, và bổ đề nói rằng các hàm bất biến là các hàm trên thương. Nếu $G$ không liên thông, điều kiện 1 cần có với mỗi $g$, chứ không chỉ với các dòng của các trường $\xi_P$.

::: proof
Cho $\alpha = \pi^*\beta$. Khi đó $\pi \circ \theta_g = \pi$ cho điều kiện 1, và $d\pi(\xi_P) = 0$ cho điều kiện 2. Vì $d\pi_x$ là toàn ánh tại mỗi $x$, phép kéo lùi $\pi^*$ là đơn ánh, nên $\beta$ là duy nhất. Theo @thm:dfm-pullback-d, $d\alpha = \pi^*d\beta$, và dạng này bằng $0$ khi và chỉ khi $d\beta = 0$.

Ngược lại, cho $\alpha$ thỏa mãn các điều kiện. Cho $V$ và $\sigma \colon V \to P$ như trong chứng minh trước, và đặt $\beta_V = \sigma^*\alpha$. Ta chứng tỏ rằng $\pi^*\beta_V = \alpha$ trên $\pi^{-1}(V)$. Cho $x \in \pi^{-1}(V)$ và $v = \pi(x)$. Khi đó $\sigma(v) = gx$ với một $g$ nào đó. Với $a_1, \dots, a_k \in T_xP$ cho $b_i = d\sigma(d\pi\,a_i)$ và $c_i = d\theta_g(a_i)$, cả hai trong $T_{gx}P$. Chúng có cùng ảnh qua $d\pi$, nên $b_i - c_i$ nằm trong hạt nhân của $d\pi_{gx}$. Hạt nhân này có số chiều của $G$ và chứa các vectơ $\xi_P(gx)$, nên nó gồm đúng các vectơ đó. Theo điều kiện 2, ta có thể thay các $b_i$ bằng các $c_i$, lần lượt từng vectơ một:
$$ (\pi^*\beta_V)(a_1, \dots, a_k) = \alpha(b_1, \dots, b_k) = \alpha(c_1, \dots, c_k) = (\theta_g^*\alpha)(a_1, \dots, a_k) = \alpha(a_1, \dots, a_k) . $$
Theo tính duy nhất, các dạng $\beta_V$ trùng nhau ở chỗ hai tập $V$ giao nhau, nên chúng là một dạng $\beta$.
:::

Chứng minh chỉ dùng rằng $\pi$ là một phép ngập toàn ánh với các quỹ đạo là các thớ, và rằng các vectơ $\xi_P(x)$ lấp đầy hạt nhân của $d\pi_x$. Ta sẽ cần điều này cho các phép tịnh tiến, vốn không phải là một nhóm compact.

::: check chk:redu-quotient
1. Cho $\mathbb{R}/\mathbb{Z}$ tác động lên mặt xuyến $T^2$ bởi $t \cdot (x, y) = (x + t, y)$. Những dạng nào trong các dạng $dx$, $dy$ và $f(y)\,dy$ là cơ sở?
2. Cho $\mathbb{R}/\mathbb{Z}$ tác động lên $\mathbb{C}$ bởi $t \cdot z = e^{-2\pi it}z$. Có một lát tại điểm $0$ không?
3. Chứng minh của @thm:redu-quotient dùng tính tự do của tác động ở đâu?
:::
