---
title: Lời giải
source: content/P1-probability/13-simulation/solutions.md
source_hash: "659abd36"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sim-generators
1. Từ 0 các trạng thái là $0, 1, 6, 7, 4, 5, 2, 3$ rồi lại 0. Vậy chu kỳ là 8, chu kỳ đầy đủ với mô-đun 8.
2. Bộ sinh có nhiều nhất $2^{32} \approx 4.3 \cdot 10^9$ trạng thái, nên chu kỳ của nó nhiều nhất bằng số này theo @prop:sim-period. Sau chừng ấy số, dãy lặp lại, và phần còn lại của lần chạy chép lại phần đầu của nó. Các mẫu không độc lập, và các thanh sai số là sai.
3. Một hạt giống cố định làm cho lần chạy tái lập được: một lỗi có thể được chạy lại và tìm ra. Một hạt giống cố định không cho thấy mã chạy đúng với các hạt giống khác, và một phép kiểm thử qua được với một hạt giống có thể qua được nhờ may mắn.
:::

::: answer chk:sim-inverse
1. $F(x) = x^3$ trên $[0, 1]$, nên $F^{-1}(u) = u^{1/3}$, và $0.125^{1/3} = 0.5$.
2. $F^{-1}(u) = u^{1/n}$, nên $X = U^{1/n}$ có phân phối của giá trị lớn nhất.
3. Hàm phân phối của con xúc xắc là $F(x) = \lfloor x \rfloor / 6$ với $0 \le x \le 6$. Vậy $F^{-1}(u) = \min\{k : k/6 \ge u\} = \lceil 6u \rceil$. Với $u$ không phải là bội của $\frac16$, $\lceil 6u \rceil = \lfloor 6u \rfloor + 1$. Các bội này có xác suất 0, nên $X = F^{-1}(U)$ với xác suất 1. Với $U = 0$, giá trị mà `Float64` có thể trả về, chương trình cho 1, một giá trị của con xúc xắc.
:::

::: answer chk:sim-discrete
1. Các tổng riêng là $0.1$, $0.3$ và $1$. Vậy $U = 0.05$ cho 0, $U = 0.25$ cho 1, và $U = 0.95$ cho 2. Giá trị $k$ cần $k + 1$ phép so sánh, và trung bình là $1 \cdot 0.1 + 2 \cdot 0.2 + 3 \cdot 0.7 = 2.6$.
2. Cột 0 cho 0. Cột 1 cho 1 với xác suất $0.6$ và 0 với xác suất $0.4$. Cột 2 cho 2 với xác suất $0.3$ và 1 với xác suất $0.7$. Mỗi cột có xác suất $\frac13$, nên phân phối là $\left(\frac{1.4}{3}, \frac{1.3}{3}, \frac{0.3}{3}\right) = \left(\frac{7}{15}, \frac{13}{30}, \frac{1}{10}\right) \approx (0.4667, 0.4333, 0.1)$.
3. Mỗi bước của phép xây dựng hoàn tất một cột ngắn, và nó lấp phần trên của cột đó từ một cột cao. Sau đó cột này không bị đụng tới nữa. Vậy mỗi cột chứa giá trị của chính nó và nhiều nhất một bí danh.
:::

::: answer chk:sim-rejection
1. Tỉ lệ chấp nhận là $\frac1M = 0.4$, nên $M = 2.5$. Số vòng $N$ có phân phối hình học, và $\mathbb{P}(N > 3) = 0.6^3 = 0.216$.
2. $f(x) = 6x(1 - x)$ có giá trị lớn nhất $\frac32$ tại $x = \frac12$, nên $M$ tốt nhất là $1.5$.
3. Ở chỗ $f(Y) \ge 1$, phép thử $V \le f(Y)$ luôn chấp nhận, nên đầu ra có mật độ tỉ lệ với $\min(f, 1)$ chứ không phải với $f$. Hàm bao phải thỏa mãn $f \le M g$, như trong @eq:sim-envelope.
:::

::: answer chk:sim-normal
1. $R = \sqrt{-2 \ln e^{-2}} = 2$ và góc là $2\pi \cdot \frac14 = \frac\pi2$. Vậy $(Z_1, Z_2) = (2 \cos \frac\pi2, 2 \sin \frac\pi2) = (0, 2)$.
2. $X = 5 + 2Z$, vì phương sai 4 là bình phương của độ lệch chuẩn 2 (@thm:normal-affine).
3. Tỉ lệ chấp nhận là diện tích hình tròn chia cho diện tích hình vuông, $\frac\pi4 \approx 0.785$. Vậy một tỉ lệ $1 - \frac\pi4 \approx 0.215$ bị loại bỏ.
:::

