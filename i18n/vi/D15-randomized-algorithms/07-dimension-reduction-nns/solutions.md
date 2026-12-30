---
title: "Lời giải"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/solutions.md
source_hash: "3b02f4d9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dimr-opening

1. Bình phương khoảng cách được nhân với $1.07021^2 = 1.1453$, tức là tăng $14.53\%$.
2. Không. $G$ được rút mà không nhìn vào các điểm, và cùng một $G$ ánh xạ tất cả các điểm.
:::

::: answer chk:dimr-jl

1. Với $n = 2$ và $k \ge 4 \ln 2/D$, cặp duy nhất giữ được bình phương khoảng cách của nó với xác suất ít nhất là $\frac12$.
2. Ở bước 3: $f(x_i) - f(x_j) = f(x_i - x_j)$, nên mỗi cặp là một vectơ, và @eq:dimr-length áp dụng được cho vectơ đó.
:::

::: answer chk:dimr-achlioptas

1. Khi đó $Q = r_1$ và $Q^2 = 1$, nên $\lVert f(x) \rVert^2 = 1$ luôn luôn.
2. Nếu $a_j$ lẻ, thì thừa số $\mathbb{E}[r_j^{a_j}] = \mathbb{E}[r_j] = 0$ làm cho tích bằng $0$.
:::

::: answer chk:dimr-keeps

1. Đồng nhất thức phân cực cần $\lVert f(x + y) \rVert^2$ và $\lVert f(x - y) \rVert^2$: mỗi cận của tích trong dùng một cận cho mỗi dấu.
2. $4783$ hàng.
:::

::: answer chk:dimr-lsh

1. Nó làm cho số trung bình $\mathbb{E}[F]$ các điểm xa trong các thùng của $q$ nhiều nhất là $L$, để bất đẳng thức Markov áp dụng được.
2. Các câu trả lời vẫn đúng, nhưng một truy vấn có thể tính tới $nL$ khoảng cách.
:::

::: answer chk:dimr-bit-sampling

1. $1 - 5/16 = 11/16$.
2. Khi $cr \ge d$ thì không có điểm xa nào, và $p_2 = 1 - cr/d \le 0$ không cho số mũ $\rho$ nào.
:::

::: answer chk:dimr-minhash

1. $\lvert \{2\} \rvert/\lvert \{1, 2, 3\} \rvert = 1/3$.
2. $\theta = \pi/2$, nên xác suất là $\frac12$.
:::

::: answer chk:dimr-known

1. $10^{6/2} = 1000$ so với $10^{6/4} = 31.6$.
2. Không: có một tập điểm cần $\Omega(\varepsilon^{-2} \log n)$ chiều với mọi ánh xạ, dù tuyến tính hay không.
:::

## Bài tập

::: solution exr:dimr-mean
$\mathbb{E}[Z_i^2] = 1$, nên $\mathbb{E}[Y] = k$. $\operatorname{Var}(Z_i^2) = 3 - 1 = 2$, và các $Z_i^2$ độc lập, nên $\operatorname{Var}(Y) = 2k$.
:::

::: solution exr:dimr-k-hundred
$D = 0.045 - 0.009 = 9/250$, và $4 \ln 100/D = 511.69$. Vậy $k = 512$.
:::

::: solution exr:dimr-one-dim
$f(x)$ có phân phối chuẩn tắc, nên xác suất là $2(\Phi(\sqrt{3/2}) - \Phi(\sqrt{1/2})) = 0.2588$. Một cặp giữ được bình phương khoảng cách của nó trong phạm vi $50\%$ chỉ với xác suất này, và với nhiều cặp thì các lần thất bại cộng dồn lại.
:::

::: solution exr:dimr-jaccard
$A \cap B = \{5, 6, 7\}$ và $A \cup B = \{1, \dots, 9\}$, nên $J = 1/3$. Theo tính độc lập, cả ba giá trị băm đều trùng nhau với xác suất $1/27$.
:::

::: solution exr:dimr-bit-three
$1 - 3/16 = 13/16$, và $(13/16)^4 = 28561/65536 = 0.4358$.
:::

