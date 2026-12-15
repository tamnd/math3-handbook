---
title: Tích phân Gauss
source: content/N1-calculus/12-techniques/06-tech-gaussian.md
source_hash: "5a4a44b4"
translator: agent
reviewed_by: ""
---

Đường cong hình chuông $y = e^{-x^2}$ là hình dạng của phân phối chuẩn trong xác suất. Các nguyên hàm của nó không có công thức, như @sec:tech-table đã nói. Thế nhưng toàn bộ diện tích nằm dưới nó lại có dạng đóng: đó là $\sqrt \pi$. @fig:tech-gaussian cho thấy diện tích này. Chứng minh thông thường bình phương tích phân rồi chuyển sang tọa độ cực trong mặt phẳng, và điều đó cần tích phân hai biến. Ta đưa ra một chứng minh chỉ với một biến. Chứng minh dùng một tích phân phụ thuộc vào một tham số $t$, và lấy đạo hàm nó theo $t$.

::: figure fig:tech-gaussian {fig=n1-gaussian width=0.9}
Đường cong hình chuông $y = e^{-x^2}$ trên $[-3, 3]$, với miền nằm dưới nó được tô bóng. Toàn bộ diện tích là $\sqrt \pi \approx 1.77245$. Phần trên $[-3, 3]$ khoảng $1.77241$, nên hai đuôi bên ngoài $\pm 3$ thêm vào ít hơn $10^{-4}$. Đường cong nét đứt $e^{-x}$ nằm trên đường cong hình chuông khi $x \ge 1$ và chặn đuôi bên phải.
:::

Tích phân này hội tụ. Trên $[0, 1]$ hàm số liên tục, và trên $[1, \infty)$ nó không vượt quá $e^{-x}$, như trong phần 1 của @ex:tech-comparisons. Vậy $\int_0^\infty e^{-x^2} \, dx$ hội tụ, và vì $e^{-x^2}$ là hàm chẵn nên $\int_{-\infty}^{0}$ cũng hội tụ, với cùng giá trị.

## Lấy đạo hàm dưới dấu tích phân

Cho $h(t, x)$ là một hàm của hai biến thực. Với $x$ cố định, viết $\dot h(t, x)$ và $\ddot h(t, x)$ cho đạo hàm cấp một và cấp hai của hàm $t \mapsto h(t, x)$. Bổ đề sau cho phép ta lấy đạo hàm $\int_a^b h(t, x) \, dx$ theo $t$ bên trong tích phân. Giả thiết của nó về $\ddot h$ là mạnh, nhưng dễ kiểm tra trong ứng dụng của ta.

::: lemma lem:tech-differentiate-under (Lấy đạo hàm dưới dấu tích phân)
Cho $J$ là một khoảng mở, và cho $h : J \times [a, b] \to \mathbb{R}$. Giả sử rằng

1. với mỗi $x \in [a, b]$, hàm $t \mapsto h(t, x)$ khả vi hai lần trên $J$;
2. với mỗi $t \in J$, các hàm $x \mapsto h(t, x)$ và $x \mapsto \dot h(t, x)$ liên tục trên $[a, b]$;
3. có một hằng số $M$ sao cho $\lvert \ddot h(t, x) \rvert \le M$ với mọi $t \in J$ và $x \in [a, b]$.

Khi đó $H(t) = \int_a^b h(t, x) \, dx$ khả vi trên $J$, với $H'(t) = \int_a^b \dot h(t, x) \, dx$.
:::

::: proof
Cố định $t \in J$ và $x \in [a, b]$, và cho $s \ne 0$ với $t + s \in J$. Đặt $g(\tau) = h(\tau, x)$. Theo định lý giá trị trung bình (@thm:mean-value), có một $\tau$ nằm giữa $t$ và $t + s$ sao cho $g(t + s) - g(t) = s \, g'(\tau)$. Đạo hàm $g'$ có đạo hàm $g''$ với $\lvert g'' \rvert \le M$, nên $\lvert g'(\tau) - g'(t) \rvert \le M \lvert \tau - t \rvert \le M \lvert s \rvert$ theo @prop:mvt-lipschitz. Do đó
$$ \big\lvert h(t + s, x) - h(t, x) - s \, \dot h(t, x) \big\rvert = \lvert s \rvert \, \lvert g'(\tau) - g'(t) \rvert \le M s^2 . $$
Điều này đúng với mọi $x \in [a, b]$. Ba hàm theo $x$ đều liên tục, nên chúng khả tích, và tính thứ tự của @thm:integral-properties cho
$$ \Big\lvert H(t + s) - H(t) - s \int_a^b \dot h(t, x) \, dx \Big\rvert \le M s^2 (b - a) . $$
Chia cho $\lvert s \rvert$. Tỉ sai phân $\frac{H(t + s) - H(t)}{s}$ sai khác $\int_a^b \dot h(t, x) \, dx$ không quá $M \lvert s \rvert (b - a)$, và lượng này dần tới 0 khi $s \to 0$.
:::

::: lean lem:tech-differentiate-under
:::

## Giá trị của tích phân

