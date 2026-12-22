---
title: Lời giải
source: content/P1-probability/10-laws-of-large-numbers/solutions.md
source_hash: "9a20770f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lln-modes
1. Có, về 0. Với mọi $\varepsilon > 0$, $|X_n| \le \frac1n < \varepsilon$ với mọi $n > \frac1\varepsilon$, nên $\mathbb{P}(|X_n| > \varepsilon) = 0$ với các $n$ này.
2. $|X_n(\omega) - X(\omega)| = \frac1n \to 0$ tại mọi kết cục $\omega$, nên sự hội tụ xảy ra chắc chắn, và do đó hầu chắc chắn.
3. Các mảnh chứa $0.6$ là $[\frac12, 1]$ (mảnh số 2), $[\frac12, \frac34]$ (mảnh số 5) và $[\frac12, \frac58]$ (mảnh số 11). Vậy $X_n(0.6) = 1$ với $n = 2, 5, 11$.
:::

::: answer chk:lln-weak-law
1. Cận là $\frac{16}{n \cdot 1^2} \le 0.01$, nên $n \ge 1600$.
2. Poisson: có, vì phương sai hữu hạn. Cauchy: không, vì không có kỳ vọng. Trung bình của $n$ biến Cauchy lại có phân phối Cauchy, nên nó không ổn định.
3. Các lần quay độc lập, nên xác suất ra màu đen vẫn như cũ sau 8 lần ra màu đỏ. Luật số lớn không bù trừ một chuỗi: nó pha loãng chuỗi đó giữa nhiều lần quay về sau (@pit:lln-no-compensation).
:::

::: answer chk:lln-exponential-bounds
1. Không quá 450 mặt ngửa có nghĩa là $\overline{X}_n - \frac12 \le -0.05$. Đuôi dưới của @thm:hoeffding cho $e^{-2 \cdot 1000 \cdot 0.05^2} = e^{-5} \approx 0.0067$.
2. Bước $\mathbb{P}(X \ge a) = \mathbb{P}(e^{tX} \ge e^{ta})$ cần hàm $x \mapsto e^{tx}$ tăng, nên $t \ge 0$. Với $t < 0$, hàm này giảm, và cùng lập luận cho $\mathbb{P}(X \le a) \le e^{-ta} \, \mathbb{E}[e^{tX}]$, một cận cho đuôi dưới.
3. Ta cần $2e^{-2n \cdot 10^{-6}} \le 10^{-6}$, nên $n \ge \frac{\ln(2 \cdot 10^6)}{2 \cdot 10^{-6}} \approx 7.25 \cdot 10^6$.
:::

::: answer chk:lln-strong-law
1. $K = \mathbb{E}[(U - \frac12)^4] = \int_{-1/2}^{1/2} y^4 \, dy = \frac{1}{80}$.
2. Trong mỗi số hạng, thừa số $Y_2$ (hoặc $Y_3$) có chỉ số không trùng với thừa số nào khác. Theo tính độc lập, kỳ vọng là $\mathbb{E}[Y_1^3] \, \mathbb{E}[Y_2] = 0$, và $\mathbb{E}[Y_1^2] \, \mathbb{E}[Y_2] \, \mathbb{E}[Y_3] = 0$.
3. Các biến $X_i^2$ là i.i.d. với kỳ vọng $\mathbb{E}[X_1^2] = 2$, và $\mathbb{E}[X_1^8] = 8!$ hữu hạn, nên @thm:strong-law-fourth-moment áp dụng được. Giới hạn là 2.
:::

::: answer chk:lln-monte-carlo
1. Tích phân là $\mathbb{E}[\sqrt{1 - U^2}]$ với $U$ có phân phối đều trên $[0, 1]$, và nó bằng $\frac\pi4$. Các giá trị nằm trong $[0, 1]$, nên khoảng sai số là $\sqrt{\ln 40 / (2 \cdot 10^4)} \approx 0.0136$.
2. Các giá trị $4 \cdot \mathbf{1}$ nằm trong $[0, 4]$, nên ta cần $4\sqrt{\ln 40 / (2n)} \le 0.001$, tức là $n \ge \frac{16 \ln 40}{2 \cdot 10^{-6}} \approx 2.95 \cdot 10^7$.
3. Cận Hoeffding chỉ phụ thuộc vào $n$, vào miền giá trị và vào rủi ro. Các điểm không cần lấp đầy không gian. Một quy tắc lưới cần một lưới lấp đầy không gian, và với $n$ điểm trong $d$ chiều, khoảng cách giữa các điểm chỉ là $n^{-1/d}$.
:::