::: solution exr:dimr-lower-vs-upper
Đặt $q(\varepsilon) = \ln(1 + \varepsilon) - \ln(1 - \varepsilon) - 2\varepsilon$, lôgarit của thương của vế phải chia cho vế trái. Khi đó $q(0) = 0$ và $q'(\varepsilon) = 2/(1 - \varepsilon^2) - 2 \ge 0$. Vậy $q \ge 0$, và thương này ít nhất là $1$.
:::

::: solution exr:dimr-pairs

1. Các cặp $(i, j)$ và $(j, i)$ cho cùng một biến cố, và $i = j$ không bao giờ thất bại.
2. Một cặp thất bại với xác suất nhiều nhất là $2n^{-a/2}$, nên có một cặp thất bại với xác suất nhỏ hơn $n^{2 - a/2}$; $a = 8$ cho xác suất nhỏ hơn $n^{-2}$. Với $n = 1000$ và $\varepsilon = 0.1$, ta có $k = 11842$, như trong bảng ứng với $n = 10^6$, vì $8 \ln 10^3 = 4 \ln 10^6$.
:::

::: solution exr:dimr-sharp
Đặt $x = e_1$, $y = e_2$, $a = (x + y)/\sqrt2$, $b = (x - y)/\sqrt2$, và $f(a) = \sqrt{1 + \varepsilon}\,a$, $f(b) = \sqrt{1 - \varepsilon}\,b$. Khi đó $\lVert f(x \pm y) \rVert^2 = 2(1 \pm \varepsilon)$, và đẳng thức phân cực cho $\langle f(x), f(y) \rangle = (2(1 + \varepsilon) - 2(1 - \varepsilon))/4 = \varepsilon$.
:::

::: solution exr:dimr-angle-estimate

1. Theo @prop:dimr-simhash, $B$ có phân phối nhị thức với $k$ phép thử và $p = \theta/\pi$. Vậy $\mathbb{E}[\hat\theta] = \pi p = \theta$ và $\operatorname{Var}(\hat\theta) = \pi^2 p(1 - p)/k = \theta(\pi - \theta)/k$.
2. Bất đẳng thức Chebyshev cho $(\pi^2 \cdot \frac29/64)/(\pi/12)^2 = \frac12$. Giá trị chính xác $0.1850$ là tổng của các số hạng nhị thức với $\lvert B/64 - \frac13 \rvert \ge \frac1{12}$; chương trình của chúng tôi tính tổng này.
:::

::: solution exr:dimr-minhash-rho

1. Theo @prop:dimr-minhash, xác suất xung đột là $J$. Với $a = 1 - s_1$ và $c = (1 - s_2)/(1 - s_1)$, chứng minh của @prop:dimr-bit-sampling cho $\rho \le 1/c$.
2. $\rho = \ln 1.25/\ln 2.5 = 0.2435$; $\log_{2.5} 10^6 = 15.08$, nên $k = 16$; $10^{6\rho}/0.8 = 36.15$, nên $L = 37$.
:::

::: solution exr:dimr-compute
Chương trình của chúng tôi (phép thử `TestSolutions` trong `examples/D15/dimred`) tìm được:

| $k$ | Nhỏ nhất | Lớn nhất | $\varepsilon$ |
| --- | --- | --- | --- |
| $332$ | $-0.3326$ | $0.3874$ | $0.5$ |
| $1595$ | $-0.1577$ | $0.1789$ | $0.2$ |
| $5921$ | $-0.0773$ | $0.0852$ | $0.1$ |

Mọi thay đổi đều nằm trong phạm vi $\pm\varepsilon$, đúng như @thm:dimr-jl cho phép.
:::

::: solution exr:dimr-fourth-moment
Trong $\mathbb{E}[Q^4] = \sum x_{j_1} x_{j_2} x_{j_3} x_{j_4} \mathbb{E}[r_{j_1} r_{j_2} r_{j_3} r_{j_4}]$, chỉ các bộ có các chỉ số ghép được thành từng cặp mới đóng góp. Vậy $\mathbb{E}[Q^4] = \sum_j x_j^4 + 3\sum_{j \ne l} x_j^2 x_l^2 = 3(\sum_j x_j^2)^2 - 2\sum_j x_j^4$. Với $x = \frac12(1, 1, 1, 1)$, giá trị này là $3 - \frac12 = \frac52$.
:::

::: solution exr:dimr-tables