::: answer chk:sim-monte-carlo
1. Sai số chuẩn là $2 / \sqrt{10^4} = 0.02$, và khoảng là $3.2 \pm 1.96 \cdot 0.02 = [3.161, 3.239]$. Một nửa độ rộng $0.01$ cần $n = (1.96 \cdot 2 / 0.01)^2 = 392^2 = 153664$ mẫu.
2. Trung bình của cặp là $A = \frac12 (\sqrt U + \sqrt{1 - U})$. Hàm $\sqrt u$ tăng, nên $\rho \le 0$ theo @prop:sim-antithetic, và $\operatorname{Var}(A) \le \frac{\sigma^2}{2}$, phương sai với hai mẫu độc lập. Về số liệu, $\sigma^2 = \frac12 - \frac49 = \frac1{18}$ và $\operatorname{Cov}(\sqrt U, \sqrt{1 - U}) = \frac\pi8 - \frac49 \approx -0.0517$, nên $\rho \approx -0.93$. Cặp đối nghịch tốt hơn khoảng 14 lần so với hai mẫu độc lập.
3. Cũng là 98 phần trăm. Biến điều khiển $1 - u$ là một hàm affine của $u$, nên tương quan của nó với $e^U$ có cùng độ lớn và ngược dấu, và $v(b^*) = \sigma^2 (1 - \rho^2)$ trong @eq:sim-control chỉ phụ thuộc vào $\rho^2$. Giá trị $b^*$ tốt nhất đổi dấu.
:::

::: answer chk:sim-metropolis
1. Từ $i$ tới $j$: $\min(1, 0.04 / 0.1) = 0.4$. Từ $j$ tới $i$: $\min(1, 0.1 / 0.04) = 1$.
2. Thuật toán chỉ dùng $\pi$ qua tỉ số $\pi(j) / \pi(i)$, và hằng số bị triệt tiêu trong tỉ số này.
3. Không phải lúc nào cũng vậy. Một tỉ lệ chấp nhận cao thường có nghĩa là các bước nhỏ, và một xích với các bước nhỏ di chuyển chậm trong không gian. Xích với $w = 0.5$ trong @ex:sim-two-humps chấp nhận 91.5 phần trăm các đề xuất của nó và có trung bình tệ nhất.
:::

::: answer chk:sim-testing
1. $E_i = 100$, và $X^2 = (100 + 100 + 0 + 25 + 25 + 0) / 100 = 2.5$. Với $k - 1 = 5$ bậc tự do, điểm 95 phần trăm là $11.07$, nên phép kiểm định không bác bỏ con xúc xắc cân đối.
2. $D_{400} > 1.36 / \sqrt{400} = 0.068$.
3. Các điểm thỏa mãn $x_{(k)} \approx 3 + 2 z_k$, trong đó $z_k$ là các phân vị chuẩn. Vậy mẫu trông như một mẫu của $3 + 2Z$, tức là của $\mathcal N(3, 4)$, với trung bình 3 và độ lệch chuẩn 2.
:::

## Bài tập

::: solution exr:sim-inverse-practice
1. $F(x) = x^2$, nên $F^{-1}(u) = \sqrt u$, và $u = 0.25$ cho $0.5$.
2. Giải $u = \frac12 + \frac1\pi \arctan x$: $F^{-1}(u) = \tan\big(\pi (u - \frac12)\big)$, và $u = 0.25$ cho $\tan(-\frac\pi4) = -1$.
3. Giải $u = 1 / (1 + e^{-x})$: $e^{-x} = (1 - u)/u$, nên $F^{-1}(u) = \ln \frac{u}{1 - u}$, và $u = 0.25$ cho $\ln \frac13 \approx -1.0986$.
:::

::: solution exr:sim-lcg-hand
Với $a = 3$ các trạng thái là $1, 3, 2, 6, 4, 5, 1$, nên chu kỳ là 6. Với $a = 2$ chúng là $1, 2, 4, 1$, và chu kỳ là 3. Từ hạt giống 0, bộ sinh đứng yên ở 0, với chu kỳ 1. Vì $x_k = a^k x_0 \bmod 7$, chu kỳ từ một hạt giống $x_0 \ne 0$ là số $k \ge 1$ nhỏ nhất với $a^k \equiv 1 \pmod 7$. Các lũy thừa cho các chu kỳ 1, 3, 6, 3, 6, 2 với $a = 1, \dots, 6$. Vậy $a = 3$ và $a = 5$ cho chu kỳ 6. Chúng là các căn nguyên thủy modulo 7.
:::

