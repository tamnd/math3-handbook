---
title: "Toán tử đóng hóa được và lõi"
source: content/N12-spectral-theory/01-unbounded-operators/04-ubd-closable.md
source_hash: "e0866c9c"
translator: agent
reviewed_by: ""
---

Toán tử $A_c$ không đóng, nhưng nó có các mở rộng đóng. Phần lớn các toán tử của vật lý lúc đầu được viết ra trên các hàm trơn, và toán tử đóng được tìm sau đó. Mục này hỏi khi nào điều đó làm được, và miền xác định ban đầu có thể nhỏ đến đâu.

## Toán tử đóng hóa được

::: definition def:ubd-closable (Toán tử đóng hóa được)
Một toán tử $A$ trong $\mathcal{H}$ là một **toán tử đóng hóa được** nếu nó có một mở rộng đóng: một toán tử đóng $B$ với $A \subset B$.
:::

::: proposition prop:ubd-closable-criterion (Khi nào một toán tử đóng hóa được)
Với một toán tử $A$ trong $\mathcal{H}$, các điều sau là tương đương.

1. $A$ đóng hóa được.
2. Nếu $x_n \in D(A)$, $x_n \to 0$ và $A x_n \to y$, thì $y = 0$.
3. Bao đóng $\overline{\Gamma(A)}$ trong $\mathcal{H} \oplus \mathcal{H}$ là đồ thị của một toán tử.

Khi đó toán tử của phần 3 là một mở rộng đóng của $A$, và nó được chứa trong mọi mở rộng đóng của $A$.
:::

::: proof
1 kéo theo 2. Cho $B$ đóng với $A \subset B$, và cho $x_n \in D(A)$ với $x_n \to 0$ và $A x_n \to y$. Khi đó $B x_n = A x_n \to y$, nên theo @eq:ubd-closed-sequences với $B$, $0 \in D(B)$ và $y = B 0 = 0$.