1. Đặt $K = \log_{1/p_2} n$. Nếu $p_2^k \le 1/n$, thì $k \ge K$ và $W(k) \ge p_1^{-K} = n^\rho$. Nếu $p_2^k \ge 1/n$, thì $k \le K$, và $n(p_2/p_1)^k$ giảm theo $k$, nên $W(k) \ge n (p_2/p_1)^K = n^\rho$.
2. $p_2^K = 1/n$ cho $W(K) = 2n^\rho$. Bộ nhớ là $nL = O(n^{1 + \rho})$ mục.
:::

::: solution exr:dimr-simplex-lower

1. Đặt $u_i = f(e_i)$. Ánh xạ $f$ là tuyến tính, nên $f(0) = 0$. Theo @eq:dimr-jl cho các cặp $0, e_i$ và $e_i, e_j$, $\lVert u_i \rVert^2$ nằm trong $[1 - \varepsilon, 1 + \varepsilon]$ và $\lVert u_i - u_j \rVert^2$ nằm trong $[2(1 - \varepsilon), 2(1 + \varepsilon)]$. Vậy $2\langle u_i, u_j \rangle = \lVert u_i \rVert^2 + \lVert u_j \rVert^2 - \lVert u_i - u_j \rVert^2$ nằm trong $[-4\varepsilon, 4\varepsilon]$. Vì $\lVert u_i \rVert \lVert u_j \rVert \ge 1 - \varepsilon > 0$, ta có $\lvert \langle v_i, v_j \rangle \rvert \le 2\varepsilon/(1 - \varepsilon) = \delta$. Vì $\varepsilon < \frac13$, ta có $\delta < 1$. Ma trận Gram $(\langle v_i, v_j \rangle)$ của $n$ vectơ của $\mathbb{R}^k$ là đối xứng và nửa xác định dương, các phần tử đường chéo của nó bằng $1$, và hạng của nó nhiều nhất là $k$.
2. Gọi $\lambda_1, \dots, \lambda_r$ là các trị riêng khác không. Bất đẳng thức Cauchy-Schwarz cho $n^2 = (\sum \lambda_i)^2 \le r \sum \lambda_i^2 = r \operatorname{tr}(A^2) \le r(n + n(n - 1)\eta^2)$.
3. Ma trận $A_t$ có các phần tử $\langle v_i, v_j \rangle^t$ là đối xứng và nửa xác định dương, vì nó là một ma trận Gram, với các phần tử đường chéo bằng $1$ và $\lvert a_{ij} \rvert \le \delta^t$ với $i \ne j$. Theo định lý đa thức, $\langle v_i, v_j \rangle^t = \sum_\alpha \binom{t}{\alpha} v_i^\alpha v_j^\alpha$, một tổng trên $\binom{k + t - 1}{t}$ số mũ $\alpha \in \mathbb{N}^k$ với $\alpha_1 + \dots + \alpha_k = t$. Ở đây $v_i^\alpha$ là tích của các tọa độ của $v_i$ với các lũy thừa $\alpha_1, \dots, \alpha_k$. Mỗi số hạng là một ma trận có hạng nhiều nhất là $1$, nên $\operatorname{rank} A_t \le \binom{k + t - 1}{t}$. Cách chọn $t$ cho $2t \ln(1/\delta) \ge \ln n$, nên $\delta^{2t} \le 1/n$. Phần 2 với $\eta = \delta^t$ cho $\operatorname{rank} A_t \ge n/(1 + (n - 1)/n) > n/2$.
4. Ở đây $\delta = 2/9$. Phần 2 cho $k \ge 10^6/(1 + (10^6 - 1) \cdot \frac{4}{81})$, giá trị này là $20.2496$ khi làm tròn tới bốn chữ số thập phân, nên $k \ge 21$. Trong phần 3, $t = \lceil 4.59 \rceil = 5$ và $\binom{k + 4}{5} > 500000$; vì $\binom{37}{5} = 435897$ và $\binom{38}{5} = 501942$, ta có $k \ge 34$.
5. Vì $t - 1 < \ln n/(2\ln(1/\delta))$, ta có $(n/2)^{1/t} > \delta^{-2(t-1)/t} 2^{-1/t}$, và vế phải dần tới $\delta^{-2}$. Với $\delta \le 2/5$, $\delta^{-2}/e \ge 25/(4e) = 2.30$. Vậy với $n$ lớn, $(k + t - 1)/t > 2$, và $k > t \ge \ln n/(2\ln(1/\delta))$.

