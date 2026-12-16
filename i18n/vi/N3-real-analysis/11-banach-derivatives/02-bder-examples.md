---
title: Đạo hàm của tích phân và của phép chồng chất
source: content/N3-real-analysis/11-banach-derivatives/02-bder-examples.md
source_hash: "331dde0e"
translator: agent
reviewed_by: ""
---

Các ánh xạ của giải tích thường biến hàm thành số hoặc thành hàm. Trong mục này ta lấy đạo hàm ba ánh xạ như vậy trên các không gian hàm liên tục: một tích phân của bình phương, ánh xạ $f \mapsto g \circ f$, và năng lượng của một đường cong. Trong mỗi trường hợp, ta đoán đạo hàm từ một khai triển hình thức, rồi chặn phần dư.

## Tích phân của một bình phương

::: example ex:bder-square-integral (Tích phân của một bình phương)
Đặt $F(f) = \int_0^1 f(x)^2 \, dx$ trên $C[0, 1]$ với chuẩn max. Khai triển bình phương:
$$ F(f + h) - F(f) = 2 \int_0^1 f h \, dx + \int_0^1 h^2 \, dx . $$
Ánh xạ $A h = 2 \int_0^1 f h$ tuyến tính, và $|A h| \le 2 \lVert f \rVert_\infty \lVert h \rVert_\infty$. Phần dư là $\int_0^1 h^2 \le \lVert h \rVert_\infty^2$, tức là $o(\lVert h \rVert_\infty)$. Vậy $DF(f) h = 2 \int_0^1 f h$.
:::

Cùng phép tính đó dùng được với chuẩn $L^2$ $\lVert h \rVert_2 = (\int_0^1 h^2)^{1/2}$ trên $C[0, 1]$. Khi đó $|A h| \le 2 \lVert f \rVert_2 \lVert h \rVert_2$ theo bất đẳng thức Cauchy-Schwarz, và phần dư là $\lVert h \rVert_2^2$.

## Toán tử chồng chất

Cho $g \colon \mathbb{R} \to \mathbb{R}$ là một hàm. [Toán tử chồng chất]{.idx} $N$ của $g$ biến một hàm $f$ thành $N(f) = g \circ f$. Với $g(t) = t^2$, đó là phép bình phương $f \mapsto f^2$ của @ex:bder-linear-bilinear, và với $g = \sin$, đó là $f \mapsto \sin \circ f$. Phỏng đoán hình thức cho đạo hàm là phép nhân với $g' \circ f$.

