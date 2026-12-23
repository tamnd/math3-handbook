---
title: "$L^2$ và định lý hình chiếu"
source: content/N6-measure/08-lp-spaces/07-lsp-hilbert.md
source_hash: "e176d0a0"
translator: agent
reviewed_by: ""
---

Hằng số $c$ nào gần $f(x) = x$ nhất trong $L^2[0, 1]$? Ta có $\lVert x - c \rVert_2^2 = \int_0^1 (x - c)^2 \, dx = \frac13 - c + c^2$, đại lượng này nhỏ nhất tại $c = \frac12$, giá trị trung bình của $f$. Sai số $x - \frac12$ có $\int_0^1 (x - \frac12) \cdot 1 \, dx = 0$: nó trực giao với các hằng số, như với chân đường vuông góc trong mặt phẳng. Mục này giải thích hình học đó.

## Tích trong của $L^2$

Với $f, g \in L^2(\mu)$, cận $|f g| \le \frac12 (f^2 + g^2)$ cho thấy $f g$ khả tích. Đặt
$$ \langle f, g \rangle = \int f g \, d\mu . $$
Đây là một tích trong trên $L^2(\mu)$ (@def:inner-product): nó đối xứng và tuyến tính, và $\langle f, f \rangle = \lVert f \rVert_2^2$ chỉ bằng $0$ với phần tử không của $L^2$. Bất đẳng thức Cauchy-Schwarz của nó $|\langle f, g \rangle| \le \lVert f \rVert_2 \lVert g \rVert_2$ là bất đẳng thức Hölder với $p = 2$.

Một **không gian Hilbert** là một không gian tích trong (@def:inner-product-space) đầy đủ với khoảng cách $\lVert x - y \rVert = \langle x - y, x - y \rangle^{1/2}$. Theo @thm:lsp-riesz-fischer, $L^2(\mu)$ là một không gian Hilbert. Các không gian $\ell^2$, từ độ đo đếm trên $\mathbb{N}$, và $\mathbb{R}^n$ với tích vô hướng cũng vậy.

