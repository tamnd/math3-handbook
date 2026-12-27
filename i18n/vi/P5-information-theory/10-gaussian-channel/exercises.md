---
title: "Bài tập"
source: content/P5-information-theory/10-gaussian-channel/exercises.md
source_hash: "c834685e"
translator: agent
reviewed_by: ""
---

::: exercise exr:gchn-triangle {level=1}
Cho $c > 0$ và $f(x) = \frac{c - |x|}{c^2}$ với $|x| \le c$, và bằng 0 ở ngoài.

1. Chỉ ra rằng $h(X) = \log(c \sqrt e)$.
2. So sánh với phân phối đều trên $[-c, c]$.
:::

::: exercise exr:gchn-units {level=1}
Một nhiệt độ $X$ tính bằng độ Celsius có $h(X) = 1.5$.

1. Tìm $h(2X)$, $h(X + 3)$ và $h\big( -\frac X4 \big)$.
2. Tìm entropy vi phân của cùng nhiệt độ đó tính bằng độ Fahrenheit, $\frac95 X + 32$.
3. Biến $X$ được lưu với 8 chữ số nhị phân sau dấu chấm. Một giá trị cần khoảng bao nhiêu bit? Số bit có phụ thuộc vào đơn vị không?
:::

::: exercise exr:gchn-ratios {level=1}
1. Tìm tỉ số $\frac PN$ để $C$ bằng $\frac12$, 1, 2 và 3 bit.
2. Một đường truyền có $\frac PN = 3$. Công suất phải tăng lên bao nhiêu lần để được 3 bit?
3. Chỉ ra rằng khi tỉ số cao, mỗi bit thêm vào cần thêm khoảng 6 dB.
:::

::: exercise exr:gchn-equal-channels {level=1}
1. Hai kênh có công suất nhiễu 1, và ngân sách là 6. Tìm các phần công suất và tổng lớn nhất. So sánh với cách dồn toàn bộ công suất vào một kênh.
2. Ngân sách $P$ được chia cho $k$ kênh có cùng công suất nhiễu $N$. Bạn được tổng nào, và giới hạn của tổng này khi $k \to \infty$ là bao nhiêu?
:::

::: exercise exr:gchn-infinite-value {level=2}
1. Cho $f(x) = \frac1{2 \sqrt x}$ trên $(0, 1]$, và bằng 0 ở những điểm khác. Vì sao $f$ không thuần? Chỉ ra rằng $h(X)$ vẫn tồn tại, và tính giá trị này. (Dùng $X = U^2$ với $U$ có phân phối đều trên $[0, 1]$.)
2. Cho $f(x) = \frac1{x (\ln x)^2}$ trên $\big( 0, \frac1e \big)$, và bằng 0 ở những điểm khác. Chỉ ra rằng $f$ là một mật độ, và rằng $-\int f \log f$ bằng $-\infty$.
:::

::: exercise exr:gchn-interval {level=2}
1. Cho $X$ có một mật độ liên tục từng khúc, bằng 0 ở ngoài $[a, b]$, và giả sử $h(X)$ tồn tại. Chỉ ra rằng $h(X) \le \log(b - a)$, và dấu bằng xảy ra khi và chỉ khi $X$ có phân phối đều.
2. Bây giờ bạn còn biết rằng $\mathbb{P}(X \le c) = \theta$ với một số $c$ sao cho $a < c < b$, và $0 < \theta < 1$. Tìm entropy lớn nhất và mật độ của phân phối đạt được entropy đó.
:::

::: exercise exr:gchn-exponential {level=2}
Cho $m > 0$.

1. Cho $X \ge 0$ có một mật độ liên tục từng khúc, có $\mathbb{E} X = m$ và có entropy. Chỉ ra rằng $h(X) \le \log(em)$, và dấu bằng xảy ra khi và chỉ khi $X$ có phân phối mũ.
2. Cho $X$ có phân phối mũ với trung bình $m = 1$. Tính entropy chính xác của phần nguyên của $\frac X\Delta$. So sánh entropy này với $h(X) - \log \Delta$ khi $\Delta = 1$ và khi $\Delta = 0.1$.
:::

::: exercise exr:gchn-two-antennas {level=2}
Hai ăng ten nhận cùng một tín hiệu, $Y_1 = x + Z_1$ và $Y_2 = x + Z_2$. Các nhiễu độc lập và có phân phối $\mathcal{N}(0, N)$. Bên gửi có ràng buộc công suất $P$.

