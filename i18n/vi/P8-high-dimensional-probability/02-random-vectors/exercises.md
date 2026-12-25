---
title: "Bài tập"
source: content/P8-high-dimensional-probability/02-random-vectors/exercises.md
source_hash: "3b3d4daa"
translator: agent
reviewed_by: ""
---

::: exercise exr:rvd-cube {level=1}
Cho $U$ có phân phối đều trong hình lập phương $[-1, 1]^n$, nên các tọa độ của nó độc lập và có phân phối đều trên $[-1, 1]$.

1. Hãy tính $\mathbb{E} \lvert U \rvert^2$, và tìm số $s > 0$ sao cho $sU$ đẳng hướng.
2. Hãy so sánh độ dài của $sU$ với độ dài của một đỉnh của hình lập phương $[-s, s]^n$. Khi $n$ lớn, gần như toàn bộ thể tích nằm ở đâu?
:::

::: exercise exr:rvd-diagonal {level=1}
Đặt $d = (1, 1, \ldots, 1) \in \mathbb{R}^n$.

1. Hãy tính góc giữa $d$ và vectơ $e_1$ của cơ sở chính tắc với $n = 10^4$.
2. Hãy chứng minh rằng không có vectơ khác không nào mà côsin của các góc với mọi $e_i$ đều có giá trị tuyệt đối nhỏ hơn $1/\sqrt n$.
:::

::: exercise exr:rvd-three-points {level=1}
Cho $X$ có phân phối đều trên ba điểm $a_1, a_2, a_3$ của mặt phẳng.

1. Cho $a_1 + a_2 + a_3 = 0$. Hãy chứng minh $X$ đẳng hướng khi và chỉ khi các điểm là các đỉnh của một tam giác đều trên đường tròn bán kính $\sqrt2$. Gợi ý: dùng ma trận $3 \times 3$ có các cột $(a_i, 1)/\sqrt3$.
2. Hãy chứng tỏ không có phân phối nào trên hai điểm của mặt phẳng với kỳ vọng $0$ là đẳng hướng. Hãy tìm một phân phối đẳng hướng trên hai điểm với một kỳ vọng khác.
:::

::: exercise exr:rvd-sum-isotropic {level=1}
Cho $X$ và $Y$ độc lập và đẳng hướng trong $\mathbb{R}^n$, với các kỳ vọng $\mu$ và $\nu$.

1. Hãy tính $\mathbb{E}[(X + Y)(X + Y)^{\mathsf T}]$.
2. Giả sử $\mu = 0$. Với những $s > 0$ nào thì $s(X + Y)$ đẳng hướng?
3. Hãy tìm $X$ và $Y$ trong số chiều $1$ sao cho chính $X + Y$ đẳng hướng.
:::

::: exercise exr:rvd-isotropic-proof {level=2}
Hãy chứng minh ba phần của @prop:rvd-isotropic. Với phần 1, hãy dùng công thức $4 x^{\mathsf T} \Sigma y = (x + y)^{\mathsf T} \Sigma (x + y) - (x - y)^{\mathsf T} \Sigma (x - y)$ của một ma trận đối xứng.
:::

::: exercise exr:rvd-whitening {level=2}
Cho $X$ là một vectơ ngẫu nhiên trong $\mathbb{R}^n$ với ma trận $\Sigma = \mathbb{E}[X X^{\mathsf T}]$ khả nghịch.

1. Cho $A$ là một ma trận thực $n \times n$. Hãy chứng minh $AX$ đẳng hướng khi và chỉ khi $A = Q \Sigma^{-1/2}$ với một ma trận trực giao $Q$.
2. Cho $n = 2$, $\delta = \sqrt{\det \Sigma}$ và $\tau = \sqrt{\operatorname{tr} \Sigma + 2 \delta}$. Hãy dùng định lý Cayley-Hamilton để chứng minh $\Sigma^{1/2} = (\Sigma + \delta I) / \tau$.
3. Hãy tính $\Sigma^{-1/2}$ cho ma trận của @fig:rvd-isotropic.
:::

