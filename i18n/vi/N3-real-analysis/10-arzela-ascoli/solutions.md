---
title: Lời giải
source: content/N3-real-analysis/10-arzela-ascoli/solutions.md
source_hash: "e268d124"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:asc-equicontinuous
1. Có. Với các hàm hằng, $|f(x) - f(x')| = 0$, nên mỗi $\delta$ dùng được cho mỗi $\varepsilon$, và họ đồng liên tục đều. Họ không bị chặn, thậm chí không bị chặn tại một điểm nào, vì các hằng số nhận mọi giá trị thực.
2. Có đối với họ thứ nhất, vì $|cx - cx'| \le 3|x - x'|$ và $\delta = \varepsilon/3$ dùng được cho mọi $c$. Họ thứ hai không đồng liên tục tại $0$. Với mọi $\delta > 0$, điểm $x = \delta/2$ và $c = 4\varepsilon/\delta$ cho $|cx - c \cdot 0| = 2\varepsilon$.
3. Ta có $|x/n - x'/n| \le |x - x'|$ với mỗi $n$, nên $\delta = \varepsilon$ dùng được cho toàn bộ họ. Hàm $f_1(x) = x$ không bị chặn trên $\mathbb{R}$.
:::

::: answer chk:asc-bounded
1. Cả hai. Mỗi giá trị nằm trong $[-1, 1]$, nên họ bị chặn đều, và do đó bị chặn từng điểm.
2. Họ chỉ bị chặn tại $x = 0$, vì $nx \to \infty$ với $x > 0$. Vậy họ không bị chặn từng điểm. Họ không đồng liên tục tại $0$: với mọi $\delta > 0$, điểm $x = 1/n < \delta$ cho $|f_n(x) - f_n(0)| = 1$.
3. Các cận $M_x = \sup_f |f(x)|$ tồn tại tại mỗi điểm, nhưng cận trên đúng của vô hạn số hữu hạn $M_x$ có thể là vô cùng, như với các hàm lều của @ex:asc-pointwise-not-uniform. Chứng minh chỉ dùng hữu hạn điểm $x_i$, nơi giá trị lớn nhất của các $M_i$ là hữu hạn.
:::

::: answer chk:asc-theorem
1. Có. Ánh xạ $c \mapsto \sin(\cdot + c)$ từ $[0, 2\pi]$ vào $C[0, 2\pi]$ thỏa mãn $\lVert \sin(\cdot + c) - \sin(\cdot + c') \rVert_\infty \le |c - c'|$, nên nó liên tục. Vì $\sin(x + c)$ có chu kỳ $2\pi$ theo $c$, tập đó là ảnh của khoảng compact $[0, 2\pi]$, và nó compact. Định lý Arzelà-Ascoli cũng cho thấy nó compact tương đối, vì nó bị chặn bởi $1$ và có độ dốc nhiều nhất là $1$.
2. Không. Hàm $\sin(cx)$ có giá trị $1$ tại $x = \pi/(2c)$, điểm này tiến tới $0$ khi $c \to \infty$, trong khi giá trị của nó tại $0$ là $0$. Vậy tập đó không đồng liên tục tại $0$, và theo @thm:asc-arzela-ascoli nó không compact tương đối.
3. Ở việc chọn $N$. Mỗi điểm $d_i$ cho một $N_i$ riêng, và $N = \max_i N_i$ tồn tại vì có hữu hạn điểm. Với vô hạn điểm, các số $N_i$ có thể không bị chặn.
:::

::: answer chk:asc-peano
1. Trên $R = [0, 1] \times [-1, 1]$ ta có $M = \max (1 + y^2) = 2$, nên $h = \min(1, \tfrac12) = \tfrac12$. Nghiệm $\tan t$ tồn tại tới $\pi/2$, nên ở đây định lý cho ít hơn sự thật.
2. Bước là $\tau = 1$. Khi đó $y_1 = 1 + \sqrt{1} = 2$ và $y_2 = 2 + \sqrt2 \approx 3.414$. Nghiệm $(\tfrac{t}{2} + 1)^2$ có giá trị $4$ tại $t = 2$.
3. Vì $f(t, 0) = \sqrt{0} = 0$, mỗi bước Euler từ $y_i = 0$ cho $y_{i+1} = 0$, và mỗi đa giác là hàm không. Định lý cho một nghiệm, ở đây là $y = 0$, và không khẳng định tìm được tất cả các nghiệm.
:::

::: answer chk:asc-compact-operators
1. Có. Tập giá trị của nó là đường thẳng gồm các bội của $(1, 0, 0, \dots)$, nên nó có hạng $1$, và một toán tử hạng hữu hạn là compact (@ex:asc-compact-operators).
2. Ở đây $(Tf)(x) = x \int_0^1 y f(y) \, dy$, nên tập giá trị là đường thẳng gồm các bội của hàm $x$. Toán tử có hạng $1$, và nó compact theo phần 1 của @ex:asc-compact-operators.
3. Không. Phép dịch phải $S$ giữ nguyên chuẩn, nên ảnh $S e_n = e_{n+1}$ của các vectơ đơn vị thỏa mãn $\lVert S e_n - S e_m \rVert_2 = \sqrt2$ với $n \ne m$. Không có dãy con nào hội tụ, mặc dù $(e_n)$ bị chặn.
:::

::: answer chk:asc-uses
1. Tập thứ nhất compact tương đối theo @prop:asc-c0-compact: mỗi dãy của nó có $|x_n| \le 1/n$, nên tập bị chặn bởi $1$ và phần đuôi sau $N$ của nó nhỏ hơn $1/N$. Tập đó không đóng, vì các phần tử của nó hội tụ tới $(1, \tfrac12, \tfrac13, \dots)$. Tập thứ hai bị chặn, nhưng phần tử của nó có các phần tử $1$ tại các vị trí $k$ và $k + 1$ có phần đuôi cỡ $1$ sau mỗi $N < k$. Vậy nó không compact tương đối.
2. Mỗi bậc có một đoạn nằm ngang và một đoạn thẳng đứng độ dài $1/m$, nên độ dài là $m \cdot 2/m = 2$. Các điểm xa đường chéo nhất là các góc nằm ngoài đường chéo, ở khoảng cách $1/(m\sqrt2)$.
3. Trong chứng minh rằng $\Gamma$ đóng: các giá trị $\gamma(t) = \lim_j \gamma_j(t)$ của một giới hạn đều nằm trong $K$ vì $K$ đóng. Không có điều này, đường cong giới hạn có thể rời khỏi $K$ qua một điểm biên bị thiếu.
:::

## Bài tập

::: solution exr:asc-equicontinuous-or-not
1. Trên $[0, \tfrac12]$ ta có $|f_n'(x)| = n x^{n-1} \le n 2^{1-n} \le 1$. Vậy họ có hằng số Lipschitz $1$, và nó đồng liên tục đều theo @prop:asc-lipschitz-family. Nó đồng liên tục tại mỗi điểm.
2. Cho $x \in [0, \pi]$ và $n \ge 2$, và giả sử $x \le \pi/2$. Các điểm $x + \frac{\pi}{2n}$ và $x + \frac{\pi}{n}$ nằm trong $[0, \pi]$. Với $s = \sin nx$ và $c = \cos nx$, các giá trị của $f_n$ tại $x$, $x + \frac{\pi}{2n}$ và $x + \frac{\pi}{n}$ là $s$, $c$ và $-s$. Nếu $|s| \ge \tfrac12$, giá trị đầu và giá trị cuối chênh nhau $2|s| \ge 1$. Nếu không thì $|c| \ge \sqrt3/2$, và hai giá trị đầu chênh nhau ít nhất $\sqrt3/2 - \tfrac12 > \tfrac13$. Với $x > \pi/2$, dùng các điểm $x - \frac{\pi}{2n}$ và $x - \frac{\pi}{n}$, với các giá trị $-c$ và $-s$. Vậy trong khoảng cách $\pi/n$ quanh $x$, hàm $f_n$ có chỗ khác $f_n(x)$ nhiều hơn $\tfrac13$. Với $\varepsilon = \tfrac13$, không có $\delta$ nào dùng được cho mọi $n$, và họ không đồng liên tục tại điểm nào.
3. Cho $x > 0$. Với $t \ge x/2$ ta có $f_n'(t) = n/(1 + n^2 t^2) \le 1/(n t^2) \le 4/x^2$. Vậy trên $[x/2, \infty)$ mọi $f_n$ có hằng số Lipschitz $4/x^2$, và họ đồng liên tục tại $x$. Trường hợp $x < 0$ giống hệt do tính đối xứng. Tại $0$ họ không đồng liên tục, vì $f_n(1/n) = \arctan 1 = \pi/4$ và $f_n(0) = 0$. Vậy họ không đồng liên tục đều.
:::

::: solution exr:asc-lipschitz-bound
1. Ta có $f_c'(x) = 1/(2\sqrt{x + c}) \le 1/(2\sqrt{c}) \le \tfrac12$, nên theo định lý giá trị trung bình mọi $f_c$ có hằng số Lipschitz $\tfrac12$. Không hằng số nào nhỏ hơn dùng được, vì $(\sqrt{1 + t} - 1)/t \to \tfrac12$ khi $t \to 0$.
2. Cho $u \ge v \ge 0$. Khi đó $(\sqrt{v} + \sqrt{u - v})^2 = u + 2\sqrt{v(u - v)} \ge u$, nên $\sqrt{u} - \sqrt{v} \le \sqrt{u - v}$. Do đó $|\sqrt{x + c} - \sqrt{x' + c}| \le \sqrt{|x - x'|}$, và $\delta = \varepsilon^2$ dùng được cho mọi $c > 0$. Một hằng số Lipschitz $L$ của $\sqrt{x + c}$ trên $[0, 1]$ phải thỏa mãn $L \ge 1/(2\sqrt{c})$, độ dốc tại $0$. Số này không bị chặn khi $c \to 0$.
3. Trên $[0, 1]$ ta có $|p'(x)| \le \sum_{k = 1}^{d} k |a_k| \le d(d + 1)/2$. Vậy $d(d + 1)/2$ là một hằng số Lipschitz chung.
:::

::: solution exr:asc-sin-nx
1. Khai triển bình phương. Ta có $\int_0^{2\pi} \sin^2 nx \, dx = \pi$, và $\int_0^{2\pi} \sin nx \sin mx \, dx = \tfrac12 \int_0^{2\pi} (\cos(n - m)x - \cos(n + m)x) \, dx = 0$ với $n \ne m$. Vậy tích phân bằng $\pi + \pi - 0 = 2\pi$.
2. Tích phân nhiều nhất là $2\pi \lVert \sin nx - \sin mx \rVert_\infty^2$, nên chuẩn ít nhất là $1$. Một dãy con hội tụ đều sẽ là một dãy Cauchy đối với chuẩn sup, điều này không thể xảy ra.
3. Tập bị chặn bởi $1$. Cho một dãy $(g_j)$ trong tập hội tụ trong $C[0, 2\pi]$. Nó là một dãy Cauchy, nên $\lVert g_j - g_k \rVert_\infty < 1$ với $j, k \ge N$. Theo phần 2, $g_j = g_N$ với $j \ge N$, và giới hạn $g_N$ nằm trong tập. Vậy tập đóng. Dãy $(\sin nx)$ không có dãy con hội tụ, nên tập không compact.
:::

::: solution exr:asc-convergent-equicontinuous
1. Cho $\varepsilon > 0$, và lấy $N$ với $\lVert f_n - f \rVert_\infty < \varepsilon/3$ với $n \ge N$. Hữu hạn hàm $f_1, \dots, f_{N-1}, f$ liên tục đều theo @thm:mcont-heine-cantor, nên có một $\delta > 0$ với $|g(x) - g(y)| < \varepsilon/3$ cho mỗi hàm $g$ trong số đó khi $d(x, y) < \delta$. Với $n \ge N$ và $d(x, y) < \delta$,
$$ |f_n(x) - f_n(y)| \le |f_n(x) - f(x)| + |f(x) - f(y)| + |f(y) - f_n(y)| < \varepsilon . $$
2. Mỗi dãy trong $S = \{ f \} \cup \{ f_n : n \ge 1 \}$ hoặc nhận một giá trị nào đó vô hạn lần, hoặc có một dãy con gồm các $f_n$ với chỉ số tiến tới vô cùng, dãy con này hội tụ tới $f$. Vậy $S$ compact, và nó đồng liên tục theo @thm:asc-arzela-ascoli. Một tập con của một họ đồng liên tục là đồng liên tục, và trên không gian compact $K$ nó đồng liên tục đều theo @thm:asc-uniform-equicontinuity.
3. Ta có $f_n(0) = 0$, và với $x > 0$ ta có $f_n(x) = 0$ ngay khi $2/n < x$. Vậy $f_n \to 0$ tại mỗi điểm. Nhưng $f_n(1/n) = 1$, nên $\lVert f_n \rVert_\infty = 1$, và sự hội tụ không đều. Vì $1/n \to 0$ và $f_n(1/n) - f_n(0) = 1$, họ không đồng liên tục tại $0$.
:::

::: solution exr:asc-unit-ball
1. Các khoảng $[\frac{1}{n+1}, \frac1n]$ với các $n$ khác nhau giao nhau nhiều nhất tại một đầu mút, nơi cả hai hàm lều đều bằng không. Tại đỉnh của $f_n$ ta có $f_n = 1$ và $f_m = 0$, nên $\lVert f_n - f_m \rVert_\infty \ge 1$. Mọi giá trị nằm trong $[0, 1]$, nên khoảng cách bằng $1$. Không có dãy con nào của $(f_n)$ là dãy Cauchy, nên $B$ không compact theo dãy và không compact.
2. Các hàm lều $f_n$ bằng không tại $0$ và có giá trị $1$ tại các điểm cách $0$ chưa tới $1/n$, nên $B$ không đồng liên tục tại $0$. Điều tương tự đúng tại mỗi điểm $x_0 \in [0, 1]$: các hàm $\max(0, 1 - n|x - x_0|)$ nằm trong $B$, nhận giá trị $1$ tại $x_0$, và giá trị $0$ tại một điểm của $[0, 1]$ ở khoảng cách $1/n$. Vậy $B$ không đồng liên tục tại điểm nào.
3. Gọi tập đó là $L$. Mỗi $f \in L$ có $|f(x)| = |f(x) - f(0)| \le x \le 1$. Họ có hằng số Lipschitz $1$, nên nó đồng liên tục. Một giới hạn đều của các hàm trong $L$ bằng không tại $0$ và thỏa mãn $|f(x) - f(y)| \le |x - y|$, vì cả hai điều kiện đều chuyển qua giới hạn tại mỗi điểm. Vậy $L$ đóng, bị chặn và đồng liên tục, và nó compact theo @thm:asc-arzela-ascoli.
:::

::: solution exr:asc-sqrt-solutions
1. Vì $y' = \sqrt{|y|} \ge 0$, định lý giá trị trung bình cho $y(s) \le y(t)$ với $s \le t$. Tập $Z$ đóng vì $y$ liên tục, và $0 \in Z$. Nếu $s < u < t$ với $s, t \in Z$, thì $0 = y(s) \le y(u) \le y(t) = 0$, nên $u \in Z$. Vậy $Z$ là một khoảng đóng $[c_1, c_2]$ với $-\infty \le c_1 \le 0 \le c_2 \le \infty$.
2. Nơi $y > 0$, quy tắc dây chuyền cho $(2\sqrt{y})' = y'/\sqrt{y} = \sqrt{y}/\sqrt{y} = 1$. Nơi $y < 0$, nó cho $(2\sqrt{-y})' = -y'/\sqrt{-y} = -1$.
3. Với $t > c_2$ ta có $y(t) \ge 0$ và $t \notin Z$, nên $y(t) > 0$. Theo phần 2, $2\sqrt{y(t)} = t + C$ trên $(c_2, \infty)$. Cho $t \to c_2$ được $C = -c_2$, nên $y(t) = \tfrac14 (t - c_2)^2$. Tương tự, $y(t) < 0$ và $2\sqrt{-y(t)} = c_1 - t$ với $t < c_1$, nên $y(t) = -\tfrac14 (t - c_1)^2$. Cùng với $y = 0$ trên $Z$, đây là @eq:asc-sqrt-solutions.
:::

::: solution exr:asc-euler-compute
Chương trình `examples/N3/peano` cho các giá trị cuối sau đây tại $t = 2$, với giá trị cuối của nghiệm ở cột cuối cùng.

| $k$ | $m = 10$ | $m = 160$ | $m = 20480$ | nghiệm |
| --- | --- | --- | --- | --- |
| 2 | 0.973525 | 1.193618 | 1.209871 | 1.21 |
| 4 | 0.649322 | 0.991332 | 1.019872 | 1.0201 |
| 6 | 0.530902 | 0.960634 | 1.001663 | 1.002001 |
| 8 | 0.462420 | 0.949274 | 0.999751 | 1.0002 |
| 10 | 0.415399 | 0.942457 | 0.999466 | 1.00002 |
| 12 | 0.380156 | 0.937580 | 0.999368 | 1.000002 |

1. Các đa giác hội tụ tới nghiệm với mỗi $k$, nhưng chậm hơn khi $k$ lớn hơn. Với $20480$ bước, sai số khoảng $10^{-4}$ khi $k = 2$ và khoảng $6 \cdot 10^{-4}$ khi $k = 12$.
2. Ánh xạ $y \mapsto y + \tau \sqrt{y}$ tăng trên $[0, \infty)$, nên giá trị cuối của đa giác với $m$ bước là một hàm liên tục tăng của $y(0)$. Từ $y(0) = 0$ nó bằng $0$. Vậy với một $m$ cố định, các giá trị cuối giảm về $0$ khi $k \to \infty$. Theo các bước: bước đầu tiên từ $10^{-k}$ chỉ thêm $\tau \, 10^{-k/2}$, và đa giác ở gần $0$ trong vài bước trước khi đi lên. Nghiệm đi lên ngay, vì $\sqrt{y}$ tăng $\tfrac12$ mỗi đơn vị thời gian ngay từ đầu.
3. Các nghiệm $(10^{-k/2} + \tfrac{t}{2})^2$ hội tụ tới $\tfrac14 t^2$, nghiệm với $c_2 = 0$, đó là nghiệm lớn nhất với $t \ge 0$.
:::

::: solution exr:asc-pointwise-uniform
1. Cho $x \in K$ và $\varepsilon > 0$, và lấy $\delta$ với $|f_n(y) - f_n(x)| < \varepsilon$ với mọi $n$ khi $d(x, y) < \delta$. Cho $n \to \infty$ được $|f(y) - f(x)| \le \varepsilon$ với $d(x, y) < \delta$. Vậy $f$ liên tục tại $x$.
2. Các hàm lều của @exr:asc-convergent-equicontinuous hội tụ tới $0$ tại mỗi điểm của $[0, 1]$, một tập trù mật, nhưng không hội tụ đều. Chúng không đồng liên tục tại $0$, nên bổ đề không áp dụng được, và kết luận của nó không đúng.
3. Hàm $\arctan$ có hằng số Lipschitz $1$, nên họ đồng liên tục đều. Với mỗi $x$, $\arctan(x - n) \to -\pi/2$. Nhưng $f_n(n) = 0$, nên $\sup_x |f_n(x) + \pi/2| \ge \pi/2$, và sự hội tụ không đều. Không gian $\mathbb{R}$ không compact.
4. Theo @prop:asc-uniform-bound và @thm:asc-arzela-ascoli, mỗi dãy con của $(f_n)$ có một dãy con hội tụ đều, với giới hạn $f$ theo giả thiết. Giả sử $f_n \not\to f$ đều. Khi đó có $\varepsilon > 0$ và một dãy con với $\lVert f_{n_k} - f \rVert_\infty \ge \varepsilon$ với mọi $k$. Một dãy con của dãy con đó hội tụ đều tới $f$, mâu thuẫn.
:::

::: solution exr:asc-lean
Bổ đề `LipschitzWith.uniformEquicontinuous` nhận họ, hằng số và cận Lipschitz của mỗi phần tử.

```lean
import Mathlib

theorem lipschitz_family_uniformEquicontinuous {ι : Type*} (f : ι → ℝ → ℝ)
    (K : NNReal) (h : ∀ i, LipschitzWith K (f i)) : UniformEquicontinuous f :=
  LipschitzWith.uniformEquicontinuous f K h

example : UniformEquicontinuous (fun (_ : ℕ) => Real.sin) :=
  lipschitz_family_uniformEquicontinuous _ 1 fun _ => Real.lipschitzWith_sin

#check @BoundedContinuousFunction.arzela_ascoli
```

Định lý `BoundedContinuousFunction.arzela_ascoli` nhận một không gian tôpô compact $\alpha$, một không gian mêtric $\beta$, một tập compact $s \subseteq \beta$ và một tập $A$ các ánh xạ liên tục bị chặn $\alpha \to \beta$ với giá trị trong $s$. Nếu $A$ đồng liên tục, thì bao đóng của $A$ compact. Với $\beta = \mathbb{R}$ và $s = [-C, C]$, đây là bước từ (2) sang (1) trong @thm:asc-arzela-ascoli. Mathlib không cần một mêtric trên $\alpha$, và các giá trị của nó có thể nằm trong một không gian mêtric bất kỳ, như trong @exr:asc-compact-range.
:::

::: solution exr:asc-total-boundedness
1. Vì $|f(d_i)| \le C$, mỗi $j_i$ là một số nguyên giữa $-C/\varepsilon - 1$ và $C/\varepsilon$. Vậy có nhiều nhất $(2C/\varepsilon + 2)^p$ bộ xuất hiện.
2. Cho $f, g \in A$ có cùng một bộ. Khi đó $f(d_i)$ và $g(d_i)$ nằm trong cùng khoảng $[j_i \varepsilon, (j_i + 1)\varepsilon)$, nên $|f(d_i) - g(d_i)| < \varepsilon$. Với $x \in K$, lấy $i$ với $d(x, d_i) < \delta$. Khi đó
$$ |f(x) - g(x)| \le |f(x) - f(d_i)| + |f(d_i) - g(d_i)| + |g(d_i) - g(x)| < 3\varepsilon . $$
3. Chọn một hàm của $A$ cho mỗi bộ xuất hiện. Hữu hạn hàm này tạo thành một $3\varepsilon$-lưới của $A$. Vì $\varepsilon$ tùy ý, $A$ hoàn toàn bị chặn, và vì $C(K)$ đầy đủ, $A$ compact tương đối theo @prop:asc-relatively-compact.
:::

::: solution exr:asc-tonelli
1. Trên $[a, a + \tau]$ ta có $y_m = y_0$. Giả sử $y_m$ đã được định nghĩa và liên tục trên $[a, a + j\tau]$ với giá trị trong $[y_0 - r, y_0 + r]$. Với $t \in [a + j\tau, a + (j + 1)\tau]$, tích phân chỉ dùng $s \le t - \tau \le a + j\tau$, nên nó định nghĩa $y_m(t)$. Vì $|f| \le M$ trên $R$, ta được $|y_m(t) - y_0| \le M(t - \tau - a) \le Mh \le r$, nên các giá trị nằm trong khoảng, và phép quy nạp tiếp tục được. Với $s, t \in J$, hàm dưới dấu tích phân bị chặn bởi $M$, nên $|y_m(t) - y_m(s)| \le M |t - s|$.
2. Các hàm $y_m$ bị chặn bởi $|y_0| + r$ và có hằng số Lipschitz $M$. Theo @thm:asc-arzela-ascoli, một dãy con $y_{m_k}$ hội tụ đều tới một $y \in C(J)$ nào đó. Với mọi $t \in J$,
$$ \Big| y_m(t) - y_0 - \int_a^t f(s, y_m(s)) \, ds \Big| \le M\tau = \frac{Mh}{m} , $$
vì hai tích phân khác nhau một tích phân trên một khoảng có độ dài nhiều nhất là $\tau$. Như trong chứng minh của @thm:asc-peano, $f(s, y_{m_k}(s)) \to f(s, y(s))$ đều nhờ tính liên tục đều của $f$ trên $R$. Qua giới hạn, $y(t) = y_0 + \int_a^t f(s, y(s)) \, ds$, và $y$ giải bài toán theo @lem:ode-integral-equation.
3. Vì $f(t, 0) = 0$, tích phân của $f(s, 0)$ bằng $0$, và bằng quy nạp mỗi $y_m$ bằng $0$. Giới hạn là nghiệm $y = 0$.
:::

::: solution exr:asc-volterra-compact
1. Với $\lVert f \rVert_\infty \le 1$ ta có $|Vf(x) - Vf(x')| \le |x - x'|$ và $Vf(0) = 0$, nên $|Vf| \le 1$. Vậy ảnh của hình cầu đơn vị bị chặn và đồng liên tục, và nó compact tương đối theo @thm:asc-arzela-ascoli. Vậy $V$ compact.
2. Giả sử $|V^{n-1} f(t)| \le \frac{t^{n-1}}{(n-1)!} \lVert f \rVert_\infty$. Khi đó $|V^n f(x)| \le \int_0^x \frac{t^{n-1}}{(n-1)!} \, dt \, \lVert f \rVert_\infty = \frac{x^n}{n!} \lVert f \rVert_\infty$. Vậy $\lVert V^n \rVert \le 1/n!$, và $f = 1$ cho $V^n 1 = x^n/n!$ với chuẩn $1/n!$.
3. Tập giá trị chứa $V(x^k) = x^{k+1}/(k + 1)$ với mỗi $k \ge 0$, và các hàm này độc lập tuyến tính. Vậy $V$ không có hạng hữu hạn. Ánh xạ $L_m$ tuyến tính, các giá trị của nó là tổng của $m + 1$ hàm mũ, và $\lVert L_m g \rVert_\infty \le \lVert g \rVert_\infty$. Vậy $L_m V$ là một toán tử bị chặn hạng hữu hạn. Cho $\lVert f \rVert_\infty \le 1$, để $g = Vf$ có hằng số Lipschitz $1$. Với $x \in [j/m, (j + 1)/m]$, giá trị $L_m g(x)$ nằm giữa $g(j/m)$ và $g((j + 1)/m)$, cả hai đều cách $g(x)$ không quá $1/m$. Vậy $\lVert L_m V - V \rVert \le 1/m \to 0$.
:::

::: solution exr:asc-lp-compact
1. Cho $\lVert x \rVert_p \le C$ với $x \in A$, và cho $\varepsilon > 0$. Lấy $N$ với phần đuôi nhỏ hơn $\varepsilon^p$, và đặt $P_N x = (x_1, \dots, x_N, 0, 0, \dots)$. Tập $P_N(A)$ bị chặn trong một không gian con $N$ chiều, nên nó hoàn toàn bị chặn theo @cor:nsp-finite-dim. Lấy một $\varepsilon$-lưới hữu hạn $\{ z_1, \dots, z_q \}$ của nó. Với $x \in A$, chọn $j$ với $\lVert P_N x - z_j \rVert_p < \varepsilon$. Khi đó $\lVert x - z_j \rVert_p \le \lVert P_N x - z_j \rVert_p + \lVert x - P_N x \rVert_p < 2\varepsilon$. Vậy $A$ hoàn toàn bị chặn. Không gian $\ell^p$ đầy đủ, nên $A$ compact tương đối theo @prop:asc-relatively-compact.
2. Một tập compact tương đối thì hoàn toàn bị chặn, nên nó bị chặn. Lấy một $\varepsilon$-lưới hữu hạn $\{ y^1, \dots, y^q \}$ của $A$ trong $\ell^p$. Mỗi $y^j$ có $\sum_{n > N_j} |y^j_n|^p < \varepsilon^p$ với một $N_j$ nào đó, và đặt $N = \max_j N_j$. Với $x \in A$, lấy $j$ với $\lVert x - y^j \rVert_p < \varepsilon$. Bất đẳng thức Minkowski trên các phần tử sau $N$ cho $(\sum_{n > N} |x_n|^p)^{1/p} < \varepsilon + \varepsilon = 2\varepsilon$.
3. Nó compact. Gọi tập đó là $E$. Với $x \in E$ ta có $\sum x_n^2 \le \sum n x_n^2 \le 1$ và $\sum_{n > N} x_n^2 \le \frac1N \sum_{n > N} n x_n^2 \le \frac1N$. Vậy $E$ bị chặn và có phần đuôi nhỏ đều, và nó compact tương đối theo phần 1. Nếu $x^{(j)} \to x$ trong $\ell^2$ với $x^{(j)} \in E$, thì mỗi thành phần hội tụ, nên $\sum_{n \le N} n x_n^2 \le 1$ với mỗi $N$, và $x \in E$. Vậy $E$ đóng, và nó compact.
:::

::: solution exr:asc-no-inverse
1. Tách tích phân tại $y = x$:
$$ u(x) = (1 - x) \int_0^x y f(y) \, dy + x \int_x^1 (1 - y) f(y) \, dy . $$
Quy tắc đạo hàm tích và định lý cơ bản của giải tích cho $u'(x) = -\int_0^x y f(y) \, dy + \int_x^1 (1 - y) f(y) \, dy$, vì các số hạng chứa $f(x)$ triệt tiêu nhau. Khi đó $u''(x) = -x f(x) - (1 - x) f(x) = -f(x)$. Ngoài ra $u(0) = u(1) = 0$. Nếu $Tf = 0$ thì $f = -(Tf)'' = 0$, nên $T$ là đơn ánh.
2. Hàm $v = \sin(n\pi x)/(n\pi)^2$ thỏa mãn $-v'' = f_n$ và $v(0) = v(1) = 0$. Hiệu $w = Tf_n - v$ có $w'' = 0$ và $w(0) = w(1) = 0$, nên $w = 0$. Do đó $T f_n = f_n/(n\pi)^2$.
3. Đặt $g_n = g + f_n/(n\pi)^2 = T(f + f_n)$. Khi đó $\lVert g_n - g \rVert_\infty = 1/(n\pi)^2 \to 0$, nhưng các nghiệm $f + f_n$ và $f$ của $T h = g_n$ và $T h = g$ cách nhau $\lVert f_n \rVert_\infty = 1$. Vậy ánh xạ ngược $Tf \mapsto f$ trên tập giá trị của $T$ không liên tục tại điểm $g$ nào, và nó không bị chặn.
:::

::: solution exr:asc-peano-rn
1. Dùng chuẩn Euclid $|\cdot|$ trên $\mathbb{R}^n$. Phép quy nạp của @lem:asc-euler-polygons đi qua nguyên văn: nếu $|y_i - y_0| \le M(t_i - a) \le Mh \le r$, thì $(t_i, y_i) \in R$, nên $|f(t_i, y_i)| \le M$ và $|y_{i+1} - y_0| \le M(t_{i+1} - a)$. Các đa giác có giá trị trong hình cầu và thỏa mãn $|\varphi_m(t) - \varphi_m(s)| \le M |t - s|$.
2. Các đa giác tạo thành một tập bị chặn của $C([a, a + h], \mathbb{R}^n)$ có chung một hằng số Lipschitz. Theo @thm:asc-arzela-ascoli với giá trị trong $\mathbb{R}^n$, một dãy con hội tụ đều tới một $\varphi$ nào đó. Khi đó chứng minh của @thm:asc-peano áp dụng được cho mỗi tọa độ. Các hàm bậc thang $g_m$ hội tụ đều tới $f(s, \varphi(s))$ nhờ tính liên tục đều của $f$ trên tập compact $R$, và $\varphi$ giải phương trình tích phân. Theo @lem:ode-integral-equation áp dụng cho mỗi tọa độ, $\varphi$ giải bài toán.
3. Cho $|f| \le M$ trên $[a, b] \times \mathbb{R}^n$, và lấy $\alpha = b - a$ và $r = M(b - a)$, hoặc $r = 1$ nếu $M = 0$. Khi đó $h = \min(\alpha, r/M) = b - a$ nếu $M > 0$ và $h = \alpha = b - a$ nếu $M = 0$, và phần 2 cho một nghiệm trên toàn bộ $[a, b]$.
:::

::: solution exr:asc-compact-range
1. Cho $(f_n)$ là một dãy Cauchy trong $C(X, Y)$. Với mỗi $x$, dãy $(f_n(x))$ là một dãy Cauchy trong $Y$, và $Y$ đầy đủ theo @prop:cpt-sequential-complete. Gọi $f(x)$ là giới hạn của nó. Nếu $d(f_n, f_k) < \varepsilon$ với $n, k \ge N$, thì cho $k \to \infty$ được $d_Y(f_n(x), f(x)) \le \varepsilon$ với mọi $x$. Vậy $f_n \to f$ đều, và $f$ liên tục theo @thm:nsp-uniform-limit.
2. Giả sử $\overline{A}$ compact. Cho $\varepsilon > 0$, và lấy một $\varepsilon/3$-lưới hữu hạn $g_1, \dots, g_q$ của $A$. Mỗi $g_j$ liên tục đều, nên một $\delta$ cho $d_Y(g_j(x), g_j(x')) < \varepsilon/3$ với mọi $j$ khi $d(x, x') < \delta$. Với $f \in A$, chọn $j$ với $d(f, g_j) < \varepsilon/3$. Ba bước cho $d_Y(f(x), f(x')) < \varepsilon$. Vậy $A$ đồng liên tục. Ngược lại, cho $A$ đồng liên tục, và cho $(f_n)$ là một dãy trong $A$. Không gian $X$ có một tập con đếm được trù mật $D$ theo @prop:cpt-separable. Mỗi dãy trong $Y$ có một dãy con hội tụ, nên lập luận đường chéo của @prop:asc-diagonal cho một dãy con hội tụ tại mỗi điểm của $D$. Chứng minh của @lem:asc-dense-convergence, với $d_Y$ thay cho $|\cdot|$, cho thấy dãy con này là một dãy Cauchy trong $C(X, Y)$. Theo phần 1 nó hội tụ, nên $A$ compact tương đối theo @prop:asc-relatively-compact.
3. Ở đây $X = Y = [0, 1]$, và tập có hằng số Lipschitz $1$, nên nó đồng liên tục và compact tương đối theo phần 2. Nó đóng, vì cận Lipschitz chuyển qua giới hạn tại mỗi điểm. Vậy nó compact, và một hàm liên tục trên nó đạt giá trị lớn nhất theo @thm:mcont-extreme-value.
:::
