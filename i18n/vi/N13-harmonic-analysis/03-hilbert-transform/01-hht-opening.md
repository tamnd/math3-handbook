---
title: "Những cận nào có thể đúng?"
source: content/N13-harmonic-analysis/03-hilbert-transform/01-hht-opening.md
source_hash: "1464efed"
translator: agent
reviewed_by: ""
---

Với $f \in L^2(\mathbb{R})$, [[hilbert-transform|biến đổi Hilbert]] $Hf$ là hàm trong $L^2(\mathbb{R})$ thỏa mãn
$$ \widehat{Hf}(\xi) = -i \operatorname{sgn}(\xi) \, \hat f(\xi) . $$ {#eq:hht-symbol}
Hàm $-i \operatorname{sgn} \xi$, mà ta nhân với $\hat f$, là *ký hiệu* của $H$; N8 gọi nó là nhân tử. Theo @thm:plch-hilbert-unitary, $\lVert Hf \rVert_2 = \lVert f \rVert_2$, $H^2 = -I$, và $Hf$ thực khi $f$ thực. Sự kiện cuối cho $H \overline f = \overline{Hf}$. Cùng với nó, công thức $\langle Hf, g \rangle = - \langle f, Hg \rangle$ của N8 trở thành
$$ \int_{\mathbb{R}} (Hf) \, g \, dx = - \int_{\mathbb{R}} f \, (Hg) \, dx \qquad (f, g \in L^2(\mathbb{R})) . $$ {#eq:hht-transpose}

::: example ex:hht-pairs (Hai cặp)
1. Với $a < b$ ta có $H 1_{[a, b]}(x) = \frac1\pi \log \big| \frac{x - a}{x - b} \big|$, theo @exr:plch-hilbert-interval. Hàm này dương gần $b$ và âm gần $a$.
2. Biến đổi Hilbert của $\frac{1}{1 + x^2}$ là $\frac{x}{1 + x^2}$, theo ví dụ sau @thm:plch-hilbert-unitary. Hàm thứ nhất thuộc $L^1$. Hàm thứ hai thuộc $L^p$ với mỗi $p > 1$, nhưng nó không thuộc $L^1$.
:::

Ký hiệu $-i \operatorname{sgn} \xi$ không đổi nếu ta thay $\xi$ bởi $\xi / r$ với $r > 0$, và nó đổi dấu nếu ta thay $\xi$ bởi $-\xi$. Vậy
$$ H\big( f(r \, \cdot) \big)(x) = (Hf)(rx) , \qquad H\big( f(- \, \cdot) \big)(x) = -(Hf)(-x) , $$ {#eq:hht-symmetry}
và $H$ giao hoán với các phép tịnh tiến (@exr:hht-scaling). Ta hãy xét một cận $\lVert Hf \rVert_q \le C \lVert f \rVert_p$ với $f(rx)$ thay cho $f(x)$. Vế trái được nhân với $r^{-1/q}$ và vế phải được nhân với $r^{-1/p}$. Với $p \ne q$ ta có thể chọn $r$ sao cho cận đó sai. Vậy $q = p$ là trường hợp duy nhất.

Khối loại trừ $p = \infty$ và $p = 1$. Thật ra $Hf$ không bao giờ khả tích khi $f \in L^1$ và $\int f \ne 0$, theo @exr:hht-mean-zero, với mở rộng của $H$ lên $L^1$ trong @sec:hht-weak. Lý do vẫn là phần đuôi $\frac{1}{\pi x} \int f$.

Cho tới lúc này $H$ được định nghĩa trên $L^2(\mathbb{R})$. Cho $f \in L^p$. Tại hầu hết mọi $x$ mà $f(x) \ne 0$, tích phân $\frac1\pi \int \frac{f(y)}{x - y} \, dy$ không hội tụ tuyệt đối, nên nó không xác định $Hf$. Ta đi tiếp theo ba bước:

1. Cận $\lVert Hf \rVert_p \le C \lVert f \rVert_p$ trên $L^2 \cap L^p$ mở rộng $H$ lên $L^p$ với $1 < p < \infty$ (@sec:hht-riesz).
2. Một cận yếu trên $L^1 \cap L^2$ mở rộng $H$ lên $L^1$, bằng các giới hạn theo độ đo (@sec:hht-weak).
3. Với $1 \le p < \infty$ các tích phân bị cắt hội tụ về $Hf(x)$ với hầu hết mọi $x$ (@sec:hht-truncations).

::: check chk:hht-opening
1. Với những $x$ nào thì $H 1_{[0,1]}(x) = 0$?
2. Hàm $f$ thuộc $L^2(\mathbb{R})$ và $Hf = f$. Hàm $f$ là hàm nào?
3. Một toán tử tuyến tính $T$ thỏa mãn $T(f(r \, \cdot)) = r^{-1} (Tf)(r \, \cdot)$ với $r > 0$. Những số mũ nào có thể thỏa mãn $\lVert Tf \rVert_q \le C \lVert f \rVert_p$ với $f, Tf \neq 0$?
:::