::: exercise exr:rvd-variance-half {level=2}
1. Hãy dùng tính lồi của $\log \Gamma$ để chứng tỏ $(\mathbb{E} \lvert g \rvert)^2 \ge n - 1$ với $n \ge 2$. Vậy $\operatorname{Var} \lvert g \rvert \le 1$ trong mọi số chiều.
2. Hãy chứng minh $\big\lvert \sqrt a - 1 - \frac{a - 1}{2} + \frac{(a-1)^2}{8} \big\rvert \le \frac12 \lvert a - 1 \rvert^3$ với $a \ge 0$. Gợi ý: đặt $a = z^2$ và đưa nhân tử $(z - 1)^3$ ra ngoài.
3. Đặt $a = \lvert g \rvert^2 / n$. Hãy chứng tỏ $\mathbb{E}[(a - 1)^2] = \frac2n$ và $\mathbb{E}[(a - 1)^4] = \frac{12 n^2 + 48 n}{n^4}$. Hãy suy ra $\operatorname{Var} \lvert g \rvert \to \frac12$.
:::

::: exercise exr:rvd-archimedes {level=2}
Cho $\theta$ có phân phối đều trên mặt cầu $S^2$ trong $\mathbb{R}^3$.

1. Hãy chứng tỏ $\theta_1$ có phân phối đều trên $[-1, 1]$. Hãy suy ra rằng phần của mặt cầu nằm giữa hai mặt phẳng song song cắt nó, cách nhau một khoảng $h$, có diện tích $2 \pi h$, bất kể các mặt phẳng ở đâu.
2. Phần bề mặt Trái Đất nằm giữa vĩ độ $30$ độ nam và $30$ độ bắc chiếm bao nhiêu phần của cả bề mặt? Hãy coi Trái Đất là một hình cầu.
3. Với những $n$ nào thì phân phối của $\theta_1$ trên $S^{n-1}$ tập trung ở hai đầu của $[-1, 1]$ nhiều hơn ở giữa?
:::

::: exercise exr:rvd-two-random {level=2}
Cho $\theta$ và $\theta'$ độc lập và có phân phối đều trên $S^{n-1}$.

