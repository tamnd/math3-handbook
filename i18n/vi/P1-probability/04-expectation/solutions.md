---
title: Lời giải
source: content/P1-probability/04-expectation/solutions.md
source_hash: "5df4f535"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exp-discrete
1. $\mathbb{E}[X] = -1 \cdot 0.3 + 0 \cdot 0.5 + 2 \cdot 0.2 = 0.1$.
2. Tiền lời là $998$ với xác suất $0.001$ và là $-2$ trong trường hợp còn lại, nên tiền lời kỳ vọng là $1000 \cdot 0.001 - 2 = -1$ euro.
3. Không. $\sum_n n \cdot \frac{6}{\pi^2 n^2} = \frac{6}{\pi^2} \sum_n \frac1n = \infty$ theo @prop:harmonic-diverges. Vậy $\mathbb{E}[X] = \infty$.
:::

::: answer chk:exp-densities
1. Mật độ bị chặn trên một khoảng bị chặn, nên kỳ vọng tồn tại. Hàm dưới dấu tích phân $\frac32 x^3$ là hàm lẻ, nên $\mathbb{E}[X] = 0$.
2. $\int_1^\infty x (a - 1) x^{-a} \, dx = (a - 1) \int_1^\infty x^{1 - a} \, dx$ hữu hạn khi và chỉ khi $a > 2$, và khi đó kỳ vọng là $\frac{a - 1}{a - 2}$.
3. Tích phân của $|x| f(x)$ phân kỳ, vì $x f(x)$ giảm như $\frac{1}{\pi x}$; tính đối xứng không giúp được gì khi cả hai nửa đều vô hạn.
:::

::: answer chk:exp-general
1. $\psi_1(1.7) = \min(1, 1.5) = 1$, $\psi_2(1.7) = \min(2, \frac64) = 1.5$ và $\psi_3(1.7) = \min(3, \frac{13}{8}) = 1.625$.
2. Không: $\mathbb{E}[|X|] = 3 + \infty = \infty$. Theo @def:expectation-general, nó không có kỳ vọng, dù người ta có thể gán cho nó giá trị $-\infty$.
3. $\mathbb{E}[W] = \frac13 \cdot 0 + \frac23 \cdot 1 = \frac23$, theo lập luận của @ex:exp-general-bus.
:::

::: answer chk:exp-linearity
1. Từ các kết cục: các tổng $2, \ldots, 12$ với số lần xuất hiện $1, 2, \ldots, 6, \ldots, 1$ cho $\frac{252}{36} = 7$. Theo tính tuyến tính: $3.5 + 3.5 = 7$.
2. Gọi $I_k$ là hàm chỉ thị của biến cố con xúc xắc thứ $k$ ra mặt sáu. Khi đó kỳ vọng là $10 \cdot \frac16 = \frac53$.
3. $\mathbb{E}[1/X] = \frac13 (1 + \frac12 + \frac13) = \frac{11}{18} \approx 0.61$, còn $1 / \mathbb{E}[X] = \frac12$. Số thứ nhất lớn hơn.
:::

::: answer chk:exp-variance
1. Kỳ vọng là 5, và $(X - 5)^2 = 25$ trong mọi trường hợp, nên $\operatorname{Var}(X) = 25$ và $\sigma = 5$.
2. Kỳ vọng là $\frac95 \cdot 20 + 32 = 68$ độ F, và độ lệch chuẩn là $\frac95 \cdot 5 = 9$ độ F.
3. $\mathbb{E}[X(X - 1)] + \mathbb{E}[X] = \mathbb{E}[X^2]$ theo tính tuyến tính. Trừ đi $\mathbb{E}[X]^2$ và dùng @prop:variance-formula.
:::

::: answer chk:exp-inequalities
1. $\mathbb{P}(T \ge 120) \le \frac{60}{120} = \frac12$.
2. $\mathbb{P}(|X - 50| \ge 10) \le \frac{25}{100} = \frac14$, nên $\mathbb{P}(40 < X < 60) \ge \frac34$.
3. Chứng minh dùng $a \mathbf{1}_A \le X$, và bất đẳng thức này sai tại những chỗ $X < 0$. Với $X = \pm 1$ với xác suất bằng nhau, $\mathbb{P}(X \ge 1) = \frac12$, nhưng $\mathbb{E}[X] / 1 = 0$.
:::

