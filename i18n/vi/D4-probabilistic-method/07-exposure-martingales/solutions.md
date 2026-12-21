---
title: Lời giải
source: content/D4-probabilistic-method/07-exposure-martingales/solutions.md
source_hash: "2f0af132"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:expo-opening
1. Ở đây $\sqrt{n - 1} = \sqrt{399} \approx 19.97$, nên khoảng là $\mathbb{E}[\chi(G)] \pm 39.95$. Nó đúng với xác suất ít nhất $1 - 2e^{-2} \approx 0.729$.
2. Trung bình là $\binom{400}{3} p^3$ với $p = 400^{-0.9}$, vào khoảng $0.998$. Một biến đếm Poisson với trung bình này bằng 0 với xác suất khoảng $e^{-1} \approx 0.37$, nên một phần lớn các mẫu sẽ không có tam giác nào. Cả 1000 mẫu đều có $\chi = 3$, nên nhiều mẫu trong số đó cần một chu trình lẻ dài hơn tam giác.
3. Bước $Y_i - Y_{i-1}$ là trung bình, trên phần chưa phơi bày, của hiệu các giá trị của $f$ tại hai đồ thị chỉ khác nhau ở các cạnh tại đỉnh $i$. Mỗi hiệu như vậy không quá 1, nên trung bình của chúng không quá 1.
:::

::: answer chk:expo-exposure
1. Biến $X_0$ là trung bình của hai giá trị của $X_1$, nên $X_1 = 2 \cdot 151/64 - 81/32 = 35/16$.
2. Không, cho cả hai câu. Một cạnh nối hai đỉnh cô lập làm mất hai đỉnh cô lập. Các cạnh từ $v$ tới $k$ đỉnh cô lập làm mất $k + 1$ đỉnh cô lập.
3. Với $c_k = 1$ và $C = 100$, mỗi đuôi không quá $e^{-2 \cdot 225/100} = e^{-4.5} \approx 0.0111$.
:::

::: answer chk:expo-chromatic
1. Đẳng thức $Y(G) = 0$ nghĩa là chính $G$ tô được bằng $u$ màu, tức là $\chi(G) \le u$.
2. Ta có $\lambda = \sqrt{\ln(100)/2} \approx 1.517$, và $c = 2\lambda \approx 3.035$.
3. Với $p = 1/2$, whp $G(n, 1/2)$ chứa $K_4$, đồ thị này không tô được bằng 3 màu.
:::

::: answer chk:expo-applications
1. Phương trình $2e^{-2\lambda^2} = 0.05$ cho $\lambda = \sqrt{\ln(40)/2} \approx 1.358$, và cửa sổ là $\mathbb{E}\alpha(G) \pm 1.358 \sqrt{99} \approx \pm 13.5$.
2. Với $\varepsilon = 1$ ta được $\lambda = 0$ và $w = 0$, nhưng @thm:expo-bounded-differences cần $t > 0$, và bất đẳng thức ngặt trong chứng minh không còn đúng.
3. Tập $A$ có độ đo khoảng $0.01216 \ge 0.01$, nên ta lấy $\varepsilon = 0.01$. Bán kính là $\sqrt{800 \ln 100} \approx 60.70$. Một điểm có trọng số ít nhất 238 ở khoảng cách ít nhất 61 tới $A$, nên các điểm này có độ đo không quá $0.01$. Độ đo thật của chúng vào khoảng $8.5 \cdot 10^{-5}$.
:::

::: answer chk:expo-talagrand
1. Tập $U_A(x)$ chỉ có một vectơ $u(x, y)$, nên $V_A(x) = \{u(x, y)\}$, và độ dài của nó là căn bậc hai của số chữ số 1 trong nó.
2. Không, khi $n \ge 3$. Giá trị $f(y) \ge 1$ đòi hỏi cả $n - 1$ cặp tại một đỉnh cô lập đều vắng mặt, và một tập $I$ với $|I| \le 1$ không thể cố định chúng.
3. Có: $s$ lần tung ra mặt ngửa chứng nhận $X \ge s$, và $X$ là Lipschitz với hằng số 1. Với $N$ chẵn, trung vị là $m = N/2$, và $\mathbb{P}(X \le N/2 - t\sqrt{N/2}) \le 2e^{-t^2/4}$. Bất đẳng thức Hoeffding cho $e^{-t^2}$ với cùng biến cố, nên ở đây hệ quả có thang đo đúng nhưng hằng số kém hơn.
:::

