---
title: Lời giải
source: content/P1-probability/03-random-variables/solutions.md
source_hash: "3d76035a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rv-random-variables
1. $\{X = 1\} = \{\mathrm{HTT}, \mathrm{THT}, \mathrm{TTH}\}$ và $\{Y = 2\} = \{\mathrm{THH}, \mathrm{THT}\}$. Biến cố $\{X = Y\}$ là $\{\mathrm{TTT}, \mathrm{HTT}, \mathrm{THH}\}$, với các giá trị chung 0, 1 và 2, nên $\mathbb{P}(X = Y) = \frac38$.
2. $X$ không phải là một biến ngẫu nhiên, vì $\{X \le 1\} = \{1\}$ không thuộc $\mathcal{F}$. $Y$ nhận giá trị 1 trên $\{1, 2\}$ và 2 trên $\{3, 4\}$, nên mỗi tập $\{Y \le y\}$ là $\varnothing$, $\{1, 2\}$ hoặc $\Omega$, và $Y$ là một biến ngẫu nhiên. Hằng $Z$ là một biến ngẫu nhiên, vì $\{Z \le z\}$ là $\varnothing$ hoặc $\Omega$.
3. Tập một điểm $\{x\} = [x, x]$ là một khoảng đóng, nên là một tập Borel, và $\{X = x\} = X^{-1}(\{x\})$. Không dùng tập Borel: $\{X = x\} = \{X \le x\} \setminus \bigcup_n \{X \le x - \frac1n\}$.
:::

::: answer chk:rv-distributions
1. $\mu_S(\{2, 3, 12\}) = \frac{1 + 2 + 1}{36} = \frac19$, và $\mu_S([0, 4.5]) = \mathbb{P}(S \le 4) = \frac{1 + 2 + 3}{36} = \frac16$.
2. $\mu_X([0.5, 1]) = \mathbb{P}(\frac14 \le \omega \le \frac12) = \frac14$ và $\mu_X([1, 5]) = \mathbb{P}(\omega \ge \frac12) = \frac12$. Có: với mọi khoảng $I$, $\mu_X(I)$ bằng một nửa độ dài của $I \cap [0, 2]$. Vậy $\mu_X$ và xác suất đều trên $[0, 2]$ có cùng hàm phân phối, và theo @thm:cdf-determines-distribution, chúng bằng nhau.
3. Chẳng hạn $X(\omega) = \omega$ và $Y(\omega) = 7 - \omega$. Cả hai đều đều trên $\{1, \ldots, 6\}$, nhưng $X(1) = 1$ còn $Y(1) = 6$.
:::

::: answer chk:rv-distribution-functions
1. $F$ bằng 0 trên $(-\infty, 1)$, bằng $\frac12$ trên $[1, 2)$, bằng $\frac56$ trên $[2, 4)$ và bằng 1 trên $[4, \infty)$. Vậy $F(3) = \frac56$, $F(4) = 1$ và $F(4-) = \frac56$.
2. $\mathbb{P}(1 < T \le 2) = F(2) - F(1) = e^{-1} - e^{-2} \approx 0.233$. Từ $e^{-t} = \frac12$ ta được $t = \ln 2 \approx 0.693$.
3. $G$ là một hàm phân phối: nó liên tục và tăng, với các giới hạn 0 và 1. $H$ thì không, vì nó giảm trên $[\frac{\pi}{2}, \frac{3\pi}{2}]$ và không có giới hạn tại $\pm \infty$.
:::

::: answer chk:rv-discrete
1. $\sum_{k \ge 0} 3^{-k} = \frac32$, nên $c = \frac23$. Khi đó $\mathbb{P}(X \ge 2) = \frac23 \sum_{k \ge 2} 3^{-k} = \frac23 \cdot \frac19 \cdot \frac32 = \frac19$.
2. $\mathbb{P}(X \in \{0, 2, 4\}) = \frac{1 + 6 + 1}{16} = \frac12$.
3. $\max(X, \frac12)$ không rời rạc. Nó nhận giá trị $\frac12$ với xác suất $\frac12$, nhưng mọi tập đếm được $S$ đều có $\mathbb{P}(X \in S \cap (\frac12, 1]) = 0$, nên $\mathbb{P}(\max(X, \frac12) \in S) \le \frac12$. Phần nguyên $\lfloor 10X \rfloor$ thì rời rạc, với các giá trị $0, 1, \ldots, 10$.
:::

