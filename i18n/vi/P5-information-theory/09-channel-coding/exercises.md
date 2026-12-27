---
title: "Bài tập"
source: content/P5-information-theory/09-channel-coding/exercises.md
source_hash: "5e6d1c6c"
translator: agent
reviewed_by: ""
---

::: exercise exr:ccth-small-table {level=1}
Cho $p(0, 0) = \frac12$, $p(0, 1) = p(1, 1) = \frac14$ và $p(1, 0) = 0$. Lấy $n = 2$ và $\varepsilon = 0.4$.

1. Tìm tất cả các cặp từ trong $A_\varepsilon^2$.
2. Tập này có xác suất bao nhiêu đối với cặp thật, và bao nhiêu đối với hai từ độc lập có cùng các phân phối biên?
3. So sánh với các cận của @thm:ccth-joint-aep.
:::

::: exercise exr:ccth-table-size {level=1}
Một mã ngẫu nhiên với tốc độ $\frac12$ và các từ gồm $n$ bit được lưu dưới dạng một bảng. Một bộ giải mã đọc một tỉ hàng trong một giây.

1. Cho $n = 60$. Bảng cần bao nhiêu gigabyte, và bộ giải mã đọc trong bao lâu?
2. Trả lời câu hỏi tương tự với $n = 128$, dùng năm thay cho giây.
3. Một ma trận sinh với $k = 64$ và $n = 128$ cần bao nhiêu bit?
:::

::: exercise exr:ccth-polar-four {level=1}
Cho $\alpha = 0.3$.

1. Tính bốn số $Z_2(i)$ và kiểm tra trung bình của chúng.
2. Chọn hai vị trí tốt nhất. Tìm từ mã cho các bit $u_3$ và $u_4$, và sai số chính xác của mã. So sánh sai số này với cận của @prop:ccth-polar-code.
:::

::: exercise exr:ccth-bsc-rate {level=1}
Lấy kênh nhị phân đối xứng với nhiễu 0.2.

1. Trong các tốc độ $\frac15$, $\frac14$ và $\frac3{10}$, những tốc độ nào đạt được?
2. Bạn muốn gửi 1000 bit với 3000 lần dùng kênh. Phần đảo yếu nói gì?
3. Gửi mỗi bit ba lần, và quyết định theo đa số. Cách làm này tạo ra một kênh mới với ít nhiễu hơn, và mỗi lần dùng kênh mới tốn ba lần dùng kênh cũ. Các mã cho kênh mới có thể đạt những tốc độ nào trên mỗi lần dùng kênh cũ?
:::

::: exercise exr:ccth-nearest-word {level=2}
Lấy ngẫu nhiên $M$ từ, mỗi từ gồm $n$ bit cân đối, mọi bit đều độc lập, cho kênh nhị phân đối xứng với nhiễu $0 < p < \frac12$. Bộ giải mã lấy từ có khoảng cách nhỏ nhất đến đầu ra. Nếu nhiều từ cùng có khoảng cách nhỏ nhất, bộ giải mã chọn một từ trong số đó, mỗi từ với cùng xác suất.

1. Nhiễu lật $t$ bit. Gọi $a$ là xác suất để một từ ngẫu nhiên có khoảng cách $t$ đến đầu ra, và $b$ là xác suất để có khoảng cách lớn hơn. Chỉ ra rằng bộ giải mã đúng với xác suất $\frac{(a + b)^M - b^M}{M a}$.
2. Tính trung bình của sai số với $n = 3$, $M = 2$ và $p = 0.1$.
3. Cho $R < 1 - h(p)$ và $M = \lceil 2^{nR} \rceil$. Dùng @cor:aepr-ball, chỉ ra rằng trung bình của sai số dần tới 0. Kết quả này chứng minh định lý mã hóa cho kênh này mà không cần các tập điển hình.
:::

