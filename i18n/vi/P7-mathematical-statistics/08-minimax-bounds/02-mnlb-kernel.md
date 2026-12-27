---
title: "Ước lượng mật độ hạch"
source: content/P7-mathematical-statistics/08-minimax-bounds/02-mnlb-kernel.md
source_hash: "3ebace02"
translator: agent
reviewed_by: ""
---

Khi chọn độ rộng băng, ta đánh đổi độ chệch lấy phương sai. Tổng của hai phần này có thể nhỏ đến mức nào còn phụ thuộc vào độ trơn của mật độ.

## Một lớp hàm trơn

::: definition def:mnlb-holder (Lớp Hölder)
Cho $\beta > 0$ và $L > 0$, và gọi $l$ là số nguyên lớn nhất nhỏ hơn $\beta$ (không bằng $\beta$). **Lớp Hölder** $\Sigma(\beta, L)$ trên một khoảng $I$ là tập tất cả các hàm $g$ trên $I$ có đạo hàm $g^{(l)}$ cấp $l$ tồn tại và thỏa mãn
$$ \lvert g^{(l)}(x) - g^{(l)}(y) \rvert \le L \lvert x - y \rvert^{\beta - l} , \qquad x, y \in I . $$ {#eq:mnlb-holder}
Gọi $\mathcal{P}(\beta, L)$ là tập tất cả các mật độ xác suất trên $\mathbb{R}$ thuộc $\Sigma(\beta, L)$.
:::

Với $\beta = 1$ ta có $l = 0$, và lớp này gồm các hàm có hằng số Lipschitz $L$. Với $\beta = 2$ ta có $l = 1$, và đạo hàm $g'$ có hằng số Lipschitz $L$. Mỗi hàm với $\lvert g'' \rvert \le L$ đều thuộc lớp này. Ở đây $g^{(0)} = g$.

Với $x, x + u \in I$, sai số của công thức Taylor thỏa mãn
$$ \Big\lvert g(x + u) - \sum_{j=0}^{l} \frac{g^{(j)}(x)}{j!} u^j \Big\rvert \le \frac{L}{l!} \lvert u \rvert^\beta . $$ {#eq:mnlb-taylor}
Với $l = 0$, đây chính là định nghĩa. Với $l \ge 1$, số hạng cuối của công thức Taylor có các số hạng đến cấp $l - 1$ là $g^{(l)}(\xi) u^l / l!$ với một điểm $\xi$ nằm giữa $x$ và $x + u$, và $\lvert g^{(l)}(\xi) - g^{(l)}(x) \rvert \le L \lvert u \rvert^{\beta - l}$.

## Các hạch khử được nhiều độ chệch hơn

Từ đây về sau, một hạch là một hàm khả tích $K$ trên $\mathbb{R}$ với $\int K = 1$. Hàm này có thể nhận giá trị âm. Ta viết
$$ \hat f_h(x) = \frac{1}{nh} \sum_{i=1}^n K \Big( \frac{X_i - x}{h} \Big) . $$ {#eq:mnlb-kernel-estimate}
Với một hạch đối xứng, đây là công thức của P2.

Hạch $K$ là một **hạch bậc $m$** nếu $\int \lvert u \rvert^m \lvert K(u) \rvert \, du < \infty$ và
$$ \int u^j K(u) \, du = 0 , \qquad j = 1, \ldots, m - 1 . $$ {#eq:mnlb-order}
Một số sách gọi đây là bậc $m - 1$. Một mật độ đối xứng có phương sai hữu hạn có bậc $2$.

::: proposition prop:mnlb-kernels (Hạch của mỗi bậc) {lean="none: Mathlib không có hạch với các moment bằng 0"}
Với mỗi $m \ge 1$ có một hạch bậc $m$ bị chặn và bằng $0$ ở ngoài $[-1, 1]$. Với $m \ge 3$, mỗi hạch bậc $m$ đều âm trên một tập có độ dài dương.
:::

::: proof
Gọi $\varphi_0, \ldots, \varphi_{m-1}$ là các đa thức có bậc $0, \ldots, m - 1$ và trực chuẩn trong $L^2[-1, 1]$. Quá trình Gram-Schmidt cho ta các đa thức này. Đặt
$$ K(u) = \sum_{k=0}^{m-1} \varphi_k(0) \, \varphi_k(u) \quad \text{với } \lvert u \rvert \le 1 , \qquad K(u) = 0 \quad \text{ở ngoài.} $$ {#eq:mnlb-legendre}
Một đa thức $q$ có bậc nhỏ hơn $m$ là tổng các hình chiếu của nó, $q = \sum_k \big( \int_{-1}^1 q \varphi_k \big) \varphi_k$. Vậy $\int q K = \sum_k \varphi_k(0) \int_{-1}^1 q \varphi_k = q(0)$. Với $q = 1$, đây là $\int K = 1$, và với $q = u^j$, $1 \le j < m$, đây là @eq:mnlb-order.

Cho $m \ge 3$. Khi đó $\int u^2 K(u) \, du = 0$. Nếu $K \ge 0$ hầu khắp nơi thì $K = 0$ hầu khắp nơi, và $\int K = 1$ không đúng.
:::

::: example ex:mnlb-order-four (Một hạch bậc 4)
Với $m = 3$, hằng số $\varphi_0^2 = \frac12$ và đa thức $\varphi_2(u) = \sqrt{\frac52} \cdot \frac{3 u^2 - 1}{2}$, cùng với $\varphi_1(0) = 0$, cho
$$ K(u) = \frac12 - \frac58 (3 u^2 - 1) = \frac{9 - 15 u^2}{8} , \qquad \lvert u \rvert \le 1 . $$
Theo tính đối xứng, moment bậc ba cũng bằng $0$, nên hạch này có bậc $4$. Hạch $\frac{15}{32} (1 - u^2)(3 - 7 u^2)$ cũng có bậc $4$, và nó không có bước nhảy (@fig:mnlb-kernels). Với $1000$ quan sát chuẩn và độ rộng băng tốt nhất $1.53$ của hạch thứ hai này, sai số bình phương tích phân trung bình là $0.00066$. Hạch $\frac34 (1 - u^2)$ bậc $2$ tốt nhất cũng chỉ đạt $0.00098$.
:::

::: figure fig:mnlb-kernels {fig=p7-mnlb-kernels width=0.95 panels=2}
Hai hạch và các ước lượng tương ứng. (a) Hạch $\frac34 (1 - u^2)$ bậc $2$ (nét đứt) và hạch $\frac{15}{32}(1 - u^2)(3 - 7u^2)$ bậc $4$ (nét liền). Hạch bậc $4$ âm ở gần hai đầu mút của khoảng. (b) Kỳ vọng $E \hat f_h$ của cả hai ước lượng với độ rộng băng $h = 1.5$, và mật độ chuẩn (đường chấm). Kỳ vọng ứng với bậc $4$ (nét liền) bám sát mật độ hơn kỳ vọng ứng với bậc $2$ (nét đứt).
:::

Một ước lượng với hạch như vậy có thể âm tại một số điểm. Vì $f \ge 0$, khi đó phần dương của ước lượng gần $f(x)$ hơn.

::: lemma lem:mnlb-bounded (Các mật độ trong lớp đều bị chặn) {lean="none: Mathlib không có ước lượng hạch của mật độ"}
Có một số $F$ chỉ phụ thuộc vào $\beta$ và $L$ sao cho $f(x) \le F$ với mọi $f \in \mathcal{P}(\beta, L)$ và mọi $x$.
:::

::: proof
Gọi $K$ là hạch bậc $l + 1$ trong @prop:mnlb-kernels. Theo @eq:mnlb-order và @eq:mnlb-taylor, $\big\lvert \int K(u) \big( f(x + u) - f(x) \big) \, du \big\rvert \le \frac{L}{l!} \int \lvert u \rvert^\beta \lvert K \rvert$. Mặt khác, $\int K(u) f(x + u) \, du \le \sup \lvert K \rvert$, vì $f$ là một mật độ. Vậy $f(x) \le \sup \lvert K \rvert + \frac{L}{l!} \int \lvert u \rvert^\beta \lvert K \rvert$.
:::

## Tốc độ của một ước lượng hạch

::: theorem thm:mnlb-kernel-upper (Cận trên tại một điểm) {lean="none: Mathlib không có ước lượng hạch của mật độ"}
Cho $K$ là một hạch có bậc $m \ge \beta$ với $\int K^2 < \infty$, và cho $X_1, \ldots, X_n$ độc lập với mật độ $f \in \mathcal{P}(\beta, L)$. Khi đó với mỗi $h > 0$ và mỗi $x$
$$ E \big( \hat f_h(x) - f(x) \big)^2 \le A^2 h^{2\beta} + \frac{B}{nh} , $$ {#eq:mnlb-bias-variance}
trong đó $A = \frac{L}{l!} \int \lvert u \rvert^\beta \lvert K \rvert$ và $B = F \int K^2$ chỉ phụ thuộc vào $\beta$, $L$ và $K$. Với $h = n^{-1/(2\beta + 1)}$, ta được
$$ \sup_{f \in \mathcal{P}(\beta, L)} \, \sup_{x \in \mathbb{R}} \, E \big( \hat f_h(x) - f(x) \big)^2 \le (A^2 + B) \, n^{-2\beta/(2\beta + 1)} . $$ {#eq:mnlb-upper-rate}
:::

::: proof
*Độ chệch.* Phép đổi biến $z = x + h u$ cho $E \hat f_h(x) = \frac1h \int K \big( \frac{z - x}{h} \big) f(z) \, dz = \int K(u) f(x + hu) \, du$. Vì $l \le m - 1$, các moment bậc $1, \ldots, l$ của $K$ bằng $0$. Vậy ta có thể trừ đi đa thức Taylor; tích của đa thức này với $K$ có tích phân bằng $f(x)$. Theo @eq:mnlb-taylor
$$ \lvert E \hat f_h(x) - f(x) \rvert \le \int \lvert K(u) \rvert \, \frac{L}{l!} \lvert h u \rvert^\beta \, du = A h^\beta . $$
Tích phân này hữu hạn vì $\lvert u \rvert^\beta \le 1 + \lvert u \rvert^m$.

*Phương sai.* Ước lượng này là trung bình của $n$ số hạng độc lập có cùng phân phối. Vậy
$$ \operatorname{Var} \hat f_h(x) \le \frac{1}{n h^2} E K \Big( \frac{X_1 - x}{h} \Big)^2 = \frac{1}{nh} \int K(u)^2 f(x + hu) \, du \le \frac{F \int K^2}{nh} . $$
Với $h = n^{-1/(2\beta + 1)}$, cả $h^{2\beta}$ và $\frac{1}{nh}$ đều bằng $n^{-2\beta/(2\beta + 1)}$.
:::

Với $\beta = 1$ tốc độ là $n^{-2/3}$, với $\beta = 2$ tốc độ là $n^{-4/5}$, và với $\beta$ lớn tốc độ đến gần $n^{-1}$. Nếu lấy tích phân của @eq:mnlb-upper-rate trên một khoảng bị chặn, ta được cùng tốc độ đó cho sai số tích phân. @fig:mnlb-bandwidths cho thấy ảnh hưởng của $h$.

::: figure fig:mnlb-bandwidths {fig=p7-mnlb-bandwidths width=0.95 panels=3}
Ba ước lượng từ cùng một mẫu với $n = 200$ và hạch chuẩn (nét liền), cùng với mật độ thật (nét đứt), một hỗn hợp của hai mật độ chuẩn. (a) Độ rộng băng $0.08$ quá nhỏ. (b) Độ rộng băng $0.35$ cho sai số nhỏ. (c) Độ rộng băng $1.2$ che mất hai đỉnh.
:::

## Hằng số cho một mật độ

::: proposition prop:mnlb-mise (Sai số tích phân của một mật độ) {lean="none: Mathlib không có ước lượng hạch của mật độ"}
Cho $K$ là một hạch bậc $2$ với $\int K^2 < \infty$ và $\kappa = \int u^2 K(u) \, du \neq 0$. Cho $f$ là một mật độ với $\int f^2 < \infty$ có đạo hàm $f'$ liên tục tuyệt đối với $0 < \int (f'')^2 < \infty$. Nếu $h \to 0$ và $nh \to \infty$ thì
$$ E \int (\hat f_h - f)^2 \, dx = \frac{\int K^2}{nh} + \frac{h^4}{4} \kappa^2 \int (f'')^2 \, dx + o \Big( \frac{1}{nh} + h^4 \Big) . $$ {#eq:mnlb-mise}
:::

::: proof
Tích phân của phương sai là $\frac{1}{nh} \int K^2 - \frac1n \int (E \hat f_h)^2$. Chuẩn của $E \hat f_h = \int K(u) f(\cdot + hu) \, du$ trong $L^2$ nhiều nhất bằng $\int \lvert K \rvert$ nhân với chuẩn của $f$, nên số hạng thứ hai là $O(\frac1n) = o(\frac{1}{nh})$.

Công thức Taylor với phần dư tích phân, cùng với $\int u K = 0$, cho độ chệch
$$ E \hat f_h(x) - f(x) = h^2 \int \!\! \int_0^1 K(u) u^2 (1 - t) f''(x + t h u) \, dt \, du . $$
Các phép tịnh tiến liên tục trong $L^2$, nên theo định lý hội tụ trội, tích phân kép tiến tới $\frac{\kappa}{2} f''$ trong $L^2$. Từ đó ta được số hạng thứ hai.
:::

Tổng của hai số hạng chính $\frac{R}{nh} + \frac{h^4 S}{4}$, với $R = \int K^2$ và $S = \kappa^2 \int (f'')^2$, nhỏ nhất tại
$$ h = \Big( \frac{R}{S n} \Big)^{1/5} , \qquad \text{với giá trị } \; \tfrac54 R^{4/5} S^{1/5} \, n^{-4/5} . $$ {#eq:mnlb-best-bandwidth}
Với hạch chuẩn và phân phối $N(\mu, \sigma^2)$ ta có $R = \frac{1}{2 \sqrt\pi}$ và $S = \frac{3}{8 \sqrt\pi \, \sigma^5}$. Vậy $h = \big( \frac43 \big)^{1/5} \sigma n^{-1/5}$, và $\big( \frac43 \big)^{1/5} = 1.0592$ là thừa số $1.06$ của quy tắc trong P2.

::: example ex:mnlb-exact-errors (Bao lâu thì đến giới hạn?)
Với $\sigma = 1$, hằng số trong @eq:mnlb-best-bandwidth là $0.3329$. Các sai số chính xác của bảng đầu tiên, nhân với $n^{4/5}$, là $0.2154$, $0.2586$ và $0.2865$ với $n = 100$, $1000$ và $10000$, và là $0.3215$ với $n = 10^7$. Vậy sự hội tụ về giới hạn rất chậm. Nhưng với $n = 100$, độ rộng băng $1.06 \, n^{-1/5}$ cho $0.00545$, còn độ rộng băng tốt nhất cho $0.00541$.
:::

::: check chk:mnlb-kernel
1. Hàm $\lvert x \rvert$ có thuộc một lớp $\Sigma(\beta, 1)$ trên $\mathbb{R}$ với $\beta = 1$ không? Còn với $\beta = 2$?
2. Với $\beta = \frac12$, @thm:mnlb-kernel-upper cho tốc độ nào, và hạch có bậc $m$ nào là đủ?
3. Tính $\int K^2$ cho hạch $\frac{9 - 15u^2}{8}$ mà không tính tích phân mới, bằng quy tắc $\int q K = q(0)$.
:::
