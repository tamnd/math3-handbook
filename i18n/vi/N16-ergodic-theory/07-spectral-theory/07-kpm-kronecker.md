---
title: "Phần phép quay lớn nhất"
source: content/N16-ergodic-theory/07-spectral-theory/07-kpm-kronecker.md
source_hash: "d82d3b7b"
translator: agent
reviewed_by: ""
---

Một hệ có thể có một số hàm riêng, nhưng không đủ để tạo thành một cơ sở. Gọi $H_d$ là bao tuyến tính đóng của mọi hàm riêng trong $L^2(\mu)$, và gọi $H_c$ là phần bù trực giao của nó.

::: lemma lem:kpm-algebra (σ-đại số của các hàm riêng)
Với mỗi hệ, họ $\mathcal{K} = \{ A \in \mathcal{B} : 1_A \in H_d \}$ là một σ-đại số với $T^{-1}\mathcal{K} \subseteq \mathcal{K}$, và $H_d = L^2(X, \mathcal{K}, \mu)$.
:::

::: proof
*Các tích.* Cho $f$ là một hàm riêng. Khi đó $\lvert f \rvert \circ T = \lvert f \rvert$ hầu khắp nơi, nên $f 1_{\{ \lvert f \rvert \le c \}}$ là một hàm riêng hoặc bằng $0$, và nó dần tới $f$ trong $L^2$ khi $c \to \infty$. Vậy bao tuyến tính $E$ của các hàm riêng bị chặn trù mật trong $H_d$. Nó đóng với phép lấy tích và phép lấy liên hợp. Cho $u, v \in H_d$ là các hàm bị chặn, và cho $u_j \to u$ và $v_k \to v$ trong $L^2$ với $u_j, v_k \in E$. Với $k$ cố định ta có $u_j v_k \to u v_k$, nên $u v_k \in H_d$. Khi đó $u v_k \to uv$, nên $uv \in H_d$.

*Một σ-đại số.* Vì $1 \in H_d$, họ $\mathcal{K}$ chứa $X$ và phần bù của các tập của nó. Theo bước thứ nhất nó chứa giao của hai tập bất kỳ của nó. Hợp của một dãy tăng các tập của $\mathcal{K}$ là một giới hạn trong $L^2$, nên hợp này nằm trong $\mathcal{K}$. Và $1_{T^{-1}A} = U1_A \in H_d$ với $A \in \mathcal{K}$.

*Không gian.* Các hàm đơn giản của $\mathcal{K}$ nằm trong $H_d$, nên $L^2(X, \mathcal{K}, \mu) \subseteq H_d$. Với chiều ngược lại, chỉ cần lấy một hàm thực bị chặn $u \in H_d$, vì $E$ trù mật và chứa liên hợp của các hàm của nó. Các đa thức của $u$ nằm trong $H_d$ theo bước thứ nhất. Theo @thm:sw-weierstrass, $\varphi(u)$ cũng vậy với $\varphi$ liên tục. Hàm $1_{\{u > c\}}$ là giới hạn của một dãy bị chặn các hàm như vậy, nên $\{ u > c \} \in \mathcal{K}$ với mỗi $c$.
:::

Vậy $(X, \mathcal{K}, \mu, T)$ là một hệ, và ánh xạ đồng nhất là một ánh xạ nhân tử từ $(X, \mathcal{B}, \mu, T)$ tới hệ đó.

::: definition def:kpm-kronecker (Nhân tử Kronecker)
**Nhân tử Kronecker** của một hệ $(X, \mathcal{B}, \mu, T)$ là hệ $(X, \mathcal{K}, \mu, T)$, trong đó $\mathcal{K}$ là σ-đại số gồm các tập $A \in \mathcal{B}$ với $1_A \in H_d$.
:::

::: theorem thm:kpm-kronecker (Nhân tử lớn nhất có phổ rời rạc)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ, khả nghịch hay không.

1. Nhân tử Kronecker có phổ rời rạc. Nếu $\varphi$ là một ánh xạ nhân tử từ $X$ tới một hệ $(Y, \mathcal{C}, \nu, S)$ có phổ rời rạc, thì $\varphi^{-1}(C) \in \mathcal{K}$ với mỗi $C \in \mathcal{C}$.
2. Cho $T$ là ergodic và $L^2(\mu)$ khả li, và cho $\theta$ là ánh xạ nhân tử trong @lem:kpm-map tới phép quay $R_a$ của $G_\Lambda$. Khi đó $H_d = \{ F \circ \theta : F \in L^2(\nu) \}$. Vậy, sai khác các tập không, $\mathcal{K}$ gồm các tập $\theta^{-1}(B)$ với $B$ là một tập Borel của $G_\Lambda$.
3. Ánh xạ $T$ trộn yếu khi và chỉ khi $\mu(A)$ bằng $0$ hoặc $1$ với mỗi $A \in \mathcal{K}$.
:::