::: answer chk:exp-jensen
1. Hàm căn bậc hai lõm trên $(0, \infty)$, nên $\mathbb{E}[\sqrt X] \le \sqrt{\mathbb{E}[X]}$ (với $X > 0$; trường hợp có giá trị 0 suy ra tương tự từ $[0, \infty)$).
2. $\varphi(\mathbb{E}[X]) = 2.5^2 = 6.25$ và $\mathbb{E}[X^2] = \frac{1 + 4 + 9 + 16}{4} = 7.5$.
3. Tại $m = 2$, $c = 1$; tại $m = -1$, $c = -1$. Tại $m = 0$, mọi $c \in [-1, 1]$ đều thỏa mãn.
:::

::: answer chk:exp-tail
1. $\mathbb{P}(X \ge n) = \frac{7 - n}{6}$ với $n = 1, \ldots, 6$, nên $\mathbb{E}[X] = \frac{6 + 5 + 4 + 3 + 2 + 1}{6} = 3.5$.
2. $\mathbb{E}[X] = \int_0^\infty (1 + x)^{-2} \, dx = 1$. Với số mũ 1, $\int_0^\infty (1 + x)^{-1} \, dx = \infty$, nên kỳ vọng là vô hạn.
3. $\sum_{n=1}^{20} 1 + 2^{20} \cdot \mathbb{P}(N > 20) = 20 + 1 = 21$ euro.
:::

## Bài tập

::: solution exr:exp-means-variances
1. $\mathbb{E}[X] = \frac1n \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2}$ và $\mathbb{E}[X^2] = \frac{(n + 1)(2n + 1)}{6}$. Vậy
$$ \operatorname{Var}(X) = \frac{(n + 1)(2n + 1)}{6} - \frac{(n + 1)^2}{4} = \frac{(n + 1)\big(2(2n + 1) - 3(n + 1)\big)}{12} = \frac{n^2 - 1}{12} . $$
Với $n = 6$, ta được $\frac{35}{12}$, như trong @ex:exp-variance-examples.
2. $\mathbb{E}[X] = \int_0^1 3x^3 \, dx = \frac34$ và $\mathbb{E}[X^2] = \int_0^1 3x^4 \, dx = \frac35$, nên $\operatorname{Var}(X) = \frac35 - \frac{9}{16} = \frac{3}{80}$.
3. $\mathbb{E}[X] = -\frac14 + \frac14 = 0$ và $\operatorname{Var}(X) = \mathbb{E}[X^2] = \frac14 + \frac14 = \frac12$.
:::

::: solution exr:exp-lotus-compute
Mật độ bằng $\frac12$ trên $[0, 2]$.

- $\mathbb{E}[X^3] = \frac12 \int_0^2 x^3 \, dx = \frac12 \cdot 4 = 2$, so với $1^3 = 1$.
- $\mathbb{E}[e^X] = \frac12 \int_0^2 e^x \, dx = \frac{e^2 - 1}{2} \approx 3.19$, so với $e \approx 2.72$.
- $\mathbb{E}\big[\frac{1}{1 + X}\big] = \frac12 \int_0^2 \frac{dx}{1 + x} = \frac{\ln 3}{2} \approx 0.55$, so với $\frac12$.

Trong cả ba trường hợp, kỳ vọng của hàm đều lớn hơn. Cả ba hàm đều lồi trên $[0, 2]$, và @thm:jensen giải thích điều này.
:::

::: solution exr:exp-indicators
1. $\mathbf{1}_A$ chỉ nhận các giá trị 0 và 1, và $0^k = 0$, $1^k = 1$. Vậy $\mathbf{1}_A^k = \mathbf{1}_A$, và kỳ vọng của nó là $\mathbb{P}(A)$.
2. $\operatorname{Var}(\mathbf{1}_A) = p(1 - p)$ với $p = \mathbb{P}(A)$. Đây là một parabol có giá trị lớn nhất $\frac14$ tại $p = \frac12$.
3. Hai vế của mỗi đẳng thức đều bằng 0 hoặc 1; hãy xét bốn trường hợp kết cục thuộc hay không thuộc $A$ và $B$. Tính tuyến tính cho $\mathbb{E}[\mathbf{1}_A \mathbf{1}_B] = \mathbb{P}(A \cap B)$ và $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$, chính là quy tắc của @thm:probability-properties.
:::