::: solution exr:sim-discrete-order
1. Các tổng riêng là $0.1, 0.3, 0.6, 1$. Vậy $U = 0.35$ cho 3 và $U = 0.72$ cho 4.
2. Theo thứ tự 1, 2, 3, 4, giá trị $k$ cần $k$ phép so sánh, và trung bình là $\sum_k k \cdot \frac{k}{10} = \frac{1 + 4 + 9 + 16}{10} = 3$. Theo thứ tự 4, 3, 2, 1, giá trị 4 cần một phép so sánh, 3 cần hai, và cứ thế, và trung bình là $1 \cdot 0.4 + 2 \cdot 0.3 + 3 \cdot 0.2 + 4 \cdot 0.1 = 2$. Thứ tự thứ hai cho các giá trị khác với một số $U$, nhưng cùng một phân phối. Tìm kiếm theo thứ tự xác suất giảm dần là nhanh nhất.
:::

::: solution exr:sim-sample-size
Nửa độ rộng là $1.96 \sqrt{p(1 - p)/n}$. Với $p = 0.3$ và nửa độ rộng $0.005$, $n = 1.96^2 \cdot 0.21 / 0.005^2 \approx 32270$. Vì $p(1 - p) \le \frac14$, số $n = 1.96^2 \cdot 0.25 / 0.005^2 = 38416$ là đủ với mọi $p$. Giảm độ rộng đi một nửa cần số mẫu gấp bốn lần.
:::

::: solution exr:sim-chi-squared-hand
Các số đếm kỳ vọng là $(500, 300, 200)$, và
$$ X^2 = \frac{40^2}{500} + \frac{20^2}{300} + \frac{20^2}{200} = 3.2 + 1.33 + 2 = 6.53 . $$
Với $k - 1 = 2$ bậc tự do, điểm 95 phần trăm là $5.99$. Vậy phép kiểm định bác bỏ phân phối này ở mức $0.05$.
:::

::: solution exr:sim-alias-hand
Các chiều cao là $h = \left(2, \frac43, \frac13, \frac13\right)$, với Small $= [2, 3]$ và Large $= [0, 1]$.

1. $s = 3$, $l = 1$: $\mathrm{Prob}(3) = \frac13$, $\mathrm{Alias}(3) = 1$, và $h(1) = \frac43 - \frac23 = \frac23$. Cột 1 chuyển sang Small $= [2, 1]$.
2. $s = 1$, $l = 0$: $\mathrm{Prob}(1) = \frac23$, $\mathrm{Alias}(1) = 0$, và $h(0) = 2 - \frac13 = \frac53$.
3. $s = 2$, $l = 0$: $\mathrm{Prob}(2) = \frac13$, $\mathrm{Alias}(2) = 0$, và $h(0) = \frac53 - \frac23 = 1$. Cột 0 ở lại trong Large.
4. Small rỗng, nên $\mathrm{Prob}(0) = 1$ và $\mathrm{Alias}(0) = 0$.

Bảng là $\mathrm{Prob} = \left(1, \frac23, \frac13, \frac13\right)$ và $\mathrm{Alias} = (0, 0, 0, 1)$. Theo @eq:sim-alias-law, giá trị 0 nhận $\frac14 \left(1 + \frac13 + \frac23\right) = \frac12$ từ các cột 0, 1 và 2. Giá trị 1 nhận $\frac14 \left(\frac23 + \frac23\right) = \frac13$ từ các cột 1 và 3. Các giá trị 2 và 3 mỗi giá trị nhận $\frac14 \cdot \frac13 = \frac1{12}$.
:::

::: solution exr:sim-integral-transform
Trước hết cho $0 < u < 1$ và $y = F^{-1}(u)$. Ta chứng minh $F(y) = u$. Theo quy tắc đổi chỗ với $x = y$, $u \le F(y)$. Mỗi $x < y$ có $F(x) < u$, cũng theo quy tắc đổi chỗ. Vì $F$ liên tục, $F(y) = \lim_{x \uparrow y} F(x) \le u$. Vậy $F(y) = u$.

