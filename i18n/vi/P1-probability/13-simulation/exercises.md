---
title: Bài tập
source: content/P1-probability/13-simulation/exercises.md
source_hash: "6a27351a"
translator: agent
reviewed_by: ""
---

::: exercise exr:sim-inverse-practice {level=1}
Với mỗi phân phối sau, hãy tìm hàm phân vị $F^{-1}$ và mẫu ứng với $u = 0.25$ bằng phép biến đổi ngược.

1. Mật độ $f(x) = 2x$ trên $[0, 1]$.
2. Phân phối Cauchy, với $F(x) = \frac12 + \frac1\pi \arctan x$ trên $\mathbb{R}$.
3. Phân phối logistic, với $F(x) = 1 / (1 + e^{-x})$ trên $\mathbb{R}$.
:::

::: exercise exr:sim-lcg-hand {level=1}
Chạy bộ sinh $x_{k+1} = a x_k \bmod 7$ từ hạt giống 1, trước hết với $a = 3$ rồi với $a = 2$. Tìm chu kỳ trong mỗi trường hợp. Điều gì xảy ra khi bắt đầu từ hạt giống 0? Những hệ số nhân $a$ nào trong $\{1, \dots, 6\}$ cho chu kỳ 6?
:::

::: exercise exr:sim-discrete-order {level=1}
Một phân phối trên $\{1, 2, 3, 4\}$ có $p(k) = k / 10$.

1. Rút một giá trị từ phân phối này bằng phương pháp bảng của @sec:sim-discrete với $U = 0.35$ và $U = 0.72$.
2. Tìm số phép so sánh trung bình của phép tìm kiếm tuyến tính khi các giá trị được kiểm tra theo thứ tự 1, 2, 3, 4, và khi chúng được kiểm tra theo thứ tự 4, 3, 2, 1.
:::

::: exercise exr:sim-sample-size {level=1}
Một mô phỏng ước lượng một xác suất $p$ gần $0.3$. Cần bao nhiêu mẫu để có một khoảng tin cậy 95 phần trăm với nửa độ rộng $0.005$? Bao nhiêu mẫu là đủ với mọi $p$? Con số này thay đổi thế nào khi nửa độ rộng giảm đi một nửa?
:::

::: exercise exr:sim-chi-squared-hand {level=1}
Một bộ lấy mẫu của phân phối $(0.5, 0.3, 0.2)$ trên $\{0, 1, 2\}$ cho các số đếm $(540, 280, 180)$ trong 1000 lần rút. Tính $X^2$ của @def:sim-chi-squared. Phép kiểm định có bác bỏ phân phối này ở mức $0.05$ không?
:::

::: exercise exr:sim-alias-hand {level=2}
Xây dựng bảng bí danh của phân phối $\left(\frac12, \frac13, \frac1{12}, \frac1{12}\right)$ trên $\{0, 1, 2, 3\}$ bằng @alg:alias-method, mỗi lần lấy phần tử cuối của mỗi danh sách như mã Go làm. Kiểm tra bằng @eq:sim-alias-law rằng bảng này cho đúng phân phối.
:::

::: exercise exr:sim-truncated {level=2}
Cho $f$ là một mật độ và $A$ là một tập với $\mathbb{P}_f(A) = q > 0$. Phân phối bị cắt cụt có mật độ $f(x) \mathbf{1}_A(x) / q$.

1. Chứng minh rằng chương trình “rút từ $f$ cho đến khi giá trị nằm trong $A$” là bộ lấy mẫu loại bỏ với $g = f$ và $M = 1/q$. Tìm số vòng trung bình.
2. Với $\mathcal N(0, 1)$ và $A = (3, \infty)$, tìm số vòng trung bình.
3. Lấy đề xuất $Y = 3 + E$ với $E \sim \operatorname{Exp}(3)$. Chứng minh rằng hàm bao tốt nhất cho xác suất chấp nhận $e^{-(Y - 3)^2/2}$ đối với đề xuất $Y$. Tỉ lệ chấp nhận khoảng $0.914$; hãy suy ra nó từ $\Phi$.
:::

::: exercise exr:sim-antithetic-square {level=2}
Ước lượng $\int_0^1 u^2 \, du = \frac13$ bằng $2n$ số đều.

1. Tìm phương sai của ước lượng thông thường.
2. Tìm phương sai của ước lượng đối nghịch với $n$ cặp, và tỉ số của hai phương sai.
3. Làm lại với $h(u) = (u - \frac12)^2$. Vì sao @prop:sim-antithetic không giúp ích ở đây?
:::