1. Hãy chứng tỏ $\mathbb{E} \langle \theta, \theta' \rangle^2 = \frac1n$.
2. Cho $n \ge 3$. Hãy chứng tỏ $\frac{1}{2 \sqrt n} < \lvert \langle \theta, \theta' \rangle \rvert < \frac{2}{\sqrt n}$ với xác suất ít nhất là $0.35$.
3. Với $n = 2$, mật độ @eq:rvd-one-coordinate không bị chặn bởi $c_n$. Vì sao? Hãy tính $\mathbb{P}\big( \lvert \langle \theta, \theta' \rangle \rvert \le \frac{1}{2 \sqrt2} \big)$.
:::

::: exercise exr:rvd-basis-norm {level=3}
Cho $X = \sqrt n \, e_J$ là vectơ ngẫu nhiên của @ex:rvd-basis.

1. Hãy chứng minh $\lVert X \rVert_{\psi_2} = \sqrt{n / \log(n + 1)}$. Gợi ý: với $s$ cố định, kỳ vọng của $\exp(\langle X, x \rangle^2/s^2)$ là một hàm lồi của $(x_1^2, \ldots, x_n^2)$.
2. Hãy so sánh kết quả với cận dưới của $K$ mà @eq:rvd-few-points cho với $N = n$ điểm.
3. Hãy tìm một phân phối đẳng hướng trên $2n$ điểm với kỳ vọng $0$ và cùng chuẩn đó.
:::

::: exercise exr:rvd-small-ball {level=3}
Cho $X_1, \ldots, X_n$ độc lập, và giả sử mỗi $X_i$ có một mật độ không vượt quá $M$.

1. Hãy chứng tỏ $\mathbb{E} e^{-\lambda X_i^2} \le M \sqrt{\pi / \lambda}$ với $\lambda > 0$.
2. Hãy chứng minh $\mathbb{P}(\lvert X \rvert \le t \sqrt n) \le (C M t)^n$ với mọi $t > 0$, trong đó $C = \sqrt{2 \pi e}$. Với vectơ Gauss chuẩn tắc và $t = 0.1$, hãy so sánh cận này với cận từ @eq:rvd-norm-tail.
3. Hãy dùng @ex:rvd-sparse để chứng tỏ cần có giả thiết các mật độ bị chặn.
:::

::: exercise exr:rvd-ball {level=3}
Cho $U$ có phân phối đều trong hình cầu đơn vị của $\mathbb{R}^n$ và đặt $X = \sqrt{n + 2} \; U$.

1. Hãy chứng tỏ $X$ đẳng hướng.
2. Hãy chứng tỏ $\lVert X \rVert_{\psi_2} \le \sqrt8$ với mọi $n$. Gợi ý: @alg:rvd-sphere và @thm:rvd-sphere.
:::

::: exercise exr:rvd-five-cycle {level=3}
Cho đồ thị là chu trình có $5$ đỉnh với các trọng số $1$.

1. Đặt $u_k = (\cos \frac{4 \pi k}{5}, \sin \frac{4 \pi k}{5})$ với $k = 0, \ldots, 4$. Hãy tính tổng theo các cạnh trong @eq:rvd-cut cho các vectơ này.
2. Hãy chứng minh đây là giá trị lớn nhất $M_v$. Gợi ý: viết tổng $\sum \langle u_i, u_j \rangle$ theo các cạnh bằng ma trận kề, và dùng giá trị riêng nhỏ nhất $2 \cos \frac{4\pi}{5}$ của ma trận này.
3. Hãy tính kỳ vọng của giá trị của lát cắt đã làm tròn, lát cắt lớn nhất $M$, và hai tỉ số so với $M_v$. Hãy chứng tỏ phép làm tròn tìm được một lát cắt lớn nhất hầu chắc chắn.
:::

::: exercise exr:rvd-psd-grothendieck {level=3}
Cho $A = (a_{ij})$ là một ma trận nửa xác định dương $N \times N$ sao cho $\sum a_{ij} s_i s_j \le 1$ với mọi $s \in \{-1, 1\}^N$.

1. Cho $B$ là một ma trận nửa xác định dương $N \times N$ khác. Hãy chứng tỏ $\sum a_{ij} b_{ij} \ge 0$.
2. Hãy chứng minh $\sum a_{ij} \langle u_i, u_j \rangle \le \frac\pi2$ với mọi vectơ đơn vị $u_1, \ldots, u_N$ trong một không gian Hilbert thực. Gợi ý: hàm arcsin có một chuỗi lũy thừa với các hệ số dương; hãy dùng @eq:rvd-tensor-power.
3. Hãy chứng minh cùng cận đó cho $\big\lvert \sum a_{ij} \langle u_i, v_j \rangle \big\rvert$ với hai họ vectơ đơn vị.
:::

::: exercise exr:rvd-frame {level=3}
Cho $u_1, \ldots, u_N \in \mathbb{R}^n$ với $\sum u_i u_i^{\mathsf T} = A I_n$ và $A > 0$.

1. Hãy viết một công thức cho $x$ theo các số $\langle x, u_i \rangle$, và chứng tỏ $N \ge n$.
2. Các số này được đo với sai số: $b_i = \langle x, u_i \rangle + z_i$, trong đó các $z_i$ độc lập, có kỳ vọng $0$ và phương sai $\sigma^2$. Hãy thay các $b_i$ vào công thức của bạn và tính kỳ vọng của bình phương sai số. Kết quả nói gì khi các $u_i$ là vectơ đơn vị?
3. Số $\langle x, u_j \rangle$ bị mất. Hãy chứng minh $\lvert u_j \rvert^2 \le A$, và chứng minh các số còn lại xác định $x$ khi và chỉ khi $\lvert u_j \rvert^2 < A$.
:::

::: exercise exr:rvd-total-variation {level=4 source=diaconisfreedman1987}
Gọi $f_n$ là mật độ của $k$ tọa độ đầu tiên của $\sqrt n \, \theta$ và $\varphi_k$ là mật độ của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$. Bài tập này chứng minh $\int \lvert f_n - \varphi_k \rvert \, dx \le 40k/n$ với $1 \le k < n$.

1. Hãy chứng tỏ chỉ cần xét $n \ge 20 k$, và tích phân không vượt quá $2 (\sup f_n / \varphi_k - 1)$.
2. Đặt $h(s) = \frac{n - k - 2}{2} \log(1 - \frac sn) + \frac s2$ với $0 \le s < n$ và $s_0 = k + 2$. Hãy chứng tỏ $h$ đạt giá trị lớn nhất tại $s_0$, và $h(s) - h(s_0) \ge - \frac{(s - s_0)^2}{n}$ với $0 \le s \le \frac n2$.
3. Đặt $S = \lvert x \rvert^2$ theo phân phối có mật độ $\varphi_k$. Hãy chứng tỏ $\sup f_n / \varphi_k = 1 / \mathbb{E} e^{h(S) - h(s_0)}$, trong đó $e^{h(s)} = 0$ với $s \ge n$. Hãy kết thúc chứng minh bằng $\mathbb{E}[(S - k - 2)^2] = 2k + 4$ và bất đẳng thức Chebyshev.
4. Cho $X_1, X_2, \ldots$ là một dãy sao cho mỗi vectơ $(X_1, \ldots, X_n)$ có phân phối bất biến dưới các phép quay. Hãy dùng cận này để mô tả phân phối của $(X_1, \ldots, X_k)$, và so sánh với bài báo.
:::

::: exercise exr:rvd-greedy {level=2 compute=true}
Hàm `Greedy` trong `examples/P8/vectors/` lấy lần lượt từng vectơ đơn vị. Hàm giữ một vectơ nếu các tích của nó với mọi vectơ đã giữ trước đó có giá trị tuyệt đối nhỏ hơn $\varepsilon$.

1. Lấy $n = 50$ và $\varepsilon = 0.3$, và chạy hàm với $1000$, $10000$ và $100000$ lần thử. Số vectơ được giữ tăng thế nào?
2. Hãy so sánh các số này với @prop:rvd-almost-orthogonal. Chứng minh của mệnh đề mất nhiều nhất ở đâu?
3. Hãy giải thích vì sao có không quá một vectơ được giữ trong số chiều $1$, và đoán điều xảy ra với $n = 50$ và $\varepsilon = 0.1$. Hãy kiểm tra dự đoán đó.
:::

::: exercise exr:rvd-lean-trace {level=2 lean=true}
Hãy chứng minh phần 2 của @prop:rvd-isotropic bằng Lean. Giả thiết `hiso` nói rằng ma trận các mômen cấp hai là ma trận đơn vị. Các tên có ích là `EuclideanSpace.real_norm_sq_eq`, `integral_finsetSum` và `Matrix.trace_one`.

```lean
open MeasureTheory

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {P : Measure Ω} {n : ℕ}
    {X : Ω → EuclideanSpace ℝ (Fin n)}
    (hint : ∀ i, Integrable (fun ω ↦ X ω i * X ω i) P)
    (hiso : (Matrix.of fun i j ↦ ∫ ω, X ω i * X ω j ∂P) = (1 : Matrix (Fin n) (Fin n) ℝ)) :
    ∫ ω, ‖X ω‖ ^ 2 ∂P = n := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy giải thích vì sao độ dài của một vectơ Gauss trong số chiều $1000$ gần như hằng số, dù mỗi tọa độ là ngẫu nhiên và mật độ lớn nhất tại gốc tọa độ.
- **Thảo luận.** Một chương trình so sánh con người bằng khoảng cách Euclid của $500$ số đo. Khi nào thì @thm:rvd-norm nói rằng khoảng cách này không cho thông tin gì, và dữ liệu thực sẽ vi phạm giả thiết nào?
- **Dự án.** Với một đồ thị có $20$ đỉnh, hãy tìm giá trị vectơ trong @eq:rvd-cut: lần lượt dời từng $u_i$ đến vị trí tốt nhất. Hãy làm tròn kết quả bằng $100$ vectơ Gauss, và so sánh lát cắt tốt nhất với lát cắt lớn nhất từ một phép tìm kiếm toàn bộ.