Bây giờ quy tắc đổi chỗ cho $\{F(X) \ge u\} = \{X \ge y\}$. Vậy
$$ \mathbb{P}(F(X) \ge u) = 1 - \mathbb{P}(X < y) = 1 - F(y) = 1 - u , $$
trong đó $\mathbb{P}(X < y) = \mathbb{P}(X \le y) = F(y)$ vì $F$ không có bước nhảy tại $y$. Vậy $\mathbb{P}(F(X) < u) = u$ với mọi $u \in (0, 1)$. Các biến cố $\{F(X) < u + \frac1n\}$ giảm về $\{F(X) \le u\}$, nên $\mathbb{P}(F(X) \le u) = \lim_n (u + \frac1n) = u$ theo tính liên tục của xác suất (@thm:continuity-of-probability). Với $u$ gần 1, hãy dùng giới hạn qua các số nhỏ hơn 1, và $F(X) \in [0, 1]$ với $\mathbb{P}(F(X) = 0) = \mathbb{P}(F(X) = 1) = 0$ theo cùng công thức đó. Đây là hàm phân phối của phân phối đều trên $(0, 1)$.
:::

::: solution exr:sim-antithetic-square
1. $\operatorname{Var}(U^2) = \frac15 - \frac19 = \frac4{45}$, nên trung bình thông thường của $2n$ mẫu có phương sai $\frac{4}{45 \cdot 2n} = \frac{2}{45 n}$.
2. Trung bình của cặp là $A = \frac12 \big(U^2 + (1 - U)^2\big) = U^2 - U + \frac12$. Khi đó $\operatorname{Var}(A) = \mathbb{E}[(U^2 - U)^2] - \left(\frac13 - \frac12\right)^2 = \frac1{30} - \frac1{36} = \frac1{180}$. Với $n$ cặp, phương sai là $\frac1{180 n}$, nhỏ hơn tám lần so với $\frac{2}{45 n} = \frac{8}{180 n}$.
3. Với $h(u) = (u - \frac12)^2$, $h(1 - U) = h(U)$, nên $\rho = 1$ và $\operatorname{Var}(A) = \sigma^2 = \frac1{80} - \frac1{144} = \frac1{180}$. Hai mẫu độc lập cho $\frac{\sigma^2}{2} = \frac1{360}$, nên các cặp đối nghịch kém hơn hai lần. Hàm này không đơn điệu, và @prop:sim-antithetic không áp dụng được.
:::

::: solution exr:sim-metropolis-hand
Các tỉ số là $\pi(j)/\pi(i) = j/i$. Từ 1, bước đi tới 2 được chấp nhận, và bước đi tới 0 bị loại bỏ. Ma trận là
$$ P = \begin{pmatrix} \frac12 & \frac12 & 0 & 0 \\ \frac14 & \frac14 & \frac12 & 0 \\ 0 & \frac13 & \frac16 & \frac12 \\ 0 & 0 & \frac38 & \frac58 \end{pmatrix} . $$
Chẳng hạn $P(3, 2) = \frac12 \cdot \frac23$ và $P(4, 3) = \frac12 \cdot \frac34$. Với $\pi = \frac1{10}(1, 2, 3, 4)$: $\pi(1) P(1, 2) = \frac1{20} = \pi(2) P(2, 1)$, $\pi(2) P(2, 3) = \frac1{10} = \pi(3) P(3, 2)$, và $\pi(3) P(3, 4) = \frac3{20} = \pi(4) P(4, 3)$. Vậy $\pi$ là phân phối dừng theo @prop:detailed-balance-stationary. Xích là tối giản và $P(1, 1) > 0$, nên nó không tuần hoàn, và nó hội tụ về $\pi$ theo @thm:markov-convergence.
:::

::: solution exr:sim-ks-free
Phân phối của $D_n$ chỉ phụ thuộc vào phân phối đồng thời của $X_1, \dots, X_n$. Theo @thm:inverse-transform, ta có thể lấy $X_k = F^{-1}(U_k)$ với $U_1, \dots, U_n$ độc lập và đều. Theo quy tắc đổi chỗ, $X_k \le x$ đúng khi $U_k \le F(x)$. Vậy $F_n(x) = G_n(F(x))$ với mọi $x$, và
$$ D_n = \sup_{x} \big| G_n(F(x)) - F(x) \big| = \sup_{t \in F(\mathbb{R})} |G_n(t) - t| . $$
Vì $F$ liên tục với các giới hạn 0 và 1, tập giá trị $F(\mathbb{R})$ của nó chứa khoảng $(0, 1)$ theo định lý giá trị trung gian, và nằm trong $[0, 1]$. Với xác suất 1, không $U_k$ nào bằng 0 hoặc 1, nên $G_n(t) - t$ bằng 0 tại $t = 0$ và $t = 1$ và liên tục từ phía trong tại đó. Vậy cận trên đúng trên $F(\mathbb{R})$ bằng cận trên đúng trên $[0, 1]$.
:::

