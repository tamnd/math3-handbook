---
title: Bài tập
source: content/P4-stochastic-processes/08-branching-processes/exercises.md
source_hash: "bc25402e"
translator: agent
reviewed_by: ""
---

::: exercise exr:brp-one-quarter {level=1}
Cho $p_0 = \frac14$ và $p_2 = \frac34$. Hãy tìm xác suất tuyệt chủng $q$, và $\mathbb{P}(Z_n = 0)$ với $n = 1, 2, 3$.
:::

::: exercise exr:brp-moments {level=1}
Cho $\sigma^2 < \infty$. Hãy lấy điều kiện theo $Z_n$ để chứng minh $\operatorname{Var}(Z_{n+1}) = \sigma^2 m^n + m^2 \operatorname{Var}(Z_n)$, và giải hệ thức truy hồi này. Với phân phối Lotka ($m = 1.1451$, $\sigma^2 = 2.5445$), hãy tính trung bình và độ lệch chuẩn của $Z_{10}$. Hãy so sánh chúng với $\mathbb{P}(Z_{10} = 0) = 0.8465$.
:::

::: exercise exr:brp-lotka-mean {level=1}
Hãy tính trung bình của phân phối Lotka từ bảng ở @sec:brp-opening. Trung bình một bé trai có bao nhiêu anh em trai, nếu bé được chọn ngẫu nhiên từ mọi người con trai trong một thế hệ của nhiều gia đình?
:::

::: exercise exr:brp-gf-criticality {level=2}
Cho $p_1 < 1$, và cho $K \ge 1$.

1. Chứng minh rằng $f_n(s) \to q$ với mọi $s \in [0, 1)$.
2. Hãy suy ra $\mathbb{P}(1 \le Z_n \le K) \to 0$ từ các hàm sinh.
3. Điều này chứng minh phần nào của @thm:brp-criticality, và phần nào còn thiếu?
:::

::: exercise exr:brp-lotka-digits {level=2}
Hãy tìm xác suất tuyệt chủng của phân phối Lotka tới ba chữ số, và chứng minh rằng chúng đúng. Bạn có thể dùng máy tính, nhưng chỉ cho hữu hạn giá trị của $f$.
:::

::: exercise exr:brp-dwass-founders {level=2}
Một quá trình bắt đầu với $k$ cá thể gốc. Hãy mở rộng bổ đề vòng cho các số nguyên $x_i \ge -1$ có tổng $-k$, và chứng minh rằng tổng số con cháu $N$ thỏa mãn $\mathbb{P}(N = n) = \frac kn \, \mathbb{P}(S_n = n - k)$ với $n \ge k$.
:::

::: exercise exr:brp-borel-dual {level=2}
Giả sử số con có phân phối Poisson với trung bình $m > 1$, và đặt $m' = mq$. Chứng minh rằng $m' < 1$, và khi biết $N < \infty$ thì $N$ có phân phối Borel với tham số $m'$. Với $m = 2$, trung bình một dòng có bao nhiêu thành viên nếu nó tuyệt chủng?
:::

::: exercise exr:brp-vaccination {level=2}
Một bệnh có $R_0 = 2$ trong mô hình Reed-Frost, và thị trấn thì lớn.

1. Hãy tìm xác suất của một đợt bùng phát lớn từ một ca và từ ba ca.
2. Một tỉ lệ $v$ của thị trấn, được chọn ngẫu nhiên, đã miễn dịch trước ca đầu tiên. Với $v$ nào thì không thể có đợt bùng phát lớn? Hãy tìm $v$ này cho một $R_0 > 1$ tổng quát.
3. Với $v = 0.3$, khả năng có một đợt bùng phát lớn từ một ca là bao nhiêu?
:::

::: exercise exr:brp-two-schools {level=2}
Trong @ex:brp-two-types, mọi tiếp xúc giảm đi theo một thừa số $c \in (0, 1)$, sao cho ma trận trung bình là $cM$. Với $c$ nào thì dòng chắc chắn tuyệt chủng? Giả sử bạn chỉ có thể giảm các tiếp xúc bên trong nhóm 1, tức phần tử $0.9$. Phần tử này phải giảm tới giá trị nào?
:::

::: exercise exr:brp-infinite-variance {level=3}
Cho $m = 1$, $p_1 < 1$ và $\sigma^2 = \infty$. Chứng minh rằng $n \, \mathbb{P}(Z_n > 0) \to 0$, và $\mathbb{E}[Z_n \mid Z_n > 0] / n \to \infty$.
:::

::: exercise exr:brp-kolmogorov-rate {level=3}
Cho $m = 1$, $\sigma^2 > 0$ và $\mathbb{E}[\xi^3] < \infty$. Hãy làm mạnh @thm:brp-kolmogorov-critical thành
$$ \frac{1}{\mathbb{P}(Z_n > 0)} = \frac{\sigma^2}{2} \, n + O(\log n) . $$
:::

