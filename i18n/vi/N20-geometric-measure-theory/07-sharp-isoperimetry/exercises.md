---
title: "Bài tập"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/exercises.md
source_hash: "64534ee0"
translator: agent
reviewed_by: ""
---

Mọi tập đều đo được, và $n \ge 2$. Gọi $\kappa_n = n \omega_n^{1/n}$ là hằng số trong @eq:isop-inequality.

::: exercise exr:isop-rectangle {level=1}
Tìm số $4\pi A / L^2$ cho một hình chữ nhật có các cạnh $a$ và $b$. Điều gì xảy ra khi $b \to 0$?
:::

::: exercise exr:isop-best-rectangle {level=1}
Trong các hình chữ nhật có chu vi $L$, hình nào có diện tích lớn nhất? Chứng minh điều đó bằng bất đẳng thức giữa trung bình cộng và trung bình nhân.
:::

::: exercise exr:isop-parallelogram {level=1}
Một hình bình hành có các đỉnh $(0, 0)$, $(b, 0)$, $(b + sh, h)$ và $(sh, h)$. Đối xứng hóa nó theo hướng của trục $x$. So sánh các chu vi.
:::

::: exercise exr:isop-segments {level=1}
Cho $p, q \in \mathbb{R}^2$, và cho $A$ và $B$ là các đoạn thẳng từ $0$ đến $p$ và từ $0$ đến $q$. Tập $A + B$ là gì, và diện tích của nó là bao nhiêu? So sánh với @thm:isop-brunn-minkowski.
:::

::: exercise exr:isop-wirtinger {level=2}
Một đường cong kín $(x(\theta), y(\theta))$ thuộc lớp $C^1$ có chu kỳ $2\pi$, tốc độ $1$ và $\int_0^{2\pi} x \, d\theta = 0$. Đặt $\mathcal{A} = \int_0^{2\pi} x y' \, d\theta$. Dùng @thm:fwrk-wirtinger để chứng minh rằng
$$ 2\pi - 2\mathcal{A} = \int_0^{2\pi} (x'^2 - x^2) \, d\theta + \int_0^{2\pi} (y' - x)^2 \, d\theta \ge 0 . $$
Suy ra $4\pi A \le L^2$ cho các đường cong đơn kín, và tìm các đường cong có dấu bằng.
:::

::: exercise exr:isop-constants {level=2}
@prop:esm-isoperimetric có hằng số $\frac{1}{2\sqrt n}$ thay cho $\frac{1}{\kappa_n}$. Tính tỉ số $\frac{\kappa_n}{2 \sqrt n}$ với $n = 2$ và $n = 3$, và giới hạn của nó khi $n \to \infty$.
:::

::: exercise exr:isop-concave {level=2}
Cho $K \subset \mathbb{R}^n$ compact và lồi, và cho $v(t)$ là thể tích $(n-1)$ chiều của $K \cap \{x_n = t\}$. Chứng minh rằng $v^{1/(n-1)}$ lõm trên khoảng mà trên đó lát cắt khác rỗng.
:::

::: exercise exr:isop-box {level=2}
Chứng minh rằng một hình hộp $E$ có các cạnh $a_1, \dots, a_n$ thỏa mãn $P(E) \ge 2n |E|^{(n-1)/n}$. Khi nào có dấu bằng? Vì sao điều này phù hợp với @thm:isop-inequality?
:::

::: exercise exr:isop-extremal {level=2}
Cho $u \in BV(\mathbb{R}^n)$ với $u \ne 0$ và có dấu bằng trong @eq:isop-sobolev. Chứng minh rằng $u = c \, 1_B$ hầu khắp nơi với một số $c$ và một hình cầu $B$.
:::

::: exercise exr:isop-lp {level=2}
Cho $1 \le p < \infty$, và cho $u$ và $v$ là các hàm như trong @def:isop-rearrangement. Chứng minh rằng $\lVert u^* \rVert_p = \lVert u \rVert_p$ và $\lVert u^* - v^* \rVert_p \le \lVert u - v \rVert_p$.
:::

::: exercise exr:isop-product {level=2}
Cho $u, v \ge 0$ là các hàm như trong @def:isop-rearrangement. Chứng minh rằng $\int uv \le \int u^* v^*$.
:::