::: solution exr:sim-lean
Tập này là khoảng $(0, F(x)]$. Quy tắc đổi chỗ biến $G(u) \le x$ thành $u \le F(x)$, và $F(x) \le 1$ làm cho điều kiện $u \le 1$ tự động đúng. Sau đó `Real.volume_Ioc` cho độ dài của nó.

```lean
open MeasureTheory Set

example (F G : ℝ → ℝ) (hF : ∀ x, F x ≤ 1)
    (hG : ∀ u ∈ Ioc (0 : ℝ) 1, ∀ x, G u ≤ x ↔ u ≤ F x) (x : ℝ) :
    volume {u : ℝ | u ∈ Ioc 0 1 ∧ G u ≤ x} = ENNReal.ofReal (F x) := by
  have h : {u : ℝ | u ∈ Ioc 0 1 ∧ G u ≤ x} = Ioc 0 (F x) := by
    ext u
    simp only [mem_setOf_eq, mem_Ioc]
    constructor
    · rintro ⟨⟨h0, h1⟩, hu⟩
      exact ⟨h0, (hG u ⟨h0, h1⟩ x).1 hu⟩
    · rintro ⟨h0, hu⟩
      exact ⟨⟨h0, hu.trans (hF x)⟩, (hG u ⟨h0, hu.trans (hF x)⟩ x).2 hu⟩
  rw [h, Real.volume_Ioc, sub_zero]
```

Nếu $F(x) \le 0$, khoảng này rỗng và `ENNReal.ofReal (F x)` bằng 0, nên chứng minh không cần xét riêng trường hợp này.
:::

::: solution exr:sim-envelope-compute
Phép kiểm thử `TestWrongEnvelope` của gói rút $10^5$ mẫu với mỗi hằng số. Cận là $1.36 / \sqrt{10^5} = 0.00430$.

| $M$ | trung bình | $D_n$ |
|---:|---:|---:|
| $2.109375$ | $0.3332$ | $0.00211$ |
| $1.5$ | $0.3440$ | $0.04600$ |

Bộ lấy mẫu đúng qua được, và bộ lấy mẫu sai trượt với hệ số mười. Với $M = 1.5$, bộ lấy mẫu chấp nhận $Y$ với xác suất $\min(1, f(Y)/1.5)$, nên nó rút từ mật độ tỉ lệ với $\min(f(x), 1.5)$ trên $[0, 1]$. Phân phối này có ít khối lượng hơn gần mốt $\frac14$, và trung bình của nó lớn hơn $\frac13$.
:::

::: solution exr:sim-metropolis-compute
Phép kiểm thử `TestMetropolisErrorBars` giữ lại $n = 199000$ trạng thái. Sai số chuẩn ngây thơ là $0.0050$ với cả hai cỡ bước, vì nó chỉ phụ thuộc vào độ phân tán của phân phối và vào $n$. Các sai số chuẩn theo lô là $0.0957$ với $w = 0.5$ và $0.0250$ với $w = 2.5$. Vậy
$$ n_{\text{eff}} \approx 199000 \cdot \Big(\frac{0.0050}{0.0957}\Big)^2 \approx 540 , \qquad n_{\text{eff}} \approx 199000 \cdot \Big(\frac{0.0050}{0.0250}\Big)^2 \approx 7960 . $$
Xích chậm có giá trị bằng khoảng 540 mẫu độc lập, xích tốt hơn khoảng 8000. Cả hai đều ít hơn rất nhiều so với 199000 trạng thái.
:::

::: solution exr:sim-rejection-general
1. Với mỗi $x$ có $q(x) > 0$, $\mathbb{P}(Y = x, \text{accept}) = q(x) \cdot \frac{p(x)}{M q(x)} = \frac{p(x)}{M}$. Ở chỗ $q(x) = 0$, cũng có $p(x) = 0$. Tổng theo $x$ là $\frac1M$, tỉ lệ chấp nhận. Với điều kiện được chấp nhận, giá trị là $x$ với xác suất $p(x)$. Các vòng độc lập, nên đầu ra có phân phối $p$, như trong chứng minh của @thm:rejection-correct.
2. Chia cho $c$: $f \le (\tilde M / c) g$, và phép thử $V \tilde M g(Y) \le \tilde f(Y)$ chính là phép thử $V (\tilde M / c) g(Y) \le f(Y)$. Vậy đây là bộ lấy mẫu của @thm:rejection-correct với $M = \tilde M / c$. Đầu ra có mật độ $f$, và tỉ lệ chấp nhận là $c / \tilde M = \int \tilde f / \tilde M$.
:::