::: solution exr:exp-markov-chebyshev
1. $\mathbb{P}(X \ge 20) \le \frac{5}{20} = \frac14$.
2. $X \ge 20$ kéo theo $|X - 5| \ge 15$, nên $\mathbb{P}(X \ge 20) \le \frac{4}{225} \approx 0.018$.
3. $\mathbb{P}(|X - 5| \ge 4) \le \frac{4}{16} = \frac14$, và $\{1 < X < 9\}$ là phần bù của $\{|X - 5| \ge 4\}$. Vậy $\mathbb{P}(1 < X < 9) \ge \frac34$.
:::

::: solution exr:exp-geometric-tail
1. $N \ge n$ có nghĩa là $n - 1$ lần tung đầu tiên đều ra mặt sấp, nên $\mathbb{P}(N \ge n) = (1 - q)^{n - 1}$. Theo @prop:tail-formula, $\mathbb{E}[N] = \sum_{n \ge 1} (1 - q)^{n - 1} = \frac{1}{1 - (1 - q)} = \frac1q$.
2. $\min(N, m) \ge n$ xảy ra khi và chỉ khi $N \ge n$ và $n \le m$. Vậy
$$ \mathbb{E}[\min(N, m)] = \sum_{n=1}^{m} (1 - q)^{n - 1} = \frac{1 - (1 - q)^m}{q} . $$
3. Với $q = \frac12$, kỳ vọng là $2(1 - 2^{-m})$, và $\mathbb{E}[N] = 2$. Ta cần $1 - 2^{-m} \ge 0.99$, tức là $2^m \ge 100$, nên $m \ge 7$.
:::

::: solution exr:exp-affine-variance
1. Đặt $\mu = \mathbb{E}[X]$. Theo tính tuyến tính, $\mathbb{E}[aX + b] = a\mu + b$, nên $(aX + b) - (a\mu + b) = a(X - \mu)$. Khi đó $\operatorname{Var}(aX + b) = \mathbb{E}[a^2 (X - \mu)^2] = a^2 \operatorname{Var}(X)$, lại theo tính tuyến tính.
2. Độ lệch chuẩn của $aX + b$ là $10a$, nên $a = 1.5$. Kỳ vọng là $1.5 \cdot 50 + b = 100$, nên $b = 25$.
3. $\mathbb{E}[Z] = (\mu - \mu)/\sigma_X = 0$, và $\operatorname{Var}(Z) = \operatorname{Var}(X)/\sigma_X^2 = 1$ theo phần 1 với $a = 1/\sigma_X$ và $b = -\mu/\sigma_X$.
:::

::: solution exr:exp-empty-boxes
1. Gọi $I_k$ là hàm chỉ thị của biến cố “hộp $k$ rỗng”. Mỗi quả bóng không rơi vào hộp $k$ với xác suất $1 - \frac1n$, và các quả bóng độc lập, nên $\mathbb{P}(I_k = 1) = (1 - \frac1n)^n$. Theo tính tuyến tính, số hộp rỗng kỳ vọng là $n (1 - \frac1n)^n$.
2. $\ln\big((1 - \frac1n)^n\big) = n \ln(1 - \frac1n) = -\frac{\ln(1 - 1/n)}{-1/n} \to -1$, vì đạo hàm của $\ln$ tại 1 bằng 1. Do tính liên tục của $\exp$, $(1 - \frac1n)^n \to e^{-1}$. Vậy khoảng $37\%$ số hộp vẫn rỗng.
3. Hộp $k$ chứa đúng một quả bóng khi một trong $n$ quả bóng rơi vào đó và $n - 1$ quả còn lại không rơi vào: xác suất là $n \cdot \frac1n (1 - \frac1n)^{n-1} = (1 - \frac1n)^{n-1}$. Số hộp kỳ vọng là $n(1 - \frac1n)^{n-1}$, cũng xấp xỉ $\frac{n}{e}$.
:::

::: solution exr:exp-best-constant
1. Viết $X - c = (X - \mu) + (\mu - c)$ và khai triển:
$$ \mathbb{E}[(X - c)^2] = \mathbb{E}[(X - \mu)^2] + 2(\mu - c) \, \mathbb{E}[X - \mu] + (\mu - c)^2 = \operatorname{Var}(X) + (\mu - c)^2 , $$
vì $\mathbb{E}[X - \mu] = 0$.
2. Số hạng $(\mu - c)^2$ không âm, và nó bằng 0 chỉ khi $c = \mu$. Vậy $c = \mu$ cho sai số bình phương trung bình nhỏ nhất, và sai số đó bằng $\operatorname{Var}(X)$.
3. $\mu = 2$ và $\operatorname{Var}(X) = \frac{4 + 1 + 9}{3} = \frac{14}{3}$. Dự đoán 1 cho $\frac{14}{3} + 1 = \frac{17}{3}$, lớn hơn.
:::