::: exercise exr:isop-rope {level=2}
Một sợi dây có độ dài $L$ nằm trên một đồng cỏ, và cả hai đầu ở trên một bờ nước thẳng. Sợi dây và bờ nước bao quanh một miền. Chứng minh rằng diện tích của miền không quá $\frac{L^2}{2\pi}$, và tìm miền tốt nhất.
:::

::: exercise exr:isop-random {level=2 compute=true}
Lấy đa giác hình chữ L của Mục 7.9. Tính thương $4\pi A / L^2$ sau $10$ phép đối xứng hóa cho các hạt giống từ $1$ đến $5$. Sau đó chỉ dùng các hướng của hai trục. Điều gì xảy ra?
:::

::: exercise exr:isop-wulff-max {level=2}
Cho $n = 2$ và $f(\nu) = \max(|\nu_1|, |\nu_2|)$. Tìm $W$ và $P_f(W)$, và so sánh với $P_f$ của hình tròn đơn vị và của một hình vuông có các cạnh song song với các trục.
:::

::: exercise exr:isop-half-space {level=3}
Cho $H = \{x_n > 0\}$, và cho $E \subset H$ với $|E| < \infty$. Chứng minh rằng $P(E; H) \ge 2^{-1/n} \kappa_n |E|^{(n-1)/n}$, với dấu bằng cho một nửa hình cầu. Trước hết chứng minh rằng $P(F) \le 2 P(E; H)$ với hợp $F$ của $E$ và ảnh đối xứng của nó.
:::

::: exercise exr:isop-double-bubble {level=3}
Ba cung thuộc lớp $C^2$ trong mặt phẳng đi từ $p$ đến $q$ và bao quanh hai miền. Cung $\Gamma_3$ là vách giữa hai miền. Giả sử độ dài tổng cộng có đạo hàm $0$ với mọi trường $X \in C_c^1(\mathbb{R}^2; \mathbb{R}^2)$ bảo toàn cả hai diện tích ở bậc nhất. Chứng minh rằng mỗi cung có độ cong hằng, rằng các cung gặp nhau theo các góc $120°$, và rằng @eq:isop-bubble-radii đúng.
:::

::: exercise exr:isop-lean {level=3 lean=true}
Cho $a_1, \dots, a_n \ge 0$ với $n \ge 1$. Chứng minh rằng $n \big( \prod_i a_i \big)^{1/n} \le \sum_i a_i$. Đây là bước $\operatorname{div} T \ge n (\det DT)^{1/n}$ của Mục 7.3. Chứng minh nó trong Lean với Mathlib.
:::

::: exercise exr:isop-fuglede {level=4 source=fuglede1989}
Cho $E = \{ \rho (\cos \theta, \sin \theta) : 0 \le \rho < 1 + u(\theta) \}$ với một hàm $u \in C^1(\mathbb{R})$ có chu kỳ $2\pi$ sao cho $|u| \le \frac1{10}$ và $|u'| \le \frac1{10}$. Cho $|E| = \pi$, cho khối tâm của $E$ là $0$, và gọi $D$ là hình tròn đơn vị. Chứng minh rằng
$$ P(E) - 2\pi \ge \frac14 \int_0^{2\pi} u'^2 \, d\theta \qquad \text{và} \qquad |E \Delta D|^2 \le 8 \, (P(E) - 2\pi) . $$
:::

## Cùng trao đổi

1. Tổ ong, màng xà phòng và các tế bào thực vật có các góc gần bằng $120°$. Biến phân bậc nhất giải thích phần nào của điều này, và không giải thích phần nào?
2. Chương này có một chứng minh bằng một ánh xạ và một chứng minh bằng tổng của các tập. Mỗi chứng minh cần những gì, và chứng minh nào cho biết nhiều hơn về trường hợp dấu bằng?
3. Một đất nước muốn có đường biên giới ngắn và diện tích lớn. Vì sao các đường biên giới thật khác xa các đường tròn?

Dự án: nhúng hai khung dây thép vào nước xà phòng và chụp ảnh các màng. Đo các góc ở nơi các màng gặp nhau. So sánh chúng với @exr:isop-double-bubble.