::: answer chk:lln-bernstein
1. $B_n f(x) = \mathbb{E}[(\frac{S_n}{n})^2] = \operatorname{Var}(\frac{S_n}{n}) + x^2 = x^2 + \frac{x(1 - x)}{n}$.
2. $B_n f(x)$ là kỳ vọng của biến $f(\frac{S_n}{n}) \ge 0$, và kỳ vọng của một biến không âm thì không âm.
3. $B_n f(\frac12) - f(\frac12) = \mathbb{E}[|\frac{S_n}{n} - \frac12|]$, với $S_n$ có phân phối nhị thức với các tham số $n$ và $\frac12$. Bất đẳng thức Jensen với $\varphi(y) = y^2$ cho $\mathbb{E}[|Y|]^2 \le \mathbb{E}[Y^2] = \frac{1}{4n}$.
:::

## Bài tập

::: solution exr:lln-sample-size
1. Một con xúc xắc có phương sai $\frac{35}{12}$. Ta cần $\frac{35/12}{n \cdot 0.01} \le 0.05$, nên $n \ge 5833.3$, và $n = 5834$ lần gieo là đủ.
2. Phương sai là $p(1 - p) \le \frac14$. Ta cần $\frac{1/4}{n \cdot 10^{-4}} \le 0.1$, nên $n \ge 25000$.
3. Ta cần $\frac{4}{n \cdot 0.25} \le 0.01$, nên $n \ge 1600$.
:::

::: solution exr:lln-weak-law-examples
1. Có: phương sai là 3, và $\overline{X}_n \to 3$.
2. Có: phương sai là $\frac14$, và $\overline{X}_n \to \frac12$.
3. Có: phương sai là $\frac23$, và $\overline{X}_n \to 0$.
4. Không. Phân phối Cauchy không có kỳ vọng, và $\overline{X}_n$ không hội tụ.
5. Kỳ vọng là $\int_1^\infty \frac32 x^{-3/2} \, dx = 3$, và $\int_1^\infty \frac32 x^{-1/2} \, dx = \infty$. @thm:weak-law không áp dụng được, nhưng luật yếu của Khinchin trong @exr:lln-truncation thì áp dụng được, và $\overline{X}_n \to 3$ theo xác suất. Luật mạnh (@thm:strong-law) cho sự hội tụ hầu chắc chắn.
:::

::: solution exr:lln-modes-examples
1. $|X_n| \le \frac1n$, nên $X_n \to 0$ chắc chắn, và theo cả ba kiểu.
2. Với $U < 1$, $U^n \to 0$, và $\mathbb{P}(U < 1) = 1$. Vậy $X_n \to 0$ hầu chắc chắn, và do đó theo xác suất và theo phân phối.
3. Với $U > 0$, $X_n = 0$ ngay khi $\frac1n < U$. Vậy $X_n \to 0$ hầu chắc chắn, và theo hai kiểu còn lại. Nhưng $\mathbb{E}[X_n] = n \cdot \frac1n = 1$ với mọi $n$, còn giới hạn có kỳ vọng 0. Hội tụ theo xác suất không mang theo kỳ vọng.
4. $X_n$ là $U$ khi $n$ chẵn và $-U$ khi $n$ lẻ. Hai biến này có phân phối khác nhau, đều trên $[0, 1]$ và đều trên $[-1, 0]$, nên các hàm phân phối không hội tụ, và $X_n$ không hội tụ theo kiểu nào trong ba kiểu.
:::

