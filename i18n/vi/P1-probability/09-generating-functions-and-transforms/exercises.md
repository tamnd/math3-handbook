---
title: Bài tập
source: content/P1-probability/09-generating-functions-and-transforms/exercises.md
source_hash: "43ac7472"
translator: agent
reviewed_by: ""
---

::: exercise exr:gf-classic-pgfs {level=1}
Hãy tìm hàm sinh xác suất của mỗi số đếm, rồi tìm kỳ vọng của nó từ $G'(1)$. Ở đây $0 < p < 1$, $q = 1 - p$ và $\lambda > 0$.

1. $X + 1$, trong đó $X \sim \operatorname{Bin}(n, p)$.
2. $2Y$, trong đó $Y \sim \operatorname{Poisson}(\lambda)$.
3. Số lần thất bại trước lần thành công đầu tiên trong các phép thử độc lập với xác suất thành công $p$.
:::

::: exercise exr:gf-read-pmf {level=1}
Hãy tìm phân phối và kỳ vọng của $X$ từ hàm sinh xác suất của nó.

1. $G_X(s) = \frac14 (s + s^2)^2$.
2. $G_X(s) = \dfrac{1}{2 - s}$ với $|s| < 2$.
:::

::: exercise exr:gf-classic-mgfs {level=1}
Hãy tìm hàm sinh mômen, và khoảng mà nó hữu hạn.

1. $X \sim \operatorname{Bin}(n, p)$.
2. $X \sim \operatorname{Geom}(p)$.
3. $X$ với mật độ $\frac12 e^{-|x|}$ trên $\mathbb{R}$. Sau đó hãy tìm $\operatorname{Var}(X)$ từ hàm sinh mômen.
:::

::: exercise exr:gf-dice-three {level=1}
Gieo ba con xúc xắc cân đối. Hãy dùng hàm sinh xác suất $\big( \frac16 (s + s^2 + \cdots + s^6) \big)^3$ để tìm xác suất của tổng 9, và so sánh nó với tổng 10 trong @ex:gf-three-dice. Vào thế kỷ 17, những người chơi cờ bạc đã hỏi vì sao 10 xuất hiện thường hơn 9, trong khi cả hai tổng đều có sáu cách phân tích thành ba mặt. Hãy giải thích câu trả lời.
:::

::: exercise exr:gf-normal-sum {level=2}
Cho $X \sim \mathcal{N}(\mu_1, \sigma_1^2)$ và $Y \sim \mathcal{N}(\mu_2, \sigma_2^2)$ độc lập.

1. Hãy dùng hàm sinh mômen để chứng minh rằng $X + Y \sim \mathcal{N}(\mu_1 + \mu_2, \sigma_1^2 + \sigma_2^2)$.
2. Hãy tìm phân phối của $X - Y$.
3. Chiều cao của phụ nữ và nam giới trong một quần thể có phân phối $\mathcal{N}(165, 7^2)$ và $\mathcal{N}(178, 8^2)$ tính bằng centimét. Chọn một phụ nữ và một nam giới một cách độc lập. Hãy biểu diễn xác suất để người phụ nữ cao hơn qua hàm phân phối chuẩn tắc $\Phi$ (@def:standard-normal-cdf).
:::

::: exercise exr:gf-exponential-moments {level=2}
Cho $X \sim \operatorname{Exp}(\lambda)$.

1. Hãy tìm $\mathbb{E}[X^n]$ từ hàm sinh mômen.
2. Hãy tìm lại $\mathbb{E}[X^n]$ bằng tích phân từng phần và quy nạp theo $n$.
3. Hãy tìm mômen trung tâm bậc ba $\mathbb{E}[(X - 1/\lambda)^3]$.
:::

::: exercise exr:gf-pgf-variance {level=2}
1. Hãy dùng @prop:gf-pgf-moments để tìm phương sai của $\operatorname{Geom}(p)$.
2. Hãy dùng hàm sinh xác suất của $\operatorname{NegBin}(r, p)$ trong bảng ở @sec:gf-sums để tìm kỳ vọng và phương sai của nó.
:::

::: exercise exr:gf-branching-compute {level=2 compute=true}
Bài tập này dùng gói `examples/P1/branching` của @alg:branching.

