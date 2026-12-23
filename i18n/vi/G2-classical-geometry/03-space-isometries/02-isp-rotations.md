---
title: Các phép quay của không gian
source: content/G2-classical-geometry/03-space-isometries/02-isp-rotations.md
source_hash: "4045f573"
translator: agent
reviewed_by: ""
---

Hãy giữ một quả bóng với tâm cố định, xoay nó quanh một phương, rồi xoay quanh một phương thứ hai. Cuối cùng quả bóng được xoay quanh một phương thứ ba duy nhất. Hợp của hai phép quay quanh các đường thẳng đi qua $0$ là một phép quay quanh một đường thẳng đi qua $0$, và trong mục này ta chứng minh điều đó. Công cụ là một vectơ riêng của một ma trận trực giao.

::: theorem thm:isp-euler (Định lý quay của Euler) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi ma trận $A$ thuộc $SO(3)$ là một phép quay $R_{\mathbf{u}, \theta}$ quanh một đường thẳng đi qua $0$, với một vectơ đơn vị $\mathbf{u}$ và một góc $\theta$ thỏa $0 \le \theta \le \pi$. Nếu $A \ne I$, các vectơ mà $A$ giữ cố định là đúng các bội của $\mathbf{u}$.
:::

::: proof
Trước hết ta tìm một vectơ bất động. Vì $A^{\mathsf{T}} A = I$,
$$A - I = A (I - A^{\mathsf{T}}) = A (I - A)^{\mathsf{T}}.$$
Lấy định thức, với $\det A = 1$: $\det(A - I) = \det(I - A) = (-1)^3 \det(A - I)$. Vậy $\det(A - I) = 0$, và có một vectơ đơn vị $\mathbf{u}$ với $A\mathbf{u} = \mathbf{u}$.

Mặt phẳng $\mathbf{u}^\perp$ gồm các vectơ vuông góc với $\mathbf{u}$ được biến vào chính nó: nếu $x \cdot \mathbf{u} = 0$ thì $Ax \cdot \mathbf{u} = Ax \cdot A\mathbf{u} = x \cdot \mathbf{u} = 0$. Chọn một cơ sở trực chuẩn $\mathbf{v}, \mathbf{w}$ của $\mathbf{u}^\perp$ với $\mathbf{v} \times \mathbf{w} = \mathbf{u}$. Trong cơ sở $\mathbf{v}, \mathbf{w}, \mathbf{u}$ ma trận của $A$ là
$$\begin{pmatrix} B & 0 \\ 0 & 1 \end{pmatrix},$$
trong đó $B$ là một ma trận trực giao cỡ $2 \times 2$ với $\det B = \det A = 1$. Theo @prop:ipl-o2, $B$ là một ma trận quay $R_\theta$, nên $A = R_{\mathbf{u}, \theta}$. Nếu $\theta$ thuộc $(\pi, 2\pi)$, thay $\mathbf{u}$ bằng $-\mathbf{u}$ và $\theta$ bằng $2\pi - \theta$. Điều này cho $0 \le \theta \le \pi$.

Nếu $A \ne I$ thì $\theta \ne 0$, nên $R_\theta - I$ khả nghịch và $A$ không giữ cố định vectơ khác không nào của $\mathbf{u}^\perp$. Một vectơ bất động $a\mathbf{u} + x$ với $x$ thuộc $\mathbf{u}^\perp$ có $Ax = x$, nên $x = 0$.
:::

::: definition def:isp-axis (Trục và góc)
Với $A \ne I$ thuộc $SO(3)$, đường thẳng $\mathbb{R}\mathbf{u}$ của @thm:isp-euler là **trục quay** của $A$, và $\theta$ là góc của nó.
:::

::: lean def:isp-axis
:::

@fig:isp-euler cho thấy một phép quay như vậy. Chứng minh còn có một hệ quả thứ hai. Trong số chiều lẻ, cùng mẹo định thức đó tìm ra trị riêng $1$, nên một phép quay của $\mathbb{R}^3$ luôn giữ cố định một đường thẳng. Trong $\mathbb{R}^2$ và $\mathbb{R}^4$ nó có thể chỉ giữ cố định $0$.