::: answer chk:rv-densities
1. $\int_{-\infty}^{\infty} e^{-2\lvert x \rvert} \, dx = 2 \cdot \frac12 = 1$, nên $c = 1$. Khi đó $\mathbb{P}(X > 1) = \int_1^\infty e^{-2x} \, dx = \frac{e^{-2}}{2} \approx 0.068$.
2. $f(x) = 3x^2$ trên $[0, 1]$ và $f = 0$ ở ngoài. $\mathbb{P}(\frac12 < X < 1) = 1 - \frac18 = \frac78$.
3. Không. $\mathbb{P}(\min(T, 1) = 1) = \mathbb{P}(T \ge 1) = e^{-1} > 0$, trong khi một biến ngẫu nhiên có mật độ gán cho mỗi điểm xác suất 0.
:::

::: answer chk:rv-transformations
1. $Y$ đều trên $[2, 5]$, với mật độ $\frac13$ trên đó và bằng 0 ở ngoài.
2. Với $y \ge 0$, $\mathbb{P}(\sqrt{X} \le y) = \mathbb{P}(X \le y^2) = 1 - e^{-y^2}$. Với $y < 0$, xác suất này bằng 0.
3. $p(0) = 0.2$, $p(1) = 0.1 + 0.3 = 0.4$ và $p(2) = 0.4$.
:::

::: answer chk:rv-quantiles
1. $F^{-1}(u) = a + (b - a) u$ với $0 < u < 1$.
2. $F_X^{-1}(u) = 1$ với $0 < u \le \frac12$, $F_X^{-1}(u) = 2$ với $\frac12 < u \le \frac56$, và $F_X^{-1}(u) = 4$ với $\frac56 < u < 1$. Mỗi $m \in [1, 2]$ là một trung vị: $\mathbb{P}(X \le m) \ge \frac12$ và $\mathbb{P}(X \ge m) \ge \frac12$. Một số lớn hơn 2 có $\mathbb{P}(X \ge m) \le \frac16$.
3. $2n = 8$ số cần xét là $0.25 - 0.1$ và $0.1 - 0$ tại $0.1$, $0.5 - 0.5$ và $0.5 - 0.25$ tại $0.5$, $0.75 - 0.6$ và $0.6 - 0.5$ tại $0.6$, $1 - 0.9$ và $0.9 - 0.75$ tại $0.9$. Số lớn nhất là $D_4 = 0.25$, ngay bên trái $0.5$.
:::

## Bài tập

::: solution exr:rv-cdf-die
1. $F_X(x) = 0$ với $x < 1$, $F_X(x) = \frac{\lfloor x \rfloor}{6}$ với $1 \le x < 6$, và $F_X(x) = 1$ với $x \ge 6$. Đồ thị là một bậc thang có sáu bậc, mỗi bậc cao $\frac16$.
2. $\mathbb{P}(2 < X \le 4) = F(4) - F(2) = \frac13$. $\mathbb{P}(X < 3.5) = F(3.5) = \frac12$, vì không có bước nhảy tại 3.5. $\mathbb{P}(X \ge 5) = 1 - F(5-) = 1 - \frac46 = \frac13$.
3. $Y$ nhận các giá trị 2, 1, 0, 1, 2, 3 ứng với $X = 1, \ldots, 6$. Vậy $p_Y(0) = \frac16$, $p_Y(1) = \frac26$, $p_Y(2) = \frac26$ và $p_Y(3) = \frac16$. $F_Y$ bằng 0 trên $(-\infty, 0)$, bằng $\frac16$ trên $[0, 1)$, bằng $\frac12$ trên $[1, 2)$, bằng $\frac56$ trên $[2, 3)$ và bằng 1 trên $[3, \infty)$.
:::

