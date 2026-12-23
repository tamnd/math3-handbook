---
title: "Lời giải"
source: content/C5-data-analysis/10-random-projections/solutions.md
source_hash: "fb5a2987"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jll-opening
1. Mỗi điểm ảnh của một ảnh bitmap là 0 hoặc 1, nên mỗi phần tử của $x - y$ là $-1$, 0 hoặc 1. Bình phương của nó bằng 1 đúng tại những điểm ảnh khác nhau, và $\lVert x - y \rVert^2$ cộng các bình phương này lại.
2. Một ánh xạ tuyến tính có $f(x) - f(y) = f(x - y)$. Vậy bình phương khoảng cách giữa các ảnh của hai điểm là bình phương độ dài của $f(x - y)$, và tính trung bình thì nó bằng $\lVert x - y \rVert^2$.
3. Hiệu của hai điểm thành phần chính là phép chiếu trực giao của $x - y$ lên không gian sinh bởi $k$ hướng chính đầu tiên, viết trong một cơ sở trực chuẩn. Một phép chiếu trực giao không bao giờ làm một vectơ dài ra. Trung bình được trừ khỏi cả hai điểm, nên nó triệt tiêu trong $x - y$.
:::

::: answer chk:jll-subgaussian
1. $\operatorname{E} e^{tX} = \frac12 e^t + \frac12 e^{-t} = \cosh t$. Biến này nằm trong $[-1, 1]$, nên @prop:jll-gaussian-bounded cho phương sai đại diện $2^2/4 = 1$. Biến $3X$ nằm trong $[-3, 3]$, và mệnh đề cho $6^2/4 = 9$, cũng bằng $3^2 \cdot 1$.
2. Nói chung là không. $X + X = 2X$ thuộc $\operatorname{subG}(4\sigma^2)$, và với một dấu ngẫu nhiên thì không có phương sai đại diện nào nhỏ hơn dùng được (@exr:jll-independence). Hai số hạng không độc lập.
3. $P(\lvert S - 50 \rvert \ge 20) \le 2 e^{-2 \cdot 400/100} = 2 e^{-8}$, xấp xỉ $6.7 \cdot 10^{-4}$.
:::

::: answer chk:jll-norm
1. Theo @eq:jll-chi, $\lVert f(x) \rVert^2 = \lVert x \rVert^2 Q/k$ với $Q \sim \chi^2(k)$. Vậy trung bình là $\lVert x \rVert^2$ và phương sai là $\lVert x \rVert^4 \cdot 2k/k^2 = 2 \lVert x \rVert^4 / k$.
2. Cận bằng 1.318, lớn hơn 1, mà mọi xác suất đều không quá 1.
3. $(r^{\mathsf T} x)^2 = (r_1 + r_2)^2$ bằng 4 khi hai dấu giống nhau và bằng 0 khi chúng khác nhau, mỗi trường hợp với xác suất $\frac12$. Vậy $\operatorname{E} (r^{\mathsf T} x)^2 = 2 = \lVert x \rVert^2$, và $\operatorname{E} \lVert Rx \rVert^2 / k = 2$.
:::

::: answer chk:jll-lemma
1. Một cặp với $x_i = x_j$ thỏa mãn @eq:jll-keep dưới dạng $0 \le 0 \le 0$ với mọi $f$, nên nó không bao giờ thất bại. Chứng minh dùng tính tuyến tính trong $f(x_i) - f(x_j) = f(x_i - x_j)$, điều này biến câu hỏi về cặp điểm thành câu hỏi về một vectơ cố định.
2. Vì $\ln n^2 = 2 \ln n$, vế phải tăng gấp đôi. Với $\varepsilon = 0.25$ mẫu số là $\frac1{32} - \frac1{192} = \frac5{192}$ thay cho $\frac1{12}$. Vậy vế phải tăng lên theo thừa số $\frac{192}{60} = 3.2$.
3. Khi $48 \ln n < 1024$, tức là $n < e^{64/3}$, xấp xỉ $1.8 \cdot 10^9$.
:::

