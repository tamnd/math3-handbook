---
title: Lời giải
source: content/D4-probabilistic-method/03-second-moment/solutions.md
source_hash: "badda6cc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smm-opening
1. @eq:smm-second-moment cho $\mathbb{P}(X = 0) \le 20/100 = 0.2$. Với $\varepsilon = 1/2$, @eq:smm-concentration cho $\mathbb{P}(\lvert X - 10 \rvert \ge 5) \le 20/25 = 0.8$, nên $\mathbb{P}(5 < X < 15) \ge 0.2$.
2. Các biến cố độc lập, nên được phép dùng quan hệ rỗng. Khi đó $\mu = mq$ và $\Delta = 0$, và cận là $\operatorname{Var} X \le mq$, nên $\mathbb{P}(X = 0) \le 1/(mq)$. Phương sai thật là $mq(1 - q)$.
3. Hai bản sao có chung ba cạnh của tam giác chung. Nếu $A_S$ xảy ra thì các cạnh này có mặt, nên $\mathbb{P}(A_T \mid A_S) = p^3$, lớn hơn $\mathbb{P}(A_T) = p^6$ khi $0 < p < 1$.
:::

::: answer chk:smm-paley
1. Ở đây $\operatorname{Var} X = 18 - 9 = 9$. @eq:smm-second-moment cho $9/9 = 1$, không nói lên điều gì. @eq:smm-pz-zero cho $9/18 = 1/2$.
2. Bước cuối bình phương $(1 - \theta) \, \mathbb{E} X \le \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)}$. Bước này cần $(1 - \theta) \, \mathbb{E} X \ge 0$, điều đúng vì $X \ge 0$. Với hằng số $X = -1$ bất đẳng thức sai: $\mathbb{P}(X > -\theta) = 0$.
3. $\mathbb{P}(A_1 \cap A_2) = 1/(n(n - 1))$, trong khi $\mathbb{P}(A_1) \mathbb{P}(A_2) = 1/n^2$. Nếu $\sigma$ giữ cố định 1 thì $\sigma(2)$ phân phối đều trên $n - 1$ giá trị, chứ không phải $n$.
:::

::: answer chk:smm-hardy-ramanujan
1. $360 = 2^3 \cdot 3^2 \cdot 5$, nên $\omega(360) = 3$ và $\Omega(360) = 6$. $1024 = 2^{10}$, nên $\omega(1024) = 1$ và $\Omega(1024) = 10$.
2. Các hiệp phương sai cộng lại nhiều nhất là $2K^2/N$, và đại lượng này chỉ nhỏ khi $K$ nhỏ hơn nhiều so với $\sqrt{N}$. Với $K = N^{1/10}$ số đếm $X$ vẫn chỉ sai khác $\omega(n)$ nhiều nhất 9.
3. Xác suất để $p$ chia hết $n$ là $\lfloor N/p \rfloor / N$, chứ không phải $1/p$. Do phép làm tròn, $\lfloor N/(pq) \rfloor / N$ không đúng bằng tích của hai xác suất. Chứng minh chặn sai số này bởi $2/N$.
:::

::: answer chk:smm-subset-sums
1. Các tổng của $\{2, 3, 4\}$ là 0, 2, 3, 4, 5, 6, 7 và 9, đều khác nhau, nên có. Với $\{2, 3, 5\}$ ta có $2 + 3 = 5$, nên không.
2. Mỗi tập con có xác suất $2^{-k}$. Vì các tổng khác nhau nên mỗi giá trị là tổng của nhiều nhất một tập con.
3. Với $k = 10$ cận là $2045 / (3 \sqrt{30}) \approx 124.5$, trong khi cận từ phép đếm là $1023/10 = 102.3$. Giá trị thật là 309 với các tập của Conway và Guy, và chưa ai biết tập nào tốt hơn.
:::

::: answer chk:smm-k4
1. Ta cần $\binom{1000}{4} p^6 = 1$. Với $\binom{1000}{4} \approx 4.142 \cdot 10^{10}$ điều này cho $p \approx 0.0170$, tức là $1.700 \, n^{-2/3}$, vì $n^{2/3} = 100$.
2. Hai tập 4 đỉnh có nhiều nhất một đỉnh chung thì không có cặp đỉnh chung nào. Vậy các biến cố của chúng phụ thuộc vào các tập cạnh rời nhau, chúng độc lập, và hiệp phương sai bằng 0.
3. Cả hai số hạng đều có bậc $n^{-3/2}$: số hạng thứ nhất là $72 n^{-3/2}$ và số hạng thứ hai xấp xỉ $96 n^{-3/2}$. Vậy các cặp có chung một tam giác cho số hạng lớn hơn.
:::