::: solution exr:rv-density-constant
1. $\int_0^2 x^2 \, dx = \frac83$, nên $c = \frac38$.
2. $F(x) = 0$ với $x < 0$, $F(x) = \frac{x^3}{8}$ với $0 \le x \le 2$, và $F(x) = 1$ với $x > 2$.
3. $\mathbb{P}(X > 1) = 1 - \frac18 = \frac78$. $\mathbb{P}(X = 1) = 0$, như với mọi điểm. Trung vị là nghiệm của $\frac{m^3}{8} = \frac12$, nên $m = 4^{1/3} \approx 1.587$.
:::

::: solution exr:rv-events-preimage
1. Với $\omega = 1, \ldots, 6$, các giá trị là 4, 1, 0, 1, 4, 9. Vậy $p_X(0) = \frac16$, $p_X(1) = \frac13$, $p_X(4) = \frac13$ và $p_X(9) = \frac16$.
2. $\{X \le 1\} = \{2, 3, 4\}$, có xác suất $\frac12$. $\{X = 4\} = \{1, 5\}$, có xác suất $\frac13$. $\{X \in (0.5, 5)\} = \{1, 2, 4, 5\}$, có xác suất $\frac23$.
3. $B = \{4\}$ thỏa mãn. Không có tập Borel nào, và thậm chí không có tập nào, với $\{X \in B\} = \{1\}$: nếu $\{X \in B\}$ chứa 1 thì $4 \in B$, và do đó nó cũng chứa 5. Một tập dạng $\{X \in B\}$ là hợp của một số tập trong các tập $\{3\}$, $\{2, 4\}$, $\{1, 5\}$ và $\{6\}$.
:::

::: solution exr:rv-cdf-check
1. Có. Nó liên tục và tăng, với các giới hạn 0 và 1. Nó không có bước nhảy, và đạo hàm $\frac{e^{-x}}{(1 + e^{-x})^2}$ của nó là một mật độ.
2. Không. Tại 0 nó không liên tục bên phải: $F(0) = 0$ nhưng $F(x) = 1$ với mọi $x > 0$. Nếu $F(0) = 1$ thì nó sẽ là hàm phân phối của hằng số 0.
3. Có. Nó không có bước nhảy, và $\frac{1}{\pi(1 + x^2)}$ là một mật độ.
4. Có. Nó không giảm và liên tục bên phải, với các giới hạn 0 và 1. Nó nhảy một lượng $\frac14$ tại 0 và một lượng $1 - \frac12 = \frac12$ tại 1. Vì có các bước nhảy nên nó không có mật độ.
5. Có. Khi $x \to -\infty$ thì $e^{-x} \to \infty$ và $F(x) \to 0$; khi $x \to \infty$ thì $F(x) \to e^0 = 1$. Nó tăng và liên tục, và $e^{-x} e^{-e^{-x}}$ là một mật độ.
:::

::: solution exr:rv-pmf-constant
1. Các tổng riêng là tổng xếp ống: $\sum_{k=1}^{n} \big(\frac1k - \frac{1}{k+1}\big) = 1 - \frac{1}{n+1} \to 1$. Vậy $c = 1$.
2. Tương tự, $\mathbb{P}(X \ge n) = \sum_{k \ge n} \big(\frac1k - \frac{1}{k+1}\big) = \frac1n$.
3. $\mathbb{P}(X \le n) = 1 - \frac{1}{n+1} \ge 0.99$ đúng khi $n + 1 \ge 100$, nên $n = 99$.
:::

