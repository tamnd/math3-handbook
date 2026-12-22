---
title: "Cận này có chặt không?"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/07-svar-sharp.md
source_hash: "883e42d9"
translator: agent
reviewed_by: ""
---

## Độ cong dương mà không có cận

::: example ex:svar-paraboloid (Mặt paraboloid)
Mặt paraboloid $z = \frac12 (x^2 + y^2)$ là một tập con đóng của $\mathbb{R}^3$, nên nó đầy đủ (@prop:hori-submanifold). Ở khoảng cách $r$ đến trục, độ cong của nó là $K = (1 + r^2)^{-2} > 0$ theo @prop:gcv-revolution, và nó không compact (@fig:svar-paraboloid). Vậy trong @thm:svar-bonnet-myers, ta không thể thay cận $k$ bằng $\operatorname{Ric} > 0$. Độ dài cung trên một kinh tuyến tính từ điểm thấp nhất là $s = \frac12 (r \sqrt{1 + r^2} + \operatorname{arsinh} r)$. Với $r$ lớn, nó gần với $\frac{r^2}{2}$, nên $s^2 K \to \frac14$. Nếu ở xa một điểm, tại khoảng cách $s$ đến điểm đó, ta có $\operatorname{Ric} \ge (n - 1) c/s^2$ với một $c > \frac14$ nào đó, và $n \ge 2$, thì $M$ compact (@exr:svar-ricci-decay).
:::

::: figure fig:svar-paraboloid {fig=g8-svar-paraboloid width=0.95}
(a) Mặt paraboloid với một kinh tuyến. (b) Độ cong $K$ dọc theo kinh tuyến như một hàm của độ dài cung $s$ tính từ điểm thấp nhất, và đường cong $\frac{1}{4s^2}$, mà nó tiến gần đến từ phía trên.
:::

## Cận và đường kính

::: example ex:svar-five (Năm không gian)
Với một mêtric Einstein có $\operatorname{Ric} = \lambda g$, cận là $\pi \sqrt{(n - 1)/\lambda}$. @fig:svar-diameters cho thấy nó cùng với đường kính thật.

- Mặt cầu $S^n$ có $\lambda = n - 1$. Cận và đường kính đều là $\pi$.
- Không gian $\mathbb{R}P^n$ có cùng cận $\pi$. Đường kính là $\frac{\pi}{2}$.
- Tích $S^2 \times S^2$ có $\lambda = 1$ và $n = 4$ (@ex:rcur-einstein-product). Cận là $\pi\sqrt3 = 5.4414$, đường kính là $\pi\sqrt2 = 4.4429$: trong một tích, bình phương các khoảng cách cộng lại với nhau.
- Tích $S^3 \times S^3$ có $\lambda = 2$ và $n = 6$. Cận là $\pi\sqrt{5/2} = 4.9673$, đường kính lại là $4.4429$.
- Không gian $\mathbb{C}P^2$ với $1 \le K \le 4$ có $\lambda = 6$ (@cor:rcur-cpn). Cận là $\frac{\pi}{\sqrt2} = 2.2214$, đường kính là $\frac{\pi}{2} = 1.5708$.
:::

::: figure fig:svar-diameters {fig=g8-svar-diameters width=0.9}
Cận $\pi/\sqrt{k}$ của @thm:svar-bonnet-myers (vòng tròn rỗng) và đường kính (vòng tròn đặc) của năm không gian.
:::

Với $S^m \times S^m$, tỉ số giữa đường kính và cận là $\sqrt{\frac{2m - 2}{2m - 1}}$. Nó tiến đến $1$ khi $m \to \infty$, nhưng không bao giờ bằng $1$. Cheng đã chứng minh rằng đẳng thức chỉ xảy ra với mặt cầu. Nếu $M$ đầy đủ và liên thông với $\operatorname{Ric} \ge (n-1)k > 0$ và $\operatorname{diam} M = \pi/\sqrt{k}$, thì $M$ đẳng cự với mặt cầu bán kính $1/\sqrt{k}$ [@cheng1975]. Cuốn G41, đang được lên kế hoạch, sẽ trình bày chứng minh. Với các thương của mặt cầu, xem @exr:svar-quotients.

## Các nhóm Lie compact

::: corollary cor:svar-weyl (Weyl)
Cho $G$ là một nhóm Lie compact và liên thông có tâm hữu hạn. Khi đó $\pi_1(G)$ hữu hạn.
:::

::: proof
Nếu $\dim G = 0$, thì $G$ tầm thường. Với số chiều $1$, một nhóm liên thông là giao hoán và vô hạn, nên tâm của nó không hữu hạn. Cho $\dim G \ge 2$. Vì $G$ compact, nó có một mêtric song bất biến (@prop:rmet-biinvariant). Cho $X$ là một vectơ đơn vị trong đại số Lie $\mathfrak{g}$ của nó và $X = e_1, \dots, e_n$ là một cơ sở trực chuẩn. Theo @prop:rcur-biinvariant
$$ \operatorname{Ric}(X, X) = \frac14 \sum_{i=2}^{n} |[X, e_i]|^2 . $$ {#eq:svar-group-ricci}
Giả sử số này bằng $0$. Khi đó $[X, Y] = 0$ với mọi $Y \in \mathfrak{g}$. Vậy $\exp(sX)$ giao hoán với $\exp(Y)$ với mọi $s$ và $Y$. Các phần tử $\exp(Y)$ sinh ra nhóm liên thông $G$, nên mọi $\exp(sX)$ đều thuộc tâm. Với $|s|$ nhỏ, chúng khác nhau, nên tâm vô hạn, mâu thuẫn. Do đó $\operatorname{Ric}(X, X) > 0$ trên mặt cầu đơn vị của $\mathfrak{g}$. Các phép tịnh tiến trái là phép đẳng cự, nên $\operatorname{Ric} > 0$ trên $G$, và @cor:svar-betti áp dụng được.
:::

Vì $\operatorname{ad} X$ phản đối xứng, vế phải của @eq:svar-group-ricci là $-\frac14 \operatorname{tr}(\operatorname{ad} X)^2$, và số này không phụ thuộc mêtric song bất biến. Các nhóm $SU(n)$ với $n \ge 2$ và $SO(n)$ với $n \ge 3$ có tâm hữu hạn, vì chỉ các bội của ma trận đơn vị giao hoán với cả nhóm. Tâm của nhóm unita $U(n)$ là một đường tròn. Nhóm cơ bản của nó vô hạn: định thức biến vòng kín $\operatorname{diag}(e^{2\pi i t}, 1, \dots, 1)$ thành một phần tử sinh của $\pi_1(S^1)$.

::: check chk:svar-sharp
1. Tính cận và đường kính cho tích của hai mặt cầu $S^2$ bán kính $2$.
2. Cho $S^2 \times S^3$ có tích của các mêtric tròn. Trong @thm:svar-bonnet-myers, ta có thể lấy $k$ nào?
3. Tại sao @cor:svar-weyl không áp dụng được cho xuyến $T^n$?
:::