1. Hãy chạy `Extinction` và `Frequency` cho phân phối $(\frac14, \frac14, \frac12)$, và kiểm tra các số trong @sec:gf-branching.
2. Cho phân phối số con là $\operatorname{Poisson}(1.5)$, cắt tại 20 con: dồn khối lượng của $\{20, 21, \ldots\}$ vào 20. Hãy tính $q$, và so sánh nó với tỉ lệ các lần chạy bị tuyệt chủng trong 10000 lần chạy.
3. Cho phân phối số con là $\operatorname{Poisson}(1)$. Hãy tính $1 - q_n$ với $n = 10$, 100 và 1000, và so sánh nó với $2/n$. Hãy ước lượng tỉ lệ các lần chạy còn sống sau 100 thế hệ.
:::

::: exercise exr:gf-lean-mgf-normal {level=2 lean=true}
Trong Mathlib, `ProbabilityTheory.mgf X P t` là hàm sinh mômen $\mathbb{E}[e^{tX}]$ dưới độ đo `P`, và `HasLaw X (gaussianReal μ v) P` nói rằng $X$ có phân phối $\mathcal{N}(\mu, v)$. Hãy phát biểu @prop:mgf-normal trong Lean, và chứng minh nó bằng định lý `ProbabilityTheory.mgf_gaussianReal`. Phương sai $v$ thuộc kiểu nào?
:::

::: lean exr:gf-lean-mgf-normal
:::

::: exercise exr:gf-binary-branching {level=2}
Trong một quá trình phân nhánh, mỗi thành viên có hai con với xác suất $p$ và không có con với xác suất $q = 1 - p$.

1. Hãy tìm $G$, $\mu$ và các điểm bất động của $G$.
2. Hãy chứng minh rằng xác suất tuyệt chủng là $\min(1, q/p)$.
3. Với $p = 0.6$, hãy tìm xác suất để quá trình tuyệt chủng, và xác suất để nó tuyệt chủng trước hoặc tại thế hệ thứ hai.
:::

::: exercise exr:gf-random-sum-mean {level=2}
Cho $S = X_1 + \cdots + X_N$, trong đó $N, X_1, X_2, \ldots$ là các số đếm độc lập, các $X_i$ có cùng một phân phối, và $N$ và $X_1$ có phương sai hữu hạn.

1. Hãy dùng @prop:gf-random-sum để chứng minh rằng $\mathbb{E}[S] = \mathbb{E}[N] \, \mathbb{E}[X_1]$.
2. Hãy chứng minh rằng $\operatorname{Var}(S) = \mathbb{E}[N] \operatorname{Var}(X_1) + \operatorname{Var}(N) \, \mathbb{E}[X_1]^2$.
3. Hãy kiểm tra phần 2 trên @ex:gf-eggs.
:::

::: exercise exr:gf-extinction-markov {level=3}
Cho $(Z_n)$ là một quá trình phân nhánh với kỳ vọng $\mu$, và cho $p_1 < 1$.

1. Cho $\mu < 1$. Hãy dùng $\mathbb{E}[Z_n] = \mu^n$ và @thm:markov-inequality để chứng minh rằng $\mathbb{P}(Z_n \ge 1) \le \mu^n$. Hãy suy ra $q = 1$, và thời gian trung bình đến khi tuyệt chủng là hữu hạn.
2. Cho $\mu = 1$. Hãy chứng minh rằng $G(s) > s$ với $0 \le s < 1$, và suy ra $q = 1$ mà không dùng @thm:extinction-probability.
3. Cho $\mu > 1$. Hãy chứng minh rằng $G(s) < s$ với $s$ gần 1 và $s < 1$, và suy ra $q < 1$.
:::

::: exercise exr:gf-mgf-sum {level=3}
Cho $X_1, \ldots, X_n$ độc lập và có cùng một phân phối, với hàm sinh mômen $M$ hữu hạn gần 0, và đặt $\bar X = (X_1 + \cdots + X_n)/n$.

1. Hãy chứng minh rằng $M_{\bar X}(t) = M(t/n)^n$.
2. Hãy tìm phân phối của $\bar X$ với $X_i \sim \mathcal{N}(\mu, \sigma^2)$, và với $X_i \sim \operatorname{Exp}(\lambda)$.
3. Cho $X_i$ có kỳ vọng $m$. Hãy chứng minh rằng $M(t/n)^n \to e^{mt}$ khi $n \to \infty$, với mỗi $t$ cố định gần 0. Điều này gợi ý gì về $\bar X$?
:::

