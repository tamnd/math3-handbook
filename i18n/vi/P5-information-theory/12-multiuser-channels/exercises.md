---
title: "Bài tập"
source: content/P5-information-theory/12-multiuser-channels/exercises.md
source_hash: "115f21db"
translator: agent
reviewed_by: ""
---

::: exercise exr:mbch-loud-adder {level=1}
Cả hai bên gửi của kênh cộng gửi các bit độc lập với $\mathbb{P}(1) = 0.9$. Tìm $a$, $b$, $c$ và hai đỉnh phía trên. Ngũ giác này có thêm điểm nào vào miền không?
:::

::: exercise exr:mbch-both-letters {level=1}
Đầu ra là cặp $Y = (X_1, X_2)$, với $|\mathcal{X}_1| = 4$ và $|\mathcal{X}_2| = 2$. Tìm hai đỉnh phía trên với các phân phối đầu vào cho trước. Miền là gì?
:::

::: exercise exr:mbch-star {level=1}
1. Tính $0.1 * 0.1$, $0.05 * 0.2$ và $0.25 * 0.3$.
2. Với $q$ nào thì $0.1 * q = 0.34$?
:::

::: exercise exr:mbch-erasure-degraded {level=1}
Các kênh đến $Y$ và $Z$ là các kênh xóa với các nhiễu 0.3 và 0.5. Cặp kênh này có suy giảm không? Nếu có, tìm $V$.
:::

::: exercise exr:mbch-xor {level=2}
Với hai bên gửi dùng các bit, đầu ra là $Y = X_1 \oplus X_2$. Tìm miền dung lượng. Có cần chia sẻ thời gian không?
:::

::: exercise exr:mbch-equal-rates {level=2}
Lấy hai kênh nhị phân đối xứng với các nhiễu 0.05 và 0.2. Cả hai bên nhận phải được cùng một tốc độ. Khi thay phiên nhau, ta được tốc độ nào, và với các phần thời gian nào? So sánh với một mã chồng chất có $\beta = 0.064$.
:::

::: exercise exr:mbch-three-senders {level=2}
Ba bên gửi có các công suất $P_1, P_2, P_3$, và có một bên nhận với nhiễu chuẩn $N$. Bên nhận tìm lần lượt từng thông điệp, theo thứ tự 1, 2, 3.

1. Cách này cho phép ba tốc độ nào? Chỉ ra rằng tổng của chúng là $C\big( \frac{P_1 + P_2 + P_3}N \big)$.
2. Tính các tốc độ với $P_1 = P_2 = P_3 = 10$ và $N = 1$.
:::

::: exercise exr:mbch-many-senders {level=2}
Cho $k$ bên gửi, mỗi bên có công suất $P$, với nhiễu chuẩn $N$ tại bên nhận.

1. Chỉ ra như trong chứng minh của @thm:mbch-gaussian-mac rằng tổng của các tốc độ không vượt quá $C(\frac{kP}N)$. Chỉ ra rằng việc thay phiên nhau đạt tới tổng này.
2. Tính tổng này và tốc độ của một bên gửi với $\frac PN = 10$ và với $k = 10$ và 100. Điều gì xảy ra khi $k \to \infty$?
:::

::: exercise exr:mbch-erasure-receivers {level=2}
Các kênh đến $Y$ và $Z$ là các kênh xóa với các nhiễu $\alpha_1 \le \alpha_2 < 1$. Chỉ ra rằng miền dung lượng là tam giác
$$ \frac{R_1}{1 - \alpha_1} + \frac{R_2}{1 - \alpha_2} \le 1 . $$
Vậy ở đây các đám mây không hơn được việc thay phiên nhau.
:::