::: exercise exr:ccth-feinstein {level=2 source=polyanskiywu2025}
Cho $W$ là một kênh, $p$ là một phân phối trên $\mathcal{X}$, $M \ge 1$, $\gamma > 0$ và
$$ \varepsilon = \mathbb{P}\big( i(X; Y) \le \log M + \gamma \big) + 2^{-\gamma} . $$
Với $\varepsilon < 1$, ta chọn các từ lần lượt từng từ một. Với một đầu vào $x$, gọi $B_x$ là tập các đầu ra $y$ có $i(x; y) > \log M + \gamma$. Giả sử đã chọn $x_1, \ldots, x_k$, với các tập rời nhau $D_1, \ldots, D_k$. Lấy $x_{k+1}$ là một đầu vào bất kỳ có $W(D_{k+1} \mid x_{k+1}) \ge 1 - \varepsilon$, trong đó $D_{k+1}$ là tập $B_{x_{k+1}}$ sau khi bỏ đi $D_1, \ldots, D_k$.

1. Chỉ ra rằng $q(B_x) \le \frac{2^{-\gamma}}M$ với mỗi $x$.
2. Chỉ ra rằng quy trình này không dừng trước khi có đủ $M$ từ. Vậy tồn tại một mã có sai số *lớn nhất* không vượt quá $\varepsilon$.
3. So sánh với @cor:ccth-simple. Bạn được lợi gì?
:::

::: exercise exr:ccth-erasure-exponent {level=2}
Lấy kênh xóa với $0 < \alpha < 1$ và các bit đầu vào cân đối.

1. Chỉ ra rằng $E_0(\rho) = - \log \big( (1 - \alpha) \, 2^{-\rho} + \alpha \big)$.
2. Đặt $E(R) = \max_{0 \le \rho \le 1} (E_0(\rho) - \rho R)$. Chỉ ra rằng $\rho$ tốt nhất bằng 1 khi và chỉ khi $R \le \frac{1 - \alpha}{1 + \alpha}$.
3. Chỉ ra rằng $E(R) = d(1 - R \,\Vert\, \alpha)$ với $\frac{1 - \alpha}{1 + \alpha} \le R < 1 - \alpha$. Điều này nói gì về các bit bị mất?
4. Cho $\alpha = \frac12$. Tính $E(0.25)$ và $E(0.4)$. Độ dài nào là đủ cho $R = 0.4$ và sai số không vượt quá $10^{-6}$?
:::

::: exercise exr:ccth-two-words {level=2}
Một mã cho kênh nhị phân đối xứng với nhiễu $0 < p < \frac12$ chỉ có hai từ. Hai từ này khác nhau ở $D$ vị trí. Đặt $r = 2 \sqrt{p (1 - p)}$.

1. Chỉ ra rằng sai số của bộ giải mã tốt nhất không vượt quá $r^D$.
2. Lấy ngẫu nhiên hai từ gồm các bit cân đối. Chỉ ra rằng trung bình của $r^D$ là $2^{-n E_0(1)}$ với @eq:ccth-e0-bsc.
3. Cho $p = 0.1$. So sánh số mũ của phần 2 với các số mũ của $r^D$ khi $D = \frac n2$ và khi $D = n$.
4. Hầu hết các cặp ngẫu nhiên có $D \approx \frac n2$. Những khoảng cách nào quyết định trung bình trong phần 2? Điều này dạy ta gì về các mã ngẫu nhiên ở các tốc độ gần 0?
:::

::: exercise exr:ccth-one-type {level=2}
Cho $W$ là một kênh rời rạc không nhớ.

