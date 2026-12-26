---
title: "Mặt tròn xoay có độ cong hằng"
source: content/G3-curves-and-surfaces/12-constant-curvature/01-ccs-revolution.md
source_hash: "7572b3dc"
translator: agent
reviewed_by: ""
---

Một mặt tròn xoay có độ cong hằng khi đường cong sinh của nó là nghiệm của một phương trình vi phân tuyến tính cấp hai. Mục này giải phương trình đó với $K = 0$, $1$ và $-1$, và tìm ra mặt giả cầu trong số các nghiệm.

## Phương trình của đường cong sinh

Cho $\boldsymbol{\beta}(s) = (\varphi(s), \psi(s))$ là một đường cong trong mặt phẳng $xz$, được tham số hóa theo độ dài cung, với $\varphi > 0$. Quay nó quanh trục $z$ cho bản đồ
$$ \mathbf{x}(s, \theta) = \big( \varphi(s)\cos\theta, \ \varphi(s)\sin\theta, \ \psi(s) \big) , $$ {#eq:ccs-chart}
với $E = 1$, $F = 0$, $G = \varphi^2$ và $K = -\varphi''/\varphi$ (@prop:gcv-revolution). Vậy $K$ là một hằng số khi và chỉ khi
$$ \varphi'' + K\varphi = 0 . $$ {#eq:ccs-profile}
Vì $\varphi'^2 + \psi'^2 = 1$, độ cao là
$$ \psi(s) = \int_0^s \sqrt{1 - \varphi'(t)^2}\, dt , $$ {#eq:ccs-height}
sai khác dấu và một hằng số. Vậy một nghiệm của @eq:ccs-profile cho một đường cong sinh đúng trên các khoảng nơi $\lvert \varphi' \rvert \le 1$.

Một phép vị tự $\mathbf{p} \mapsto c\,\mathbf{p}$ với $c > 0$ nhân độ dài với $c$ và nhân độ cong Gauss với $1/c^2$. Vậy chỉ cần tìm các mặt có $K = 1$, $0$ và $-1$.

::: theorem thm:ccs-revolution (Mặt tròn xoay có độ cong hằng) {lean="none: Lean chỉ kiểm tra rằng mỗi hàm trong danh sách là nghiệm của phương trình của đường cong sinh, chứ không chứng minh rằng đường cong sinh của một mặt tròn xoay có độ cong hằng phải là một trong các hàm này"}
Cho $S$ là một mặt tròn xoay có đường cong sinh $(\varphi, \psi)$ được tham số hóa theo độ dài cung trên một khoảng, với $\varphi > 0$, và cho $K$ là hằng trên $S$. Sau một phép dịch $s$ và, nếu cần, phép đổi $s \mapsto -s$, hàm $\varphi$ là một trong các hàm sau, và $\psi$ được cho bởi @eq:ccs-height.

1. Nếu $K = 0$, thì $\varphi = as + b$ với $\lvert a \rvert \le 1$.
2. Nếu $K = 1$, thì $\varphi = C\cos s$ với $C > 0$.
3. Nếu $K = -1$, thì $\varphi = C\cosh s$ hoặc $\varphi = C\sinh s$ với $C > 0$, hoặc $\varphi = e^{-s}$.
:::

::: proof
Các nghiệm của @eq:ccs-profile là $as + b$ với $K = 0$, và $\lvert a \rvert = \lvert \varphi' \rvert \le 1$. Với $K = 1$ chúng là $A\cos s + B\sin s = C\cos(s - s_0)$ với $C = \sqrt{A^2 + B^2}$, và $C > 0$ vì $\varphi > 0$. Với $K = -1$ chúng là $\varphi = A\cosh s + B\sinh s$.

- Nếu $\lvert A \rvert > \lvert B \rvert$, đặt $C = \sqrt{A^2 - B^2}$ và $\tanh s_0 = -B/A$. Khi đó $\varphi = \pm C\cosh(s - s_0)$, và $\varphi > 0$ cho dấu $+$.
- Nếu $\lvert A \rvert < \lvert B \rvert$, đặt $C = \sqrt{B^2 - A^2}$ và $\tanh s_0 = -A/B$. Khi đó $\varphi = \pm C\sinh(s - s_0)$. Phép đổi $s \mapsto -s$ đổi dấu, vì $\sinh$ là hàm lẻ.
- Nếu $\lvert A \rvert = \lvert B \rvert$, thì $\varphi = A e^{\pm s}$ với $A > 0$. Phép đổi $s \mapsto -s$ cho $A e^{-s}$, và phép dịch một đoạn $\log A$ cho $e^{-s}$.

Trường hợp $A = B = 0$ không xảy ra, vì $\varphi > 0$.
:::

## Độ cong 1 và độ cong 0

Với $K = 1$ và $C = 1$ đường cong sinh là $(\cos s, \sin s)$, và $S$ là mặt cầu đơn vị bỏ đi hai cực. Với $C < 1$ ta có $\lvert \varphi' \rvert = C\lvert \sin s \rvert < 1$, và đường cong sinh trên $(-\pi/2, \pi/2)$ chạm tới trục ở cả hai đầu. Ở đó nó hợp với trục một góc khác không, vì $\boldsymbol{\beta}' = (\mp C, \sqrt{1 - C^2})$ tại $s = \pm\pi/2$. Mặt này là một [mặt hình con suốt]{.idx} với hai đỉnh giống đỉnh của một mặt nón. Với $C > 1$ đường cong sinh chỉ tồn tại nơi $\lvert \sin s \rvert \le 1/C$. Ở hai đầu $\psi' = 0$, nên mặt phẳng tiếp xúc nằm ngang, và đường cong sinh không thể kéo dài tiếp với $\lvert \varphi' \rvert \le 1$. Mặt này là một [mặt phình]{.idx}, một cái thùng giữa hai đường tròn bán kính $\sqrt{C^2 - 1}$. @fig:ccs-revolution cho thấy một mặt hình con suốt và một mặt phình. Chỉ $C = 1$ cho một mặt compact không có đỉnh hay cạnh, và định lý Liebmann trong @sec:ccs-liebmann nói rằng đây không phải là tình cờ.

Với $K = 0$ đường cong sinh là một đường thẳng. Nó cho mặt trụ khi $a = 0$, một mặt nón khi $0 < \lvert a \rvert < 1$, và một hình vành khăn phẳng khi $\lvert a \rvert = 1$.

## Độ cong $-1$

Ba trường hợp của $K = -1$ cho ba mặt.

- [Kiểu hyperboloid]{.idx}, $\varphi = C\cosh s$ trên $\lvert s \rvert \le \operatorname{arsinh}(1/C)$. Nó là một ống chỉ mà đường tròn hẹp nhất, tại $s = 0$, có bán kính $C$. Ở hai đầu $\lvert \varphi' \rvert = 1$, nên mặt phẳng tiếp xúc nằm ngang ở đó, và bán kính là $\sqrt{C^2 + 1}$.
- [Kiểu nón]{.idx}, $\varphi = C\sinh s$ trên $0 < s \le \operatorname{arcosh}(1/C)$, cần $C < 1$. Tại $s = 0$ đường cong sinh gặp trục dưới một góc khác không, như với một mặt nón. Ở đầu kia mặt phẳng tiếp xúc nằm ngang.
- Trường hợp $\varphi = e^{-s}$ trên $s > 0$. Tại $s = 0$ bán kính là $1$ và mặt phẳng tiếp xúc nằm ngang. Khi $s \to \infty$ mặt tiến gần tới trục và không bao giờ chạm tới nó. Đây là mặt giả cầu của định nghĩa tiếp theo.

::: figure fig:ccs-revolution {fig=g3-ccs-revolution width=1.0}
Các mặt tròn xoay có độ cong hằng. Trên: $K = 1$, mặt cầu ($C = 1$), một mặt hình con suốt ($C = 0.7$) và một mặt phình ($C = 1.5$). Dưới: $K = -1$, kiểu hyperboloid ($C = 1$), kiểu nón ($C = 0.5$) và mặt giả cầu.
:::

Không mặt nào trong các mặt có $K = -1$ có thể kéo dài qua các cạnh của nó với cùng độ cong. Định lý Hilbert trong @sec:ccs-hilbert chứng tỏ rằng điều này đúng với mọi mặt có $K = -1$, chứ không chỉ với mặt tròn xoay.

## Đường tractrix và mặt giả cầu

::: definition def:ccs-pseudosphere (Đường tractrix và mặt giả cầu)
**Đường tractrix** là đường cong
$$ \boldsymbol{\beta}(v) = \Big( \sin v, \ \cos v + \log\tan\frac{v}{2} \Big) , \qquad 0 < v < \pi , $$ {#eq:ccs-tractrix}
trong mặt phẳng $xz$. **Mặt giả cầu** là mặt tròn xoay sinh bởi phần của nó với $\pi/2 < v < \pi$ quanh trục $z$.
:::

::: lean def:ccs-pseudosphere
:::

Đường tractrix có $\boldsymbol{\beta}(\pi/2) = (1, 0)$ và $\boldsymbol{\beta}(\pi - v) = (x, -z)$ khi $\boldsymbol{\beta}(v) = (x, z)$. Vậy hai nửa của nó là ảnh gương của nhau qua trục $x$. Vận tốc của nó là
$$ \boldsymbol{\beta}'(v) = \Big( \cos v, \ -\sin v + \frac{1}{\sin v} \Big) = \frac{\cos v}{\sin v}\,(\sin v, \cos v) , $$
bằng $\mathbf{0}$ tại $v = \pi/2$, nơi đường cong có một điểm lùi. Tên gọi đến từ chữ Latin *trahere*, nghĩa là kéo. Một vật nặng buộc vào một sợi dây dài $1$ trong mặt phẳng, bị kéo bởi một bàn tay đi dọc theo trục $z$, di chuyển dọc theo một đường tractrix, vì sợi dây luôn tiếp xúc với quỹ đạo của nó. @fig:ccs-tractrix cho thấy tính chất này.

::: proposition prop:ccs-pseudosphere (Mặt giả cầu)
1. Với $v \ne \pi/2$, tiếp tuyến của đường tractrix tại $\boldsymbol{\beta}(v)$ gặp trục $z$ ở khoảng cách $1$ từ $\boldsymbol{\beta}(v)$.
2. Đặt $s = -\log\sin v$ với $\pi/2 < v < \pi$. Khi đó $s$ là một độ dài cung của đường tractrix, nó chạy trên $(0, \infty)$, và mặt giả cầu có bản đồ @eq:ccs-chart với $\varphi = e^{-s}$. Các hệ số của nó là $E = 1$, $F = 0$, $G = e^{-2s}$, và $K = -1$.
:::

::: proof
1. Tiếp tuyến là $\boldsymbol{\beta}(v) + \lambda\,(\sin v, \cos v)$. Nó gặp trục $x = 0$ tại $\lambda = -1$, và $(\sin v, \cos v)$ là một vectơ đơn vị.
2. Với $\pi/2 < v < \pi$, $\lVert \boldsymbol{\beta}' \rVert = -\cos v/\sin v = ds/dv$. Vậy $s$ tăng theo $v$, từ $0$ tại $v = \pi/2$ tới $\infty$ tại $v = \pi$, và nó là một độ dài cung. Khi đó $\varphi = \sin v = e^{-s}$, và $K = -\varphi''/\varphi = -1$ theo @prop:gcv-revolution.
:::

::: lean prop:ccs-pseudosphere
:::

::: figure fig:ccs-tractrix {fig=g3-ccs-tractrix width=0.8}
Đường tractrix @eq:ccs-tractrix, được vẽ với trục $z$ nằm ngang, và điểm lùi $\boldsymbol{\beta}(\pi/2) = (1, 0)$ của nó. Mỗi đoạn tiếp tuyến từ một điểm của đường cong tới trục $z$ có độ dài $1$.
:::

Mặt giả cầu là trường hợp $\varphi = e^{-s}$ của @thm:ccs-revolution. Cạnh của nó là đường tròn $s = 0$, mà các kinh tuyến chạm tới sau một độ dài hữu hạn. Diện tích của nó là $2\pi$ (@exr:ccs-pseudosphere-area), bằng diện tích của một nửa mặt cầu bán kính $1$. Beltrami gọi các mặt có độ cong âm hằng là giả cầu, vì chúng có độ cong hằng như mặt cầu, nhưng với dấu ngược lại.

::: check chk:ccs-revolution
1. Chứng tỏ rằng đường cong sinh của mặt hình con suốt với $C = 1/2$ hợp với trục một góc $\pi/6$ tại $s = \pi/2$.
2. Tìm bán kính của các đường tròn ở hai đầu của kiểu hyperboloid với $C = 1$.
3. Chứng tỏ rằng nửa của đường tractrix với $z \ge 0$ là đồ thị $z = \operatorname{arcosh}(1/x) - \sqrt{1 - x^2}$ trên $0 < x \le 1$.
:::