::: answer chk:expo-lis
1. Ta có $100^{40}/(40!)^2 \approx 1.50 \cdot 10^{-16}$, và dạng yếu hơn cho $(e^2/16)^{40} \approx 3.79 \cdot 10^{-14}$.
2. Các đuôi là $e^{-u^2/(4m)}$ và $e^{-u^2/(4(m + u))}$. Để có một cận theo $s = u/n^{1/4}$ không phụ thuộc vào $m_n$, chứng minh cần một cận trên cho $m_n$ có bậc $\sqrt{n}$.
3. Phương trình $4e^{-s^2/16} = 0.01$ cho $s = 4\sqrt{\ln 400} \approx 9.791$, không vượt quá $n^{1/4} = 10$. Nửa độ rộng là $s n^{1/4} \approx 97.91$.
:::

::: answer chk:expo-limits
1. Ta có $\sqrt{10^6} = 1000$, và $10^6/(2 \log_2 10^6) \approx 25086$. Cửa sổ vào khoảng 4 phần trăm của giá trị, nên nó không cho ta giá trị.
2. Một cặp nằm trong $n - 2$ tam giác của $K_n$, và khi biết cặp đó là cạnh, mỗi tam giác có mặt với xác suất $p^2 = 1/n$. Vậy trung bình là $(n - 2)/n < 1$, nhưng trường hợp xấu nhất là $n - 2$.
:::

## Bài tập

::: solution exr:expo-triangles
Một cặp nằm trong $n - 2$ tam giác của $K_n$, và một đỉnh nằm trong $\binom{n - 1}{2}$ tam giác, nên $c = n - 2$ và $c' = \binom{n - 1}{2}$. So sánh $K_n$ với $K_n$ bỏ đi một cạnh, hoặc bỏ đi các cạnh tại một đỉnh, ta thấy cả hai giá trị đều đạt được. Phơi bày cạnh có $N = \binom{n}{2}$ tọa độ và cho một cửa sổ cỡ $(n - 2)\sqrt{N}$. Phơi bày đỉnh có $n - 1$ tọa độ, là các cặp từ đỉnh $i$ tới $[i - 1]$ với $2 \le i \le n$, và cho $\binom{n - 1}{2} \sqrt{n - 1}$. Tỉ số của cửa sổ thứ hai với cửa sổ thứ nhất là $(n - 1)/\sqrt{2n}$, lớn hơn 1 khi $n \ge 4$. Vậy phơi bày cạnh cho cửa sổ nhỏ hơn khi $n \ge 4$, còn phơi bày đỉnh cho cửa sổ nhỏ hơn khi $n = 3$.
:::