::: solution exr:rv-linear-density
1. Vì $a < 0$, chia cho $a$ làm bất đẳng thức đổi chiều: $\{aX + b \le y\} = \{X \ge \frac{y - b}{a}\}$. Vậy $F_Y(y) = 1 - \mathbb{P}(X < \frac{y - b}{a}) = 1 - F_X\big(\frac{y - b}{a} -\big)$, theo phần 4 của @thm:cdf-properties.
2. Với $a > 0$, đây là @ex:rv-linear. Với $a < 0$, $F_X$ liên tục, nên $F_Y(y) = 1 - F_X(\frac{y - b}{a})$. Theo phần 3 của @prop:rv-density-facts và quy tắc đạo hàm hàm hợp, $F_Y$ có đạo hàm liên tục $-\frac1a f_X(\frac{y - b}{a}) = \frac{1}{\lvert a \rvert} f_X(\frac{y - b}{a})$ tại mọi điểm, và chiều ngược lại trong @prop:rv-density-facts cho thấy nó là một mật độ.
3. Theo phần 1 với $a = -1$ và $b = 0$, và vì $F$ liên tục, $F_{-X}(y) = 1 - F(-y) = \int_{-y}^{\infty} f(t) \, dt$. Phép đổi biến $t = -s$ biến tích phân này thành $\int_{-\infty}^{y} f(-s) \, ds = \int_{-\infty}^{y} f(s) \, ds = F(y)$. Vậy $-X$ có hàm phân phối $F$, và theo @thm:cdf-determines-distribution, nó có cùng phân phối với $X$.
:::

::: solution exr:rv-square-density
1. Với $y \ge 0$, $\{X^2 \le y\} = \{-\sqrt y \le X \le \sqrt y\}$, và $\mathbb{P}(-\sqrt y \le X \le \sqrt y) = F_X(\sqrt y) - F_X(-\sqrt y)$, vì $\mathbb{P}(X = -\sqrt y) = 0$.
2. Với $y > 0$, quy tắc đạo hàm hàm hợp và phần 3 của @prop:rv-density-facts cho
$$ F_Y'(y) = f_X(\sqrt y) \cdot \frac{1}{2\sqrt y} - f_X(-\sqrt y) \cdot \Big( -\frac{1}{2\sqrt y} \Big) = \frac{f_X(\sqrt y) + f_X(-\sqrt y)}{2\sqrt y} , $$
và biểu thức này liên tục trên $(0, \infty)$. $F_Y$ liên tục, và bằng 0 trên $(-\infty, 0]$. Theo chiều ngược lại trong @prop:rv-density-facts, với một điểm ngoại lệ duy nhất là 0, công thức trên là một mật độ. Với $X$ đều trên $[-1, 1]$, có $f_X = \frac12$ trên đó, công thức cho $\frac{1}{2\sqrt y}$ với $0 < y < 1$ và 0 với $y > 1$, như ở @ex:rv-square. Việc $f_X$ có bước nhảy tại $\pm 1$ chỉ thêm điểm ngoại lệ $y = 1$.
3. Với $y > 0$, $f_T(\sqrt y) = e^{-\sqrt y}$ và $f_T(-\sqrt y) = 0$, nên $f_{T^2}(y) = \frac{e^{-\sqrt y}}{2\sqrt y}$. Đạo hàm của $F_Y$ tại $y > 0$ chỉ dùng $f_T$ ở gần $\pm \sqrt y$, là các điểm khác 0, và $f_T$ liên tục tại đó.
:::

::: solution exr:rv-max-uniforms
1. Giá trị lớn nhất không vượt quá $x$ khi và chỉ khi mỗi $U_i$ không vượt quá $x$. Do tính độc lập, $F_M(x) = \mathbb{P}(U_1 \le x) \cdots \mathbb{P}(U_n \le x) = x^n$ với $0 \le x \le 1$, với $F_M = 0$ ở bên trái và $F_M = 1$ ở bên phải. Một mật độ là $n x^{n-1}$ trên $[0, 1]$.
2. $\{L > x\} = \{U_1 > x\} \cap \cdots \cap \{U_n > x\}$. Các phần bù của các biến cố độc lập cũng độc lập (@prop:cp-independent-complements), nên $\mathbb{P}(L > x) = (1 - x)^n$ và $F_L(x) = 1 - (1 - x)^n$ trên $[0, 1]$. Một mật độ là $n (1 - x)^{n-1}$ trên $[0, 1]$.
3. $\mathbb{P}(M > 0.9) = 1 - 0.9^{10} \approx 0.651$ và $\mathbb{P}(L > 0.1) = 0.9^{10} \approx 0.349$.
4. Các mật độ $1$, $2x$ và $5x^4$ dồn ngày càng nhiều xác suất về gần 1. Giá trị lớn nhất của nhiều điểm đều nằm gần 1 với xác suất cao.
:::