1. Bên nhận chỉ dùng $\frac12 (Y_1 + Y_2)$. Bên nhận có thể đạt được những tốc độ nào?
2. Chỉ ra rằng một bên nhận dùng cả hai đầu ra theo cách tùy ý cũng không thể đạt được một tốc độ lớn hơn $\frac12 \log(1 + \frac{2P}N)$.
3. Chỉ ra rằng số này nhỏ hơn hai lần số tương ứng của một ăng ten. Khi nào thì số này lớn gần gấp đôi?
:::

::: exercise exr:gchn-normal-pair {level=2}
Cho $(X, Y)$ có phân phối chuẩn hai chiều (@def:bivariate-normal) với các phương sai $\sigma_1^2, \sigma_2^2 > 0$ và hệ số tương quan $\rho$, trong đó $|\rho| < 1$. Gọi $f$ là mật độ đồng thời, và đặt $h(X, Y) = -\mathbb{E} \log f(X, Y)$.

1. Chỉ ra rằng $h(X, Y) = \log \big( 2 \pi e \, \sigma_1 \sigma_2 \sqrt{1 - \rho^2} \big)$.
2. Suy ra rằng $I(X; Y) = h(X) + h(Y) - h(X, Y) = -\frac12 \log(1 - \rho^2)$.
3. Từ phần 2, suy ra @eq:gchn-capacity cho một đầu vào chuẩn.
:::

::: exercise exr:gchn-bit-energy {level=2}
Trong mô hình của @sec:gchn-parallel, đặt $\rho = \frac rW$, là số bit trong một giây cho mỗi Hz.

1. Chỉ ra rằng một tốc độ $r$ nhỏ hơn $C_W$ cần $\frac{E_b}{N_0} > \frac{2^\rho - 1}\rho$.
2. Chỉ ra rằng vế phải tăng ngặt theo $\rho$ và có giới hạn $\ln 2$ khi $\rho \to 0$.
3. Tính vế phải theo đêxiben với $\rho = 6$, 2, 1 và 0.1.
4. Một máy vô tuyến có $\frac{E_b}{N_0} = 3$ dB. Giới hạn của máy này là $\rho$ nào?
:::

::: exercise exr:gchn-uniform-noise {level=2}
Nhiễu $Z$ có phân phối đều trên $[-1, 1]$, và mỗi chữ cái đầu vào phải thuộc $[-1, 1]$.

1. Cho $X$ nhận hữu hạn giá trị trong $[-1, 1]$. Chỉ ra rằng $h(X + Z) - h(Z) \le 1$, và tìm một đầu vào để dấu bằng xảy ra.
2. Nêu một mã có tốc độ 1 và không có sai số nào.
3. Chỉ ra rằng mỗi mã $(n, M)$ có xác suất thành công trung bình không vượt quá $\frac{2^n}M$.
4. Bây giờ các đầu vào thuộc $[-A, A]$ với một số nguyên $A \ge 1$. Trả lời lại các phần 1 và 2.
:::

::: exercise exr:gchn-large-power {level=2}
1. Cho $P \ge \sum_j (\max_i N_i - N_j)$. Tìm một công thức cho các phần công suất của @thm:gchn-water-filling.
2. Tính các phần công suất với các công suất nhiễu 1, 2 và 5 và ngân sách 13. So sánh tổng tốt nhất với tổng khi các phần công suất bằng nhau.
3. Chỉ ra rằng hiệu của hai tổng này dần tới 0 khi $P \to \infty$, với mọi cách chọn các công suất nhiễu.
:::

::: exercise exr:gchn-worst-noise {level=2}
Cho $Z$ có mật độ thuần $f$ với trung bình 0 và phương sai $N$. Biến $Z$ không nhất thiết có phân phối chuẩn. Cho $X$ có phân phối $\mathcal{N}(0, P)$ và độc lập với $Z$, và đặt $Y = X + Z$, có mật độ $q$.