::: solution exr:lln-chernoff-binomial
1. Với $t \ge 0$, @thm:chernoff-bound cho $\mathbb{P}(S_n \ge an) \le e^{-tan} (1 - p + pe^t)^n = e^{-n g(t)}$ với $g(t) = ta - \ln(1 - p + pe^t)$. Khi đó $g'(t) = 0$ khi $\frac{pe^t}{1 - p + pe^t} = a$, tức là $e^t = \frac{a(1 - p)}{p(1 - a)}$, lớn hơn 1 vì $a > p$. Thay giá trị này vào $g$: $1 - p + pe^t = \frac{1 - p}{1 - a}$, và $g(t) = a \ln \frac{a(1 - p)}{p(1 - a)} - \ln\frac{1 - p}{1 - a} = D(a \| p)$.
2. $D(p \| p) = 0$. Xem như một hàm của $a$, $\frac{\partial D}{\partial a} = \ln\frac ap - \ln\frac{1 - a}{1 - p}$, bằng 0 tại $a = p$, và $\frac{\partial^2 D}{\partial a^2} = \frac{1}{a(1 - a)} \ge 4$. Theo định lý Taylor theo $a$ quanh $p$, $D(a \| p) \ge \frac12 \cdot 4 (a - p)^2 = 2(a - p)^2 > 0$. Vậy cận Chernoff ít nhất cũng tốt bằng cận Hoeffding $e^{-2n(a - p)^2}$.
3. $D(0.2 \| 0.1) = 0.2 \ln 2 + 0.8 \ln\frac89 \approx 0.0444$, và cận là $e^{-4.44} \approx 0.012$. Chebyshev cho $\frac{100 \cdot 0.09}{10^2} = 0.09$. Giá trị chính xác là $0.0020$. Chernoff lớn gấp 6 lần, và Chebyshev gấp 45 lần.
:::

::: solution exr:lln-chernoff-poisson
1. Với $t \ge 0$, $\mathbb{P}(X \ge a) \le e^{-ta + \lambda(e^t - 1)}$. Số mũ nhỏ nhất tại $e^t = \frac a\lambda > 1$, tại đó nó bằng $-a \ln\frac a\lambda + a - \lambda$. Vậy $\mathbb{P}(X \ge a) \le e^{-\lambda} e^a \left(\frac\lambda a\right)^a = e^{-\lambda} \left(\frac{e\lambda}{a}\right)^a$.
2. $e^{-2} (e/3)^6 \approx 0.075$. Giá trị chính xác là $0.0166$, và bất đẳng thức Markov cho $\frac26 \approx 0.33$.
:::

::: solution exr:lln-chernoff-normal
1. $\mathbb{P}(Z \ge a) \le e^{-ta + t^2/2}$ với $t \ge 0$, và $t = a$ cho $e^{-a^2/2}$.
2. $e^{-4.5} \approx 0.0111$ vào khoảng 8 lần giá trị thật $0.00135$. Chebyshev cho $\mathbb{P}(|Z| \ge 3) \le \frac19 \approx 0.111$, so với giá trị thật $0.0027$.
3. $\overline{Z}_n$ có hàm sinh mômen $e^{t^2/(2n)}$ theo @thm:mgf-sum-independent, nên $\mathbb{P}(\overline{Z}_n \ge \varepsilon) \le e^{-t\varepsilon + t^2/(2n)}$, và $t = n\varepsilon$ cho $e^{-n\varepsilon^2/2}$.
:::

::: solution exr:lln-typewriter
1. Thế hệ $k$ có $2^k$ mảnh độ dài $2^{-k}$, và chúng mang các số $n = 2^k - 1, \ldots, 2^{k+1} - 2$, tức là $n + 1 = 2^k + j$ với $0 \le j < 2^k$. Mảnh thứ $j$ của thế hệ là $[\frac{j}{2^k}, \frac{j+1}{2^k}]$. Vậy $\mathbb{P}(X_n \ne 0) = 2^{-k}$, và $k \to \infty$ khi $n \to \infty$. Với mọi $\varepsilon > 0$, $\mathbb{P}(|X_n| > \varepsilon) \le 2^{-k} \to 0$.
2. Các mảnh của thế hệ $k$ phủ $[0, 1]$, nên $\omega$ nằm trong một mảnh, và khi đó $X_n(\omega) = 1$ với số $n$ của mảnh đó. Với $k \ge 2$, có một mảnh của thế hệ $k$ không chứa $\omega$, nên $X_n(\omega) = 0$ với một $n$ nào đó của thế hệ. Vậy dãy nhận cả hai giá trị 0 và 1 vô hạn lần, và nó không hội tụ.
3. Lấy $n_k = 2^k - 1$, mảnh đầu tiên $[0, 2^{-k}]$ của mỗi thế hệ. Với $\omega > 0$, $X_{n_k}(\omega) = 0$ ngay khi $2^{-k} < \omega$. Vậy $X_{n_k} \to 0$ ngoài $\{0\}$, một biến cố có xác suất 0.
:::