::: theorem thm:gaussian-integral (Tích phân Gauss)
$$ \int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt \pi . $$ {#eq:tech-gaussian}
:::

::: proof
Với $t$ thực, đặt
$$ G(t) = \Big( \int_0^t e^{-x^2} \, dx \Big)^2 , \qquad H(t) = \int_0^1 \frac{e^{-t^2 (1 + x^2)}}{1 + x^2} \, dx . $$
Ta chứng minh rằng $G + H$ là hằng số, rồi cho $t \to \infty$.

Theo dạng thứ nhất của định lý cơ bản (@thm:ftc-first) và quy tắc dây chuyền, $G'(t) = 2 e^{-t^2} \int_0^t e^{-x^2} \, dx$.

Với $H$, đặt $h(t, x) = e^{-t^2 (1 + x^2)}/(1 + x^2)$. Theo @thm:exp-derivative và quy tắc dây chuyền,
$$ \dot h(t, x) = -2t \, e^{-t^2 (1 + x^2)} , \qquad \ddot h(t, x) = \big( 4t^2 (1 + x^2) - 2 \big) e^{-t^2 (1 + x^2)} . $$
Trên $J = (-T, T)$ và với $x \in [0, 1]$ ta có $\lvert \ddot h \rvert \le 8T^2 + 2$, vì thừa số mũ không vượt quá 1. Các giả thiết còn lại của @lem:tech-differentiate-under thỏa mãn, vì $h$ và $\dot h$ được xây dựng từ các hàm liên tục. Vì $T$ tùy ý, bổ đề cho với mọi $t$ thực
$$ H'(t) = -2t \int_0^1 e^{-t^2} e^{-t^2 x^2} \, dx = -2 e^{-t^2} \int_0^1 t \, e^{-(tx)^2} \, dx = -2 e^{-t^2} \int_0^t e^{-u^2} \, du . $$
Bước cuối là phép đổi biến $u = tx$ (@cor:ftc-linear-substitution) khi $t \ne 0$, và cả hai vế bằng 0 khi $t = 0$. Vậy $G'(t) + H'(t) = 0$ với mọi $t$, và $G + H$ là hằng số theo @prop:zero-derivative-constant. Tại $t = 0$ ta được
$$ G(t) + H(t) = G(0) + H(0) = 0 + \int_0^1 \frac{dx}{1 + x^2} = \arctan 1 = \frac\pi4 , $$
với $\arctan 1 = \pi/4$ theo Chương 16.

Bây giờ cho $t \to \infty$. Vì $e^{-t^2 (1 + x^2)} \le e^{-t^2}$, ta có $0 \le H(t) \le e^{-t^2} \cdot \frac\pi4$, dần tới 0. Vậy $G(t) \to \frac\pi4$. Tích phân $\int_0^t e^{-x^2} \, dx$ dương khi $t > 0$, và nó bằng $\sqrt{G(t)}$, dần tới $\frac{\sqrt \pi}{2}$ theo tính liên tục của căn bậc hai. Do đó $\int_0^\infty e^{-x^2} \, dx = \frac{\sqrt \pi}{2}$. Theo tính đối xứng, tích phân trên $(-\infty, 0]$ có cùng giá trị, và tổng là $\sqrt \pi$.
:::

Hàm $H$ là mẹo của chứng minh. Tại $t = 0$ nó là một tích phân đã biết, và khi $t \to \infty$ nó triệt tiêu. Ở giữa, tổng $G + H$ không đổi. Tập sách về giải tích nhiều biến đưa ra chứng minh bằng tọa độ cực, trong đó $\big( \int e^{-x^2} \, dx \big)^2$ trở thành tích phân của $e^{-(x^2 + y^2)}$ trên mặt phẳng.

::: example ex:tech-normal-density (Mật độ chuẩn)
Mật độ của phân phối chuẩn tắc là $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$. Với $b > 0$, phép đổi biến $x = \sqrt 2 \, u$ (@cor:ftc-linear-substitution) cho $\int_0^b e^{-x^2/2} \, dx = \sqrt 2 \int_0^{b/\sqrt 2} e^{-u^2} \, du$. Khi $b \to \infty$, lượng này dần tới $\sqrt 2 \cdot \frac{\sqrt \pi}{2}$. Vậy $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx = \sqrt{2\pi}$, và $\int_{-\infty}^{\infty} \varphi = 1$. Tổng xác suất bằng 1, đúng như phải thế. Tập sách về xác suất được xây dựng trên điều này.
:::

::: example ex:tech-gaussian-numbers (Phần đuôi lớn đến đâu?)
Phần đuôi bên ngoài 3 rất nhỏ. Với $x \ge 3$ ta có $x^2 \ge 3x$, nên theo @prop:improper-comparison
$$ \int_3^\infty e^{-x^2} \, dx \le \int_3^\infty e^{-3x} \, dx = \frac{e^{-9}}{3} \approx 4.1 \times 10^{-5} . $$
Vậy $\int_{-3}^{3} e^{-x^2} \, dx$ sai khác $\sqrt \pi$ ít hơn $8.3 \times 10^{-5}$. Hiệu thực sự là khoảng $3.9 \times 10^{-5}$.
:::

::: check chk:tech-gaussian
1. Tính $\int_{-\infty}^{\infty} e^{-4x^2} \, dx$.
2. Tính $\int_0^\infty x e^{-x^2} \, dx$ bằng một nguyên hàm. Vì sao tích phân này dễ hơn @eq:tech-gaussian?
3. Trong chứng minh của @thm:gaussian-integral, ta dùng việc $t$ có thể âm ở đâu, và chứng minh có thể tránh điều đó không?
:::