::: answer chk:smm-clique
1. $f(10) = f(9) \cdot 91 / (10 \cdot 2^9) = 27.68 \cdot 91 / 5120 \approx 0.492$.
2. Hai tập $k$ phần tử có nhiều nhất một đỉnh chung thì không có cặp đỉnh chung nào, nên các biến cố chúng là clique độc lập với nhau.
3. Phần bù của $G(n, 1/2)$ có cùng phân phối với $G(n, 1/2)$, vì mỗi cặp đỉnh không là cạnh với xác suất $1/2$, một cách độc lập. Một tập độc lập của $G$ là một clique của phần bù của nó. Vậy $\alpha(G(n, 1/2))$ có cùng phân phối với $\omega(G(n, 1/2))$.
:::

::: answer chk:smm-limits
1. Các số mũ là $5 - 7 \cdot 0.7 = 0.1$ và $4 - 6 \cdot 0.7 = -0.2$.
2. Không có dải nào như vậy. $H'$ có 4 đỉnh và 4 cạnh, nên $\mathbb{E} X_{H'}$ có bậc $(np)^4$, còn tam giác có trung bình bậc $(np)^3$. Cả hai đều có ngưỡng $1/n$, vì tam giác có cùng mật độ với $H'$.
3. Theo @eq:smm-pz-zero, $\mathbb{E}[X^2] / (\mathbb{E} X)^2 \ge 1/\mathbb{P}(X > 0)$, đại lượng này dần tới vô cùng. Trừ đi 1.
:::

## Bài tập

::: solution exr:smm-triangle-variance
1. Hai bộ ba bất kỳ trong 4 bộ ba của $\{1, 2, 3, 4\}$ có chung hai đỉnh, nên các tam giác của chúng có chung một cạnh. Với $p = 1/2$: $\mu = 4p^3 = 0.5$, và 12 cặp có thứ tự cho $\Delta = 12 p^5 = 0.375$. Phương sai chính xác là
$$ \operatorname{Var} T = 4 p^3 (1 - p^3) + 12 (p^5 - p^6) = 0.4375 + 0.1875 = 0.625 . $$
2. $K_5$ có 10 tam giác. Hai tam giác có chung một cạnh khi và chỉ khi chúng có chung hai đỉnh. Mỗi cạnh nằm trong 3 tam giác, cho $3 \cdot 2 = 6$ cặp có thứ tự, và có 10 cạnh, nên có 60 cặp có thứ tự. Khi đó $\mu = 1.25$, $\Delta = 60/32 = 1.875$ và $\operatorname{Var} T = 10 \cdot (1/8)(7/8) + 60 (1/32 - 1/64) = 2.03125$.
3. Các cận là $0.875 \ge 0.625$ và $3.125 \ge 2.03125$. Tỉ số $\operatorname{Var} T / \mu^2$ bằng $2.5$ và $1.3$, nên @thm:smm-second-moment không nói lên điều gì với các $n$ nhỏ này.
:::

::: solution exr:smm-fixed-points-small
Phép đồng nhất có 3 điểm bất động, ba phép chuyển vị mỗi phép có 1, và hai chu trình độ dài 3 không có điểm bất động nào. Vậy $\mathbb{E} F = (3 + 1 + 1 + 1)/6 = 1$, $\mathbb{E}[F^2] = (9 + 1 + 1 + 1)/6 = 2$ và $\mathbb{P}(F \ge 1) = 4/6 = 2/3$. Vì $D_3 = 2$ nên cũng có $1 - D_3/3! = 2/3$. Cận $1/2$ của @prop:smm-fixed-points đúng.
:::

::: solution exr:smm-clique-f100
$f(8) \approx 693.2$, $f(9) \approx 27.68$ và $f(10) \approx 0.492$, nên $k_0 = 9$. Tỉ số là $(100 - 9)/(10 \cdot 2^9) = 91/5120 \approx 0.0178$, và $27.68 \cdot 0.0178 \approx 0.492$. Mômen bậc nhất cho $\mathbb{P}(\omega \ge 10) \le 0.492$, tức là $\omega \le 9$ với xác suất ít nhất khoảng một nửa. Nó cho $\mathbb{P}(\omega \ge 11) \le f(11) \approx 0.0039$.
:::