::: solution exr:exp-exponential-moments
Với $k = 0$, cả hai vế đều bằng 1. Cho $k \ge 1$. Tích phân từng phần cho
$$ \int_0^b x^k \lambda e^{-\lambda x} \, dx = \Big[-x^k e^{-\lambda x}\Big]_0^b + k \int_0^b x^{k-1} e^{-\lambda x} \, dx . $$
Số hạng biên $-b^k e^{-\lambda b}$ dần tới 0 khi $b \to \infty$. Vậy $\mathbb{E}[X^k] = \frac{k}{\lambda} \mathbb{E}[X^{k-1}]$, và theo quy nạp $\mathbb{E}[X^k] = \frac{k}{\lambda} \cdot \frac{(k-1)!}{\lambda^{k-1}} = \frac{k!}{\lambda^k}$.

Với $m = \frac1\lambda$ và tính tuyến tính,
$$ \mathbb{E}[(X - m)^3] = \mathbb{E}[X^3] - 3m \, \mathbb{E}[X^2] + 3m^2 \, \mathbb{E}[X] - m^3 = \frac{6 - 6 + 3 - 1}{\lambda^3} = \frac{2}{\lambda^3} . $$
Mômen này dương: phân phối mũ có một đuôi dài về bên phải.
:::

::: solution exr:exp-running-means
1. Với mọi $x$, $\tan(\pi(u - \frac12)) \le x$ khi và chỉ khi $u \le \frac12 + \frac1\pi \arctan x$, vì $\tan$ tăng trên $(-\frac\pi2, \frac\pi2)$. Vậy hàm phân phối là $\frac12 + \frac1\pi \arctan x$. Đạo hàm của nó là $\frac{1}{\pi(1 + x^2)}$, tức là mật độ Cauchy.
2. Hàm `Means` của gói tính các trung bình lũy tiến. Kiểm thử `TestTable` in chúng ra với hạt giống $(2026, 4)$, và cho đúng bảng của @sec:exp-densities. Cột phân phối chuẩn dần tới 0. Cột phân phối Cauchy không ổn định.
3. Hàm `FarFraction` thực hiện các lần chạy. Với hạt giống $(2026, 4)$, có 197 trong 400 lần chạy Cauchy và không lần nào trong 400 lần chạy chuẩn kết thúc ngoài $[-1, 1]$. Trung bình của 1000 mẫu Cauchy chuẩn tắc có phân phối Cauchy chuẩn tắc, nên nó nằm ngoài $[-1, 1]$ với xác suất $1 - \frac2\pi \arctan 1 = \frac12$, và 197 gần với 200. Trung bình của 1000 mẫu chuẩn tắc có độ lệch chuẩn $\frac{1}{\sqrt{1000}} \approx 0.03$. Theo bất đẳng thức Chebyshev, xác suất để nó nằm ngoài $[-1, 1]$ không quá $0.001$, nên ta chờ đợi nhiều nhất $0.4$ lần chạy như vậy trong 400 lần.
:::

::: solution exr:exp-lean-chebyshev
Định lý của Mathlib có phát biểu sau:

```lean
theorem ProbabilityTheory.meas_ge_le_variance_div_sq {Ω : Type*} {mΩ : MeasurableSpace Ω}
    {μ : Measure Ω} [IsFiniteMeasure μ] {X : Ω → ℝ} (hX : MemLp X 2 μ) {c : ℝ} (hc : 0 < c) :
    μ {ω | c ≤ |X ω - μ[X]|} ≤ ENNReal.ofReal (variance X μ / c ^ 2)
```

Một độ đo xác suất là một độ đo hữu hạn, nên instance `IsFiniteMeasure P` suy ra từ `IsProbabilityMeasure P`, và chứng minh chỉ có một dòng:

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : Ω → ℝ) (hX : MemLp X 2 P) (t : ℝ) (ht : 0 < t) :
    P {ω | t ≤ |X ω - P[X]|} ≤ ENNReal.ofReal (variance X P / t ^ 2) :=
  meas_ge_le_variance_div_sq hX ht