::: solution exr:sim-box-muller-full
Ánh xạ $T(u_1, u_2) = (z_1, z_2)$ là một song ánh từ $(0, 1)^2$ lên mặt phẳng bỏ đi nửa đường thẳng $\{z_2 = 0, z_1 \ge 0\}$, tập có xác suất 0. Đặt $r^2 = z_1^2 + z_2^2$. Ánh xạ ngược có $u_1 = e^{-r^2/2}$ và $u_2 = \theta / (2\pi)$, với $\partial \theta / \partial z_1 = -z_2 / r^2$ và $\partial \theta / \partial z_2 = z_1 / r^2$. Vậy
$$ \det \frac{\partial(u_1, u_2)}{\partial(z_1, z_2)} = \frac{1}{2\pi} \det \begin{pmatrix} -z_1 e^{-r^2/2} & -z_2 e^{-r^2/2} \\ -z_2 / r^2 & z_1 / r^2 \end{pmatrix} = -\frac{1}{2\pi} e^{-r^2/2} . $$
Mật độ của $(U_1, U_2)$ bằng 1 trên hình vuông. Theo @thm:jd-change-of-variables, mật độ của $(Z_1, Z_2)$ là $\frac{1}{2\pi} e^{-(z_1^2 + z_2^2)/2} = \varphi(z_1) \varphi(z_2)$. Vậy $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn tắc theo @thm:independence-product-density.
:::

::: solution exr:sim-polar-method
1. Điểm này đều trong hình tròn có diện tích $\pi$. Với $0 < s \le 1$ và $0 \le t \le 2\pi$, tập $\{S \le s, \Theta \le t\}$ là một hình quạt có bán kính $\sqrt s$ và góc $t$, có diện tích $\frac12 s t$. Vậy $\mathbb{P}(S \le s, \Theta \le t) = s \cdot \frac{t}{2\pi}$. Đây là tích của các hàm phân phối của các phân phối đều trên $(0, 1)$ và trên $[0, 2\pi)$, nên $S$ và $\Theta$ độc lập với các phân phối này.
2. $V_1 / \sqrt S = \cos \Theta$ và $V_2 / \sqrt S = \sin \Theta$. Vậy đầu ra là $\big(\sqrt{-2 \ln S} \cos \Theta, \sqrt{-2 \ln S} \sin \Theta\big)$, chính là đầu ra của @thm:box-muller với $U_1 = S$ và $U_2 = \Theta / (2\pi)$. Hai biến này độc lập và đều, nên hai số là độc lập và có phân phối chuẩn tắc.
3. Một cặp được chấp nhận với xác suất $\frac{\pi}{4}$, diện tích hình tròn chia cho diện tích hình vuông $(-1, 1)^2$. Tâm có xác suất 0. Số cặp có phân phối hình học với trung bình $\frac4\pi \approx 1.27$.
:::

::: solution exr:sim-control-optimal
Ước lượng dùng $h(X) - b(c(X) - \mathbb{E}[c(X)])$, có trung bình $\theta$. Theo @prop:jd-covariance-rules, phương sai của nó là $v(b) = \sigma^2 - 2b \operatorname{Cov}(h, c) + b^2 \operatorname{Var}(c)$. Đây là một tam thức bậc hai theo $b$ với hệ số cao nhất dương, và $v'(b) = 0$ tại $b^* = \operatorname{Cov}(h, c) / \operatorname{Var}(c)$. Khi đó
$$ v(b^*) = \sigma^2 - \frac{\operatorname{Cov}(h, c)^2}{\operatorname{Var}(c)} = \sigma^2 \Big( 1 - \frac{\operatorname{Cov}(h, c)^2}{\sigma^2 \operatorname{Var}(c)} \Big) = \sigma^2 (1 - \rho_{hc}^2) . $$
Với $h(u) = e^u$ và $c(u) = u$: $\mathbb{E}[U e^U] = 1$ bằng tích phân từng phần, nên $\operatorname{Cov}(e^U, U) = 1 - \frac{e - 1}{2} = \frac{3 - e}{2} \approx 0.14086$. Với $\operatorname{Var}(U) = \frac1{12}$, $b^* = 6(3 - e) \approx 1.690$. Ngoài ra $\sigma^2 = \frac{e^2 - 1}{2} - (e - 1)^2 \approx 0.24204$. Vậy $\rho_{hc}^2 = 0.14086^2 / (0.24204 / 12) \approx 0.984$, và biến điều khiển loại bỏ 98.4 phần trăm phương sai.
:::