::: solution exr:smm-binomial-zero
$\mathbb{E} X = 5$, $\operatorname{Var} X = 100 \cdot 0.05 \cdot 0.95 = 4.75$ và $\mathbb{E}[X^2] = 29.75$. @eq:smm-second-moment cho $4.75/25 = 0.19$ và @eq:smm-pz-zero cho $4.75/29.75 \approx 0.160$. Giá trị thật là $0.95^{100} \approx 0.0059$. Cả hai cận đều cách xa giá trị này. Chúng chỉ dùng hai mômen, trong khi giá trị thật nhỏ theo hàm mũ của trung bình.
:::

::: solution exr:smm-zero-bound
1. Vì $X \ge 0$ nên $X = X \mathbf{1}[X > 0]$. Bất đẳng thức Cauchy-Schwarz cho $\mathbb{E} X \le \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(X > 0)}$. Bình phương hai vế, đều không âm, rồi chia cho $\mathbb{E}[X^2]$.
2. Nếu $\mathbb{P}(X = a) = q$ và $\mathbb{P}(X = 0) = 1 - q$ thì $\mathbb{E} X = aq$ và $\mathbb{E}[X^2] = a^2 q$, nên $(\mathbb{E} X)^2 / \mathbb{E}[X^2] = q = \mathbb{P}(X > 0)$.
3. $\mathbb{P}(X = 0) \le 1 - (\mathbb{E} X)^2 / \mathbb{E}[X^2] = \operatorname{Var} X / \mathbb{E}[X^2]$, và $\mathbb{E}[X^2] = \operatorname{Var} X + (\mathbb{E} X)^2$. Đại lượng này nhiều nhất là $\operatorname{Var} X / (\mathbb{E} X)^2$, và nó nhỏ hơn 1.
:::

::: solution exr:smm-pz-fourth
1. $\mathbb{E}[\varepsilon_i \varepsilon_j] = 0$ với $i \ne j$, nên $\mathbb{E}[S^2] = \sum_i a_i^2 = s^2$. Trong $\mathbb{E}[S^4]$ chỉ còn lại các tích mà mỗi chỉ số xuất hiện một số chẵn lần: $\mathbb{E}[S^4] = \sum_i a_i^4 + 3 \sum_{i \ne j} a_i^2 a_j^2 = 3 s^4 - 2 \sum_i a_i^4 \le 3 s^4$.
2. Áp dụng @thm:smm-paley-zygmund cho $X = S^2$ với $\theta = 1/4$: $\mathbb{P}(S^2 > s^2/4) \ge (3/4)^2 s^4 / \mathbb{E}[S^4] \ge (9/16)/3 = 3/16$. Biến cố $S^2 > s^2/4$ chính là biến cố $\lvert S \rvert > s/2$.
:::

::: solution exr:smm-two-cycles
1. Một cặp $\{i, j\}$ là một chu trình của $\sigma$ khi $\sigma(i) = j$ và $\sigma(j) = i$, với xác suất $(n - 2)!/n!$. Có $\binom{n}{2}$ cặp, nên $\mathbb{E} C = \binom{n}{2} / (n(n - 1)) = 1/2$. Số $C(C - 1)$ đếm các cặp có thứ tự gồm hai chu trình độ dài 2 phân biệt, và chúng rời nhau. Có $\binom{n}{2} \binom{n - 2}{2}$ cặp có thứ tự gồm hai cặp rời nhau, mỗi cặp với xác suất $(n - 4)!/n!$, nên $\mathbb{E}[C(C - 1)] = 1/4$.
2. $\mathbb{E}[C^2] = 1/4 + 1/2 = 3/4$, nên $\mathbb{P}(C \ge 1) \ge (1/4)/(3/4) = 1/3$. @thm:smm-second-moment cho $\operatorname{Var} C / (\mathbb{E} C)^2 = (1/2)/(1/4) = 2$, không nói lên điều gì. Giới hạn thật là $1 - e^{-1/2} \approx 0.393$.
:::

::: solution exr:smm-triangle-threshold
Trung bình là $\mu = \binom{n}{3} p^3 \le (np)^3/6$, dần tới 0 khi $np \to 0$. Khi đó $\mathbb{P}(T > 0) \le \mu \to 0$.

