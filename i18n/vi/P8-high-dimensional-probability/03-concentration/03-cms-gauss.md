---
title: "Không gian Gauss"
source: content/P8-high-dimensional-probability/03-concentration/03-cms-gauss.md
source_hash: "dc5c73fd"
translator: agent
reviewed_by: ""
---

Không gian $\mathbb{R}^n$ với phân phối $\gamma^n$ của một vectơ Gauss chuẩn tắc được gọi là không gian Gauss. Với một hàm tuyến tính của $g$, ta đã biết phân phối. Với một hàm Lipschitz bất kỳ, chứng minh dùng tính bất biến của phân phối Gauss dưới các phép quay.

::: theorem thm:cms-gauss (Bất đẳng thức tập trung Gauss) {lean="none: Mathlib có định lý Fernique nhưng không có cận cho các hàm Lipschitz"}
Cho $f : \mathbb{R}^n \to \mathbb{R}$ là $L$-Lipschitz với $L > 0$. Khi đó $f(g)$ khả tích,
$$ \mathbb{E} \exp\big( \lambda (f(g) - \mathbb{E} f(g)) \big) \le e^{\pi^2 L^2 \lambda^2 / 8} \qquad (\lambda \in \mathbb{R}) , $$ {#eq:cms-gauss-mgf}
và với mọi $t \ge 0$
$$ \mathbb{P}\big( f(g) - \mathbb{E} f(g) \ge t \big) \le \exp\Big( -\frac{2t^2}{\pi^2 L^2} \Big) . $$ {#eq:cms-gauss}
:::

Đây là **bất đẳng thức tập trung Gauss**. Hàm $-f$ cũng là $L$-Lipschitz, nên đuôi dưới có cùng cận, và $\mathbb{P}(\lvert f(g) - \mathbb{E} f(g) \rvert \ge t) \le 2 \exp(-2t^2/(\pi^2L^2))$. Số chiều $n$ không xuất hiện trong cận. Hằng số $2/\pi^2 = 0.203$ không phải là hằng số tốt nhất: hàm tuyến tính $f(x) = x_1$ cho thấy không số nào lớn hơn $\frac12$ dùng được, và Chương 5 chứng minh định lý với $\frac12$.

## Chỉ cần xét các hàm trơn

Chứng minh dùng gradient của $f$, nhưng một hàm Lipschitz không có gradient tại mọi điểm. Vì vậy trước hết ta lấy trung bình của $f$ trên một đám mây Gauss nhỏ.

::: lemma lem:cms-smoothing (Làm trơn bằng phân phối Gauss) {lean="none: Mathlib có tích chập, nhưng không có phát biểu này"}
Cho $f : \mathbb{R}^n \to \mathbb{R}$ là $L$-Lipschitz, cho $\varepsilon > 0$, và đặt $f_\varepsilon(x) = \mathbb{E} f(x + \varepsilon g)$.

1. Hàm $f_\varepsilon$ hữu hạn, và có các đạo hàm riêng liên tục mọi cấp.
2. Hàm $f_\varepsilon$ là $L$-Lipschitz, nên $\lvert \nabla f_\varepsilon(x) \rvert \le L$ với mọi $x$.
3. Với mọi $x$, $\lvert f_\varepsilon(x) - f(x) \rvert \le \varepsilon L \, \mathbb{E} \lvert g \rvert \le \varepsilon L \sqrt n$.
:::

::: proof
Vì $\lvert f(x + \varepsilon g) - f(x) \rvert \le \varepsilon L \lvert g \rvert$ và $\mathbb{E} \lvert g \rvert \le (\mathbb{E} \lvert g \rvert^2)^{1/2} = \sqrt n$, kỳ vọng hữu hạn và phần 3 đúng. Với phần 2, $\lvert f_\varepsilon(x) - f_\varepsilon(y) \rvert \le \mathbb{E} \lvert f(x + \varepsilon g) - f(y + \varepsilon g) \rvert \le L \lvert x - y \rvert$. Khi gradient tồn tại, độ dài của nó là đạo hàm theo hướng lớn nhất, và mỗi đạo hàm theo hướng là giới hạn của các tỉ số sai phân có giá trị tuyệt đối không vượt quá $L$.

Với phần 1, ta chuyển biến $x$ vào mật độ $p(z) = (2\pi\varepsilon^2)^{-n/2} e^{-\lvert z \rvert^2/(2\varepsilon^2)}$, nên $f_\varepsilon(x) = \int f(y) \, p(y - x) \, dy$. Một đạo hàm riêng cấp bất kỳ của $p(y - x)$ theo $x$ có dạng $q(y - x) \, p(y - x)$ với một đa thức $q$. Cho $\lvert x \rvert < R$. Khi đó $\lvert y \rvert^2 \le 2\lvert y - x \rvert^2 + 2R^2$, nên giá trị tuyệt đối của đạo hàm này không vượt quá $C' (1 + \lvert y \rvert)^k e^{-\lvert y \rvert^2/(4\varepsilon^2)}$, trong đó $C'$ và $k$ không phụ thuộc vào $x$ và $y$. Tích của biểu thức này với $\lvert f(y) \rvert \le \lvert f(0) \rvert + L \lvert y \rvert$ khả tích. Vậy ta có thể lấy đạo hàm dưới dấu tích phân, lần lượt theo từng biến (@thm:mct-parameter-derivative). Các đạo hàm liên tục theo định lý hội tụ bị trội (@thm:mct-dominated).
:::

## Phép quay

Gọi $h$ là một bản sao độc lập của $g$. Ta so sánh $f(g)$ với $f(h)$ chứ không với kỳ vọng, dọc theo một đường đi từ $h$ đến $g$. Các điểm của đường đi thẳng có phân phối khác: điểm giữa $\frac12(g + h)$ có độ dài quá nhỏ. Phép quay một phần tư vòng
$$ g_\varphi = h \cos\varphi + g \sin\varphi , \qquad \dot g_\varphi = - h \sin\varphi + g \cos\varphi \qquad (0 \le \varphi \le \tfrac\pi2) $$ {#eq:cms-rotation}
giữ nguyên phân phối. Với mỗi $\varphi$ cố định, cặp $(g_\varphi, \dot g_\varphi)$ là ảnh của vectơ Gauss $(h, g)$ trong $\mathbb{R}^{2n}$ qua một ma trận trực giao. Vậy cặp này có cùng phân phối với $(h, g)$ (@prop:lind-gaussian-linear): điểm $g_\varphi$ và vận tốc $\dot g_\varphi$ là hai vectơ Gauss chuẩn tắc độc lập. @fig:cms-rotation cho thấy đường đi này với hai điểm của mặt phẳng.

::: figure fig:cms-rotation {fig=p8-cms-rotation width=0.72}
Hai điểm $h$ và $g$ trong mặt phẳng, đường đi $g_\varphi$ của @eq:cms-rotation từ $h$ đến $g$, và vận tốc $\dot g_\varphi$ tại $\varphi = 30^\circ$ (nhân với $\frac12$). Các đoạn màu xám nối $h$ và $g$ với gốc tọa độ. Đoạn nét đứt từ $h$ đến $g$ là đường đi thẳng. Điểm giữa của nó bằng $\frac1{\sqrt2}$ nhân với điểm $g_{45^\circ}$, và nằm trên đoạn nét đứt màu xám từ $0$ đến điểm này.
:::

::: proof (Chứng minh @thm:cms-gauss)
*Tính khả tích.* Vì $\lvert f(x) \rvert \le \lvert f(0) \rvert + L \sum \lvert x_i \rvert$ và $\mathbb{E} e^{a \lvert g_1 \rvert} \le 2e^{a^2/2}$, biến $e^{\lambda f(g)}$ khả tích với mỗi $\lambda$. Do đó $f(g)$ cũng khả tích.

*Bước 1: các hàm trơn.* Cho $f$ có các đạo hàm riêng liên tục và $\lvert \nabla f \rvert \le L$. Theo quy tắc dây chuyền
$$ f(g) - f(h) = \int_0^{\pi/2} \langle \nabla f(g_\varphi), \dot g_\varphi \rangle \, d\varphi . $$ {#eq:cms-path}
Độ đo $\frac2\pi d\varphi$ trên $[0, \frac\pi2]$ là một độ đo xác suất. Áp dụng bất đẳng thức Jensen (@prop:lsp-jensen) cho hàm mũ, ta được
$$ \exp\big( \lambda (f(g) - f(h)) \big) \le \frac2\pi \int_0^{\pi/2} \exp\Big( \frac{\pi\lambda}2 \langle \nabla f(g_\varphi), \dot g_\varphi \rangle \Big) \, d\varphi . $$
Lấy kỳ vọng và đổi chỗ kỳ vọng với tích phân (@thm:fub-tonelli). Với $\varphi$ cố định, hai vectơ $g_\varphi$ và $\dot g_\varphi$ độc lập. Với mỗi giá trị cố định $v$ của $\nabla f(g_\varphi)$, biến $\langle v, \dot g_\varphi \rangle$ có phân phối $N(0, \lvert v \rvert^2)$, và $\mathbb{E} \exp(\frac{\pi\lambda}2 \langle v, \dot g_\varphi \rangle) = e^{\pi^2\lambda^2 \lvert v \rvert^2/8} \le e^{\pi^2\lambda^2L^2/8}$. Vậy
$$ \mathbb{E} \exp\big( \lambda (f(g) - f(h)) \big) \le e^{\pi^2 L^2 \lambda^2/8} . $$ {#eq:cms-two-copies}

*Bước 2: từ bản sao đến kỳ vọng.* Do tính độc lập, vế trái là $\mathbb{E} e^{\lambda f(g)} \cdot \mathbb{E} e^{-\lambda f(h)}$. Theo bất đẳng thức Jensen, nhân tử thứ hai ít nhất là $e^{-\lambda \mathbb{E} f(h)} = e^{-\lambda \mathbb{E} f(g)}$. Từ đó suy ra @eq:cms-gauss-mgf cho $f$ trơn.

*Bước 3: mọi hàm Lipschitz.* Xét các hàm $f_\varepsilon$ của @lem:cms-smoothing. Chúng trơn với $\lvert \nabla f_\varepsilon \rvert \le L$, nên @eq:cms-gauss-mgf đúng với chúng. Vì $\lvert f_\varepsilon - f \rvert \le \varepsilon L \sqrt n$ ở mọi nơi, bất đẳng thức đó đúng với $f$ khi thêm nhân tử $e^{2 \lvert \lambda \rvert \varepsilon L \sqrt n}$ vào vế phải. Cho $\varepsilon \to 0$ với $n$ cố định.

*Bước 4: đuôi.* Theo cận Chernoff (@thm:chernoff-bound), xác suất trong @eq:cms-gauss không vượt quá $\exp(-\lambda t + \pi^2L^2\lambda^2/8)$ với mỗi $\lambda \ge 0$. Chọn $\lambda = 4t/(\pi^2L^2)$, ta được khẳng định cần chứng minh.
:::

Theo @thm:sgv-equivalence, định lý này cho biết $\lVert f(g) - \mathbb{E} f(g) \rVert_{\psi_2} \le CL$ (@exr:cms-psi2-lipschitz).

::: example ex:cms-maximum (Tọa độ lớn nhất)
Xét $f(x) = \max_i x_i$. Với mỗi $i$ ta có $x_i \le y_i + \lvert x - y \rvert \le f(y) + \lvert x - y \rvert$, nên $f$ là $1$-Lipschitz. Do đó $\mathbb{P}( \lvert f(g) - \mathbb{E} f(g) \rvert \ge t ) \le 2 e^{-2t^2/\pi^2}$ với mọi $n$. Kỳ vọng tăng như $\sqrt{2 \log n}$ (@prop:sgv-gaussian-maximum), còn các dao động vẫn bị chặn. Một phép tính tích phân số cho các độ lệch chuẩn $0.587$, $0.351$ và $0.248$ với $n = 10$, $1000$ và $10^6$. Các độ lệch chuẩn này thậm chí còn giảm. Định lý chỉ dùng hằng số Lipschitz, nên không thể phát hiện điều này.
:::

Lập luận đó cũng dùng được cho các biến phụ thuộc. Cho $X = Ag$ là một vectơ Gauss có kỳ vọng $0$ và đặt $\sigma^2 = \max_i \operatorname{Var}(X_i)$. Các hàng $a_i$ của $A$ có $\lvert a_i \rvert \le \sigma$, nên $x \mapsto \max_i \langle a_i, x \rangle$ là $\sigma$-Lipschitz. Nếu $\sigma > 0$ thì
$$ \mathbb{P}\big( \big\lvert \max_i X_i - \mathbb{E} \max_i X_i \big\rvert \ge t \big) \le 2 \exp\Big( -\frac{2t^2}{\pi^2\sigma^2} \Big) . $$ {#eq:cms-gaussian-maximum}
Chương 12 dùng định lý theo cách này cho cận trên đúng của các quá trình Gauss.

::: check chk:cms-gauss
1. Cho $A$ là một ma trận cỡ $n \times n$ với chuẩn toán tử $\lVert A \rVert$. Hằng số Lipschitz nhỏ nhất của $x \mapsto \lvert Ax \rvert$ là bao nhiêu?
2. Chứng minh dùng tính độc lập của $g$ và $h$ ở đâu?
3. Bước nào của chứng minh không còn đúng với đường đi thẳng $(1 - s) h + s g$?
:::