::: figure fig:isp-euler {fig=g2-isp-euler width=0.55}
Một phép quay của không gian quanh trục $\mathbb{R}\mathbf{u}$. Mặt phẳng vuông góc với $\mathbf{u}$ quay trong chính nó một góc $\theta$, và một điểm $x$ di chuyển trên một đường tròn quanh trục đến $Ax$.
:::

## Trục và góc từ ma trận

::: proposition prop:isp-trace-angle (Góc từ vết)
Cho $A = R_{\mathbf{u}, \theta}$ thuộc $SO(3)$. Khi đó
$$\operatorname{tr} A = 1 + 2 \cos\theta,$$
và trục là không gian null của $A - I$ khi $A \ne I$. Ngoài ra
$$(a_{32} - a_{23},\; a_{13} - a_{31},\; a_{21} - a_{12}) = 2 \sin\theta \; \mathbf{u}.$$
:::

::: proof
Vết không đổi khi đổi cơ sở (@prop:similar-trace), và trong cơ sở $\mathbf{v}, \mathbf{w}, \mathbf{u}$ đường chéo là $\cos\theta$, $\cos\theta$, $1$. Không gian null của $A - I$ là đường thẳng gồm các vectơ bất động, theo @thm:isp-euler. Với công thức cuối, gọi $K$ là ma trận của ánh xạ $x \mapsto \mathbf{u} \times x$. Trong cơ sở $\mathbf{v}, \mathbf{w}, \mathbf{u}$ ta có $\mathbf{u} \times \mathbf{v} = \mathbf{w}$ và $\mathbf{u} \times \mathbf{w} = -\mathbf{v}$, nên ở đó $A - A^{\mathsf{T}} = 2 \sin\theta \, K$. Cả hai vế là ma trận của các ánh xạ tuyến tính, và tích có hướng là như nhau trong mỗi cơ sở trực chuẩn với $\mathbf{v} \times \mathbf{w} = \mathbf{u}$. Vậy $A - A^{\mathsf{T}} = 2\sin\theta\, K$ cả trong cơ sở chính tắc. Trong cơ sở chính tắc
$$K = \begin{pmatrix} 0 & -u_3 & u_2 \\ u_3 & 0 & -u_1 \\ -u_2 & u_1 & 0 \end{pmatrix},$$
và các phần tử dưới đường chéo cho công thức.
:::

::: lean prop:isp-trace-angle
:::

Khi $0 < \theta < \pi$, công thức cuối cho $\mathbf{u}$ cùng với dấu của nó. Khi $\theta = \pi$ nó cho $0$, nhưng khi đó $A = 2\mathbf{u}\mathbf{u}^{\mathsf{T}} - I$, và mỗi cột khác không của $A + I$ là một bội của $\mathbf{u}$.

::: example ex:isp-cyclic
Ma trận hoán vị
$$C = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$$
biến $\mathbf{e}_1 \mapsto \mathbf{e}_2 \mapsto \mathbf{e}_3 \mapsto \mathbf{e}_1$. Vết của nó là $0$, nên $\cos\theta = -1/2$ và $\theta = 2\pi/3$. Vectơ của mệnh đề là $(1, 1, 1)$, nên trục là đường thẳng đi qua $(1, 1, 1)$, và nhìn từ điểm đó phép quay quay ngược chiều kim đồng hồ một góc $2\pi/3$.
:::

Phép quay với trục và góc cho trước có một công thức tường minh.

::: theorem thm:isp-rodrigues (Công thức Rodrigues)
Cho $\mathbf{u}$ là một vectơ đơn vị. Phép quay một góc $\theta$ quanh $\mathbf{u}$ là
$$R_{\mathbf{u}, \theta}\, x = \cos\theta \; x + \sin\theta \; (\mathbf{u} \times x) + (1 - \cos\theta)(\mathbf{u} \cdot x)\, \mathbf{u}.$$
Dưới dạng ma trận, $R_{\mathbf{u}, \theta} = I + \sin\theta \, K + (1 - \cos\theta) K^2$, với $K$ như trong @prop:isp-trace-angle.
:::

