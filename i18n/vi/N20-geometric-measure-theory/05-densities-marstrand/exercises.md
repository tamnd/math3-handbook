---
title: "Bài tập"
source: content/N20-geometric-measure-theory/05-densities-marstrand/exercises.md
source_hash: "daea455b"
translator: agent
reviewed_by: ""
---

Ở đây $C$ là tập Cantor bỏ phần ba ở giữa. Trong các bài tập về $C$, $\nu$ là độ đo tự nhiên của nó và $s = \log 2/\log 3$.

::: exercise exr:mdns-three-radii {level=1}
Tính $q(0, r) = \nu(\overline{B}(0, r))/(2r)^s$ với $r = \frac19$, $\frac29$ và $\frac13$. Cho giá trị chính xác và bốn chữ số thập phân.
:::

::: exercise exr:mdns-three-segments {level=1}
Ba đoạn thẳng trong mặt phẳng có một đầu mút chung và không gặp nhau ở chỗ nào khác. Gọi $E$ là hợp của chúng. Tìm $\Theta^1(\mathcal{H}^1 \llcorner E, x)$ tại mọi điểm $x$ của $E$. Tập $E$ có chính quy không?
:::

::: exercise exr:mdns-point-mass {level=1}
Tính $I_s(\mu)$ với một khối lượng điểm $\mu$ và $s > 0$. Tổng của một khối lượng điểm và một độ đo hữu hạn khác có thể có năng lượng hữu hạn không?
:::

::: exercise exr:mdns-segment-projection {level=1}
Cho $A$ là một đoạn thẳng có độ dài $1$ theo hướng $\alpha$. Tìm độ dài và số chiều của $p_\theta(A)$ với mọi $\theta \in [0, \pi)$.
:::

::: exercise exr:mdns-square-corner {level=2}
Cho $Q = [0, 1]^2$. Tìm $\operatorname{Tan}(\mu, 0)$ cho độ đo Lebesgue trên $Q$ và cho độ dài trên biên của $Q$. Có độ đo tiếp xúc nào là đều trong một trong hai trường hợp không?
:::

::: exercise exr:mdns-line-uniform {level=2}
Chứng minh rằng mọi độ đo $1$-đều trên $\mathbb{R}$ là một bội của độ đo Lebesgue. Chứng minh rằng độ đo đếm của $\mathbb{Z}$ phân bố đều, nhưng không $s$-đều với bất kỳ $s > 0$ nào.
:::

::: exercise exr:mdns-uniform-support {level=2}
Cho $\nu$ là $s$-đều trên $\mathbb{R}^n$ với $s > 0$, và gọi $S$ là giá của nó. Chứng minh rằng $0 < \mathcal{H}^s(S \cap \overline{B}(x, r)) < \infty$ với mọi $x \in S$ và $r > 0$, và $\dim_H S = s$.
:::

::: exercise exr:mdns-lower-upper {level=2}
Chứng minh rằng $\Theta_*^s(\mathcal{H}^s \llcorner C, x) \le 4^{-s}$ với $\nu$-hầu hết mọi $x$. Ở đó mật độ trên và mật độ dưới khác nhau ít nhất một nhân tử là bao nhiêu? Dùng các điểm có nhiều chữ số $0$ liên tiếp sau vị trí $m$.
:::

::: exercise exr:mdns-sum-uniform {level=2}
Cho $\nu_1$ và $\nu_2$ là $s$-đều trên $\mathbb{R}^n$.

1. Chứng minh rằng $\nu_1 + \nu_2$ là $s$-đều nếu hai giá bằng nhau.
2. Cho $n = 2$, $s = 1$, và cho các $\nu_i$ là độ dài trên hai đường thẳng song song cách nhau một khoảng $1$. Tổng của chúng có phân bố đều không? Nó có $1$-đều không?
3. Trả lời các câu hỏi đó cho hai đường thẳng cắt nhau.
:::

::: exercise exr:mdns-energy-levels {level=2}
Cho $\mu$ là một độ đo Radon hữu hạn trên $\mathbb{R}^n$ và $s > 0$. Chứng minh rằng
$$ I_s(\mu) = s \int \int_0^\infty \frac{\mu(\overline{B}(x, r))}{r^{s+1}} \, dr \, d\mu(x) . $$
Suy ra rằng $\Theta^s(\mu, x) = 0$ với $\mu$-hầu hết mọi $x$ nếu $I_s(\mu) < \infty$.
:::

::: exercise exr:mdns-product-energy {level=2}
Cho $\mu$ và $\nu$ là các độ đo Radon hữu hạn trên $\mathbb{R}^n$ và $\mathbb{R}^k$, và $s, t > 0$. Chứng minh rằng $I_{s+t}(\mu \times \nu) \le I_s(\mu) \, I_t(\nu)$. Suy ra rằng $\dim_H(A \times B) \ge \dim_H A + \dim_H B$ với các tập compact khác rỗng.
:::

::: exercise exr:mdns-infinite-measure {level=2}
Cho $A$ là một tập Borel và $\mu \ne 0$ là một độ đo Radon hữu hạn với $\mu(\mathbb{R}^n \setminus A) = 0$ và $I_s(\mu) < \infty$ với một $s > 0$ nào đó. Chứng minh rằng $\mathcal{H}^s(A) = \infty$.
:::