1. Chỉ ra rằng mỗi mã $(n, M)$ chứa một mã với ít nhất $\frac M{(n + 1)^{|\mathcal{X}|}}$ thông điệp mà mọi từ mã đều có cùng kiểu, và rằng sai số lớn nhất của mã đó không lớn hơn.
2. Bảng chữ cái đầu vào có hai chữ cái, $n = 1000$ và $M = 2^{500}$. Nhiều nhất bao nhiêu bit của $\log M$ bị mất?
3. Mọi từ mã của một mã $(n, M)$ với $M \ge 2$ đều có kiểu $P$, và sai số trung bình của mã là $e < 1$. Chỉ ra rằng $\log M \le \frac{n I(P, W) + 1}{1 - e}$.
:::

::: exercise exr:ccth-linear-distance {level=2}
Cho $G$ là một ma trận gồm các bit cân đối độc lập với $k$ hàng và $n$ cột, và $0 < a < \frac12$.

1. Chỉ ra rằng với xác suất ít nhất là $1 - 2^{k - n (1 - h(a))}$, mỗi từ $uG$ với $u \ne 0$ có nhiều hơn $an$ số một.
2. Cho $k = \lceil nR \rceil$. Với những $a$ nào thì cận này dần tới 1? Tính cận trên đúng của các số $a$ này khi $R = \frac12$ và khi $R = \frac14$.
3. Dùng @thm:ms-packing-bound, chỉ ra rằng khi $n$ lớn, không có mã nào với tốc độ $R$ có khoảng cách nhỏ nhất bằng $an$ hoặc lớn hơn, nếu $a < 1$ và $h(\frac a2) > 1 - R$. So sánh với phần 2.
4. Một mã với tốc độ $\frac12$ có khoảng cách nhỏ nhất $0.11 n$. Mã này chắc chắn sửa được bao nhiêu lần lật? Theo @thm:ccth-linear, một mã tốt với tốc độ này chịu được mức nhiễu nào?
:::

::: exercise exr:ccth-kappa {level=2}
Một nguồn với các chữ cái trong $\mathcal{V}$, $|\mathcal{V}| \ge 2$, được dùng kênh $\kappa$ lần cho mỗi chữ cái, trong đó $\kappa > 0$ là một số thực. Vậy $n$ chữ cái được $\lfloor \kappa n \rfloor$ lần dùng.

1. Cho $H$ như trong phần 1 của @thm:ccth-separation, và giả sử $H < \kappa C$. Chỉ ra rằng có thể làm cho sai số từ dần tới 0.
2. Cho nguồn là một nguồn dừng với $\overline H > \kappa C$. Tìm một cận dưới cho sai số từ.
3. Nguồn có các chữ cái độc lập với phân phối $(\frac12, \frac14, \frac18, \frac18)$, và kênh là kênh nhị phân đối xứng với nhiễu 0.1. Những $\kappa$ nào là đủ?
:::

::: exercise exr:ccth-exact-match {level=2}
Một nguồn phát ra các bit cân đối. Kênh nhị phân đối xứng với nhiễu $0 < p < \frac12$ được dùng một lần cho mỗi bit. Sai số bit là trung bình của tỉ lệ các bit sai.

1. Gửi nguyên từng bit, không mã hóa. Tìm sai số bit và sai số từ đối với $n$ bit.
2. Chỉ ra rằng không có mã nguồn-kênh nào, với bất kỳ độ dài nào, có sai số bit nhỏ hơn.
3. Một cách làm chỉ gửi bit đầu trong mỗi nhóm ba bit, nhưng gửi ba lần. Bên nhận đoán hai bit còn lại. Tìm sai số bit của cách làm này với $p = 0.1$, và so sánh.
:::

::: exercise exr:ccth-own-inverse {level=2}
Đánh số các vị trí từ 0 đến $N - 1$ và viết các số này trong cơ số 2 với $n$ chữ số. Với $x = T_n(u)$, gọi $i_1, \ldots, i_n$ là các chữ số của một vị trí $i$ của $x$ và $j_1, \ldots, j_n$ là các chữ số của một vị trí $j$ của $u$, chữ số cao nhất đứng trước.