::: exercise exr:mbch-common-message {level=2}
Trong một kênh quảng bá suy giảm có thêm một thông điệp thứ ba $m_0$ với tốc độ $R_0$, mà cả hai bên nhận đều muốn có. Cả ba thông điệp độc lập và có phân phối đều. Cho $R_0, R_1, R_2 > 0$. Chỉ ra rằng $(R_0, R_1, R_2)$ thuộc bao đóng của tập các bộ ba đạt được khi và chỉ khi $(R_1, R_0 + R_2)$ thuộc miền dung lượng của kênh.
:::

::: exercise exr:mbch-feedback-degraded {level=2}
Cho kênh là suy giảm vật lý, và giả sử bên gửi thấy $(Y_i, Z_i)$ sau mỗi bước. Vậy $x_i$ là một hàm của $m_1$, $m_2$ và các đầu ra trước đó. Đặt $U_i = (m_2, Y^{i-1}, Z^{i-1})$.

1. Chỉ ra rằng $I(m_1; Y^n, Z^n \mid m_2) \le \sum_i I(X_i; Y_i \mid U_i)$.
2. Chỉ ra rằng $I(m_2; Z^n) \le \sum_i I(U_i; Z_i)$.
3. Kết luận rằng phản hồi không mở rộng miền.
:::

::: exercise exr:mbch-adder-zero-error {level=2}
1. Chỉ ra rằng đối với kênh cộng, một mã có $n = 1$ và không có sai số thì có $M_1 M_2 \le 2$.
2. Dùng lặp lại nhiều lần mã của @sec:mbch-opening. Với $n$ chẵn và không có sai số, mã này cho cặp $(R_1, R_2)$ nào? Điểm này nằm ở đâu trong @fig:mbch-pentagon?
:::

::: exercise exr:mbch-power-target {level=2}
Cho $P = 10$, $N_1 = 1$ và $N_2 = 5$ như trong @ex:mbch-power-split. Điện thoại ở xa cần tốc độ $\frac12$. Phần công suất $\alpha$ còn lại cho điện thoại ở gần là bao nhiêu, và điện thoại này được tốc độ nào? So sánh với việc thay phiên nhau dùng công suất 10 ở mỗi bước.
:::

::: exercise exr:mbch-slepian-wolf {level=3}
Cho $(U_i, V_i)$ là các cặp độc lập có phân phối $p(u, v)$ trên các tập hữu hạn. Anna thấy $U^n$ và gửi một số $f_1(U^n)$ thuộc $\{1, \ldots, M_1\}$. Ben thấy $V^n$ và gửi $f_2(V^n)$ thuộc $\{1, \ldots, M_2\}$. Bên nhận phải tìm $(U^n, V^n)$ từ hai số này. Đặt $M_j = \lceil 2^{n R_j} \rceil$.

1. Cố định $v^n$. Chỉ ra rằng có nhiều nhất $2^{n (H(U \mid V) + 2 \varepsilon)}$ từ $u^n$ điển hình đồng thời với $v^n$.
2. Lấy ngẫu nhiên mọi giá trị của $f_1$ và $f_2$, độc lập và có phân phối đều. Chỉ ra rằng sai số dần tới 0 nếu $R_1 > H(U \mid V)$, $R_2 > H(V \mid U)$ và $R_1 + R_2 > H(U, V)$.
3. Dùng bất đẳng thức Fano, chỉ ra rằng để các sai số dần tới 0 thì cần $R_1 \ge H(U \mid V)$, $R_2 \ge H(V \mid U)$ và $R_1 + R_2 \ge H(U, V)$.
4. Tìm ba cận này cho cặp có phân phối đều trên $(0, 0)$, $(0, 1)$, $(1, 1)$.
:::

::: exercise exr:mbch-source-pair {level=3}
Anna và Ben thấy các từ $U^n$ và $V^n$ của nguồn trong phần 4 của @exr:mbch-slepian-wolf. Họ muốn gửi các từ này qua kênh cộng trong $n$ bước.