::: exercise exr:mdns-four-corner {level=2 compute=true}
Cho $\lambda$ là độ đo tự nhiên của tập bốn góc $F$, với khối lượng $4^{-k}$ trên mỗi hình vuông mức $k$, và đặt $Q(r) = \lambda(\overline{B}(0, r))/(2r)$.

1. Chứng minh rằng $Q(r/4) = Q(r)$ với $r < 3$.
2. Chứng minh rằng $Q(\frac34) = \frac16$ và $Q(\frac{\sqrt{17}}{4}) \ge \frac{3}{2\sqrt{17}}$. Suy ra rằng $F$ không có mật độ tại $0$.
3. Tìm giá trị nhỏ nhất và giá trị lớn nhất của $Q$ đến ba chữ số thập phân bằng một chương trình. Chương trình này đếm các hình vuông nằm trong hình tròn và các hình vuông bị đường tròn cắt.
:::

::: exercise exr:mdns-cantor-energy {level=2}
Chứng minh rằng $\nu(\overline{B}(x, r)) \le 4 r^s$ với mọi $x \in \mathbb{R}$ và $r > 0$. Suy ra rằng $I_t(\nu) < \infty$ với $0 < t < s$, và $I_s(\nu) = \infty$.
:::

::: exercise exr:mdns-plane-lines {level=3}
Cho $\nu$ là $1$-đều trên $\mathbb{R}^2$ với hằng số $c$ và giá $S$. Chứng minh rằng $S$ là một đường thẳng và $\nu = \frac c2 \mathcal{H}^1 \llcorner S$. Cho $0 \in S$.

1. Cho $S$ không nằm trong đường thẳng nào. Đặt $I(t) = \int e^{-t|z|^2} d\nu(z)$. Chứng minh rằng $\int e^{-t|z|^2} e^{2t z \cdot y} \, d\nu(z) = e^{t|y|^2} I(t)$ với $y \in S$. Khai triển khi $t \to 0$ và tìm một vectơ $b$ và một ma trận đối xứng $M \ge 0$ có vết $1$ sao cho $2 b \cdot y + y \cdot My = |y|^2$ với mọi $y \in S$.
2. Suy ra rằng $S$ nằm trong một parabol hoặc trong hai đường thẳng song song.
3. Chứng minh $\nu = \frac c2 \mathcal{H}^1 \llcorner S$, sao cho $\mathcal{H}^1(S \cap \overline{B}(y, r)) = 2r$ với mọi $y \in S$ và $r > 0$. Loại trừ cả hai trường hợp.
:::

::: exercise exr:mdns-frostman-line {level=3}
Cho $A \subset \mathbb{R}$ compact và $0 < s \le 1$ với $\mathcal{H}^s_\infty(A) > 0$. Đặt $\varphi(t) = \mathcal{H}^s_\infty(A \cap (-\infty, t])$. Chứng minh rằng $\varphi$ là hàm phân phối của một độ đo $\mu$ trên $A$ với $\mu(\overline{B}(x, r)) \le \omega_s r^s$ với mọi $x$ và $r > 0$. So sánh khối lượng của nó với @thm:mdns-frostman.
:::

::: exercise exr:mdns-lean {level=3 lean=true}
Làm việc trong Lean với Mathlib. Cho `μ` là một độ đo trên một không gian mêtric `X`. Cho `μ U ≤ b * Metric.ediam U ^ d` với mọi tập `U` có đường kính không quá `ε`, trong đó `ε > 0` và `b` khác cả `0` lẫn `⊤`. Chứng minh `μ E ≤ b * μH[d] E` với mọi tập `E`, và `d ≤ dimH E` nếu `μ E ≠ 0`.
:::

::: exercise exr:mdns-lines-in-space {level=4 source=mattila1995}
Cho $A \subset \mathbb{R}^3$ compact, và với một vectơ đơn vị $e \in S^2$ đặt $p_e(x) = x \cdot e$. Gọi $\sigma$ là độ đo mặt của $S^2$.

1. Chứng minh rằng $\int_{S^2} |z \cdot e|^{-t} d\sigma(e) = \frac{4\pi}{1 - t} |z|^{-t}$ với $z \ne 0$ và $0 < t < 1$.
2. Chứng minh rằng $\dim_H p_e(A) = \min(\dim_H A, 1)$ với $\sigma$-hầu hết mọi $e$.
3. Chứng minh rằng $p_e(A)$ có độ dài dương với $\sigma$-hầu hết mọi $e$ nếu $\dim_H A > 1$.
4. Tìm một tập compact $A$ có số chiều $1$ mà tập các $e$ ngoại lệ trong phần 2 có số chiều $1$.
:::

## Cùng trao đổi

1. Một người bạn nói: “Với một fractal, khối lượng của một hình cầu là $r^s$, sai khác một hằng số.” Điều này đúng với những tập nào, và định lý Marstrand bổ sung điều gì?
2. Tập bốn góc và một đoạn thẳng đều có số chiều $1$. Những phép đo nào của chương này phân biệt được chúng?
3. So sánh bổ đề Frostman với giao thông trên các con đường. Dung lượng là gì, và phép phủ là gì?

Dự án: lấy một tập điểm từ một bức ảnh. Gán cho mỗi điểm cùng một khối lượng, vẽ khối lượng của các hình cầu theo bán kính với lôgarit, và tìm một hệ số góc. Hệ số góc có ý nghĩa trên những tỉ lệ nào?