1. Đặt $T = \frac{q(Y) \, \varphi_N(Z)}{f(Z) \, \varphi_{P + N}(Y)}$. Chỉ ra rằng $\mathbb{E} T \le 1$.
2. Từ $\ln t \le t - 1$, suy ra rằng $h(Y) - h(Z) \ge \frac12 \log(1 + \frac PN)$.
3. Với một bên gửi dùng đầu vào chuẩn, nhiễu nào có phương sai $N$ là xấu nhất? So sánh phần 2 với điều mà bất đẳng thức công suất entropy cho.
:::

::: exercise exr:gchn-counting-questions {level=3}
1. Cho $K$ là một số nguyên ngẫu nhiên nhận hữu hạn giá trị. Chỉ ra rằng
$$ H(K) \le \frac12 \log \Big( 2 \pi e \Big( \operatorname{Var} K + \frac1{12} \Big) \Big) . $$
(Cộng thêm một biến có phân phối đều trên $[0, 1]$.)
2. So sánh hai vế với số mặt ngửa trong một lần tung một đồng xu cân đối.
3. Có $k$ đồng xu trên một cái bàn, mỗi đồng ngửa hoặc sấp, và bạn không nhìn thấy chúng. Bạn chọn trước $s$ tập đồng xu. Với mỗi tập, người ta cho bạn biết trong tập có bao nhiêu đồng ngửa. Sau đó bạn biết mặt của mọi đồng xu, dù các đồng xu nằm thế nào. Chứng minh rằng
$$ s \ge \frac{2k}{\log \big( 2 \pi e ( \frac k4 + \frac1{12} ) \big)} . $$
4. Theo cận này, cần bao nhiêu tập khi $k = 100$? Cận đơn giản $H(K) \le \log(k + 1)$ cho gì?
:::

::: exercise exr:gchn-time-slots {level=3}
Một kênh Gauss với công suất nhiễu $N$ cứ hai lần dùng thì bị tắt một lần. Bên gửi và bên nhận biết kênh tắt khi nào. Ràng buộc công suất vẫn như thường lệ: tổng các bình phương của một từ có độ dài $n$ không vượt quá $nP$.

1. Cho $n$ chẵn. Chỉ ra rằng $\frac14 \log(1 + \frac{2P}N)$ là cận trên đúng của các tốc độ đạt được.
2. So sánh với kênh luôn bật, khi $\frac PN = 1000$ và khi $\frac PN = 0.01$. Khi nào việc tắt kênh làm mất một nửa tốc độ, và khi nào gần như không làm mất gì?
3. Kênh luôn bật, nhưng một bên gửi chỉ dùng một phần $\theta$ của thời gian, với $0 < \theta \le 1$. Chỉ ra rằng bên gửi này có thể đạt được các tốc độ nhỏ hơn $g(\theta) = \frac\theta2 \log(1 + \frac P{\theta N})$, và rằng $g$ tăng ngặt.
4. Hai bên gửi luân phiên dùng chung một kênh. Mỗi bên có ràng buộc công suất $P$, và cứ hai lần dùng thì mỗi bên được một lần. So sánh tổng các tốc độ của hai bên với tốc độ tốt nhất của một bên gửi có ràng buộc công suất $2P$.
:::

::: exercise exr:gchn-two-levels {level=3}
Đặt $u = \frac PN$. Đầu vào $X$ là $\sqrt P$ hoặc $-\sqrt P$, mỗi giá trị với xác suất $\frac12$.

1. Chỉ ra rằng với công suất nhiễu 1 và $P = a^2$,
$$ I(X; Y) = \big( a^2 - \mathbb{E} \ln \cosh(aY) \big) \log e . $$
2. Chỉ ra rằng $\cosh t \le e^{t^2/2}$ với mọi số thực $t$.
3. Suy ra rằng $0 \le C - I(X; Y) \le \frac{u^2}2 \log e$ với mỗi $N$. Vậy khi công suất nhỏ, hai mức gần như không làm mất gì.
4. Trong mô hình của @cor:gchn-band, một bên gửi chỉ dùng hai mức này cho mỗi mẫu, và $W$ tăng trong khi $P$ và $N_0$ cố định. Bên gửi có thể đạt được những tốc độ nào, tính bằng bit trong mỗi giây?
:::

::: exercise exr:gchn-mean-power {level=4 source=polyanskiy2010b}
Công suất chỉ bị giới hạn tính trung bình trên các thông điệp, như trong @eq:gchn-mean-power. Đặt $C(p) = \frac12 \log(1 + \frac pN)$.