Cho $np \to \infty$. Khi đó $\mu \ge (n - 2)^3 p^3 / 6 \to \infty$. Hai tam giác phụ thuộc nhau khi chúng có chung một cạnh, tức là hai đỉnh, và khi đó hợp của chúng có 5 cạnh. Có $\binom{n}{3} \cdot 3 \cdot (n - 3)$ cặp có thứ tự như vậy. Vậy
$$ \frac{\Delta}{\mu^2} = \frac{3 (n - 3)}{\binom{n}{3} p} = \frac{18 (n - 3)}{n (n - 1)(n - 2) \, p} \le \frac{18}{n^2 p} , $$
vì $n (n - 3) \le (n - 1)(n - 2)$. Ở đây $n^2 p = n \cdot np \to \infty$. Theo @prop:smm-variance-indicators, $\mathbb{P}(T = 0) \le 1/\mu + \Delta/\mu^2 \to 0$.
:::

::: solution exr:smm-lambda-best
1. Chứng minh cho $1 - 1/\lambda^2 \le (\lambda n \sqrt{k} + 1)/2^k$ với mỗi $\lambda > 1$. Giải theo $n$.
2. Đặt $g(\lambda) = \lambda^{-1} - \lambda^{-3}$. Khi đó $g'(\lambda) = -\lambda^{-2} + 3 \lambda^{-4}$, bằng 0 tại $\lambda^2 = 3$, dương trước đó và âm sau đó. Giá trị lớn nhất là $g(\sqrt{3}) = 2/(3\sqrt{3}) \approx 0.385$. Với $k$ lớn, số hạng $-1$ nhỏ so với $2^k$, nên $\lambda = \sqrt{3}$ cho cận tốt nhất.
:::

::: solution exr:smm-subset-sums-search
Phép tìm kiếm của @alg:smm-subset-sums, hay chương trình `MinLargest`, cho các phần tử lớn nhất 1, 2, 4, 7, 13, 24 và 44. Các tập có các phần tử lớn nhất này là $\{1\}$, $\{1, 2\}$, $\{2, 3, 4\}$, $\{3, 5, 6, 7\}$, $\{6, 9, 11, 12, 13\}$, $\{11, 17, 20, 22, 23, 24\}$ và $\{20, 31, 37, 40, 42, 43, 44\}$. Với $k = 5$ có đúng hai tập có phần tử lớn nhất 13: $\{3, 6, 11, 12, 13\}$ và $\{6, 9, 11, 12, 13\}$.
:::

::: solution exr:smm-lean-chebyshev
Tập nơi $X = 0$ là một phần của tập nơi $\mathbb{E} X \le \lvert X - \mathbb{E} X \rvert$, vì ở đó $\lvert 0 - \mathbb{E} X \rvert = \mathbb{E} X$. Bất đẳng thức Chebyshev với $c = \mathbb{E} X$ chặn độ đo của tập lớn hơn.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsFiniteMeasure μ]
    {X : Ω → ℝ} (hX : MemLp X 2 μ) (hpos : 0 < μ[X]) :
    μ {ω | X ω = 0} ≤ ENNReal.ofReal (variance X μ / (μ[X]) ^ 2) := by
  calc μ {ω | X ω = 0} ≤ μ {ω | μ[X] ≤ |X ω - μ[X]|} := by
        apply measure_mono
        intro ω hω
        simp only [Set.mem_setOf_eq] at hω ⊢
        rw [hω, zero_sub, abs_neg, abs_of_pos hpos]
    _ ≤ ENNReal.ofReal (variance X μ / (μ[X]) ^ 2) := meas_ge_le_variance_div_sq hX hpos
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:smm-prime-set
Làm theo chứng minh của @thm:smm-hardy-ramanujan với $K = N^{1/10}$ và $X = \sum_{p \in P, \, p \le K} X_p$. Như ở đó, $\omega_P(n) - 9 \le X \le \omega_P(n)$. Trung bình là $\mathbb{E} X = S(K) + O(1)$, và $S(N) - S(K) \le \sum_{K < p \le N} 1/p = \ln 10 + o(1)$ theo @eq:smm-mertens, nên $\mathbb{E} X = S(N) + O(1)$. Các hiệp phương sai được chặn như trước, nên $\operatorname{Var} X \le S(K) + 2 N^{-4/5} = S(N) + O(1)$. Nếu $\lvert \omega_P(n) - S(N) \rvert > g \sqrt{S(N)}$ thì $\lvert X - \mathbb{E} X \rvert > \frac12 g \sqrt{S(N)}$ với $N$ đủ lớn, và bất đẳng thức Chebyshev chặn xác suất bởi $4 (S(N) + O(1)) / (g^2 S(N)) \to 0$. Với các số nguyên tố $p \equiv 1 \pmod 4$, một định lý cùng loại với định lý của Mertens cho $S(x) = \frac12 \ln \ln x + O(1)$.
:::