::: proof
1. Theo @lem:kpm-algebra các hàm riêng là các hàm trong $L^2(X, \mathcal{K}, \mu)$ có bao tuyến tính trù mật. Nếu $g$ là một hàm riêng của $S$, thì $g \circ \varphi$ là một hàm riêng của $T$. Ánh xạ $g \mapsto g \circ \varphi$ là một phép đẳng cự, nên nó đưa $L^2(\nu)$ vào $H_d$. Nói riêng, $1_{\varphi^{-1}(C)} = 1_C \circ \varphi \in H_d$.
2. Ánh xạ $F \mapsto F \circ \theta$ là một phép đẳng cự và đưa $\chi_\lambda$ tới $g_\lambda$. Bao tuyến tính của các $\chi_\lambda$ trù mật trong $C(G_\Lambda)$, do đó trong $L^2(\nu)$, và bao tuyến tính của các $g_\lambda$ trù mật trong $H_d$. Nếu $1_A = F \circ \theta$ hầu khắp nơi, thì $A$ là $\theta^{-1}(F^{-1}(1))$ sai khác một tập có độ đo không.
3. Theo @thm:wmx-eigenfunctions, $T$ trộn yếu khi và chỉ khi $H_d$ chỉ gồm các hằng số.
:::

Vậy nhân tử Kronecker của một hệ chuẩn ergodic là một phép quay của một nhóm compact.

::: proposition prop:kpm-splitting (Hai phần của $L^2$)
Với mỗi hệ và mỗi $f \in L^2(\mu)$ các điều sau tương đương.

1. Ta có $f \in H_c$.
2. Độ đo $\sigma_f$ không có nguyên tử.
3. Ta có $\langle U^n f, g \rangle \to 0$ theo mật độ với mỗi $g \in L^2(\mu)$.
:::

Chứng minh là @exr:kpm-splitting.

::: example ex:kpm-skew (Một tích lệch)
Cho $\alpha$ là số vô tỉ và $F(x, y) = (x + \alpha, y + x)$ trên $\mathbb{T}^2$. Các sóng $e_{(k,l)}(x, y) = e^{2\pi i(kx + ly)}$ thỏa mãn $U e_{(k,l)} = e^{2\pi i k\alpha} \, e_{(k + l, l)}$. Với $l = 0$ chúng là các hàm riêng. Bây giờ cho $l \ne 0$. Các số sóng $(k + nl, l)$ với $n \in \mathbb{Z}$ đôi một khác nhau, nên $\langle U^n e_{(k,l)}, e_{(k,l)} \rangle = 0$ với $n \ne 0$. Vậy các sóng này có độ đo phổ $m$. Bao tuyến tính đóng của các sóng với $l \ne 0$ là một tổng của các không gian con cyclic $Z(e_{(k,l)})$ với $0 \le k < \lvert l \rvert$. Theo @prop:kpm-cyclic và @lem:kpm-sums, độ đo phổ của mỗi hàm trong đó có một mật độ. Vậy không gian này là $H_c$ theo @prop:kpm-splitting, và $H_d$ gồm các hàm của $x$. Nhân tử Kronecker là phép quay theo $\alpha$, với $\theta(x, y) = x$ (@fig:kpm-kronecker). Kiểu phổ tối đại là lớp của $m + \sum_k 2^{-\lvert k \rvert} \delta_{k\alpha}$.
:::

::: figure fig:kpm-kronecker {fig=n16-kpm-kronecker width=0.95}
Tích lệch $F(x, y) = (x + \alpha, y + x)$ với $\alpha = \sqrt2 - 1$. Trái: một dải thẳng đứng và hai ảnh đầu tiên của nó. Phải: các tương quan của $e^{2\pi i x}$ (phần thực) và của $e^{2\pi i y}$.
:::

::: check chk:kpm-kronecker
1. Tìm nhân tử Kronecker của ánh xạ con mèo.
2. Nhân tử Kronecker của tích của một phép quay vô tỉ và ánh xạ con mèo là gì?
3. Cho $T$ là ánh xạ đồng nhất. Tìm $H_d$ và $\mathcal{K}$.
:::