::: exercise exr:sim-metropolis-hand {level=2}
Cho $\pi(i) \propto i$ trên $\{1, 2, 3, 4\}$. Đề xuất đi tới $i - 1$ hoặc $i + 1$, mỗi hướng với xác suất $\frac12$, và một đề xuất nằm ngoài $\{1, 2, 3, 4\}$ bị loại bỏ. Viết ma trận chuyển của @alg:metropolis. Kiểm tra cân bằng chi tiết, và giải thích vì sao xích hội tụ về $\pi$.
:::

::: exercise exr:sim-ks-hand {level=2}
Cho $x_{(1)} \le \dots \le x_{(n)}$ là một mẫu đã sắp xếp và $F$ là một hàm phân phối liên tục.

1. Chứng minh rằng
$$ D_n = \max_{1 \le k \le n} \max\Big( \frac kn - F(x_{(k)}), \ F(x_{(k)}) - \frac{k - 1}n \Big) . $$
2. Tính $D_4$ cho mẫu $(0.9, 0.1, 0.4, 0.35)$ so với phân phối đều trên $[0, 1]$.
:::

::: exercise exr:sim-lean {level=2 lean=true}
Trong Mathlib, `volume` trên `ℝ` là độ đo Lebesgue, và số đều $U$ là một điểm của `Set.Ioc 0 1` dưới `volume`. Hãy chứng minh bước của @thm:inverse-transform cần đến độ đo: nếu $G$ thỏa mãn quy tắc đổi chỗ $G(u) \le x \iff u \le F(x)$ trên $(0, 1]$ và $F \le 1$, thì tập mà trên đó $G(U) \le x$ có độ đo $F(x)$.

```lean
open MeasureTheory Set

example (F G : ℝ → ℝ) (hF : ∀ x, F x ≤ 1)
    (hG : ∀ u ∈ Ioc (0 : ℝ) 1, ∀ x, G u ≤ x ↔ u ≤ F x) (x : ℝ) :
    volume {u : ℝ | u ∈ Ioc 0 1 ∧ G u ≤ x} = ENNReal.ofReal (F x) := by
  sorry
```
:::

::: exercise exr:sim-envelope-compute {level=2 compute=true}
Dùng hàm `Reject` của `examples/P1/sampling` để lấy mẫu $\operatorname{Beta}(2, 4)$ với đề xuất đều, một lần với hằng số đúng $M = 2.109375$ và một lần với $M = 1.5$, giá trị làm hỏng @eq:sim-envelope gần mốt. Mỗi lần rút $10^5$ mẫu, rồi so sánh các trung bình và các khoảng cách $D_n$ với cận $1.36 / \sqrt n$. Bộ lấy mẫu thứ hai rút từ phân phối nào?
:::

::: exercise exr:sim-metropolis-compute {level=2 compute=true}
Chạy xích Metropolis của `examples/P1/sampling` trên hai bướu của @ex:sim-two-humps với $w = 0.5$ và $w = 2.5$, trong $2 \cdot 10^5$ bước. Bỏ 1000 bước đầu, và so sánh sai số chuẩn ngây thơ với sai số của `BatchMeans` với 20 lô. Một lần chạy gồm $n$ trạng thái tương quan có giá trị bằng $n_{\text{eff}} = n \, (\text{naive SE} / \text{batch SE})^2$ mẫu độc lập. Tính $n_{\text{eff}}$ cho cả hai cỡ bước.
:::

::: exercise exr:sim-rejection-general {level=3}
Chứng minh hai mở rộng của @thm:rejection-correct.

1. Phân phối rời rạc: cho $p$ và $q$ là các phân phối trên một tập đếm được với $p(x) \le M q(x)$ với mọi $x$. Chấp nhận đề xuất $Y \sim q$ khi $V M q(Y) \le p(Y)$, với $V$ đều. Chứng minh rằng đầu ra có phân phối $p$ và tỉ lệ chấp nhận là $\frac1M$.
2. Mật độ chưa chuẩn hóa: cho $\tilde f = c f$ với một hằng số $c > 0$ chưa biết, và $\tilde f \le \tilde M g$. Chấp nhận khi $V \tilde M g(Y) \le \tilde f(Y)$. Chứng minh rằng đầu ra có mật độ $f$, và tìm tỉ lệ chấp nhận.
:::

::: exercise exr:sim-box-muller-full {level=3}
Chứng minh @thm:box-muller theo chiều ngược lại. Viết ánh xạ ngược $(z_1, z_2) \mapsto (u_1, u_2)$ với $u_1 = e^{-(z_1^2 + z_2^2)/2}$ và $u_2 = \theta / (2\pi)$, trong đó $\theta \in [0, 2\pi)$ là góc của $(z_1, z_2)$. Tính định thức Jacobi của nó, và suy ra mật độ của $(Z_1, Z_2)$ bằng @thm:jd-change-of-variables.
:::