::: exercise exr:gf-generation-variance {level=3}
Cho phân phối số con có kỳ vọng $\mu$ và phương sai $\sigma^2$, và đặt $v_n = \operatorname{Var}(Z_n)$.

1. Lấy đạo hàm hai lần của $G_{n+1} = G_n \circ G$, và chứng minh rằng $v_{n+1} = \mu^2 v_n + \mu^n \sigma^2$.
2. Hãy suy ra $v_n = \sigma^2 \mu^{n-1} (\mu^n - 1)/(\mu - 1)$ với $\mu \ne 1$, và $v_n = n \sigma^2$ với $\mu = 1$.
3. Cho $p_1 < 1$. Với $\mu = 1$ kỳ vọng vẫn bằng 1 còn phương sai tăng. Hãy giải thích điều này phù hợp với $q = 1$ như thế nào.
:::

::: exercise exr:gf-loaded-dice-impossible {level=3}
Hãy chứng minh rằng không thể làm lệch hai con xúc xắc sao cho tổng các mặt của chúng có phân phối đều trên $\{2, 3, \ldots, 12\}$. Gợi ý: viết các hàm sinh xác suất dưới dạng $s \, a(s)$ và $s \, b(s)$ với các đa thức có bậc không quá 5, và xét các nghiệm thực của $a$, $b$ và $1 + s + \cdots + s^{10}$.
:::

::: exercise exr:gf-sicherman-dice {level=3}
Một con xúc xắc có các mặt 1, 2, 2, 3, 3, 4, và một con xúc xắc khác có các mặt 1, 3, 4, 5, 6, 8.

1. Hãy chứng minh rằng tổng của hai con xúc xắc này có cùng phân phối với tổng của hai con xúc xắc thông thường. Gợi ý: $s + s^2 + \cdots + s^6 = s (1 + s)(1 + s + s^2)(1 - s + s^2)$.
2. Hãy chứng minh rằng đây là cặp xúc xắc duy nhất khác có các mặt là số nguyên dương và có phân phối tổng này.
:::

::: exercise exr:gf-family-names {level=4 source=watson1875}
Năm 1873 Francis Galton hỏi về xác suất để một họ bị tuyệt tự [@watson1875]. Mỗi người đàn ông truyền họ cho các con trai của mình. Cho số con trai có phân phối $p_0 = \frac12$ và $p_k = \frac15 (\frac35)^{k-1}$ với $k \ge 1$.

1. Hãy kiểm tra rằng đây là một phân phối, và tìm hàm sinh xác suất và kỳ vọng của nó.
2. Hãy tìm xác suất $q$ để họ của một người đàn ông bị tuyệt tự.
3. Hãy tìm xác suất để một họ mà ngày nay có $m$ người đàn ông mang bị tuyệt tự, nếu các gia đình của họ độc lập.
4. Henry William Watson đã tính $G_n$, và ông kết luận rằng cuối cùng mọi họ đều bị tuyệt tự. Hãy tìm lỗi trong kết luận này bằng @thm:extinction-probability. David Kendall (1966) kể lại câu chuyện này [@kendall1966].
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một đa thức có thể chứa một phân phối xác suất, và vì sao nhân hai đa thức lại cộng hai số đếm độc lập.
- Hãy thảo luận với một người bạn: một quần thể với kỳ vọng đúng 1 con trên mỗi thành viên giữ kích thước trung bình bằng 1 ở mọi thế hệ, nhưng nếu $p_1 < 1$ thì nó tuyệt chủng với xác suất 1. Làm sao cả hai điều đều đúng?
- Hãy thảo luận trong nhóm xem những họ nào ở nước bạn phổ biến và những họ nào hiếm. @thm:extinction-probability có giải thích vì sao một vài họ trở nên phổ biến không?
- Dự án nhỏ: hãy chạy mô phỏng phân nhánh cho một phân phối số con do bạn chọn, vẽ tay đường cong $G$ và hình bậc thang như trong @fig:gf-extinction-fixed-point, rồi trình bày cả hai cho người khác.