::: answer chk:jll-subspace
1. Cả hai vế của @eq:jll-embedding được nhân với $c^2$ khi thay $v$ bằng $cv$. Vậy bất đẳng thức đúng với $v \ne 0$ khi nó đúng với $v / \lVert v \rVert$, và nó đúng với $v = 0$.
2. Hai điểm cách nhau một khoảng 2. Với $\rho \le 2$ một $\rho$-lưới phải chứa cả hai điểm, và với $\rho > 2$ thì một điểm là đủ. Cận $1 + 2/\rho$ không nhỏ hơn 2 đúng khi $\rho \le 2$.
3. Hàng $i$ của $GU$ là $g_i^{\mathsf T} U$, với $g_i$ là hàng $i$ của $G$. Phần tử $j$ của nó là $g_i^{\mathsf T} u_j$, có phân phối chuẩn với phương sai $\lVert u_j \rVert^2 = 1$ theo @thm:normal-affine. Hai phần tử của cùng một hàng có hiệp phương sai $u_j^{\mathsf T} u_l = 0$, và một vectơ có phân phối chuẩn đồng thời với các phần tử không tương quan thì có các phần tử độc lập. Các hàng khác nhau thì độc lập.
:::

::: answer chk:jll-sketch
1. $Xb - y = [X \ y] \begin{bmatrix} b \\ -1 \end{bmatrix}$ là một tổ hợp tuyến tính của các cột của $[X \ y]$.
2. Thừa số này nhân $\lVert S(Xb - y) \rVert$ với $1/\sqrt{m}$ với mọi $b$. Một thừa số dương không làm thay đổi $b$ nào đạt cực tiểu.
3. Bình phương của tỉ số không quá $(1 + 0.5)/(1 - 0.5) = 3$, nên tỉ số giữa các chuẩn không quá $\sqrt{3}$.
:::