1. Viết $T_1$ và $T_2$ dưới dạng các tổng, và kiểm tra rằng $T_2(T_2(u)) = u$.
2. Chỉ ra rằng $x_i$ là tổng theo modulo 2 của các $u_j$ có $i_1 \le j_n$, $i_2 \le j_{n-1}$, ..., $i_n \le j_1$.
3. Chỉ ra rằng $T_n(T_n(u)) = u$ với mỗi $n$ và mỗi từ $u$.
:::

::: exercise exr:ccth-concave-exponent {level=3 source=gallager1965}
Cho $p$ là một phân phối trên $\mathcal{X}$ và $W$ là một kênh. Ta chỉ ra rằng $\rho \mapsto E_0(\rho, p)$ lõm trên $[0, 1]$.

1. Cho hữu hạn số $a_i, b_i \ge 0$ và $0 < \lambda < 1$. Chỉ ra rằng $\sum_i a_i^\lambda b_i^{1 - \lambda} \le (\sum_i a_i)^\lambda (\sum_i b_i)^{1 - \lambda}$.
2. Đặt $\rho = \lambda \rho_1 + (1 - \lambda) \rho_2$ và $\theta = \frac{\lambda (1 + \rho_1)}{1 + \rho}$. Chỉ ra rằng $\frac1{1 + \rho} = \frac\theta{1 + \rho_1} + \frac{1 - \theta}{1 + \rho_2}$.
3. Đặt $A_y(\rho) = \sum_x p(x) W(y \mid x)^{1/(1 + \rho)}$. Chỉ ra rằng $A_y(\rho)^{1 + \rho} \le A_y(\rho_1)^{\lambda (1 + \rho_1)} A_y(\rho_2)^{(1 - \lambda)(1 + \rho_2)}$, và chứng minh khẳng định.
4. Suy ra rằng $E_0(\rho, p) \le \rho I(p, W)$. Với những tốc độ nào thì cận Gallager với $p$ này không có ích?
:::

::: exercise exr:ccth-compound {level=3}
Hai kênh $W_1$ và $W_2$ có cùng các bảng chữ cái. Tự nhiên chọn một trong hai kênh trước lần dùng đầu tiên và giữ nguyên kênh đó. Cả bên gửi lẫn bên nhận đều không biết đó là kênh nào. Một tốc độ $R$ là đạt được nếu có các mã $(n, M_n)$ với $M_n \ge 2^{nR}$ mà các sai số lớn nhất dần tới 0 đối với *cả hai* kênh. Đặt
$$ C^* = \max_p \min\big( I(p, W_1), \, I(p, W_2) \big) . $$

1. Chỉ ra rằng không có tốc độ $R > C^*$ nào đạt được.
2. Chỉ ra rằng mỗi tốc độ $R < C^*$ đều đạt được. (Coi một từ là khớp với đầu ra nếu từ đó vượt qua phép thử của @thm:ccth-one-shot đối với ít nhất một trong hai kênh.)
3. Trong $W_1$, chữ cái 0 luôn đến nơi, và 1 đến nơi thành 0 hoặc 1, mỗi trường hợp với xác suất $\frac12$. Trong $W_2$, vai trò của 0 và 1 đổi chỗ cho nhau. Tìm $C^*$ và so sánh với hai dung lượng.
:::

::: exercise exr:ccth-polar-gap {level=4 source=hassani2014}
Các mã của @sec:ccth-polar có thể tiến đến gần dung lượng nhanh đến mức nào? Cho $0 < \alpha < 1$, đặt $N = 2^n$, và gọi $Z_n$ là số ngẫu nhiên trong chứng minh của @thm:ccth-polar-bec. Cho $S$ là một tập gồm $K = RN$ vị trí với $\sum_{i \in S} Z_n(i) \le \delta$. *Khe hở* là $1 - \alpha - R$.