1. Cho $C(P) < R < C(2P)$. Xây dựng các mã có ít nhất $2^{nR}$ thông điệp và tuân theo giới hạn này, sao cho với mỗi $\eta > 0$, sai số trung bình nhỏ hơn $\frac12 + \eta$ với mọi $n$ đủ lớn. Vì sao điều này không mâu thuẫn với @thm:gchn-strong-converse?
2. Cho $0 < \varepsilon < 1$ và $R < C\big( \frac P{1 - \varepsilon} \big)$. Xây dựng các mã có ít nhất $2^{nR}$ thông điệp và có sai số trung bình không vượt quá $\varepsilon$ với mọi $n$ đủ lớn.
3. Cho $P = N$ và $R = 0.6$. Với phần 2, bạn đạt được những sai số nào? Với $n$ lớn, @eq:gchn-weak loại trừ những sai số nào?
4. Bây giờ hãy đòi hỏi sai số *lớn nhất* phải nhỏ. Chỉ ra rằng với $R > C(P)$, sai số lớn nhất của mọi mã có giới hạn @eq:gchn-mean-power dần tới 1.
:::

::: exercise exr:gchn-many-levels {level=3 compute=true}
Cho công suất nhiễu là 1, và lấy $m$ mức có xác suất bằng nhau @eq:gchn-levels với mức lớn nhất là $A$. Với một mức $x_j$ và nhiễu $z$, đặt $J_j(z) = \ln \frac{\varphi_1(z)}{q(x_j + z)}$, gọi $J$ là trung bình của các $J_j$, và đặt $G = \varphi_1 J$. Vậy $\int G(z) \, dz$ là thông tin tính bằng nat.

1. Chỉ ra rằng $-\frac{z^2}2 \le J_j(z) \le \ln m$, $|J_j'| \le 2A$ và $|J_j''| \le A^2$.
2. Suy ra rằng $\int |G''| \, dz \le \ln m + 2 + 3.2 A + A^2$.
3. Tổng $s \sum_i G(is)$ trên mọi số nguyên $i$ là công thức hình thang với bước $s$. Chỉ ra rằng sai số của công thức này không vượt quá $\frac{s^2}8 \int |G''| \, dz$.
4. Tính thông tin cho 2, 4, 8, 16, 32 và 64 mức tại 10 dB, cùng với một cận cho sai số. Thông tin này có dần tới $C$ không? Giải thích kết quả.
:::

::: exercise exr:gchn-lean-water {level=2 lean=true}
Với hai kênh đều ngập, phần 2 của @thm:gchn-water-filling là một bất đẳng thức cho các số thực. Chứng minh bất đẳng thức này trong Lean:

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem water_two (N₁ N₂ ν P₁ P₂ : ℝ) (h₁ : 0 < N₁) (h₂ : 0 < N₂)
    (hν₁ : N₁ ≤ ν) (hP₁ : 0 ≤ P₁) (hP₂ : 0 ≤ P₂)
    (hsum : P₁ + P₂ ≤ (ν - N₁) + (ν - N₂)) :
    Real.log (1 + P₁ / N₁) + Real.log (1 + P₂ / N₂)
      ≤ Real.log (ν / N₁) + Real.log (ν / N₂) := by
  sorry
```

Định lý này không có giả thiết $N_2 \le \nu$. Vì sao khẳng định vẫn đúng khi không có giả thiết đó?
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Xếp các bậc bằng giấy hoặc bằng gạch đồ chơi ở đáy một cái bể, rồi rót nước vào. Giải thích vì sao mực nước cho biết phải đặt công suất vào đâu. Điều gì xảy ra nếu một bậc trở nên cao hơn?
- **Thảo luận.** Điện thoại của bạn báo tín hiệu yếu và kết nối chậm. Trong các số $W$, $P$ và $N_0$, điện thoại của bạn có thể thay đổi số nào, mạng có thể thay đổi những số nào, và số nào không ai thay đổi được?
- **Dự án.** Dùng điện thoại ghi âm mười giây im lặng, rồi mười giây tiếng nói. Tính trung bình bình phương của các mẫu. Công thức của $C$ cho bao nhiêu bit cho mỗi mẫu? So sánh với 16 bit của tệp âm thanh, và nói xem bản ghi âm của bạn không thỏa mãn những giả thiết nào của chương này.