```

Độ đo của một tập là một giá trị trong $[0, \infty]$, nên cận được bọc trong `ENNReal.ofReal`. Định lý không đòi hỏi tập đó đo được, vì lý do đã nêu trong ghi chú về Lean của Chương 1.
:::

::: hint exr:exp-jensen-cases
1. Lấy đường thẳng tựa $\varphi(m) + c(x - m)$ của @lem:exp-supporting-line tại $m = \mathbb{E}[X]$, điểm này nằm trong $I$ như trong chứng minh của @thm:jensen. Nhân $\varphi(x) \ge \varphi(m) + c(x - m)$ với $p_X(x)$ rồi cộng theo $x$; các chuỗi hội tụ tuyệt đối.
2. Làm tương tự với $f_X(x) \, dx$ thay cho $p_X(x)$, và với các tích phân suy rộng.
3. Với $\varphi$ lồi ngặt, bất đẳng thức $\varphi(x) \ge \varphi(m) + c(x - m)$ là ngặt khi $x \ne m$. Nếu $\mathbb{P}(X \ne m) > 0$, thì độ chênh $\varphi(X) - \varphi(m) - c(X - m) \ge 0$ dương với một xác suất dương, nên kỳ vọng của nó dương (dùng tính liên tục của xác suất cho các biến cố mà độ chênh ít nhất bằng $\frac1n$).
:::

::: hint exr:exp-cauchy-no-mean
1. Hàm dưới dấu tích phân là hàm lẻ.
2. $\int_{-b}^{2b} = \int_{b}^{2b}$ theo phần 1, và $\int_b^{2b} \frac{x \, dx}{\pi(1 + x^2)} = \frac{1}{2\pi} \ln \frac{1 + 4b^2}{1 + b^2}$.
3. Dùng các đầu mút $-b$ và $kb$ với một hằng số $k > 0$, chúng cho $\frac{\ln k}{\pi}$; chọn $k = e^{\pi L}$.
4. $|x|^r f(x)$ bị chặn gần 0 và giảm như $|x|^{r - 2}$, mà $r - 2 < -1$.
:::

::: hint exr:exp-lyapunov
Đặt $Y = |X|^r \ge 0$ và $p = s/r > 1$; hàm $y^p$ lồi trên $[0, \infty)$. Bất đẳng thức Jensen cho $\mathbb{E}[Y]^p \le \mathbb{E}[Y^p] = \mathbb{E}[|X|^s]$. Lập luận đường thẳng tựa cũng dùng được trên $[0, \infty)$, hoặc áp dụng bất đẳng thức Jensen cho $Y + \varepsilon$ rồi cho $\varepsilon \to 0$. Lấy lũy thừa $1/s$ của hai vế.
:::

::: hint exr:exp-tail-moments
1. $k^2 = \sum_{n=1}^{k} (2n - 1)$. Viết $\mathbb{E}[N^2] = \sum_k k^2 p(k)$ và đổi thứ tự lấy tổng của tổng kép không âm, như trong chứng minh của @prop:tail-formula.
2. Lấy tích phân từng phần như trong chứng minh phần 2 của @prop:tail-formula, với $-x^k (1 - F(x))$ thay cho $-x(1 - F(x))$.
3. $\mathbb{E}[N^2] = \sum_n (2n - 1)(1 - q)^{n-1} = \frac{2 - q}{q^2}$, nên $\operatorname{Var}(N) = \frac{1 - q}{q^2}$.
:::

::: hint exr:exp-st-petersburg
1. $\mathbb{P}(Y > b) \le \frac2b$ theo @sec:exp-tail, và cận hợp cho xác suất đó không quá $\frac{2n}{b_n} = \frac{2}{\log_2 n}$.
2. Khoản tiền thắng đã cắt giữ lại các lần tung với $2^k \le b_n$, mỗi lần đóng góp 1 vào kỳ vọng và $2^k$ vào $\mathbb{E}[Y'^2]$. Một tổng hình học cho $\mathbb{E}[Y'^2] \le 2 b_n$.
3. $\operatorname{Var}(S_n') \le 2 n b_n$, nên $\mathbb{P}(|S_n' - n \mathbb{E}[Y']| > \varepsilon b_n) \le \frac{2}{\varepsilon^2 \log_2 n}$. Ngoài ra $n \mathbb{E}[Y'] / b_n \to 1$, và $S_n = S_n'$ ngoài biến cố của phần 1. Đây là phương pháp của Feller [@feller1945].
4. Giá $\log_2 n$ euro cho mỗi ván trong $n$ ván là công bằng theo nghĩa tỉ số giữa tổng tiền thắng và tổng số tiền trả dần tới 1 theo xác suất. Giá công bằng tăng theo số ván chơi.
:::