::: solution exr:smm-subset-vectors
Đặt $Y = \sum_i \varepsilon_i v_i$ với các $\varepsilon_i \in \{0, 1\}$ độc lập và cân đối. Mỗi tọa độ $Y_c$ có phương sai $\sigma_c^2 = \frac14 \sum_i v_{i,c}^2 \le k n^2 / 4$. Theo bất đẳng thức Chebyshev và cận hợp, xác suất để $\lvert Y_c - \mathbb{E} Y_c \rvert > \lambda \sigma_c$ với một $c$ nào đó nhiều nhất là $d/\lambda^2$. Điều này cũng đúng khi $\sigma_c = 0$, vì khi đó $Y_c$ là hằng số. Lấy $\lambda = \sqrt{2d}$, để xác suất này nhiều nhất là $1/2$. Hộp đóng $\{ y : \lvert y_c - \mathbb{E} Y_c \rvert \le \lambda \sigma_c \text{ với mọi } c \}$ có xác suất ít nhất $1/2$. Nó chứa nhiều nhất $\prod_c (2 \lambda \sigma_c + 1) \le (\sqrt{2dk} \, n + 1)^d$ điểm nguyên, và $Y$ nhận mỗi giá trị với xác suất $2^{-k}$ hoặc 0. Vậy $1/2 \le 2^{-k} (\sqrt{2dk} \, n + 1)^d$.
:::

::: solution exr:smm-c4-threshold
Mỗi tập 4 đỉnh mang 3 chu trình độ dài 4, nên $\mu = 3 \binom{n}{4} p^4 \le (np)^4/8$. Đại lượng này dần tới 0 khi $np \to 0$.

Cho $np \to \infty$. Khi đó $\mu \to \infty$. Hai chu trình độ dài 4 phân biệt $C$ và $C'$ phụ thuộc nhau khi chúng có chung một cạnh. Gọi $F$ là đồ thị con chung của chúng, với $v_F$ đỉnh và $e_F \ge 1$ cạnh. Hợp của chúng có $8 - v_F$ đỉnh và $8 - e_F$ cạnh. Các kiểu của $F$ là một cạnh ($v_F = 2$, $e_F = 1$) và một cạnh cùng với một đỉnh chung thứ ba ($3$, $1$). Các kiểu còn lại là một đường đi gồm hai cạnh ($3$, $2$), và hai cạnh đối nhau khi $C$ và $C'$ có cùng 4 đỉnh ($4$, $2$). Số cặp của mỗi kiểu là $O(n^{8 - v_F})$, nên phần của nó trong $\Delta / \mu^2$ là $O(n^{8 - v_F} p^{8 - e_F} / (n^8 p^8)) = O(1 / (n^{v_F} p^{e_F}))$. Trong mỗi trường hợp $e_F \le v_F$, nên $n^{v_F} p^{e_F} \ge (np)^{e_F} \to \infty$, nhờ $n \ge 1$. Vậy $\Delta = o(\mu^2)$, và $Y > 0$ whp.
:::

::: solution exr:smm-clique-p
Đặt $b = 1/p$. Tỉ số là $f_p(k + 1)/f_p(k) = (n - k) p^k / (k + 1)$, nhiều nhất là $n^{-1/2}$ khi $k \ge \frac32 \log_b n$. Như trong @prop:smm-clique-k0, $k_0 = 2 \log_b n - O(\log \log n)$. Trong bổ đề, $h(i) = \binom{k}{i} \binom{n - k}{k - i} \binom{n}{k}^{-1} b^{\binom{i}{2}}$. Với $i \le k/2$ ta có $b^{(i - 1)/2} \le n^{1/2}$ khi $k \le 2 \log_b n + 1$, và tổng là $O(k^4/n)$. Với $i > k/2$, đặt $j = k - i$, cơ số nhiều nhất là $k n \, b^{-(2k - j - 1)/2} \le \sqrt{b} \, k \, n^{-1/8}$, và tổng nhiều nhất là $1/f_p(k)$ với $n$ đủ lớn. Vậy $\mathbb{P}(\omega < k) \le 2/f_p(k) + O(k^4/n)$. Hai trường hợp trong chứng minh của @thm:smm-clique-two-point khi đó vẫn đúng mà không cần thay đổi gì, và $k_0 / (2 \log_b n) \to 1$.
:::