Phương pháp này cho cận $\Omega(\varepsilon^{-2} \log n/\log(1/\varepsilon))$ của Alon [@larsen2017]. Nó không thể cho $\varepsilon^{-2} \log n$: Larsen và Nelson ghi chú rằng có các vectơ đơn vị gần trực giao trong $o(\varepsilon^{-2} \log n)$ chiều khi $\varepsilon < 2^{-\omega(\sqrt{\log n})}$, và các vectơ này nhúng được đơn hình.
:::

::: solution exr:dimr-sparse

1. $f(x)_i = \sum_{\pi(j) = i} \sigma_j x_j$. Các số hạng chéo có trung bình $0$, nên $\mathbb{E}[f(x)_i^2 \mid \pi] = \sum_{\pi(j) = i} x_j^2$. Lấy tổng theo $i$.
2. Khi biết $\pi(1)$, có $m - 1$ trong $d - 1$ vị trí còn lại chung hàng với nó. Khi đó $\lVert f(x) \rVert^2 = (\sigma_1 + \sigma_2)^2/2$; trong trường hợp ngược lại, giá trị này bằng $1$. Với $m = 100$: $99/9999 = 1/101$.
3. Cố định $\pi$. Các dấu $r_j = \sigma_j \sqrt d\, x_j$ độc lập và có phân phối đều, và $f(x)_i = d^{-1/2} \sum_{\pi(j) = i} r_j = Q_i/\sqrt k$ với $Q_i = m^{-1/2} \sum_{\pi(j) = i} r_j$. Các khối rời nhau, nên các $Q_i$ là các bản sao độc lập của $Q$ ứng với $\frac{1}{\sqrt m}(1, \dots, 1)$. Cận này là @thm:dimr-achlioptas.
:::

::: solution exr:dimr-achlioptas-lower

1. Hàm $\varphi(y) = 1 - y + y^2/2 - e^{-y}$ có $\varphi(0) = 0$ và $\varphi'(y) = y - 1 + e^{-y} \ge 0$. Lấy $y = tQ^2$, $\mathbb{E}[Q^2] = 1$ và $\mathbb{E}[Q^4] \le 3$.
2. Bất đẳng thức Markov cho $e^{-t\sum Q_i^2}$ và tính độc lập.
3. Hàm $\psi(u) = u - u^2/2 + u^3/3 - \ln(1 + u)$ có $\psi(0) = 0$ và $\psi'(u) = u^3/(1 + u) \le 0$.
4. Cả hai vế đều là đa thức có bậc nhiều nhất là $9$. Chương trình của chúng tôi kiểm tra đồng nhất thức này một cách chính xác tại $20$ điểm.
5. Trên $(0, \frac14)$, $\frac32 s^2 + \frac{235}{24}s^3 + \frac{63}{2}s^5 \le (\frac38 + \frac{235}{384} + \frac{63}{512})s < \frac{21}{8}s$, nên biểu thức trong ngoặc của $G$ lớn hơn $\frac16$. Theo các phần 2 đến 4, cận nhiều nhất là $e^{-kD/2}$. Nếu không có $u^3/3$, hiệu được thêm $u^3/3 = -s^3/3 + O(s^4)$, trong khi $G(s) = s^3/6 + O(s^4)$, nên hiệu trở thành âm với $s$ nhỏ.
:::

::: solution exr:dimr-lean
Viết $\varepsilon^2/2 - \varepsilon^3/3 = \varepsilon^2(3 - 2\varepsilon)/6$; cả hai thừa số đều dương.

```lean
import Mathlib

theorem dimr_D_pos (ε : ℝ) (h0 : 0 < ε) (h1 : ε < 1) :
    0 < ε ^ 2 / 2 - ε ^ 3 / 3 := by
  have h2 : 0 < ε ^ 2 := by positivity
  have h3 : 0 < 3 - 2 * ε := by linarith
  have h4 : ε ^ 2 / 2 - ε ^ 3 / 3 = ε ^ 2 * (3 - 2 * ε) / 6 := by ring
  rw [h4]
  exact div_pos (mul_pos h2 h3) (by norm_num)
```

Chúng tôi đã kiểm tra mã này với Lean 4.36.0 và Mathlib.
:::