::: solution exr:lln-subsequence
Với mỗi $k$, $\mathbb{P}(|X_n - X| > 2^{-k}) \to 0$ khi $n \to \infty$, nên ta có thể chọn $n_k > n_{k-1}$ với $\mathbb{P}(|X_{n_k} - X| > 2^{-k}) \le 2^{-k}$. Cho $A_k$ là biến cố này. Khi đó $\sum_k \mathbb{P}(A_k) \le 1 < \infty$, và theo @thm:borel-cantelli-first, hầu chắc chắn chỉ có hữu hạn $A_k$ xảy ra. Ngoài biến cố “vô hạn $A_k$ xảy ra”, ta có $|X_{n_k} - X| \le 2^{-k}$ với mọi $k$ đủ lớn, nên $X_{n_k} \to X$.
:::

::: solution exr:lln-constant-limit
Hằng số $c$ có hàm phân phối $F(x) = 0$ với $x < c$ và $F(x) = 1$ với $x \ge c$, và mọi $x \ne c$ là một điểm liên tục. Cho $\varepsilon > 0$. Khi đó
$$ \mathbb{P}(|X_n - c| > \varepsilon) \le F_n(c - \varepsilon) + 1 - F_n(c + \varepsilon) . $$
Khi $n \to \infty$, $F_n(c - \varepsilon) \to 0$ và $F_n(c + \varepsilon) \to 1$. Vậy vế phải dần về 0.
:::