::: proposition prop:bder-superposition (Phép chồng chất trên các hàm liên tục)
Cho $g \colon \mathbb{R} \to \mathbb{R}$ có đạo hàm liên tục. Khi đó $N(f) = g \circ f$ khả vi trên $C[a, b]$ với chuẩn max, và
$$ DN(f) h = (g' \circ f) \, h . $$ {#eq:bder-superposition}
:::

::: proof
Cố định $f$ và đặt $R = \lVert f \rVert_\infty + 1$. Hàm $g'$ liên tục đều trên $[-R, R]$ theo @thm:mcont-heine-cantor. Vậy với $\varepsilon > 0$ có $\delta \in (0, 1)$ với $|g'(s) - g'(t)| \le \varepsilon$ khi $s, t \in [-R, R]$ và $|s - t| \le \delta$. Cho $\lVert h \rVert_\infty \le \delta$, và cố định $x \in [a, b]$. Theo @thm:mean-value có $\xi$ nằm giữa $f(x)$ và $f(x) + h(x)$ với
$$ g(f(x) + h(x)) - g(f(x)) - g'(f(x)) h(x) = \big( g'(\xi) - g'(f(x)) \big) h(x) . $$
Cả $\xi$ và $f(x)$ đều nằm trong $[-R, R]$, và $|\xi - f(x)| \le \delta$. Vậy vế trái có giá trị tuyệt đối nhiều nhất là $\varepsilon \lVert h \rVert_\infty$. Cận này đúng với mọi $x$, nên phần dư có chuẩn max nhiều nhất là $\varepsilon \lVert h \rVert_\infty$. Ánh xạ $h \mapsto (g' \circ f) h$ tuyến tính, với chuẩn nhiều nhất là $\lVert g' \circ f \rVert_\infty$.
:::

Chứng minh cần chuẩn max. Nó chặn phần dư tại mỗi điểm bởi $\varepsilon \lvert h(x) \rvert$ chỉ khi $\lvert h(x) \rvert \le \delta$ tại mỗi điểm, và một chuẩn $L^1$ nhỏ không cho điều này.

::: pitfall
Với chuẩn $L^1$ $\lVert h \rVert_1 = \int_0^1 |h|$ trên $C[0, 1]$, ánh xạ $f \mapsto \sin \circ f$ không khả vi tại $f = 0$. Một hàm lều $h$ cao và hẹp, với chiều cao $\pi$, có chuẩn $L^1$ nhỏ, nhưng $\sin \circ h - h$ không nhỏ so với $h$. Chi tiết nằm trong @exr:bder-superposition-l1. Một toán tử chồng chất trên $L^1$ chỉ khả vi khi $g$ là hàm affine.
:::

## Năng lượng của một đường cong

Cho $C^1([0, 1], \mathbb{R}^n)$ là không gian các đường cong $\gamma$ có đạo hàm liên tục, với chuẩn $\lVert \gamma \rVert_{C^1} = \lVert \gamma \rVert_\infty + \lVert \gamma' \rVert_\infty$. Ở đây $\lVert \gamma \rVert_\infty = \max_t |\gamma(t)|$ với chuẩn Euclid trên $\mathbb{R}^n$. Không gian này đầy đủ theo @prop:nsp-derivative-limit, áp dụng cho mỗi tọa độ.

::: example ex:bder-energy (Năng lượng của một đường cong)
Năng lượng của một đường cong là $E(\gamma) = \frac12 \int_0^1 |\gamma'(t)|^2 \, dt$. Khai triển bình phương:
$$ E(\gamma + h) - E(\gamma) = \int_0^1 \gamma' \cdot h' \, dt + \frac12 \int_0^1 |h'|^2 \, dt . $$
Số hạng thứ nhất tuyến tính theo $h$ và có giá trị tuyệt đối nhiều nhất là $\lVert \gamma' \rVert_\infty \lVert h \rVert_{C^1}$. Số hạng thứ hai nhiều nhất là $\frac12 \lVert h \rVert_{C^1}^2$. Vậy $DE(\gamma) h = \int_0^1 \gamma' \cdot h' \, dt$.
:::

Năng lượng không khả vi trên $C([0, 1], \mathbb{R}^n)$ với chuẩn max, vì nó không được định nghĩa ở đó. Việc chọn không gian là một phần của bài toán. Một điểm mà tại đó đạo hàm bằng không là một [điểm tới hạn]{.idx}. Với các đường cong có đầu mút cố định, đạo hàm tác động lên các hướng $h$ với $h(0) = h(1) = 0$, vì $\gamma + h$ phải có cùng các đầu mút.

::: proposition prop:bder-energy-critical (Các đường cong tới hạn là đoạn thẳng)
Cho $\gamma \in C^1([0, 1], \mathbb{R}^n)$ thỏa mãn $\int_0^1 \gamma' \cdot h' \, dt = 0$ với mỗi $h \in C^1([0, 1], \mathbb{R}^n)$ có $h(0) = h(1) = 0$. Khi đó $\gamma'$ là hằng, và $\gamma$ là đoạn thẳng $\gamma(t) = \gamma(0) + t (\gamma(1) - \gamma(0))$.
:::

::: proof
Đặt $c = \int_0^1 \gamma' \, dt = \gamma(1) - \gamma(0)$, và đặt $h(t) = \int_0^t (\gamma'(s) - c) \, ds$. Khi đó $h$ thuộc lớp $C^1$, $h(0) = 0$ và $h(1) = c - c = 0$. Theo giả thiết,
$$ 0 = \int_0^1 \gamma' \cdot (\gamma' - c) \, dt = \int_0^1 |\gamma' - c|^2 \, dt + c \cdot \int_0^1 (\gamma' - c) \, dt = \int_0^1 |\gamma' - c|^2 \, dt . $$
Hàm dưới dấu tích phân liên tục và không âm, nên nó bằng không, và $\gamma' = c$ trên $[0, 1]$.
:::

Đây là ví dụ đầu tiên của phép tính biến phân. Đoạn thẳng cũng có năng lượng nhỏ nhất trong số các đường cong có cùng các đầu mút: bất đẳng thức Cauchy-Schwarz cho $|\gamma(1) - \gamma(0)|^2 \le \int_0^1 |\gamma'|^2$, với dấu bằng xảy ra cho đoạn thẳng.

::: check chk:bder-examples
1. Tìm đạo hàm của $F(f) = \int_0^1 f(x)^3 \, dx$ trên $C[0, 1]$.
2. Đặt $N(f) = e^f$ trên $C[0, 1]$. Viết $DN(0)$.
3. Chứng minh rằng năng lượng $E$ là một ánh xạ bậc hai: $E(\gamma) = q(\gamma, \gamma)$ với một ánh xạ song tuyến tính bị chặn $q$. Dùng @eq:bder-bilinear để tìm lại $DE$.
:::