::: solution exr:smm-longest-run
1. Đặt $m = \lceil (1 + \varepsilon) \log_2 n \rceil$. Một chuỗi $m$ mặt ngửa bắt đầu tại một trong nhiều nhất $n$ vị trí, mỗi vị trí với xác suất $2^{-m} \le n^{-1 - \varepsilon}$. Số trung bình các vị trí như vậy nhiều nhất là $n^{-\varepsilon} \to 0$.
2. Với $1 \le i \le n - k$, gọi $I_i$ là biến chỉ thị của biến cố lần tung thứ $i$ ra mặt sấp và các lần tung $i + 1, \dots, i + k$ ra mặt ngửa, và đặt $Y = \sum_i I_i$. Khi đó $\mathbb{P}(I_i = 1) = 2^{-k - 1}$, và $\mu = (n - k) 2^{-k - 1} \ge (n - k) n^{\varepsilon - 1}/2 \to \infty$. Nếu $\lvert i - j \rvert > k$ thì $I_i$ và $I_j$ phụ thuộc vào các lần tung rời nhau. Nếu $1 \le j - i \le k$ thì lần tung thứ $j$ phải ra mặt ngửa đối với $I_i$ và ra mặt sấp đối với $I_j$, nên $\mathbb{P}(I_i I_j = 1) = 0$. Vậy $\Delta = 0$, $\operatorname{Var} Y \le \mu$ và $\mathbb{P}(Y = 0) \le 1/\mu \to 0$. Nếu $Y > 0$ thì $R_n \ge k$.
:::

::: solution exr:smm-normal-order
Đặt $S = \sum_{p \le N} 1/p = \ln \ln N + O(1)$ và $L = \ln \ln N$. Đếm theo các số nguyên tố: $\sum_{n \le N} \omega(n) = \sum_{p \le N} \lfloor N/p \rfloor \ge N S - N$, vì có nhiều nhất $N$ số nguyên tố không vượt quá $N$ và mỗi phần nguyên mất ít hơn 1. Và
$$ \sum_{n \le N} \omega(n)^2 = \sum_{p \le N} \Bigl\lfloor \frac{N}{p} \Bigr\rfloor + \sum_{p \ne q, \, pq \le N} \Bigl\lfloor \frac{N}{pq} \Bigr\rfloor \le N S + N S^2 . $$
Vậy
$$ \sum_{n \le N} (\omega(n) - L)^2 \le N S + N S^2 - 2L (NS - N) + N L^2 = N (S - L)^2 + N S + 2 N L = O(N L) . $$
:::

::: solution exr:smm-clique-k0
Với $k$ gần $2 \log_2 n$, $\binom{n}{k} = (1 + o(1)) \, n^k / k!$, vì $k^2/n \to 0$. Với công thức Stirling $k! = (1 + o(1)) (k/e)^k \sqrt{2 \pi k}$,
$$ \log_2 f(k) = k \Bigl( \log_2 n - \log_2 k + \log_2 e - \frac{k - 1}{2} \Bigr) - \frac12 \log_2 (2 \pi k) + o(1) . $$
Đặt $k = d(n) + x$. Khi đó $\log_2 k = 1 + \log_2 \log_2 n + o(1)$ và $(k - 1)/2 = \log_2 n - \log_2 \log_2 n + \log_2 (e/2) + x/2$. Biểu thức trong ngoặc trở thành $-x/2 + o(1)$, nên $\log_2 f(k) = -k x/2 + o(k)$. Đại lượng này dần tới $-\infty$ với $x = \varepsilon$ và dần tới $+\infty$ với $x = -\varepsilon$. Vì $f$ giảm theo $k$ trong khoảng này nên $k_0 = \lfloor d(n) + o(1) \rfloor$. Các giá trị của $d(n)$ là $9.71$, $11.30$, $15.18$ và $33.11$ với $n = 100$, 200, 1000 và $10^6$, và $k_0$ bằng 9, 11, 15 và 33.
:::