::: solution exr:rv-products
1. Với $y < 0$, $\{X^2 \le y\} = \varnothing$. Với $y \ge 0$, $\{X^2 \le y\} = \{X \le \sqrt y\} \setminus \{X < -\sqrt y\}$, và $\{X < x\} = \bigcup_n \{X \le x - \frac1n\}$ là một biến cố. Vậy theo @prop:rv-halflines, $X^2$ là một biến ngẫu nhiên.
2. Theo @prop:rv-sums, $X + Y$ và $X - Y = X + (-1) Y$ là các biến ngẫu nhiên. Theo phần 1, bình phương của chúng cũng vậy, và @prop:rv-sums một lần nữa cho biến ngẫu nhiên $\frac14 \big( (X + Y)^2 - (X - Y)^2 \big) = XY$.
3. Đặt $g(t) = \frac1t$ với $t \ne 0$ và $g(0) = 0$. Hàm này liên tục trừ tại một điểm, nên $g(Y)$ là một biến ngẫu nhiên, như đã nhận xét sau @prop:rv-function-of-rv. Khi đó theo phần 2, $X / Y = X \cdot g(Y)$ là một biến ngẫu nhiên.
:::

::: solution exr:rv-broken-stick
1. Mảnh ngắn hơn là $S = \min(U, 1 - U)$. Với $0 \le s \le \frac12$, $\{S \le s\} = \{U \le s\} \cup \{U \ge 1 - s\}$, có xác suất $2s$. Vậy $S$ đều trên $[0, \frac12]$. Với $\frac12 \le x \le 1$, $\mathbb{P}(L \le x) = \mathbb{P}(S \ge 1 - x) = 1 - 2(1 - x) = 2x - 1$, nên $L$ đều trên $[\frac12, 1]$.
2. Ánh xạ $s \mapsto \frac{s}{1 - s}$ tăng trên $[0, \frac12]$, và $\frac{s}{1 - s} \le r$ nghĩa là $s \le \frac{r}{1 + r}$. Vậy với $0 \le r \le 1$,
$$ F_R(r) = \mathbb{P}\Big(S \le \frac{r}{1 + r}\Big) = \frac{2r}{1 + r} , $$
với $F_R = 0$ khi $r < 0$ và $F_R = 1$ khi $r > 1$. Một mật độ là $\frac{2}{(1 + r)^2}$ trên $[0, 1]$.
3. $\frac{2r}{1 + r} = \frac12$ cho $r = \frac13$. Các trung vị của $S$ và $L$ là $\frac14$ và $\frac34$, và tỉ số của chúng cũng là $\frac13$. Lý do là $R$, $S$ và $L$ là các hàm đơn điệu của cùng một biến ngẫu nhiên $S$. Nói chung, trung vị của một tỉ số không phải là tỉ số của các trung vị.
:::

::: solution exr:rv-lean-cdf-limits
Mệnh đề thứ nhất là cặp gồm hai định lý của Mathlib. Trong tệp `Mathlib/Probability/CDF.lean`, độ đo là một đối số tường minh. Với mệnh đề thứ hai, giới hạn tại $\infty$ nói rằng $\frac12 < F(x)$ đúng với mọi $x$ đủ lớn, vì $(\frac12, \infty)$ là một lân cận của 1, và một tính chất đúng với mọi $x$ đủ lớn thì đúng với một $x$ nào đó.

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    Tendsto (cdf μ) atTop (𝓝 1) ∧ Tendsto (cdf μ) atBot (𝓝 0) :=
  ⟨tendsto_cdf_atTop μ, tendsto_cdf_atBot μ⟩

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    ∃ x : ℝ, 1 / 2 < cdf μ x :=
  ((tendsto_cdf_atTop μ).eventually (lt_mem_nhds (by norm_num : (1 / 2 : ℝ) < 1))).exists