::: solution exr:sim-antithetic-monotone
Cho $h$ tăng; trường hợp giảm cũng vậy với $-h$. Với mọi $u$ và $v$ trong $(0, 1)$, các số $h(u) - h(v)$ và $h(1 - u) - h(1 - v)$ trái dấu hoặc bằng 0, vì $u \ge v$ cho $1 - u \le 1 - v$. Vậy
$$ \big( h(u) - h(v) \big) \big( h(1 - u) - h(1 - v) \big) \le 0 . $$
Đặt $u = U$ và $v = V$ với $V$ là một bản sao độc lập của $U$, và lấy kỳ vọng. Khai triển tích. Các cặp $(U, 1 - U)$ và $(V, 1 - V)$ có cùng phân phối và độc lập, nên bốn số hạng cho
$$ 2 \, \mathbb{E}[h(U) h(1 - U)] - 2 \, \mathbb{E}[h(U)] \, \mathbb{E}[h(1 - V)] = 2 \operatorname{Cov}\big(h(U), h(1 - U)\big) \le 0 . $$
Vậy $\rho \le 0$.
:::

::: solution exr:sim-hastings
Với $j \ne i$, xích đi từ $i$ tới $j$ với xác suất $P(i, j) = Q(i, j) \, a(i, j)$. Nếu $Q(i, j) = 0$ thì $Q(j, i) = 0$, và cả hai vế của cân bằng chi tiết bằng 0. Trong trường hợp còn lại
$$ \pi(i) P(i, j) = \min\big( \pi(i) Q(i, j), \ \pi(j) Q(j, i) \big) , $$
vì $\pi(i) Q(i, j) \min(1, r) = \min(\pi(i) Q(i, j), \pi(i) Q(i, j) r)$ với $r = \pi(j) Q(j, i) / (\pi(i) Q(i, j))$. Vế phải không đổi khi $i$ và $j$ đổi chỗ cho nhau, nên $\pi(i) P(i, j) = \pi(j) P(j, i)$. Với $j = i$ không có gì để kiểm tra. Vậy $\pi$ là phân phối dừng theo @prop:detailed-balance-stationary. Thuật toán chỉ dùng $\pi$ trong tỉ số $\pi(j) / \pi(i)$, nơi một thừa số hằng bị triệt tiêu. Với $Q$ đối xứng, quy tắc này chính là quy tắc của @alg:metropolis.
:::

::: solution exr:sim-importance
1. $\mathbb{E}\big[h(Y) f(Y) / g(Y)\big] = \int h(y) \frac{f(y)}{g(y)} g(y) \, dy = \int h f = \theta$. Theo @thm:variance-of-sum,
$$ \operatorname{Var}(\hat\theta) = \frac1n \Big( \int \frac{h^2 f^2}{g} - \theta^2 \Big) . $$
2. Với $g = h f / \theta$, mỗi số hạng là $h f / g = \theta$, một hằng số, và phương sai bằng 0. Một chương trình không thể dùng $g$ này, vì $g$ chứa số $\theta$ chưa biết.
3. $f(y) / g(y) = \exp\big(-\frac{y^2}{2} + \frac{(y - 4)^2}{2}\big) = e^{8 - 4y}$. Mô-men bậc hai của một số hạng là $\mathbb{E}[\mathbf{1}_{Y > 4} e^{16 - 8Y}]$. Viết $Y = 4 + W$ với $W \sim \mathcal N(0, 1)$. Nó bằng $e^{-16} \mathbb{E}[e^{-8W} \mathbf{1}_{W > 0}] = e^{-16} e^{32} (1 - \Phi(8))$, vì $e^{-8w} \varphi(w) = e^{32} \varphi(w + 8)$. Vậy phương sai của một số hạng là $e^{16}(1 - \Phi(8)) - p^2 \approx 4.52 \cdot 10^{-9}$, và độ lệch chuẩn của nó là $2.12 \, p$. Một nửa độ rộng tương đối 10 phần trăm cần $n = (1.96 \cdot 2.12 / 0.1)^2 \approx 1730$ mẫu. Ước lượng thông thường cần $n \approx 3.84 / (p \cdot 0.01) \approx 1.2 \cdot 10^7$, nhiều hơn bảy nghìn lần. Phép kiểm thử `TestImportanceTail` cho kết quả phù hợp. Với $10^4$ mẫu, lấy mẫu theo tầm quan trọng cho $3.206 \cdot 10^{-5}$ với sai số chuẩn tương đối $0.022$. Monte Carlo thông thường với $10^6$ mẫu cho $3.4 \cdot 10^{-5}$ với sai số chuẩn tương đối $0.18$.
:::