1. Nêu một cách không có sai số nào.
2. Chỉ ra rằng một kế hoạch gồm hai công việc riêng biệt thất bại: không có cặp $(R_1, R_2)$ nào vừa ở trên các cận của @exr:mbch-slepian-wolf vừa thuộc miền dung lượng của kênh cộng.
3. Kế hoạch của phần 1 mang được 1.585 bit ở mỗi bước. Vì sao điều này không mâu thuẫn với @thm:mbch-mac-converse?
:::

::: exercise exr:mbch-gerber-words {level=4 source=wynerziv1973}
Cho $U$ có hữu hạn giá trị, và cho $Y^n$ là một từ gồm các bit. Cho $Z_i = Y_i \oplus B_i$, trong đó các $B_i$ là các bit độc lập với $\mathbb{P}(B_i = 1) = q \le \frac12$, và cũng độc lập với $(U, Y^n)$.

1. Chỉ ra rằng $H(Z_i \mid Z^{i-1}, U) \ge H(Z_i \mid Y^{i-1}, U)$.
2. Chỉ ra rằng $H(Z^n \mid U) \ge n \, f_q\big( \frac1n H(Y^n \mid U) \big)$.
3. Cho $U$ là hằng số và $0 < q < \frac12$. Với mỗi giá trị của $\frac1n H(Y^n)$ trong $[0, 1]$, nêu các từ $Y^n$ để dấu bằng xảy ra.
:::

::: exercise exr:mbch-z-search {level=3 compute=true}
Kênh mạnh luôn chuyển 0 thành 0, và chuyển 1 thành 0 với xác suất $e$. Kênh yếu là kênh nhị phân đối xứng với nhiễu 0.1.

1. Chỉ ra rằng cặp kênh này là suy giảm, với bên nhận mạnh như trên, khi và chỉ khi $e \le \frac19$.
2. Cho $e = 0.1$. Tìm kiếm trên các chữ cái $U$ có hai giá trị và trên các phân phối $p(x \mid u)$ thuộc một lưới. Tính các cặp của @eq:mbch-degraded-pairs và bao lồi của chúng.
3. So sánh với việc thay phiên nhau với $R_2 = 0.1$, 0.2, 0.3 và 0.4. Kết quả của bạn có phải là miền dung lượng không?
:::

::: exercise exr:mbch-lean-star {level=2 lean=true}
Chứng minh trong Lean rằng với ba bước có nhiễu nối tiếp nhau, ghép hai bước đầu trước hay ghép hai bước cuối trước đều cho cùng một kết quả, và rằng với $0 \le a, b \le \frac12$, số $a * b$ nằm giữa $\max(a, b)$ và $\frac12$:

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

def bstar (a b : ℝ) : ℝ := a * (1 - b) + (1 - a) * b

theorem bstar_assoc (a b p : ℝ) : bstar a (bstar b p) = bstar (bstar a b) p := by
  sorry

theorem bstar_bounds (a b : ℝ) (ha₀ : 0 ≤ a) (ha : a ≤ 1 / 2)
    (hb₀ : 0 ≤ b) (hb : b ≤ 1 / 2) :
    max a b ≤ bstar a b ∧ bstar a b ≤ 1 / 2 := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Cùng với hai người bạn, dùng tổng của số ngón tay để giải thích vì sao hai người có thể gửi nhiều hơn một bit ở mỗi bước. Những tổng nào không rõ ràng?
- **Thảo luận.** Trong một căn phòng đông người, nhiều cặp nói chuyện cùng một lúc. Kênh nào của chương này gần với tình huống này nhất? Mọi người làm được điều gì mà các bên gửi của chúng ta không làm được?
- **Dự án.** Viết một thông điệp bằng các chữ thật to và lấp đầy các nét chữ bằng chữ viết nhỏ. Tìm những khoảng cách mà từ đó người ta đọc được phần chữ to và phần chữ nhỏ. Cho biết cái gì là đám mây và cái gì là từ trong đám mây đó.