::: answer chk:jll-randomized
1. Hàng $i$ của $A \Omega$ là $a_i^{\mathsf T} \Omega = (\Omega^{\mathsf T} a_i)^{\mathsf T}$. Ma trận $\Omega^{\mathsf T}$ là một ma trận $\ell \times n$ gồm các phần tử chuẩn tắc độc lập, giống nhau cho mọi hàng. Vậy mỗi hàng là ảnh của $a_i$ qua cùng một phép chiếu ngẫu nhiên Gauss, không có thừa số $1/\sqrt{\ell}$.
2. Bất đẳng thức ở giữa, $\lVert f(x_i) - f(x_{j'}) \rVert^2 \le \lVert f(x_i) - f(x_j) \rVert^2$.
3. Nhiều bình phương khoảng cách giữa các ảnh bitmap bằng nhau. Khi đó tập 10 chỉ số gần nhất không duy nhất, và một láng giềng có cùng khoảng cách với láng giềng thứ 10 cũng gần không kém bất kỳ láng giềng nào trong số đó.
:::

## Lời giải

::: solution exr:jll-mean-variance
Theo @eq:jll-chi, $\lVert f(x) \rVert^2 = \lVert x \rVert^2 Q / k$ với $Q \sim \chi^2(k)$, và $Q$ có trung bình $k$ và phương sai $2k$ (@prop:sdist-chi-squared-mgf). Vậy
$$ \operatorname{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2 , \qquad \operatorname{Var} \lVert f(x) \rVert^2 = \frac{\lVert x \rVert^4}{k^2} \cdot 2k = \frac{2 \lVert x \rVert^4}{k} . $$
Tỉ số có độ lệch chuẩn $\sqrt{2/k}$, không quá 0.1 khi $k \ge 200$.
:::

::: solution exr:jll-million
Với $\varepsilon = 0.1$ mẫu số là $\frac{1}{200} - \frac{1}{3000} = \frac{7}{1500}$, và $4 \ln 10^6 = 24 \ln 10$. Vậy $k \ge 24 \ln 10 \cdot \frac{1500}{7} = 11841.9$, và cần 11842 hàng. Với $\varepsilon = 0.2$ mẫu số là $\frac{13}{750}$, và $k \ge 24 \ln 10 \cdot \frac{750}{13} = 3188.2$, nên cần 3189 hàng. Với $n = 10^9$ và $\varepsilon = 0.1$, $4 \ln n = 36 \ln 10$ và $k \ge 17762.8$, nên cần 17763 hàng. Số điểm tăng gấp một nghìn lần chỉ tốn thêm một nửa số hàng. Giảm độ méo đi một nửa tốn hơn ba lần số hàng.
:::

::: solution exr:jll-sign-proxy
$\operatorname{E} X = 0$ và $\operatorname{E} e^{tX} = \cosh t$. Hai chuỗi là
$$ \cosh t = \sum_{j \ge 0} \frac{t^{2j}}{(2j)!} , \qquad e^{t^2/2} = \sum_{j \ge 0} \frac{t^{2j}}{2^j \, j!} . $$
Tích $(2j)!$ chứa $j$ thừa số chẵn $2, 4, \dots, 2j$, có tích bằng $2^j j!$. Vậy $(2j)! \ge 2^j j!$, mỗi số hạng của chuỗi thứ nhất không lớn hơn số hạng tương ứng của chuỗi thứ hai, và $\cosh t \le e^{t^2/2}$.
:::

::: solution exr:jll-uniform-proxy
1. $\operatorname{E} e^{tU} = \frac12 \int_{-1}^1 e^{tu} \, du = \frac{e^t - e^{-t}}{2t} = \frac{\sinh t}{t}$.
2. Hai chuỗi là
$$ \frac{\sinh t}{t} = \sum_{j \ge 0} \frac{t^{2j}}{(2j + 1)!} , \qquad e^{t^2/6} = \sum_{j \ge 0} \frac{t^{2j}}{6^j \, j!} . $$
Ta chứng minh $(2j + 1)! \ge 6^j j!$. Với $j = 0$ cả hai vế bằng 1. Khi đi từ $j$ đến $j + 1$, vế trái được nhân thêm thừa số $(2j + 2)(2j + 3) = 2(j + 1)(2j + 3)$, còn vế phải được nhân thêm thừa số $6(j + 1)$, không lớn hơn vì $2j + 3 \ge 3$. Mọi số hạng đều không âm, nên $\sinh(t)/t \le e^{t^2/6}$. Cùng với $\operatorname{E} U = 0$, điều này nói rằng $U \in \operatorname{subG}(\frac13)$.
3. Theo @exr:jll-variance-proxy mỗi phương sai đại diện đều không nhỏ hơn $\operatorname{Var} U = \frac13$.
:::

::: solution exr:jll-coins
Mỗi lần tung nằm trong $[0, 1]$, nên $\sum_i (b_i - a_i)^2 = 1000$, và hai đuôi của @eq:jll-hoeffding cho
$$ P(\lvert S - 500 \rvert \ge s) \le 2 e^{-2 s^2 / 1000} = 2 e^{-s^2/500} . $$
Với $s = 50$ cận là $2 e^{-5} = 0.0135$. Cận không quá 0.01 khi $s^2 \ge 500 \ln 200$, tức là $s \ge 51.47$, nên số nguyên nhỏ nhất là $s = 52$. Độ lệch chuẩn của $S$ là $\sqrt{250}$, và 52 nằm giữa 3 và 4 độ lệch chuẩn.
:::

::: solution exr:jll-variance-proxy
Cận @eq:jll-subgaussian tại $t$ và tại $-t$ cho $\operatorname{E} e^{\lvert tX \rvert} \le \operatorname{E} e^{tX} + \operatorname{E} e^{-tX} < \infty$. Vậy hàm sinh mômen hữu hạn gần 0, và
$$ \operatorname{E} e^{tX} = 1 + t \operatorname{E} X + \frac{t^2}{2} \operatorname{E} X^2 + o(t^2) , \qquad e^{\sigma^2 t^2 / 2} = 1 + \frac{\sigma^2 t^2}{2} + o(t^2) . $$
Nếu $\operatorname{E} X = \mu \ne 0$, thì với $t$ nhỏ cùng dấu với $\mu$, vế trái là $1 + t\mu + o(t)$, lớn hơn vế phải. Vậy @eq:jll-subgaussian buộc $\mu = 0$. Sau đó trừ 1, chia cho $t^2$ và cho $t \to 0$: $\operatorname{E} X^2 \le \sigma^2$. Vì trung bình bằng 0, đây chính là phương sai.
:::

::: solution exr:jll-tail-moments
$$ \operatorname{E} X^2 = \int_0^\infty 2s \, P(\lvert X \rvert \ge s) \, ds \le \int_0^\infty 4s \, e^{-s^2/2} \, ds = \Big[ -4 e^{-s^2/2} \Big]_0^\infty = 4 . $$
@exr:jll-variance-proxy cho cận tốt hơn $\operatorname{E} X^2 \le 1$. Cận đuôi mất đi một thừa số vì nó bỏ quên hàm sinh mômen.
:::

::: solution exr:jll-independence
1. Một dấu ngẫu nhiên thuộc $\operatorname{subG}(1)$ theo @prop:jll-gaussian-bounded, và @thm:jll-subgaussian-sum với $a_1 = a_2 = 1$ cho $X + X' \in \operatorname{subG}(2)$.
2. $\operatorname{E} e^{2tX} = \frac12 (e^{2t} + e^{-2t}) = \cosh 2t$. Các chuỗi cho
$$ \cosh 2t - e^{t^2} = (1 + 2t^2 + O(t^4)) - (1 + t^2 + O(t^4)) = t^2 + O(t^4) , $$
dương với $t \ne 0$ nhỏ. Vậy @eq:jll-subgaussian không đúng với $\sigma^2 = 2$.
3. Phương sai đại diện 4: $2X \in \operatorname{subG}(4)$ theo phép co giãn, và $\operatorname{Var} 2X = 4$, nên theo @exr:jll-variance-proxy không có phương sai đại diện nào nhỏ hơn dùng được.
:::

::: solution exr:jll-signs-mean
Với một hàng $r$, đặt $Y = (r^{\mathsf T} x)^2 = \sum_j x_j^2 + 2 \sum_{j < l} r_j r_l x_j x_l$. Mỗi tích $r_j r_l$ với $j < l$ là một dấu ngẫu nhiên. Hai tích như vậy ứng với hai cặp khác nhau thì không tương quan, vì $\operatorname{E} r_j r_l r_{j'} r_{l'} = 0$ trừ khi hai cặp bằng nhau. Vậy $\operatorname{E} Y = \lVert x \rVert^2$ và
$$ \operatorname{Var} Y = 4 \sum_{j < l} x_j^2 x_l^2 = 2 \Big( \lVert x \rVert^4 - \sum_j x_j^4 \Big) . $$
$k$ hàng là độc lập, nên $\lVert Rx \rVert^2 / k$ có trung bình $\lVert x \rVert^2$ và phương sai $\operatorname{Var} Y / k$. Phương sai này không bao giờ lớn hơn phương sai trong trường hợp Gauss $2 \lVert x \rVert^4 / k$. Nó bằng 0 đúng khi $\sum_j x_j^4 = \lVert x \rVert^4$, tức là khi $x$ có nhiều nhất một phần tử khác 0. Khi đó $\lVert Rx \rVert^2 = k \lVert x \rVert^2$ với mọi $R$.
:::

::: solution exr:jll-inner-products
Theo tính tuyến tính, $f(x)^{\mathsf T} f(y) = \frac14 (\lVert f(x + y) \rVert^2 - \lVert f(x - y) \rVert^2)$. Trừ đi $x^{\mathsf T} y = \frac14 (\lVert x + y \rVert^2 - \lVert x - y \rVert^2)$:
$$ \lvert f(x)^{\mathsf T} f(y) - x^{\mathsf T} y \rvert \le \frac{\varepsilon}{4} \big( \lVert x + y \rVert^2 + \lVert x - y \rVert^2 \big) = \frac{\varepsilon}{4} \big( 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 \big) . $$
Áp dụng @thm:jll-lemma cho $2n$ điểm $x_1, \dots, x_n, -x_1, \dots, -x_n$. Các hiệu của chúng gồm cả $x_i - x_j$ và $x_i + x_j$. Với các vectơ đơn vị, sai số khi đó không quá $\varepsilon$, với $\ln (2n)$ thay cho $\ln n$ trong @eq:jll-bound.
:::

::: solution exr:jll-lean-mgf
Bổ đề `mgf_id_gaussianReal` của Mathlib phát biểu hàm sinh mômen của `gaussianReal μ v` là hàm `fun t => Real.exp (μ * t + v * t ^ 2 / 2)`. Vậy một lần viết lại đóng mục tiêu thứ nhất. Với phân phối chuẩn tắc, phép viết lại để lại `Real.exp (0 * t + 1 * t ^ 2 / 2) = Real.exp (t ^ 2 / 2)`, sai khác phép ép kiểu `v` sang số thực. Sau đó `simp` loại bỏ các thừa số 0 và 1.

```lean
import Mathlib.Probability.Distributions.Gaussian.Real

open ProbabilityTheory

theorem jll_mgf_normal (μ : ℝ) (v : NNReal) (t : ℝ) :
    mgf id (gaussianReal μ v) t = Real.exp (μ * t + v * t ^ 2 / 2) := by
  rw [mgf_id_gaussianReal]

theorem jll_mgf_std_normal (t : ℝ) :
    mgf id (gaussianReal 0 1) t = Real.exp (t ^ 2 / 2) := by
  rw [mgf_id_gaussianReal]
  simp
```
:::

::: solution exr:jll-chi-best
1. Đặt $\varphi(\lambda) = -\lambda (1 + \varepsilon) k - \frac{k}{2} \ln (1 - 2\lambda)$, lôgarit của cận. Khi đó $\varphi'(\lambda) = -(1 + \varepsilon) k + k/(1 - 2\lambda)$ và $\varphi''(\lambda) = 2k/(1 - 2\lambda)^2 > 0$. Vậy $\varphi$ lồi, và nó nhỏ nhất tại nơi $1 - 2\lambda = 1/(1 + \varepsilon)$, tức là tại $\lambda = \varepsilon / (2(1 + \varepsilon))$. Tại đó $\varphi = -\frac{k}{2} (\varepsilon - \ln (1 + \varepsilon))$, chính là @eq:jll-chi-upper.
2. Đặt $\psi(\lambda) = \lambda (1 - \varepsilon) k - \frac{k}{2} \ln (1 + 2\lambda)$ với $\lambda > 0$. Hàm này lồi, và $\psi'(\lambda) = 0$ cho $1 + 2\lambda = 1/(1 - \varepsilon)$, nên $\lambda = \varepsilon/(2(1 - \varepsilon))$ và $\psi = \frac{k}{2} (\varepsilon + \ln (1 - \varepsilon))$.
3. Cận của đuôi dưới là cận nhỏ hơn khi $\varepsilon + \ln (1 - \varepsilon) \le -(\varepsilon - \ln (1 + \varepsilon))$, tức là khi $\ln \frac{1 + \varepsilon}{1 - \varepsilon} \ge 2\varepsilon$. Điều này đúng, vì $\ln \frac{1 + \varepsilon}{1 - \varepsilon} = 2 \sum_{j \ge 0} \frac{\varepsilon^{2j+1}}{2j+1}$ và mọi số hạng của chuỗi đều dương. Chứng minh của @thm:jll-chi-squared cho thấy số mũ của đuôi dưới không quá $-\varepsilon^2/2$. Số mũ của đuôi trên $\varepsilon - \ln(1 + \varepsilon)$ nhỏ hơn $\varepsilon^2/2$, vì $\ln(1 + \varepsilon) > \varepsilon - \varepsilon^2/2$ với $\varepsilon > 0$. Vậy đuôi trên cần đến số hạng bậc ba.
:::

::: solution exr:jll-beta
Với $k$ mới, $k (\varepsilon^2/2 - \varepsilon^3/3)/2 \ge (2 + \beta) \ln n$. Vậy một cặp thất bại với xác suất không quá $2 e^{-(2 + \beta) \ln n} = 2 n^{-2-\beta}$. Theo cận hợp, có một cặp nào đó thất bại với xác suất không quá
$$ \frac{n (n - 1)}{2} \cdot 2 n^{-2-\beta} < n^{-\beta} . $$
Với các ảnh bitmap và $\beta = 1$, vế phải bằng $\frac{6}{4}$ lần $359.706$, tức là 539.56, nên cần 540 hàng.
:::

::: solution exr:jll-net-lower
1. Các quả cầu mở $B(t, \rho)$ với $t \in T$ phủ $B$. Vậy tổng thể tích của chúng không nhỏ hơn thể tích của $B$: $\lvert T \rvert c_d \rho^d \ge c_d$, và $\lvert T \rvert \ge \rho^{-d}$.
2. Lấy một tập tách rời cực đại $T \subseteq B$, như trong chứng minh của @thm:jll-net. Nếu có $y \in B$ với $\lVert y - t \rVert \ge \rho$ với mọi $t \in T$, ta có thể thêm $y$ vào $T$. Vậy $T$ là một $\rho$-lưới. Các quả cầu $B(t, \rho/2)$ rời nhau và nằm trong $B(0, 1 + \rho/2)$, và so sánh thể tích cho $\lvert T \rvert \le (1 + 2/\rho)^d$.
3. Kích thước nhỏ nhất nằm giữa $(1/\rho)^d$ và $(1 + 2/\rho)^d$. Với $\rho < 1$ cả hai đều là lũy thừa của một số lớn hơn 1, nên cả hai tăng theo hàm mũ của $d$.
:::

::: solution exr:jll-sketch-coefficients
1. $X \tilde b - y = X (\tilde b - \hat b) + \hat r$. Theo hệ phương trình chuẩn (@thm:normal-equations), $X^{\mathsf T} \hat r = 0$, nên $(Xc)^{\mathsf T} \hat r = c^{\mathsf T} X^{\mathsf T} \hat r = 0$ với mọi $c$. Định lý Pythagoras cho đẳng thức cần chứng minh.
2. Theo @eq:jll-sketch và phần 1, $\lVert X (\tilde b - \hat b) \rVert^2 \le \big( \frac{1 + \varepsilon}{1 - \varepsilon} - 1 \big) \lVert \hat r \rVert^2 = \frac{2\varepsilon}{1 - \varepsilon} \lVert \hat r \rVert^2$.
3. Gọi $\sigma_p$ là giá trị kỳ dị nhỏ nhất của $X$. Khi đó $\lVert Xc \rVert \ge \sigma_p \lVert c \rVert$, nên
$$ \lVert \tilde b - \hat b \rVert \le \frac{1}{\sigma_p} \sqrt{\frac{2\varepsilon}{1 - \varepsilon}} \, \lVert \hat r \rVert . $$
Khi $X$ có điều kiện xấu, $\sigma_p$ nhỏ. Một thay đổi của $b$ theo vectơ kỳ dị phải ứng với $\sigma_p$ chỉ làm $Xb$ thay đổi ít, nên phần dư hầu như không nhận ra nó, và các hệ số có thể dịch chuyển xa.
:::

::: solution exr:jll-random-subspace
1. Đặt $Q_1 = g_1^2 + \dots + g_k^2$ và $Q_2 = g_{k+1}^2 + \dots + g_d^2$. Chúng độc lập, với các phân phối $\chi^2(k)$ và $\chi^2(d - k)$, và $\lVert g \rVert^2 = Q_1 + Q_2$, nên $L = Q_1/(Q_1 + Q_2)$. Theo tính đối xứng, các số $\operatorname{E} y_i^2$ bằng nhau, và tổng của chúng là $\operatorname{E} \lVert y \rVert^2 = 1$. Vậy mỗi số bằng $1/d$, và $\operatorname{E} L = k/d$.
2. Khi đó $L = Q_1 / (Q_1 + Q_2) \le (1 + a) k / ((1 - a) d)$.
3. Đặt $a = \varepsilon / (2 + \varepsilon)$ và $h(a) = a^2/2 - a^3/3$. Nếu $L > (1 + \varepsilon) k/d$, thì $Q_1 > (1 + a) k$ hoặc $Q_1 + Q_2 < (1 - a) d$. Vì $Q_1 + Q_2 \sim \chi^2(d)$ và $d \ge k$, @thm:jll-chi-squared và cận hợp cho
$$ P\big( L > (1 + \varepsilon) k/d \big) \le e^{-k h(a)/2} + e^{-d h(a)/2} \le 2 e^{-k h(a)/2} . $$
Với đuôi dưới, đặt $a' = \varepsilon/(2 - \varepsilon)$, sao cho $(1 - a')/(1 + a') = 1 - \varepsilon$. Biến cố $L < (1 - \varepsilon) k/d$ đòi hỏi $Q_1 < (1 - a') k$ hoặc $Q_1 + Q_2 > (1 + a') d$, và xác suất của nó không quá $2 e^{-k h(a')/2}$. Vì $a \le a'$ và $h$ tăng trên $(0, 1)$, cả hai đuôi đều không quá $2 e^{-k h(a)/2}$.
4. Với một cặp có $x_i \ne x_j$, đặt $u = (x_i - x_j) / \lVert x_i - x_j \rVert$. Khi đó $\lVert \sqrt{d/k} \, P u \rVert^2$ có phân phối của $(d/k) L$, nên cặp này thất bại với xác suất không quá $4 e^{-k h(a)/2}$. Nếu $k \ge (4 \ln n + 2 \ln 2) / h(\varepsilon/(2 + \varepsilon))$, xác suất này không quá $2/n^2$, và cận hợp trên các cặp cho xác suất thành công ít nhất $1/n$, như trong @thm:jll-lemma. Với $\varepsilon$ nhỏ, $h(\varepsilon/(2 + \varepsilon))$ gần $\varepsilon^2/8$, nên chứng minh đơn giản này đòi hỏi khoảng bốn lần số hàng so với @eq:jll-bound. Dasgupta và Gupta đánh giá trực tiếp phân phối của $L$ và không mất thừa số như vậy [@dasgupta2003].
:::

::: solution exr:jll-achlioptas
1. Theo định lý đa thức, $(r^{\mathsf T} x)^{2q}$ là tổng các số hạng $c_\alpha \prod_j (r_j x_j)^{\alpha_j}$ với $c_\alpha > 0$ và $\sum_j \alpha_j = 2q$, và $(g^{\mathsf T} x)^{2q}$ có cùng các số hạng với $g$ thay cho $r$. Theo tính độc lập, một số hạng có kỳ vọng $c_\alpha \prod_j x_j^{\alpha_j} \operatorname{E} r_j^{\alpha_j}$. Nếu có $\alpha_j$ lẻ, thì $\operatorname{E} r_j^{\alpha_j} = \operatorname{E} g_j^{\alpha_j} = 0$. Nếu tất cả đều chẵn, thì $\prod_j x_j^{\alpha_j} \ge 0$ và $\operatorname{E} r_j^{\alpha_j} = 1 \le \operatorname{E} g_j^{\alpha_j}$. Vậy mỗi số hạng ứng với $r$ không lớn hơn số hạng ứng với $g$.
2. Với $t \ge 0$, $e^{tY} = \sum_q t^q Y^q / q!$ có các số hạng không âm, nên phần 1 cho $\operatorname{E} e^{tY} \le \operatorname{E} e^{t (g^{\mathsf T} x)^2}$. Biến $g^{\mathsf T} x$ có phân phối chuẩn tắc (@thm:normal-affine), nên bình phương của nó có phân phối $\chi^2(1)$, và vế phải là $(1 - 2t)^{-1/2}$. Các hàng của $R$ độc lập, nên $\operatorname{E} e^{t \lVert Rx \rVert^2} \le (1 - 2t)^{-k/2}$, và chứng minh đuôi trên của @thm:jll-chi-squared vẫn đúng mà không cần thay đổi.
3. Các số hạng chéo của $Y$ có trung bình 0, nên $\operatorname{E} Y = \lVert x \rVert^2 = 1$, và phần 1 cho $\operatorname{E} Y^2 \le \operatorname{E} (g^{\mathsf T} x)^4 = 3$. Vậy $\operatorname{E} e^{-\lambda Y} \le 1 - \lambda + \frac32 \lambda^2$. Bất đẳng thức Markov cho $e^{-\lambda \lVert Rx \rVert^2}$, như trong chứng minh đuôi dưới, cho
$$ P\big( \lVert Rx \rVert^2 \le (1 - \varepsilon) k \big) \le e^{\lambda (1 - \varepsilon) k} \big( \operatorname{E} e^{-\lambda Y} \big)^k \le \Big( e^{\lambda (1 - \varepsilon)} \big( 1 - \lambda + \tfrac32 \lambda^2 \big) \Big)^k . $$
4. Bây giờ cả hai đuôi đều không quá $e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2}$, nên @eq:jll-one-vector đúng với $Rx/\sqrt{k}$, với mọi $x$ sau khi co giãn về độ dài 1. Khi đó chứng minh của @exr:jll-beta cho xác suất thành công $1 - n^{-\beta}$.
:::

::: hint exr:jll-bitmaps-draws
Dùng một ma trận 400 hàng cho mỗi hạt giống, và với mỗi $k$ lấy $k$ hàng đầu tiên của nó, như hàm `Extremes` làm. Độ méo là số lớn hơn trong hai số $1 - \min r_{ij}$ và $\max r_{ij} - 1$. Mỗi hạt giống cần cả 1613706 cặp tại mỗi $k$, nên hãy cập nhật các bình phương khoảng cách theo từng hàng, như `Recall` làm.
:::