::: solution exr:sim-alias-split
Gọi một cột là hoàn tất khi bước 3 hoặc bước 5 gán các mục của nó. Khẳng định là các chiều cao $h$ của các cột chưa hoàn tất có tổng bằng số cột đó. Lúc đầu tổng là $\sum n p(i) = n$. Bước 3 hoàn tất $s$ và hạ $h(l)$ đi $1 - h(s)$, nên tổng giảm $h(s) + (1 - h(s)) = 1$, và số cột giảm 1.

Vòng lặp kết thúc khi Small hoặc Large rỗng, sau nhiều nhất $n$ vòng. Nếu Small rỗng, mọi chiều cao chưa hoàn tất đều ít nhất bằng 1 và có tổng bằng số cột đó, nên chúng đều bằng 1. Nếu Large rỗng, mọi chiều cao đều nhỏ hơn 1 và có tổng bằng số cột đó, điều chỉ có thể xảy ra khi không còn cột nào. Vậy bước 5 chỉ gán xác suất 1 cho các cột có chiều cao 1.

Về phân phối: giá trị $j$ bắt đầu với khối lượng $h_0(j) = n p(j)$. Mỗi vòng mà $j$ là cột cao $l$ chuyển khối lượng $1 - h(s)$ lên phần trên của cột $s$, và $j$ giữ phần còn lại trong cột của chính nó. Vậy tổng khối lượng của $j$ trong bảng vẫn là $n p(j)$, và bộ lấy mẫu cho $j$ với xác suất $p(j)$, như @eq:sim-alias-law nói.

Trong mỗi vòng, cột $l$ ở lại trong một trong hai danh sách. Vậy cột $l$ cuối cùng được hoàn tất ở bước 5, với giá trị của chính nó làm bí danh. Do đó ít nhất một cột không có bí danh thực sự, và nhiều nhất $n - 1$ cột bị tách.
:::

::: solution exr:sim-randu-planes
1. Phép suy ra nằm trong @sec:sim-testing. Vì $0 < u_k < 1$, tổng $9 u_k - 6 u_{k+1} + u_{k+2}$ nằm thực sự giữa $-6$ và $10$. Vậy $c \in \{-5, \dots, 9\}$.
2. Hai mặt phẳng song song $\mathbf{n} \cdot \mathbf{x} = c$ và $\mathbf{n} \cdot \mathbf{x} = c + 1$ cách nhau một khoảng $1 / |\mathbf{n}|$, với $\mathbf{n} = (9, -6, 1)$ và $|\mathbf{n}| = \sqrt{81 + 36 + 1} = \sqrt{118}$.
3. Chu kỳ đầy đủ của RANDU rải các điểm của nó đều trên mỗi mặt phẳng, với cùng một mật độ trên mỗi mặt phẳng. Vậy tỉ lệ của mặt phẳng $c$ tỉ lệ với diện tích phần mặt phẳng nằm trong hình lập phương. Với một điểm đều trong hình lập phương, $f_S(c)$ là diện tích này chia cho $|\mathbf{n}|$, nên các tỉ lệ gần với $f_S(c)$. Tổng $A = 9 U_0 - 6 U_1$ có mật độ tăng tuyến tính từ 0 tại $-6$ tới $\frac19$ tại 0, giữ $\frac19$ cho tới 3, và giảm về 0 tại 9. Khi đó $f_S(c) = \int_{c - 1}^{c} f_A$. Vậy $f_S(-5) = \int_{-6}^{-5} \frac{s + 6}{54} \, ds = \frac1{108} \approx 0.00926$ và $f_S(2) = \frac19 \approx 0.1111$. Phép kiểm định tìm được các tỉ lệ $0.00936$ và $0.1117$.
4. $(6 \cdot 2^{31})^{1/3} \approx 2344$. RANDU dùng 15 mặt phẳng, ít hơn rất nhiều so với mức cận cho phép, nên các khoảng trống $0.092$ của nó là rộng. Một hệ số nhân tốt cho mô-đun này đặt các bộ ba trên nhiều mặt phẳng hơn hẳn, gần nhau hơn nhiều.
:::