::: exercise exr:sim-polar-method {level=3}
Trong @ex:sim-polar-method, cho $(V_1, V_2)$ đều trong hình tròn đơn vị bỏ đi tâm, và viết $V_1 = \sqrt S \cos \Theta$, $V_2 = \sqrt S \sin \Theta$.

1. Chứng minh rằng $S$ đều trên $(0, 1)$, $\Theta$ đều trên $[0, 2\pi)$, và chúng độc lập.
2. Kết luận bằng @thm:box-muller rằng phương pháp tọa độ cực trả về hai số chuẩn tắc độc lập.
3. Chứng minh rằng số cặp số đều trung bình cho mỗi cặp đầu ra là $\frac4\pi$.
:::

::: exercise exr:sim-control-optimal {level=3}
Chứng minh @eq:sim-control. Sau đó lấy $h(u) = e^u$ và $c(u) = u$ với $U$ đều trên $(0, 1)$. Tính $b^*$ và $\rho_{hc}^2$, và kiểm tra khẳng định rằng biến điều khiển loại bỏ 98 phần trăm phương sai.
:::

::: exercise exr:sim-hastings {level=3}
Cho $\pi > 0$ là một phân phối trên một tập hữu hạn và $Q$ là một ma trận chuyển với $Q(i, j) > 0$ khi và chỉ khi $Q(j, i) > 0$. Từ $i$, đề xuất $j$ với xác suất $Q(i, j)$ và chấp nhận nó với xác suất
$$ a(i, j) = \min\Big( 1, \frac{\pi(j) \, Q(j, i)}{\pi(i) \, Q(i, j)} \Big) . $$
Chứng minh rằng xích thỏa mãn cân bằng chi tiết với $\pi$, nên $\pi$ là phân phối dừng theo @prop:detailed-balance-stationary. Chứng minh rằng thuật toán chỉ cần biết $\pi$ sai khác một hằng số nhân.
:::

::: exercise exr:sim-importance {level=3}
Lấy mẫu theo trọng số. Cho $f$ và $g$ là các mật độ với $g > 0$ tại những chỗ $h f \ne 0$, và cho $Y_1, \dots, Y_n$ độc lập với mật độ $g$.

1. Chứng minh rằng $\hat\theta = \frac1n \sum_k h(Y_k) f(Y_k) / g(Y_k)$ là một ước lượng không chệch của $\theta = \mathbb{E}_f[h(X)]$, và tìm phương sai của nó.
2. Với $h \ge 0$ và $\theta > 0$, chứng minh rằng $g = h f / \theta$ cho phương sai 0. Vì sao một chương trình không thể dùng $g$ này?
3. Cho $p = \mathbb{P}(Z > 4) \approx 3.167 \cdot 10^{-5}$ với $Z \sim \mathcal N(0, 1)$. Với $g$ là mật độ của $\mathcal N(4, 1)$, chứng minh rằng trọng số là $f(y) / g(y) = e^{8 - 4y}$. Chứng minh rằng phương sai của một số hạng là $e^{16} (1 - \Phi(8)) - p^2$. So sánh số mẫu cần cho sai số tương đối 10 phần trăm với ước lượng thông thường.
:::

::: exercise exr:sim-alias-split {level=3}
Chứng minh rằng @alg:alias-method kết thúc với một bảng đúng, và có nhiều nhất $n - 1$ cột có bí danh khác với giá trị của chính nó. Gợi ý: chứng minh rằng chiều cao của các cột chưa hoàn tất luôn có tổng bằng số cột đó.
:::

::: exercise exr:sim-randu-planes {level=4}
Bài tập này nghiên cứu RANDU, $x_{k+1} = 65539 \, x_k \bmod 2^{31}$, theo Marsaglia [@marsaglia1968].

1. Suy ra @eq:sim-randu-planes, và chứng minh rằng số nguyên $c$ là một trong các số $-5, \dots, 9$.
2. Chứng minh rằng khoảng cách giữa hai mặt phẳng kề nhau $9x - 6y + z = c$ là $1 / \sqrt{118}$.
3. Với $U_0, U_1, U_2$ đều và độc lập, tổng $S = 9 U_0 - 6 U_1 + U_2$ có một mật độ $f_S$. Giải thích vì sao tỉ lệ các bộ ba của RANDU nằm trên mặt phẳng $c$ phải gần với $f_S(c)$. Tính $f_S(-5)$ và $f_S(2)$, và so sánh chúng với các số đếm 9356 và 111655 trong $10^6$ bộ ba ở @sec:sim-testing.
4. Marsaglia đã chứng minh rằng các bộ ba của mọi bộ sinh đồng dư tuyến tính với mô-đun $m$ nằm trên nhiều nhất $(6m)^{1/3}$ mặt phẳng song song. Tính cận này với $m = 2^{31}$ và so sánh nó với 15.
:::