::: solution exr:lln-uncorrelated
1. $\operatorname{Var}(S_n) = \sum_i \operatorname{Var}(X_i) + \sum_{i \ne j} \operatorname{Cov}(X_i, X_j) \le n\sigma^2$. Khi đó bất đẳng thức Chebyshev cho $\mathbb{P}(|\overline{X}_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0$, như trong chứng minh của @thm:weak-law.
2. Mỗi $X_n$ bằng $\pm 1$ với xác suất $\frac12$, nên $\mathbb{E}[X_n] = 0$ và $\operatorname{Var}(X_n) = 1$. Tích của hai số hạng khác nhau là một tích các $Y$ trong đó có một $Y_i$ xuất hiện đúng một lần: ví dụ $Y_1 \cdot Y_1 Y_2 = Y_2$. Kỳ vọng của nó bằng 0, nên các số hạng đôi một không tương quan. Chúng không độc lập: $X_1 X_2 X_3 = Y_1^2 Y_2^2 = 1$ tại mọi kết cục, trong khi với các số hạng độc lập thì $\mathbb{E}[X_1 X_2 X_3] = \mathbb{E}[X_1] \, \mathbb{E}[X_2] \, \mathbb{E}[X_3] = 0$. Theo phần 1, $\overline{X}_n \to 0$ theo xác suất.
3. $\operatorname{Var}(S_n) \le n\sigma^2 + 2n \sum_{k \ge 1} c^k = n\left(\sigma^2 + \frac{2c}{1 - c}\right)$, nên cận của phần 1 vẫn đúng với một hằng số lớn hơn.
:::

::: solution exr:lln-hoeffding-poll
1. Chebyshev: $\frac{1/4}{n \cdot 0.0004} \le 0.01$ cho $n \ge 62500$. Hoeffding: $2e^{-2n \cdot 0.0004} \le 0.01$ cho $n \ge \frac{\ln 200}{0.0008} \approx 6623$.
2. Nửa độ rộng là $\sqrt{\ln 40 / 5000} \approx 0.027$, nên khoảng là $[0.493, 0.547]$. Khoảng này chứa các giá trị nhỏ hơn $\frac12$, nên với rủi ro này, cuộc thăm dò không thể nói rằng phần lớn mọi người ủng hộ kế hoạch.
3. Cận hợp cho $20 \cdot 0.05 = 1$, một cận không nói lên điều gì. Nếu các cuộc thăm dò độc lập, xác suất cả 20 khoảng đều chứa $p$ của chúng ít nhất là $0.95^{20} \approx 0.36$, nên xác suất có một khoảng bỏ lỡ có thể lên đến $0.64$. Để cả năm an toàn với rủi ro $0.05$, mỗi cuộc thăm dò cần rủi ro $0.0025$.
:::

::: solution exr:lln-hoeffding-sum
1. Ở đây $\sum (b_i - a_i)^2 = 100$, và hai đuôi cộng lại cho $\mathbb{P}(|S| \ge s) \le 2e^{-2s^2/100}$. Với $s = 10$, cận này là $2e^{-2} \approx 0.27$, và với $s = 20$, nó là $2e^{-8} \approx 0.00067$.
2. $\operatorname{Var}(S) = \frac{100}{12} \approx 8.33$. Chebyshev cho $\frac{8.33}{100} \approx 0.083$ với $s = 10$ và $\frac{8.33}{400} \approx 0.021$ với $s = 20$.
3. Chebyshev tốt hơn với 10 euro, và Hoeffding tốt hơn với 20 euro. Bất đẳng thức Hoeffding chỉ dùng miền giá trị của mỗi sai số, và một miền có độ dài 1 cho phép phương sai lên đến $\frac14$, gấp ba lần phương sai thật. Bất đẳng thức Chebyshev dùng phương sai thật, nhưng cận của nó chỉ giảm như $\frac{1}{s^2}$. Ở xa trong đuôi, sự giảm theo hàm mũ thắng.
:::

::: solution exr:lln-monte-carlo-ball
1. Hàm `BallVolume` của gói làm việc này, và bài kiểm thử `TestBallVolume` chạy nó với hạt giống $(2026, 10)$. Nó cho $3.174 \pm 13.9$ với $n = 10^4$, $2.734 \pm 4.40$ với $n = 10^5$ và $2.557 \pm 1.39$ với $n = 10^6$. Thể tích thật là $2.550$.
2. Cận Hoeffding chỉ dùng miền giá trị $[0, 1024]$. Phần lớn các giá trị bằng 0, và phương sai $1024^2 \hat p(1 - \hat p)$ nhỏ hơn bình phương độ dài miền khoảng 400 lần. Khoảng sai số của Chương 11 dùng phương sai, và bài kiểm thử in ra $1.12$, $0.33$ và $0.10$. Khoảng sai số của bất đẳng thức Hoeffding đúng với mọi $n$, còn khoảng sai số của Chương 11 chỉ đúng trong giới hạn.
3. Bài kiểm thử `TestPiCoverageSmall` làm việc này với hạt giống $(2026, 11)$: 998 trong 1000 khoảng chứa $\pi$. Bảo đảm là trung bình 900, và cận không chặt.
:::

::: solution exr:lln-lean-strong-law
Định lý của Mathlib có cùng các điều kiện, được viết với ký hiệu `X i ⟂ᵢ[μ] X j` cho `IndepFun (X i) (X j) μ`. Vậy chứng minh chỉ có một dòng:

```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (X : ℕ → Ω → ℝ) (hint : Integrable (X 0) P)
    (hindep : Pairwise fun i j => IndepFun (X i) (X j) P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ range n, X i ω) / n) atTop (𝓝 P[X 0]) :=
  strong_law_ae_real X hint hindep hident
```

Định lý `MeasureTheory.tendstoInMeasure_of_tendsto_ae` nói rằng hội tụ hầu khắp nơi kéo theo hội tụ theo độ đo, với một độ đo hữu hạn, nếu mỗi hàm đo được mạnh hầu khắp nơi. Đây là @prop:as-implies-probability, và nó biến luật mạnh thành luật yếu. Mathlib chỉ cần tính độc lập từng đôi. Chứng minh của Etemadi cho dạng mạnh hơn này [@etemadi1981].
:::

::: hint exr:lln-strong-law-details
1. Khai triển $T_n^4$. Chỉ các số hạng $Y_i^4$ và $Y_i^2 Y_j^2$ với $i \ne j$ có kỳ vọng khác 0, như trong chứng minh của @thm:strong-law-fourth-moment, và có $n$ và $3n(n - 1)$ số hạng như vậy.
2. $T_2$ nhận các giá trị $2, 0, 0, -2$, nên $\mathbb{E}[T_2^4] = 8 = 2 \cdot 1 + 3 \cdot 2 \cdot 1$.
3. $\mathbb{P}(|\overline{X}_{k^2} - \mu| > \varepsilon) \le \frac{\sigma^2}{k^2 \varepsilon^2}$, và $\sum_k \frac{1}{k^2} < \infty$.
4. Với $X_i \ge 0$, $S_{k^2} \le S_n \le S_{(k+1)^2}$. Chia cho $n$, và dùng $\frac{(k + 1)^2}{k^2} \to 1$.
:::

::: hint exr:lln-bernstein-lipschitz
1. $|B_n f(x) - f(x)| \le L \, \mathbb{E}[|\frac{S_n}{n} - x|]$, và bất đẳng thức Jensen với $y^2$ cho $\mathbb{E}[|Y|] \le \sqrt{\mathbb{E}[Y^2]}$.
2. Dùng khai triển Taylor của @ex:lln-bernstein-sine. Số hạng bậc nhất có kỳ vọng 0, và số hạng bậc hai không vượt quá $\frac12 \lVert f'' \rVert \frac{x(1 - x)}{n}$.
3. Với $\sin(2\pi x)$, phần 2 cho $\frac{4\pi^2}{8n} \approx \frac{4.93}{n}$, và các sai số tính được gần với $\frac{3.9}{n}$.
:::


::: hint exr:lln-truncation
1. Cận hợp cho khẳng định thứ nhất. Với khẳng định thứ hai, $cn \, \mathbf{1}_{\{|X_1| > cn\}} \le |X_1| \mathbf{1}_{\{|X_1| > cn\}}$, và kỳ vọng của vế phải dần về 0 khi $n \to \infty$, vì $X_1$ khả tích.
2. $|\mathbb{E}[Y_{n,1}] - \mu| \le \mathbb{E}[|X_1| \mathbf{1}_{\{|X_1| > \varepsilon^3 n\}}] \to 0$.
3. $Y_{n,1}^2 \le \varepsilon^3 n \, |X_1|$.
4. $\mathbb{P}(|\frac1n \sum_i Y_{n,i} - \mathbb{E}[Y_{n,1}]| > \varepsilon) \le \frac{\varepsilon^3 n \, \mathbb{E}[|X_1|]}{n \varepsilon^2} = \varepsilon \, \mathbb{E}[|X_1|]$. Kết hợp với phần 1 và 2, $\limsup_n \mathbb{P}(|\overline{X}_n - \mu| > 2\varepsilon) \le \varepsilon \, \mathbb{E}[|X_1|]$ với mọi $\varepsilon$. Đây là phương pháp của Khinchin [@khinchin1929].
:::

::: hint exr:lln-borel-normal
1. Biến cố $\{D_1 = d_1, \ldots, D_k = d_k\}$ là một khoảng có độ dài $10^{-k}$.
2. Áp dụng @cor:lln-frequency cho các biến cố $\{D_i = d\}$.
3. Với một khối $w$ có độ dài $k$ và một lớp $r$, các biến cố “khối $w$ bắt đầu tại vị trí $mk + r$”, với $m = 0, 1, 2, \ldots$, dùng những tập chữ số rời nhau. Vậy chúng độc lập, mỗi biến cố có xác suất $10^{-k}$. Tần suất trên mọi vị trí là trung bình của $k$ tần suất theo lớp.
4. Một hợp đếm được của các biến cố có xác suất 0 có xác suất 0. Mọi số hữu tỉ đều không chuẩn tắc trong hệ cơ số 10, vì các chữ số của nó lặp lại; ví dụ $\frac13 = 0.333\ldots$. Bài báo năm 1909 của Borel là nguồn [@borel1909].
:::