Khai triển $\langle x \pm y, x \pm y \rangle$ cho đẳng thức hình bình hành
$$ \lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 . $$ {#eq:lsp-parallelogram}
Với $p \ne 2$ chuẩn $\lVert \cdot \rVert_p$ không thỏa luật này ngay khi có hai tập rời nhau có độ đo dương hữu hạn. Với $f = \mathbf{1}_{[0, 1]}$ và $g = \mathbf{1}_{[1, 2]}$ trong $L^1(\mathbb{R})$, vế trái là $2^2 + 2^2 = 8$ và vế phải là $2 + 2 = 4$. Vậy chuẩn của $L^1$ không đến từ tích trong nào.

## Điểm gần nhất

Một tập $C$ là lồi khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó. @fig:lsp-projection cho thấy một điểm $x$ và điểm gần nhất với nó trong một tập lồi đóng của mặt phẳng.

::: figure fig:lsp-projection {fig=n6-lsp-projection width=0.6}
Một tập lồi đóng $C$ của mặt phẳng, một điểm $x$ bên ngoài nó, và điểm $y_0$ của $C$ gần $x$ nhất. Với mọi $y \in C$, góc tại $y_0$ giữa $x - y_0$ và $y - y_0$ ít nhất là một góc vuông. Cung nét đứt là đường tròn tâm $x$ đi qua $y_0$, và $C$ nằm bên ngoài nó.
:::

::: theorem thm:lsp-projection (Định lý hình chiếu)
Cho $H$ là một không gian Hilbert, $C \subseteq H$ là một tập lồi đóng khác rỗng và $x \in H$.

1. Có đúng một $y_0 \in C$ với $\lVert x - y_0 \rVert = \inf_{y \in C} \lVert x - y \rVert$.
2. Nó là điểm duy nhất của $C$ với $\langle x - y_0, y - y_0 \rangle \le 0$ cho mọi $y \in C$.
3. Nếu $C$ là một không gian con đóng $M$, thì $y_0$ là điểm duy nhất của $M$ với $x - y_0 \in M^{\perp}$, trong đó $M^\perp = \{ z \in H : \langle z, u \rangle = 0 \text{ với mọi } u \in M \}$.
:::

::: proof
1. Cho $d$ là cận dưới đúng, và chọn $y_n \in C$ với $\lVert x - y_n \rVert^2 < d^2 + \frac1n$. Áp dụng @eq:lsp-parallelogram cho $x - y_n$ và $x - y_m$. Trung điểm $\frac12 (y_n + y_m)$ thuộc $C$, nên $\lVert x - \frac12 (y_n + y_m) \rVert \ge d$, và
$$ \lVert y_n - y_m \rVert^2 = 2 \lVert x - y_n \rVert^2 + 2 \lVert x - y_m \rVert^2 - 4 \big\lVert x - \tfrac12 (y_n + y_m) \big\rVert^2 < \tfrac2n + \tfrac2m . $$
Vậy $(y_n)$ là một dãy Cauchy. Nó hội tụ, vì $H$ đầy đủ, về một $y_0 \in C$ nào đó, vì $C$ đóng, và $\lVert x - y_0 \rVert = d$. Nếu $y_0'$ là một điểm gần nhất khác, cùng đẳng thức đó với $y_0$ và $y_0'$ thay cho $y_n$ và $y_m$ cho $\lVert y_0 - y_0' \rVert^2 \le 0$.
2. Cho $y \in C$ và $0 < t \le 1$. Điểm $y_0 + t (y - y_0)$ thuộc $C$, nên khoảng cách của nó đến $x$ ít nhất là $d$:
$$ \lVert x - y_0 \rVert^2 - 2t \langle x - y_0, y - y_0 \rangle + t^2 \lVert y - y_0 \rVert^2 \ge \lVert x - y_0 \rVert^2 . $$
Chia cho $t$ và cho $t \to 0$. Ngược lại, nếu $z \in C$ có $\langle x - z, y - z \rangle \le 0$ với mọi $y \in C$, thì $\lVert x - y \rVert^2 = \lVert x - z \rVert^2 - 2 \langle x - z, y - z \rangle + \lVert y - z \rVert^2 \ge \lVert x - z \rVert^2$, nên $z$ là điểm gần nhất.
3. Với $C = M$, các điểm $y = y_0 \pm u$ với $u \in M$ thuộc $M$, và phần 2 cho $\langle x - y_0, u \rangle = 0$.
:::

Trong phần 3, $y_0$ là hình chiếu trực giao của $x$ lên $M$, và $x = y_0 + (x - y_0)$ viết $x$ thành một vectơ của $M$ cộng một vectơ của $M^\perp$. Trong ví dụ đầu tiên, $M$ là đường thẳng các hằng số và $y_0 = \frac12$.

## Các phiếm hàm tuyến tính trên $L^2$

Cố định $g \in L^2$. Khi đó $\Lambda f = \langle f, g \rangle$ tuyến tính theo $f$, và $|\Lambda f| \le \lVert g \rVert_2 \lVert f \rVert_2$. Chẳng hạn, $\Lambda f = \int_0^{1/2} f$ trên $L^2[0, 1]$ đến từ $g = \mathbf{1}_{[0, 1/2]}$. Mọi phiếm hàm tuyến tính bị chặn đều xuất hiện theo cách này.

::: proposition prop:lsp-l2-functional (Biểu diễn Riesz trên $L^2$)
Cho $H$ là một không gian Hilbert, và cho $\Lambda : H \to \mathbb{R}$ tuyến tính với $|\Lambda x| \le A \lVert x \rVert$ với mọi $x$. Khi đó có đúng một $g \in H$ với $\Lambda x = \langle x, g \rangle$ với mọi $x \in H$. Với $H = L^2(\mu)$ điều này nói rằng $\Lambda f = \int f g \, d\mu$.
:::

::: proof
Nếu $\Lambda = 0$, lấy $g = 0$. Ngược lại hạt nhân $M = \{\Lambda = 0\}$ là một không gian con đóng, vì $\Lambda$ liên tục, và $M \ne H$. Lấy $x_1 \notin M$, và cho $y_0$ là hình chiếu của nó lên $M$ (@thm:lsp-projection). Khi đó $z = x_1 - y_0$ trực giao với $M$, và $z \notin M$, nên $\Lambda z \ne 0$. Với mọi $x$, vectơ $x - \frac{\Lambda x}{\Lambda z} z$ thuộc $M$, nên nó trực giao với $z$:
$$ \langle x, z \rangle = \frac{\Lambda x}{\Lambda z} \lVert z \rVert^2 , \qquad \text{tức là} \qquad \Lambda x = \Big\langle x, \frac{\Lambda z}{\lVert z \rVert^2} z \Big\rangle . $$
Nếu $g$ và $g'$ đều thỏa, thì $\langle x, g - g' \rangle = 0$ với mọi $x$. Lấy $x = g - g'$.
:::

Đây là **biểu diễn Riesz của phiếm hàm trên $L^2$**. Chương 9 dùng nó để dựng mật độ của các độ đo.

::: check chk:lsp-hilbert
1. Tìm hằng số gần $x^2$ nhất trong $L^2[0, 1]$, và khoảng cách.
2. Kiểm tra rằng @eq:lsp-parallelogram không đúng với $x = (1, 0)$ và $y = (0, 1)$ với chuẩn $\lVert \cdot \rVert_\infty$ của $\mathbb{R}^2$.
3. Hàm $g$ nào biểu diễn $\Lambda f = \int_0^1 x f(x) \, dx$ trên $L^2[0, 1]$? Tìm $A$ tốt nhất cho $\Lambda$ này.
:::