1. Đặt $f(z) = \sqrt{z (1 - z)}$. Chỉ ra rằng tính trung bình, một bước nhân $f$ với một số ít nhất là $\frac1{\sqrt2}$, và rằng $\mathbb{E} f(Z_n) \ge \sqrt{\frac{\alpha (1 - \alpha)}N}$.
2. Chỉ ra rằng $N (1 - \alpha - R) = \sum_{i \notin S} (1 - Z_n(i)) - \sum_{i \in S} Z_n(i)$. Suy ra rằng khe hở ít nhất là $\frac{\alpha (1 - \alpha) - 2 \delta}N$.
3. Bây giờ dùng $\varphi(z) = z (1 - z)$ thay cho $f$. Chỉ ra rằng tính trung bình, một bước nhân $\varphi$ với $1 - \varphi(z)$, và rằng
$$ 1 - \alpha - R \ge \alpha (1 - \alpha) \, N^{-0.416} - \frac{2 \delta}N . $$
4. So sánh với khe hở của các mã từ @cor:ccth-dispersion. Theo nghĩa nào thì bây giờ bạn có một giới hạn cho các mã phân cực, và theo nghĩa nào thì không?
:::

::: exercise exr:ccth-polar-program {level=2 compute=true}
Cho $\alpha = \frac12$ và $N = 1024$.

1. Viết một chương trình sắp xếp các số $Z_{10}(i)$ và tìm $K$ vị trí tốt nhất. Tính tổng các $Z$ của các vị trí này với $K = 300$, 350 và 400.
2. Mô phỏng mã với $K = 300$. Tỉ lệ các khối thất bại là bao nhiêu? Nói rõ bộ sinh bạn dùng, hạt giống của nó và số khối. (Chỉ mẫu các vị trí bị mất là quan trọng. Một từ máy có thể chứa 64 mẫu: khi đó hai bước là các phép toán “or” và “and”.)
3. Làm tương tự với $K = 350$ và $K = 400$. Khi nào tổng các $Z$ là một ước lượng tốt của sai số?
:::

::: exercise exr:ccth-lean-step {level=2 lean=true}
Bước 2 của chứng minh @thm:ccth-polar-bec cần một bất đẳng thức cho các số thực. Chứng minh bất đẳng thức này trong Lean mà không dùng từ “lõm”:

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

theorem polar_step (z : ℝ) (h0 : 0 ≤ z) (h1 : z ≤ 1) :
    √(z + z ^ 2) + √((1 - z) + (1 - z) ^ 2) ≤ √3 := by
  sorry
```

Số nào thay cho $\sqrt3$ nếu bạn chỉ dùng $(s + t)^2 \le 2 (s^2 + t^2)$?
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Tạo 8 từ ngẫu nhiên, mỗi từ gồm 10 bit, bằng 80 lần tung đồng xu, và viết chúng lên một tờ giấy. Để bạn cùng lớp chọn một từ và bí mật lật một hoặc hai bit của từ đó. Tìm ra từ này, và giải thích vì sao một danh sách ngẫu nhiên lại hiệu quả hơn bạn tưởng.
- **Thảo luận.** Chứng minh của Shannon chỉ ra rằng gần như mọi bảng đều tốt, vậy mà phải mất hàng thập kỷ mới tìm được các mã tốt mà máy có thể giải mã. “Hầu hết các mã đều tốt” khác với “tôi có thể viết ra một mã tốt” ở chỗ nào? Bạn có biết những chỗ khác trong toán học cũng xảy ra điều này không?
- **Dự án.** Lấy một tệp văn bản. Nén tệp bằng một chương trình tạo tệp ZIP, và lật một bit ngẫu nhiên của tệp đã nén. Sau đó lật một bit ngẫu nhiên của tệp gốc. Bạn vẫn đọc được tệp nào? Giải thích điều này nói gì về thứ tự của hai bộ mã hóa trong @fig:ccth-separation, và thêm một mã Hamming (@ex:ccth-hamming) để sửa chỗ hỏng.