::: exercise exr:brp-growth-rate {level=3}
Cho $1 < m < \infty$, không có điều kiện nào trên $\mathbb{E}[\xi \log^+ \xi]$. Chứng minh rằng $\frac1n \log Z_n \to \log m$ hầu chắc chắn trên biến cố sống sót. Với cận dưới, hãy thay $\xi$ bằng $\min(\xi, K)$, và dùng việc $Z_j \to \infty$ trên biến cố sống sót.
:::

::: exercise exr:brp-general-epidemic {level=3}
Trong một dịch bệnh khác, mỗi người đang nhiễm trong một thời gian ngẫu nhiên $L$ có phân phối mũ với trung bình 1. Khi biết $L$, số người mà người này lây nhiễm lúc đầu có phân phối Poisson với trung bình $R_0 L$. Hãy tìm phân phối số con, và xác suất để quá trình phân nhánh sống sót. Hãy so sánh nó với mô hình Reed-Frost với $R_0 = 2$. Vì sao cùng một $R_0$ lại cho một rủi ro khác?
:::

::: exercise exr:brp-progeny-gf {level=3}
Đặt $G(s) = \sum_{n \ge 1} \mathbb{P}(N = n) s^n$ với $0 \le s \le 1$.

1. Chứng minh rằng $G(s) = s f(G(s))$, và $G(s)$ là nghiệm nhỏ nhất $x \in [0, 1]$ của $x = s f(x)$.
2. Cho $m < 1$ và $\sigma^2 < \infty$. Chứng minh rằng $\operatorname{Var}(N) = \frac{\sigma^2}{(1 - m)^3}$.
:::

::: exercise exr:brp-watson {level=4 source=watson1875}
Watson đã đưa câu hỏi của Galton về phương trình $f(s) = s$, và ông đã chọn nghiệm 1 [@watson1875]. Bài tập này đo xem ta có thể mất bao nhiêu theo cách đó khi trung bình chỉ lớn hơn 1 một chút.

1. Cho $m > 1$ và $\sigma^2 < \infty$. Chứng minh rằng $1 - q \ge \frac{2(m - 1)}{\mathbb{E}[\xi(\xi - 1)]}$.
2. Giả sử số con có phân phối Poisson với trung bình $1 + \varepsilon$. Chứng minh rằng $\frac{1 - q}{\varepsilon} \to 2$ khi $\varepsilon \downarrow 0$.
3. Hãy so sánh cận ở phần 1 với giá trị thực của $1 - q$ cho phân phối Lotka.
:::

::: exercise exr:brp-dying-lines {level=4 source=kendall1966}
Kendall đã viết một bài lịch sử của chủ đề này kể từ năm 1873 [@kendall1966]. Câu hỏi của Galton là về những họ biến mất. Vậy hãy chỉ xét những dòng tuyệt chủng. Cho $m > 1$, $p_0 > 0$, và gọi $q$ là xác suất tuyệt chủng.

1. Chứng minh rằng một dòng, khi biết nó tuyệt chủng, là một quá trình phân nhánh với hàm sinh số con $\hat f(s) = f(qs)/q$.
2. Chứng minh rằng quá trình này là dưới tới hạn, và tìm trung bình của nó với phân phối Lotka.
3. Các gia đình trong hồ sơ sẽ trông như thế nào nếu ai đó chỉ nghiên cứu những họ đã tuyệt chủng?
:::

::: exercise exr:brp-compute {level=2 compute=true}
Hãy tính xác suất tuyệt chủng của phân phối Lotka bằng phép lặp của @alg:brp-extinction. Sau đó hãy mô phỏng $10^5$ dòng bằng @alg:brp-simulate, và tìm tỉ lệ dòng đã tuyệt chủng sau 50 thế hệ. Tỉ lệ này nên gần với số nào, và gần đến mức nào? Giới hạn trên kích thước của một thế hệ có vô hại không?
:::

::: exercise exr:brp-lean-chord {level=2 lean=true}
Hàm sinh $f$ lồi trên $[0, 1]$, nên $f(s) \le p_0 + (1 - p_0) s$. Hãy chứng minh trong Lean, với `ConvexOn`, rằng một hàm lồi trên $[0, 1]$ nằm dưới dây cung của nó:

```lean
import Mathlib

theorem below_chord (f : ℝ → ℝ) (hf : ConvexOn ℝ (Set.Icc 0 1) f)
    {s : ℝ} (hs : s ∈ Set.Icc (0 : ℝ) 1) :
    f s ≤ (1 - s) * f 0 + s * f 1 := by
  sorry
```
:::