::: proof
Viết $x = (\mathbf{u} \cdot x)\mathbf{u} + x_\perp$ với $x_\perp$ thuộc $\mathbf{u}^\perp$. Phép quay giữ cố định phần thứ nhất. Trong mặt phẳng $\mathbf{u}^\perp$, vectơ $\mathbf{u} \times x_\perp$ là $x_\perp$ quay một góc $\pi/2$ theo chiều dương, vì $\mathbf{u} \times \mathbf{v} = \mathbf{w}$ và $\mathbf{u} \times \mathbf{w} = -\mathbf{v}$. Vậy phép quay biến $x_\perp$ thành $\cos\theta \, x_\perp + \sin\theta \, (\mathbf{u} \times x_\perp)$. Bây giờ dùng $x_\perp = x - (\mathbf{u} \cdot x)\mathbf{u}$ và $\mathbf{u} \times x_\perp = \mathbf{u} \times x$. Với dạng ma trận, $K^2 x = \mathbf{u} \times (\mathbf{u} \times x) = (\mathbf{u} \cdot x)\mathbf{u} - x$.
:::

::: lean thm:isp-rodrigues
:::

## Phép quay từ các phép phản xạ

::: proposition prop:isp-two-reflections (Hai phép phản xạ qua mặt phẳng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\Pi_1$ và $\Pi_2$ là các mặt phẳng. Nếu chúng cắt nhau theo một đường thẳng $\ell$ dưới góc $\varphi$, thì $\sigma_{\Pi_2} \sigma_{\Pi_1}$ là phép quay quanh $\ell$ một góc $2\varphi$. Nếu chúng song song, nó là phép tịnh tiến theo hai lần vectơ từ $\Pi_1$ đến $\Pi_2$.
:::

::: proof
Với hai mặt phẳng cắt nhau, đặt một điểm của $\ell$ tại $0$ và lấy cơ sở $\mathbf{v}, \mathbf{w}, \mathbf{u}$ với $\mathbf{u}$ dọc theo $\ell$. Cả hai phép phản xạ giữ cố định $\mathbf{u}$, và mỗi phép biến $\mathbf{u}^\perp$ vào chính nó. Trên $\mathbf{u}^\perp$ chúng là các phép phản xạ qua các đường thẳng nơi hai mặt phẳng cắt $\mathbf{u}^\perp$, và các đường thẳng này cắt nhau dưới góc $\varphi$. Theo @prop:ipl-two-reflections tích của chúng là phép quay của $\mathbf{u}^\perp$ một góc $2\varphi$. Với hai mặt phẳng song song, lấy $\mathbf{n}$ vuông góc với cả hai. Hai phép phản xạ chỉ thay đổi tọa độ dọc theo $\mathbf{n}$, và trên đường thẳng đó chúng là các phép phản xạ qua hai điểm cách nhau $d$. Tích của chúng là phép dời một đoạn $2d$.
:::

Vậy mỗi phép quay là tích của hai phép phản xạ, qua hai mặt phẳng bất kỳ đi qua trục của nó và hợp với nhau một góc bằng nửa góc quay. Điều này giải thích sự kiện ở đầu mục. Cho $A$ và $A'$ là các phép quay quanh các trục đi qua $0$, và cho $\Pi$ là một mặt phẳng chứa cả hai trục. Viết $A' = \sigma_\Pi \sigma_{\Pi_1}$ và $A = \sigma_{\Pi_2} \sigma_\Pi$, với $\Pi_1$ đi qua trục của $A'$ và $\Pi_2$ đi qua trục của $A$. Khi đó $AA' = \sigma_{\Pi_2} \sigma_\Pi \sigma_\Pi \sigma_{\Pi_1} = \sigma_{\Pi_2} \sigma_{\Pi_1}$. Các mặt phẳng $\Pi_1$ và $\Pi_2$ đi qua $0$, nên $AA'$ là một phép quay quanh giao tuyến của chúng.

## Phân loại

::: theorem thm:isp-classification (Phân loại các phép đẳng cự của không gian) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi phép đẳng cự thuận của không gian là ánh xạ đồng nhất, một phép tịnh tiến, một phép quay quanh một đường thẳng hoặc một phép xoắn vít. Mỗi phép đẳng cự nghịch là một phép phản xạ qua một mặt phẳng, một phép đối xứng trượt hoặc một phép quay phản xạ.
:::

::: proof
Cho $f(x) = Ax + b$. Trước hết cho $A$ thuận. Nếu $A = I$ thì $f$ là ánh xạ đồng nhất hoặc một phép tịnh tiến. Nếu không, $A = R_{\mathbf{u}, \theta}$ với $\theta \ne 0$ theo @thm:isp-euler. Viết $b = t\mathbf{u} + b_\perp$ với $b_\perp$ thuộc $\mathbf{u}^\perp$. Trên $\mathbf{u}^\perp$ ánh xạ $I - A$ khả nghịch, nên có $c$ thuộc $\mathbf{u}^\perp$ với $c - Ac = b_\perp$. Khi đó
$$f(x) = A(x - c) + c + t\mathbf{u}.$$
Ánh xạ $x \mapsto A(x - c) + c$ là phép quay quanh đường thẳng đi qua $c$ theo phương $\mathbf{u}$. Nếu $t = 0$ thì đây là $f$; nếu $t \ne 0$ thì $f$ là phép quay này tiếp theo là phép tịnh tiến theo $t\mathbf{u}$ dọc theo trục, tức là một phép xoắn vít.

Bây giờ cho $A$ nghịch. Khi đó $-A$ thuộc $SO(3)$, nên $-A = R_{\mathbf{u}, \alpha}$ theo @thm:isp-euler, và $A = R_{\mathbf{u}, \alpha + \pi} M$, trong đó $M$ là ma trận phản xạ $I - 2\mathbf{u}\mathbf{u}^{\mathsf{T}}$ qua mặt phẳng $\mathbf{u}^\perp$. Đặt $\theta = \alpha + \pi$. Nếu $\theta \equiv 0$ thì $A = M$ giữ cố định mặt phẳng $\mathbf{u}^\perp$. Viết $b = t\mathbf{u} + b_\perp$. Ánh xạ $x \mapsto Mx + t\mathbf{u}$ là phép phản xạ qua mặt phẳng $\mathbf{u} \cdot x = t/2$, nên $f$ là một phép phản xạ nếu $b_\perp = 0$ và là một phép đối xứng trượt trong trường hợp còn lại. Nếu $\theta \not\equiv 0$, các trị riêng của $A$ là $-1$ và $e^{\pm i\theta}$, nên $I - A$ khả nghịch, và $f$ có một điểm bất động duy nhất $c$ với $c - Ac = b$. Khi đó $f(x) = A(x - c) + c$ là phép quay một góc $\theta$ quanh đường thẳng đi qua $c$ theo phương $\mathbf{u}$, tiếp theo là phép phản xạ qua mặt phẳng đi qua $c$ vuông góc với đường thẳng đó.
:::

Định lý cho biết số phép phản xạ mà mỗi loại cần. Theo @prop:isp-two-reflections, tích của hai phép phản xạ là một phép quay hoặc một phép tịnh tiến. Một phép xoắn vít không có điểm bất động và không phải là phép tịnh tiến, nên nó cần bốn phép phản xạ. Một phép đối xứng trượt và một phép quay phản xạ không phải là phép phản xạ, nên chúng cần ba.

::: check chk:isp-rotations
1. Tìm trục và góc của ma trận có các hàng $(0, -1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$.
2. Một ma trận thuộc $SO(3)$ có vết $-1$. Góc của nó bằng bao nhiêu, và bình phương của nó là gì?
3. Ánh xạ $(x, y, z) \mapsto (-y, x, z + 1)$ là một phép quay hay một phép xoắn vít?
:::