::: solution exr:expo-independence-lipschitz
Cho $H'$ là $H$ thêm một cạnh $\{a, b\}$. Một tập độc lập của $H'$ thì độc lập trong $H$, nên $\alpha(H') \le \alpha(H)$. Nếu $I$ độc lập trong $H$ thì $I \setminus \{a\}$ độc lập trong $H'$, nên $\alpha(H') \ge \alpha(H) - 1$. Với hai đỉnh, đồ thị rỗng có $\alpha = 2$ và $K_2$ có $\alpha = 1$. Với $\chi$, một cách tô $H'$ cũng là một cách tô $H$, và một cách tô $H$ cùng một màu mới cho $a$ là một cách tô $H'$, nên $\chi(H) \le \chi(H') \le \chi(H) + 1$. Cũng hai đồ thị đó có $\chi = 1$ và $\chi = 2$.
:::

::: solution exr:expo-azuma-hundred
Phần 1 của @prop:mart-azuma cho $e^{-s^2/200}$, và $e^{-s^2/200} \le 0.01$ khi $s \ge \sqrt{200 \ln 100} \approx 30.35$. @thm:expo-bounded-differences với $c_k = 1$ cho $e^{-2s^2/100}$, không quá $0.01$ khi $s \ge \sqrt{50 \ln 100} \approx 15.17$, bằng một nửa giá trị thứ nhất.
:::

::: solution exr:expo-clique-three
Số clique bằng 1 với đồ thị rỗng, bằng 3 với tam giác và bằng 2 với 6 đồ thị còn lại, nên $X_0 = (1 + 12 + 3)/8 = 2$. Nếu cặp đầu tiên là một cạnh, hai cặp còn lại cho $2, 2, 2, 3$, nên $X_1 = 9/4$. Nếu không, chúng cho $1, 2, 2, 2$, nên $X_1 = 7/4$. Trung bình của $9/4$ và $7/4$ là 2.
:::

::: solution exr:expo-which-lipschitz
Cho $n \ge 2$. Số cạnh thay đổi đúng 1. Số đỉnh cô lập thay đổi không quá 2, và một cạnh nối hai đỉnh cô lập đạt giá trị 2. Mỗi bậc thay đổi không quá 1, nên bậc lớn nhất cũng vậy, và đồ thị rỗng với $K_2$ khác nhau 1. Một cạnh nối nhiều nhất hai thành phần liên thông thành một, nên số thành phần liên thông thay đổi không quá 1, và cũng hai đồ thị đó đạt giá trị này. Vậy $c = 1, 2, 1, 1$.
:::

::: solution exr:expo-vertex-edges
Gọi $G_i$ là đồ thị con của $G$ cảm sinh trên $[i]$. Khi biết các cặp trong $[i]$, mỗi cặp trong $N - \binom{i}{2}$ cặp còn lại là cạnh với xác suất $p$, nên $Y_i = e(G_i) + (N - \binom{i}{2}) p$. Khi đó $Y_i - Y_{i-1} = d_i - (i - 1)p$, trong đó $d_i$ là số cạnh từ $i$ tới $[i - 1]$. Vì $0 \le d_i \le i - 1$, bước này nằm trong $[-(i - 1)p, (i - 1)(1 - p)]$, một khoảng có độ dài $i - 1$. @thm:expo-bounded-differences trên các tọa độ đỉnh, với $c_i = i - 1$, cho $C = \sum_{i=1}^{n-1} i^2 = (n - 1) n (2n - 1)/6$, tức là một cửa sổ cỡ $n^{3/2}$. Phơi bày cạnh cho $\sqrt{N}$, có cỡ $n$, và cửa sổ này tốt hơn.
:::

::: solution exr:expo-from-azuma
Bước $M_k - M_{k-1}$ là một trung bình theo $x \in \Omega_k$ của $g_k(\xi_1, \dots, \xi_k) - g_k(\xi_1, \dots, \xi_{k-1}, x)$, và mỗi số hạng có giá trị tuyệt đối không quá $c_k$. Vậy $|M_k - M_{k-1}| \le c_k$, và phần 1 của @prop:mart-azuma cho $\mathbb{P}(Z - \mathbb{E}Z \ge t) \le e^{-t^2/(2C)}$. Tại $t = \lambda\sqrt{C}$, cận này là $e^{-\lambda^2/2}$, so với $e^{-2\lambda^2}$ trong @eq:expo-bounded-differences. Với một mức $\varepsilon$, cận thứ nhất cần $\lambda = \sqrt{2 \ln(1/\varepsilon)}$, còn cận thứ hai cần $\sqrt{\ln(1/\varepsilon)/2}$, bằng một nửa.
:::

::: solution exr:expo-clique-windows
Số clique là Lipschitz theo cạnh và Lipschitz theo đỉnh. Phần 1 của @cor:expo-graph-lipschitz cho $\mathbb{P}(|\omega - \mathbb{E}\omega| \ge \lambda\sqrt{N}) \le 2e^{-2\lambda^2}$, một cửa sổ cỡ $n/\sqrt{2}$. Cửa sổ này lớn hơn $n$ khi $\lambda > \sqrt{2}$, và vô dụng vì $\omega \le n$. Phần 2 cho $\lambda\sqrt{n - 1}$, vẫn lớn hơn nhiều so với $\omega \approx 2\log_2 n$. @thm:smm-clique-two-point đặt $\omega$ vào hai giá trị với xác suất dần về 1. Ở đây phương pháp mômen bậc hai thắng, vì nó dùng đúng phân phối của số clique.
:::

::: solution exr:expo-distinct-values
Nếu $X(y) \ge s$, ta chọn $s$ vị trí mà tại đó $y$ có các giá trị phân biệt. Mỗi $z$ trùng với $y$ tại các vị trí đó có ít nhất $s$ giá trị phân biệt, nên $X$ là một hàm có chứng nhận. Đổi $\xi_i$ làm mất nhiều nhất một giá trị và thêm nhiều nhất một giá trị, nên $X$ thay đổi không quá 1. Với một trung vị nguyên $m \ge 1$, @cor:expo-median cho $\mathbb{P}(X \le m - t\sqrt{m}) \le 2e^{-t^2/4}$, và $\mathbb{P}(X \ge b) \le 2e^{-t^2/4}$ khi $b - t\sqrt{b} \ge m$. Vì $X \le K$ nên thang đo không quá $\sqrt{K}$, trong khi @thm:expo-bounded-differences cho $\sqrt{N}$. Thang đo thứ nhất tốt hơn khi $K$ nhỏ hơn $N$ nhiều.
:::

::: solution exr:expo-lis-compute
Phép thử `TestScan` trong `examples/D4/lis/lis_test.go` thực hiện phép tính này bằng `Stats(n, 400, n)`. Mẫu thứ $k$ dùng bộ sinh `rand.NewPCG(n, k)`, nên hạt giống là $n$. Phép thử kiểm tra các trung bình, trung vị và độ phân tán dưới đây. Nó cũng kiểm tra rằng độ phân tán chia cho $n^{1/4}$ giảm dần, và độ phân tán chia cho $n^{1/6}$ nằm giữa $0.7$ và $1$.

| $n$ | trung bình | trung vị | độ lệch chuẩn | độ lệch chuẩn$/n^{1/4}$ | độ lệch chuẩn$/n^{1/6}$ |
| --- | --- | --- | --- | --- | --- |
| $10^3$ | 57.875 | 58 | 2.52 | 0.448 | 0.796 |
| $10^4$ | 192.2425 | 192 | 4.14 | 0.414 | 0.892 |
| $10^5$ | 621.245 | 621 | 6.34 | 0.356 | 0.930 |

Tỉ số với $n^{1/4}$ giảm dần, còn tỉ số với $n^{1/6}$ nằm giữa $0.79$ và $0.93$. Vậy thang đo $n^{1/6}$ của Baik, Deift và Johansson khớp với các mẫu, và cửa sổ của @thm:expo-lis quá rộng. Các trung bình đều nhỏ hơn $2\sqrt{n}$, tức là nhỏ hơn $63.25$, $200$ và $632.46$.
:::

::: solution exr:expo-lean-azuma
Mathlib chứng minh bất đẳng thức với một tham số $c_i$ cho mỗi bước. Với hằng số $c_i = c$, tổng các tham số là $nc$, và `simp` viết lại tổng đó.

```lean
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory Real
open scoped NNReal

/-- Azuma-Hoeffding with the same parameter `c` at each step: if `Y 0` and each later increment,
given the past, have a sub-Gaussian mgf with parameter `c`, then the sum of the first `n` terms is
at least `ε` with probability at most `exp (-ε ^ 2 / (2 * (n * c)))`. -/
example {Ω : Type*} {mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {ℱ : Filtration ℕ mΩ} {Y : ℕ → Ω → ℝ} {c : ℝ≥0}
    (h_adapted : StronglyAdapted ℱ Y) (h0 : HasSubgaussianMGF (Y 0) c μ) (n : ℕ)
    (h_subG : ∀ i < n - 1, HasCondSubgaussianMGF (ℱ i) (ℱ.le i) (Y (i + 1)) c μ)
    {ε : ℝ} (hε : 0 ≤ ε) :
    μ.real {ω | ε ≤ ∑ i ∈ Finset.range n, Y i ω} ≤ exp (-ε ^ 2 / (2 * ((n : ℝ) * c))) := by
  have h := measure_sum_ge_le_of_hasCondSubgaussianMGF (cY := fun _ ↦ c) h_adapted h0 n h_subG hε
  simpa [Finset.sum_const, Finset.card_range, nsmul_eq_mul] using h
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:expo-cube-half
Ánh xạ $x \mapsto (1 - x_1, \dots, 1 - x_n)$ biến các điểm có nhiều hơn $n/2$ chữ số 1 thành các điểm có ít hơn $n/2$ chữ số 1. Vậy các điểm đó chiếm không quá một nửa hình lập phương, và $A$ có ít nhất $2^{n-1}$ điểm. Để đi từ $x$ với $|x| > n/2$ tới $A$, cần ít nhất $|x| - n/2$ chữ số 1 đổi thành 0, và chừng đó là đủ. Vậy $d_H(\xi, A) \ge r$ với $r > 0$ nghĩa là $|\xi| - n/2 \ge r$, và @thm:hoeffding cho $e^{-2r^2/n}$. Cận này không quá $\varepsilon$ khi $r = \sqrt{n \ln(1/\varepsilon)/2}$. @thm:expo-cube áp dụng được khi $\varepsilon \le 1/2$ và cho $\sqrt{2n \ln(1/\varepsilon)}$, lớn gấp đôi. Với $\varepsilon = 1/2$ và $n = 100, 400, 10^4$, các cặp bán kính là $11.77$ và $5.89$, $23.55$ và $11.77$, và $117.74$ và $58.87$.
:::

::: hint exr:expo-five-values
Một tập tối tiểu $T$ không tô được bằng $k$ màu có $t \ge k + 1$ đỉnh và bậc nhỏ nhất ít nhất $k$, nên có ít nhất $kt/2$ cạnh. Hãy làm theo chứng minh của @lem:expo-three-colorable. Cơ số của lũy thừa bậc $t$ không quá một hằng số nhân với $n t^{k/2 - 1} p^{k/2} \le c' n^{1/2 + k/4 - \alpha k/2}$, và số mũ âm khi $\alpha > 1/2 + 1/k$. Với $k = 4$, hãy dùng 4 màu mới trong chứng minh của @thm:expo-shamir-spencer.
:::

::: hint exr:expo-talagrand-hamming
Hãy dùng @lem:expo-weights với $a_i = 1/\sqrt{N}$. Khi đó $\mathbb{P}(A) \, \mathbb{P}(d_H(\xi, A) \ge r) \le e^{-r^2/(4N)}$. Với $\mathbb{P}(A) \ge \varepsilon$, cận này không quá $\varepsilon$ khi $r = \sqrt{8N \ln(1/\varepsilon)}$, gấp đôi bán kính trong @thm:expo-cube.
:::

::: hint exr:expo-lcs-talagrand
Trong chứng minh của @thm:expo-certifiable, $|I| \le rb$ và $k \ge t\sqrt{rb}$ cho $k/\sqrt{|I|} \ge t$. Một dãy con chung có độ dài $s$ được chứng nhận bởi $2s$ chữ cái của nó, và đổi một chữ cái làm độ dài thay đổi không quá 1. Độ dài có bậc $n$, nên thang đo $\sqrt{rb}$ lại có bậc $\sqrt{n}$, như trong P3.
:::

::: hint exr:expo-matching
Chính $s$ cặp của $s$ cạnh rời nhau chứng nhận $\nu \ge s$. Với $p = n^{-3/2}$, số cạnh trung bình vào khoảng $\sqrt{n}/2$, và ít cạnh trong số đó gặp nhau. Vậy trung vị của $\nu$ có bậc $\sqrt{n}$, và cửa sổ của @cor:expo-median có bậc $n^{1/4}$, so với $\sqrt{N}$, có bậc $n$.
:::

::: hint exr:expo-bounded-values
Bài báo chứng minh một cận cho số giá trị phụ thuộc vào $\alpha$. Hãy so sánh bước tô tập nhỏ $S$ với @exr:expo-five-values.
:::

::: hint exr:expo-talagrand-general
Bài báo chứng minh bất đẳng thức bằng cùng phép quy nạp theo số chiều. Hãy tìm khoảng cách tới bao lồi, và bổ đề giải tích mà phép quy nạp sử dụng.
:::