2 kéo theo 3. Bao đóng $G = \overline{\Gamma(A)}$ là một không gian con đóng. Cho $(x, y)$ và $(x, y')$ nằm trong $G$. Có $x_n, x_n' \in D(A)$ với $x_n \to x$, $A x_n \to y$, $x_n' \to x$ và $A x_n' \to y'$. Khi đó $x_n - x_n' \to 0$ và $A (x_n - x_n') \to y - y'$, nên $y = y'$ theo phần 2. Vậy mỗi $x$ có nhiều nhất một $y$ với $(x, y) \in G$. Cho $D$ là tập các $x$ có một $y$ như vậy, và cho $B x$ là $y$ đó. Vì $G$ là một không gian con, $D$ là một không gian con và $B$ tuyến tính, và $\Gamma(B) = G$.

3 kéo theo 1. Cho $\overline{\Gamma(A)} = \Gamma(B)$. Đồ thị của $B$ đóng và chứa $\Gamma(A)$, nên $B$ là một mở rộng đóng của $A$.

Với khẳng định cuối cùng, cho $C$ đóng với $A \subset C$. Khi đó $\Gamma(C)$ là một tập đóng chứa $\Gamma(A)$, nên nó chứa $\overline{\Gamma(A)} = \Gamma(B)$, tức là $B \subset C$.
:::

@exr:ubd-closable-graph chứng minh cùng điều này từ chính đồ thị, không dùng dãy.

::: definition def:ubd-closure (Bao đóng của toán tử)
Cho $A$ đóng hóa được. **Bao đóng của toán tử** $A$ là toán tử $\overline{A}$ với $\Gamma(\overline{A}) = \overline{\Gamma(A)}$, tức là mở rộng đóng nhỏ nhất của $A$ theo @prop:ubd-closable-criterion.
:::

Viết lại theo đồ thị, $x \in D(\overline{A})$ khi có $x_n \in D(A)$ với $x_n \to x$ và $A x_n$ hội tụ, và khi đó $\overline{A} x = \lim A x_n$. Vậy $D(\overline{A})$ là bao đóng của $D(A)$ theo chuẩn đồ thị của $\overline{A}$. Một toán tử đóng thì đóng hóa được và bằng bao đóng của nó.

::: example ex:ubd-not-closable
Cố định $h \in L^2(\mathbb{R})$ với $h \ne 0$, và đặt $A f = f(0) h$ trên $D(A) = C_c(\mathbb{R})$, không gian này trù mật trong $L^2(\mathbb{R})$ vì nó chứa $C_c^\infty(\mathbb{R})$ (@prop:ftr-schwartz-dense). Đặt $f_n(x) = \max(0, 1 - n |x|)$, một hàm lều có độ cao $1$ trên $[-\frac1n, \frac1n]$. Khi đó
$$ \lVert f_n \rVert_2^2 = 2 \int_0^{1/n} (1 - n x)^2 \, dx = \frac{2}{3n} \to 0 , \qquad A f_n = h \ \text{ với mọi } n . $$
Vậy $f_n \to 0$ và $A f_n \to h \ne 0$, và $A$ không đóng hóa được theo @prop:ubd-closable-criterion (@fig:ubd-not-closable).
:::

::: figure fig:ubd-not-closable {fig=n12-ubd-not-closable width=0.95}
(a) Các hàm lều $f_n$ với $n = 1, 2, 4, 8$. (b) Đồ thị của $A$ trên không gian sinh bởi $f_n$, với các tọa độ là $\lVert f \rVert_2$ và hệ số của $h$ trong $A f$. Nó là đường thẳng có hệ số góc $\sqrt{3n/2}$, và điểm $(f_n, h)$ trên đường này dần tới $(0, h)$.
:::

Ví dụ này không phải ngẫu nhiên. Cho $\varphi$ là một phiếm hàm tuyến tính không bị chặn trên một không gian con $D$ của $\mathcal{H}$, và đặt $A x = \varphi(x) h$. Có $x_n \in D$ với $\lVert x_n \rVert < \frac1n$ và $|\varphi(x_n)| \ge 1$, và $y_n = x_n / \varphi(x_n)$ có $y_n \to 0$ và $A y_n = h$. Vậy $A$ không đóng hóa được.

## Lõi

::: definition def:ubd-core (Lõi)
Cho $A$ đóng hóa được. Một không gian con $D \subset D(A)$ là một **lõi của toán tử** $A$ nếu bao đóng của thu hẹp $A|_D$ là $\overline{A}$.
:::

Vì luôn có $\overline{A|_D} \subset \overline{A}$, $D$ là một lõi khi và chỉ khi $D$ trù mật trong $D(\overline{A})$ đối với chuẩn đồ thị của $\overline{A}$. Theo định nghĩa, chính $D(A)$ là một lõi của $\overline{A}$. Một cận $\lVert A x \rVert \le c \lVert x \rVert$ trên một lõi thì đúng trên $D(\overline{A})$.

::: example ex:ubd-core-interval
Theo @ex:ubd-cc-not-closed và @exr:ubd-closure-cc, $C_c^\infty(0, 1)$ là một lõi của toán tử $A_{00}$, tức đạo hàm trên các $u \in H^1(0, 1)$ với $u(0) = u(1) = 0$. Nó không phải là một lõi của $A_0$: chuẩn đồ thị kiểm soát $u(1)$ theo @eq:ubd-sup-bound, nên $u(1) = 0$ còn lại trong giới hạn. Thật vậy, $u(x) = x$ nằm trong $D(A_0)$, và với $v \in C_c^\infty(0, 1)$, @eq:ubd-sup-bound cho $1 = |u(1) - v(1)| \le \sqrt 2 \lVert u - v \rVert_{A_0}$.
:::

Trên $\mathbb{R}^n$ không có biên, và các hàm trơn có giá compact là một lõi của toán tử Laplace. Cho $-\Delta$ tác động trên
$$ D(-\Delta) = H^2(\mathbb{R}^n) = \{ u \in L^2(\mathbb{R}^n) : (1 + |\xi|^2) \hat u \in L^2 \} , $$ {#eq:ubd-laplacian-domain}
với không gian Sobolev của @def:tdis-sobolev. Theo @prop:tdis-sobolev-integer, $\Delta u \in L^2$ với $u \in H^2(\mathbb{R}^n)$, và theo @prop:fpde-laplacian-multiplier, $\widehat{-\Delta u}(\xi) = 4\pi^2 |\xi|^2 \hat u(\xi)$, với biến đổi của N8.

::: proposition prop:ubd-laplacian-core (Một lõi của toán tử Laplace)
Toán tử $-\Delta$ trên $H^2(\mathbb{R}^n)$ đóng, chuẩn đồ thị của nó tương đương với chuẩn của $H^2(\mathbb{R}^n)$, và $C_c^\infty(\mathbb{R}^n)$ là một lõi của nó.
:::

::: proof
Theo định lý Plancherel (@thm:plch-plancherel),
$$ \lVert u \rVert^2 + \lVert \Delta u \rVert^2 = \int_{\mathbb{R}^n} (1 + 16 \pi^4 |\xi|^4) \, |\hat u(\xi)|^2 \, d\xi . $$
Với $t = |\xi|^2$, thương $(1 + 16\pi^4 t^2) / (1 + t)^2$ liên tục, dương và dần tới $16\pi^4$, nên nó nằm giữa hai hằng số $c, C > 0$. Vậy $c \lVert u \rVert_{H^2}^2 \le \lVert u \rVert_{-\Delta}^2 \le C \lVert u \rVert_{H^2}^2$. Không gian $H^2(\mathbb{R}^n)$ đầy đủ, nên $D(-\Delta)$ đầy đủ theo chuẩn đồ thị, và $-\Delta$ đóng theo @prop:ubd-closed-graph-norm.

Còn phải chỉ ra rằng $C_c^\infty(\mathbb{R}^n)$ trù mật trong $H^2(\mathbb{R}^n)$. Thứ nhất, $\mathcal{S}(\mathbb{R}^n)$ trù mật. Cho $u \in H^2$ và $w = (1 + |\xi|^2) \hat u \in L^2$. Theo @prop:ftr-schwartz-dense, có $\psi_k \in C_c^\infty(\mathbb{R}^n)$ với $\psi_k \to w$ trong $L^2$. Hàm $\psi_k / (1 + |\xi|^2)$ nằm trong $C_c^\infty \subset \mathcal{S}$, nên nó là $\hat u_k$ với một $u_k \in \mathcal{S}(\mathbb{R}^n)$ nào đó, và $\lVert u_k - u \rVert_{H^2} = \lVert \psi_k - w \rVert_2 \to 0$.

Thứ hai, mỗi $\varphi \in \mathcal{S}(\mathbb{R}^n)$ là một giới hạn của các hàm trong $C_c^\infty$. Cho $\chi \in C_c^\infty(\mathbb{R}^n)$ với $0 \le \chi \le 1$ và $\chi = 1$ trên hình cầu $|x| \le 1$, và đặt $\varphi_R(x) = \chi(x / R) \varphi(x)$. Khi đó $\varphi_R \to \varphi$ trong $L^2$ theo hội tụ bị trội (@thm:mct-dominated), và
$$ \Delta \varphi_R - \Delta \varphi = \big( \chi(x/R) - 1 \big) \Delta \varphi + \frac{2}{R} \nabla \chi(x/R) \cdot \nabla \varphi + \frac{1}{R^2} (\Delta \chi)(x/R) \, \varphi . $$ {#eq:ubd-cutoff-laplacian}
Mỗi số hạng dần tới $0$ trong $L^2$: số hạng thứ nhất theo hội tụ bị trội, hai số hạng kia vì $\nabla \chi$ và $\Delta \chi$ bị chặn và $\nabla \varphi, \varphi \in L^2$. Vậy $\varphi_R \to \varphi$ theo chuẩn đồ thị. Kết hợp lại, $C_c^\infty(\mathbb{R}^n)$ trù mật trong $D(-\Delta)$ đối với chuẩn đồ thị, chính là điều cần chứng minh.
:::

@fig:ubd-core cho thấy bước thứ hai với $\varphi(x) = 1 / (1 + x^2)$, hàm này nằm trong $H^2(\mathbb{R})$ nhưng không nằm trong $\mathcal{S}(\mathbb{R})$. @exr:ubd-graph-norm-h2 tìm các hằng số tốt nhất $c$ và $C$ của chứng minh khi $n = 1$.

::: figure fig:ubd-core {fig=n12-ubd-core width=0.95}
(a) $\varphi(x) = 1/(1 + x^2)$ và các bản cắt $\chi(x/R) \varphi$ của nó với $R = 1, 2$, trong đó $\chi$ bằng $1$ trên $[-1, 1]$ và bằng $0$ bên ngoài $[-2, 2]$. (b) Khoảng cách $\lVert \chi(\cdot / R) \varphi - \varphi \rVert$ theo chuẩn đồ thị của $-d^2/dx^2$, trên các thang lôgarit. Nó giảm như $R^{-3/2}$.
:::

::: pitfall
Một không gian con trù mật của $D(A)$ không nhất thiết là một lõi, vì tính trù mật phải đúng theo chuẩn đồ thị. Không gian $C_c^\infty(0, 1)$ trù mật trong $L^2(0, 1)$ nhưng không phải là một lõi của $A_0$ (@ex:ubd-core-interval).
:::

::: check chk:ubd-closable
1. Cho $A$ đóng hóa được. $D(\overline{A})$ có luôn lớn hơn $D(A)$ không?
2. Vì sao toán tử $A f = f(0) h$ của @ex:ubd-not-closable không thỏa phần 3 của @prop:ubd-closable-criterion?
3. $C_c^\infty(\mathbb{R})$ có là một lõi của $M_x$ trên $L^2(\mathbb{R})$ không?
:::