```

Ở đây `lt_mem_nhds` nói rằng các điểm lớn hơn $\frac12$ tạo thành một lân cận của 1, và `Filter.Eventually.exists` lấy ra một điểm từ mệnh đề “với mọi $x$ đủ lớn”. Theo @prop:rv-quantile-switch với $u = \frac12$, mọi $x$ với $\frac12 \le F(x)$ đều có $F^{-1}(\frac12) \le x$.
:::

::: solution exr:rv-ecdf-compute
Hai vùng mã của gói ở @sec:rv-quantiles làm công việc này.

1. Các bài kiểm thử cho bảng ở @sec:rv-quantiles: $D_n$ dần tới 0 với tốc độ cỡ $\frac{1}{\sqrt n}$. Các hạt giống khác cho các số khác nhưng cùng cỡ.
2. Với $-\frac12 \ln(1 - u)$, theo @thm:quantile-transform, các điểm có hàm phân phối $G(x) = 1 - e^{-2x}$. Khi đó $F_n$ tiến gần đến $G$ chứ không phải đến $F$, và $D_n$ dần tới $\sup_x (G(x) - F(x)) = \sup_x (e^{-x} - e^{-2x})$. Đặt $t = e^{-x}$, đây là giá trị lớn nhất của $t - t^2$, bằng $\frac14$ tại $t = \frac12$. Bài kiểm thử `TestWrongQuantile` đo được $D_n = 0.2762$ với $n = 1000$ và $D_n = 0.2502$ với $n = 10^5$.
3. Giữa hai điểm liên tiếp của mẫu đã sắp xếp, $F_n$ không đổi còn $F$ không giảm. Vậy $F_n - F$ lớn nhất ở đầu mút bên trái, nơi $F_n$ vừa nhảy lên, còn $F - F_n$ lớn nhất ở đầu mút bên phải, ngay trước bước nhảy tiếp theo. Bên trái điểm đầu tiên và bên phải điểm cuối cùng, điều tương tự vẫn đúng với $F_n = 0$ và $F_n = 1$.
:::

::: hint exr:rv-cdf-determines
1. Mỗi xác suất của một khoảng là $F(b) - F(a)$, $F(b) - F(a-)$, $F(b-) - F(a)$ hoặc $F(b-) - F(a-)$, trong đó cho phép $a = -\infty$ hoặc $b = \infty$, và mọi số này chỉ phụ thuộc vào $F$.
2. Một hợp hữu hạn các khoảng là một hợp rời nhau hữu hạn các khoảng. Hãy dùng tính cộng tính.
3. Một tập mở là một hợp đếm được của các khoảng mở có đầu mút hữu tỉ. Liệt kê chúng thành $I_1, I_2, \ldots$, đặt $A_n = I_1 \cup \cdots \cup I_n$, và dùng tính liên tục từ dưới.
:::

::: hint exr:rv-probability-integral
1. Tập $\{F = u\}$ khác rỗng theo định lý giá trị trung gian, đóng vì $F$ liên tục, và bị chặn trên vì $F \to 1$. Gọi $x$ là điểm lớn nhất của nó. Khi đó $F(X) \le u$ khi và chỉ khi $X \le x$, vì $F$ không giảm và $F > u$ ở bên phải $x$.
2. Ngoài ra $\mathbb{P}(F(X) \le 0) = \mathbb{P}(F(X) = 0) = 0$ theo cùng lập luận với $u$ nhỏ, và luôn có $F(X) \le 1$.
3. $F(0) = \frac12$ và $F(1) = 1$, nên $F(X)$ nhận các giá trị $\frac12$ và 1, mỗi giá trị với xác suất $\frac12$.
:::

::: hint exr:rv-jumps-countable
1. Nếu $x_1 < \cdots < x_m$ là các bước nhảy có độ lớn lớn hơn $\frac1n$ thì tổng các bước nhảy đó không vượt quá $F(x_m) - F(x_1 -) \le 1$, nên $\frac{m}{n} < 1$.
2. Tập mọi bước nhảy là hợp theo $n$ của các tập hữu hạn ở phần 1.
3. Liệt kê các số hữu tỉ thành $q_1, q_2, \ldots$ và đặt $F(x) = \sum_{n \,:\, q_n \le x} 2^{-n}$. Đây là hàm phân phối của một biến ngẫu nhiên với $\mathbb{P}(X = q_n) = 2^{-n}$.
:::

::: hint exr:rv-halflines-other
1. Trong chứng minh của @prop:rv-halflines, hãy thay họ các nửa đường thẳng. Từ $\{X < x\}$, bạn có $\{X \le x\} = \bigcap_n \{X < x + \frac1n\}$.
2. $\{X > x\}$ là phần bù của $\{X \le x\}$.
3. Với mọi số thực $x$, $\{X \le x\} = \bigcap_n \{X \le q_n\}$ với các số hữu tỉ $q_n \downarrow x$.
:::

::: hint exr:rv-quantile-properties
1. Với $u \le v$, tập $\{F \ge v\}$ nằm trong $\{F \ge u\}$. Để chứng minh tính liên tục bên trái, cho $u_n \uparrow u$ và đặt $q = \lim F^{-1}(u_n)$. Theo quy tắc đổi chỗ, $u_n \le F(q)$ với mọi $n$, nên $u \le F(q)$ và $F^{-1}(u) \le q$.
2. Áp dụng @prop:rv-quantile-switch với $u = F(x)$. Để có một bất đẳng thức ngặt, lấy $x = 3$ trong @fig:rv-quantile: $F^{-1}(F(3)) = F^{-1}(0.8) = 2$.
3. Nếu $F$ nhảy tại $x$ từ $a$ lên $b$ thì mỗi $u \in (a, b)$ có $F^{-1}(u) = x$ và $F(F^{-1}(u)) = b > u$. Nếu $F$ liên tục thì $q = F^{-1}(u)$ có $F(y) < u$ với $y < q$, nên $F(q) = F(q -) \le u$.
4. $F^{-1}(F(x)) < x$ chỉ xảy ra khi $F$ không đổi trên một khoảng $[y, x]$ với $y < x$. Các khoảng như vậy, khi lấy lớn nhất có thể, rời nhau, nên chỉ có đếm được khoảng, và mỗi khoảng có xác suất 0.
:::

::: hint exr:rv-cantor
1. Các tổng riêng $X_n$ là các biến ngẫu nhiên, chúng tăng đến $X$, và $\{X \le x\} = \bigcap_n \{X_n \le x\}$.
2. Biết $n$ lần tung đầu, $X$ nằm trong một khoảng $[x, x + 3^{-n}]$ với $x = \sum_{k \le n} 2 B_k 3^{-k}$, vì phần còn lại của tổng không vượt quá $\sum_{k > n} 2 \cdot 3^{-k} = 3^{-n}$. Đó là $2^n$ khoảng của $C_n$.
3. Với mọi $n$, $X = x$ xác định $n$ lần tung đầu, và điều này có xác suất $2^{-n}$.
4. Nếu $f$ là một mật độ, bị chặn bởi $K$ ở gần $C_n$, thì $1 = \mathbb{P}(X \in C_n) = \int_{C_n} f \le K (\frac23)^n \to 0$. Với $f$ không bị chặn gần hữu hạn điểm, trước hết hãy cắt bỏ các khoảng nhỏ quanh các điểm đó.
5. $X \le x$ xảy ra khi dãy các lần tung đứng trước $(b_k)$ theo thứ tự từ điển, sai khác một tập có xác suất 0. Hãy đếm bằng @thm:cp-coin-tossing. Nguồn gốc là cách xây dựng của Cantor [@cantor1884], và cách nhìn xác suất về tập Cantor bắt nguồn từ Lebesgue [@lebesgue1904].
:::
