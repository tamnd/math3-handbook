---
title: Lời giải
source: content/N10-dynamical-systems/10-chaos/solutions.md
source_hash: "aa98668a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chao-definition
1. Không. Nó bắc cầu, vì mọi quỹ đạo đều trù mật (@thm:orb-irrational-rotation), nhưng nó không có điểm tuần hoàn nào, và nó là một phép đẳng cự, nên nó không có sự phụ thuộc nhạy cảm.
2. $T \circ T$ có bốn khúc, mỗi khúc được biến lên $[0, 1]$ với hệ số góc $\pm 4$, nên nó có một điểm bất động trong mỗi khúc: $0$, $\frac25$, $\frac23$ và $\frac45$. Các điểm $\frac25$ và $\frac45$ tạo thành một chu trình $2$ điểm.
3. Chứng minh cần, với mọi $x$, cả một quỹ đạo tuần hoàn ở xa $x$, vì nó so sánh $p$ với $f^{m-k}(q)$ với một $m - k$ chưa biết. Hai điểm khác nhau của cùng một quỹ đạo không cho điều này.
:::

::: answer chk:chao-entropy
1. Cực đại theo $i < n + 1$ bao gồm cực đại theo $i < n$. Vậy một tập $(n, \varepsilon)$-tách cũng là $(n + 1, \varepsilon)$-tách.
2. $h(f) = 0$, vì $d(f(x), f(y)) \le d(x, y)$ cho $d_n = d$ (@exr:chao-rotation-entropy).
3. $\log 3$, và $\log(1 + \sqrt3) = 1.005$, lôgarit của nghiệm Perron của ma trận có các hàng $(1, 1, 1)$, $(1, 1, 1)$ và $(1, 1, 0)$, với đa thức đặc trưng $-x (x^2 - 2x - 2)$.
:::

::: answer chk:chao-interval-entropy
1. Cả hai ánh xạ đều đơn điệu, nên $\ell(f^n) = 1$ và $h(f) = 0$ với mỗi ánh xạ.
2. $\ell(f^n) \le 3^n$, nên $h(f) \le \log 3$.
3. Chu trình $3$ điểm hút hầu hết mọi quỹ đạo, nhưng entropy đếm mọi quỹ đạo. Một điểm có chu kỳ $3$ kéo theo các điểm có mọi chu kỳ (@thm:logi-sharkovskii), và $3$ không phải là lũy thừa của $2$. Các quỹ đạo không đi tới chu trình tạo thành một tập Cantor, và chúng tách xa nhau.
:::

::: answer chk:chao-lyapunov
1. $\lambda(p_\mu) = \log |f_\mu'(p_\mu)| = \log |2 - \mu|$, bằng $0$ khi $\mu = 1$ và $\mu = 3$.
2. $\log 3$ và $-\log 2$, ứng với các vectơ $(1, 0)$ và $(0, 1)$.
3. Các số mũ cần quan tâm thuộc về tập hút. Giai đoạn chuyển tiếp để quỹ đạo đi tới tập hút, và nó giữ cho điểm đầu không làm lệch trung bình.
:::

::: answer chk:chao-attractors
1. $\bigcap_n [-2^{-n}, 2^{-n}] = \{ 0 \}$. Với $f(x) = 2x/(1 + x^2)$, $f([-2, 2]) = [-1, 1]$ và $f([-1, 1]) = [-1, 1]$, nên tập thu hút là $[-1, 1]$. Nó chứa điểm bất động đẩy $0$ và các điểm bất động hút $\pm 1$.
2. Xem @exr:chao-henon-basics: nghịch đảo là $(x, y) \mapsto (y/b, \, x - 1 + a y^2/b^2)$, và cả hai ánh xạ đều liên tục.
3. Nếu $f(K)$ nằm trong phần trong của $K$, thì $f$ biến một lân cận của $K$ vào $K$, và các điểm của lân cận đó tiến tới tập thu hút. Với ánh xạ đồng nhất $f(K) = K$, và không có điểm nào bên ngoài $K$ tiến tới $K$.
:::

::: answer chk:chao-shadowing
1. $\lambda u^u_k - e^u_k = \sum_{j \ge 0} \lambda^{-j} e^u_{k+j} - e^u_k = \sum_{j \ge 0} \lambda^{-(j+1)} e^u_{k+1+j} = u^u_{k+1}$, và $\lambda^{-1} u^s_k - e^s_k = -\sum_{j \ge 0} \lambda^{-j} e^s_{k-j} = u^s_{k+1}$.
2. $u^s_k = 0$ và $u^u_k = \delta/(\lambda - 1)$, nên $\tilde x_k = \tilde y_k + \frac{\delta}{\lambda - 1} e_u$ và $|u_k| = 0.618\,\delta$.
3. Dọc theo $e_u$ ánh xạ nhân với $\lambda > 1$. Nếu giải xuôi từ một $u^u_0$ cố định, các sai số sẽ bị nhân với $\lambda$ ở mỗi bước và tăng lên. Khi giải ngược, chúng bị chia cho $\lambda$, và chuỗi hội tụ.
:::

::: answer chk:chao-dimension
1. $1$ và $2$. Các điểm $1, \frac12, \ldots, \frac1k$ cách nhau ít nhất $\varepsilon$ và cần $k$ hộp, và $[0, \frac1k]$ cần thêm khoảng $k$ hộp nữa. Vậy $N(\varepsilon) \approx 2k$ và $\log N / \log(1/\varepsilon) \to \frac12$.
2. $D_{KY} = 2 + 0.5/2 = 2.25$. Với ánh xạ con mèo $\lambda_1 + \lambda_2 = 0$, nên $j = 2$ và $D_{KY} = 2$.
3. Các ảnh lát kín $[0, 1]$, nên tập hút là $[0, 1]$, có số chiều $1 = \log 4 / \log 4$.
:::

## Bài tập

::: solution exr:chao-tripling-exponent
1. $E'(x) = 3$ tại mọi điểm, nên mỗi số hạng của @eq:chao-mean-log bằng $\log 3$.
2. $E$ nhân ba các khoảng cách nhỏ hơn $\frac16$. $3^n \cdot 2$ điểm $j/(2 \cdot 3^n)$ là $(n, \frac16)$-tách, vì một khoảng cách ít nhất $1/(2 \cdot 3^n)$ đạt tới $\frac16$ sau nhiều nhất $n - 1$ lần nhân ba. Ngược lại, với $\varepsilon \le \frac16$, các điểm cách nhau không quá $\varepsilon 3^{1-n}$ vẫn cách nhau không quá $\varepsilon$ trong $n$ bước, nên $r(n, \varepsilon) \le 3^{n-1}/\varepsilon + 1$. Vậy $h(E) = \log 3$.
:::

::: solution exr:chao-rotation-entropy
1. $|f^i(x) - f^i(y)| = 2^{-i} |x - y| \le |x - y|$, nên $d_n = d$, và như trong @prop:chao-rotation $s(n, \varepsilon) = s(1, \varepsilon) \le 1/\varepsilon + 1$.
2. Tương tự: $d(f^i x, f^i y) \le d(x, y)$ cho $d_n = d$.
:::

::: solution exr:chao-identity
1. Mọi điểm đều bất động, nên các điểm tuần hoàn trù mật. Ánh xạ đồng nhất không bắc cầu, vì $f^n(U) = U$ không gặp một $V$ rời với nó, và $d_n = d$ loại trừ sự phụ thuộc nhạy cảm.
2. Mọi điểm có chu kỳ $3$, nên các điểm tuần hoàn trù mật. Một cung nhỏ $U$ có các ảnh $U$, $U + \frac13$ và $U + \frac23$, chúng không gặp phần lớn các cung mở, nên $R_{1/3}$ không bắc cầu. Nó là một phép đẳng cự, nên nó không nhạy cảm.
3. Nó có sự phụ thuộc nhạy cảm với mọi $\delta$, vì $|2^n x - 2^n y| = 2^n |x - y|$. Điểm tuần hoàn duy nhất của nó là $0$, và một quỹ đạo không bao giờ quay lại một tập mở mà nó đã rời khỏi, nên nó không thỏa mãn điều kiện nào trong hai điều kiện còn lại.
:::

::: solution exr:chao-exponent-periodic
1. $T$ có các điểm bất động $0$ và $\frac23$, cả hai có $|T'| = 2$ và số mũ $\log 2$. $L$ có điểm $0$ với $L'(0) = 4$, số mũ $\log 4$, và điểm $\frac34$ với $L'(\frac34) = -2$, số mũ $\log 2$.
2. $p_\mu = 0.6875$ và $f_\mu'(p_\mu) = 2 - \mu = -1.2$, nên $\lambda = \log 1.2 = 0.182 > 0$, và $p_\mu$ đẩy.
3. Trong mỗi chu kỳ của @eq:chao-mean-log có một số hạng bằng $\log |f_\mu'(\frac12)| = \log 0 = -\infty$.
:::

::: solution exr:chao-doubling-devaney
1. $D^n(x) = 2^n x \bmod 1$ là ánh xạ $x \mapsto 2^n x - j$ trên cung đó, ánh xạ này đi lên $[0, 1]$.
2. Mọi tập mở $U$ chứa một cung như vậy khi $n$ đủ lớn, nên $D^n(U)$ là toàn bộ đường tròn và gặp mọi $V$. Các điểm tuần hoàn $k/(2^n - 1)$ trù mật theo @prop:orb-doubling-periodic, và đường tròn là vô hạn, nên @thm:chao-banks cho sự phụ thuộc nhạy cảm.
3. $\delta = \frac14$ dùng được: một điểm $y \ne x$ ở gần trong phạm vi $\varepsilon$ có $d(D^n x, D^n y) = 2^n d(x, y)$ chừng nào giá trị này còn dưới $\frac14$, nên khoảng cách vượt qua $\frac14$ tại một $n$ nào đó.
:::

::: solution exr:chao-tent-laps
1. $T^n$ tuyến tính với hệ số góc $\pm 2^n$ trên mỗi khoảng trong $2^n$ khoảng $[j 2^{-n}, (j + 1) 2^{-n}]$, và các hệ số góc đổi dấu luân phiên.
2. $f$ biến $[0, 1]$ vào $[0, f(c)] \subseteq [0, c]$, nơi $f$ tăng. Vậy $f^{n-1}$ tăng trên $[0, f(c)]$, và $f^n = f^{n-1} \circ f$ có cùng hai khúc như $f$. Khi đó $h(f) = 0$ theo @thm:chao-misiurewicz-szlenk. Với $f_\mu$, $f_\mu(\frac12) = \mu/4 \le \frac12$ nghĩa là $\mu \le 2$.
3. Bảng bắt đầu là $[0, 1] \mapsto 1$. Vì $\frac12$ nằm bên trong và $f_4([0, \frac12]) = f_4([\frac12, 1]) = [0, 1]$, bước 1 cho bảng $[0, 1] \mapsto 2$. Các bước 2 và 3 cho $[0, 1] \mapsto 4$ và $[0, 1] \mapsto 8$, nên $\ell_1, \ell_2, \ell_3 = 2, 4, 8$.
:::

::: solution exr:chao-two-cycle-exponent
1. Số mũ của một chu trình $2$ điểm là $\frac12 \log |(f^2)'(q_1)|$, và $(f^2)'(q_1) = 5 - (\mu - 1)^2 = 4 + 2\mu - \mu^2$.
2. Nhân tử bằng $1$ tại $\mu = 3$ và bằng $-1$ tại $\mu = 1 + \sqrt6$, nên tại đó số mũ bằng $0$. Nó bằng $-\infty$ khi nhân tử bằng $0$, tại $\mu = 1 + \sqrt5$.
3. Trong hình, số mũ giảm từ $0$ tại $\mu = 3$ xuống một mũi nhọn hướng xuống tại $3.236$ và tăng trở lại $0$ tại $3.449$.
:::

::: solution exr:chao-middle-half
1. $f_1([0, 1]) \cup f_2([0, 1]) = [0, \frac14] \cup [\frac34, 1]$, bước thứ nhất, và áp dụng $H$ cho bước thứ $k$ cho bước tiếp theo. Vậy $H^k([0, 1])$ là bước thứ $k$, và giới hạn $C_{1/4}$ của nó là tập hút theo @thm:cmap-hutchinson.
2. Bước thứ $k$ gồm $2^k$ khoảng độ dài $4^{-k}$, cách nhau bởi các khe có độ dài ít nhất $2 \cdot 4^{-k}$. Như trong @prop:chao-box-cantor, $2^{k-1} \le N(4^{-k}) \le 2^k$, và $\log 2^k / \log 4^k = \frac12$.
:::

::: solution exr:chao-kaplan-yorke
1. Ánh xạ con mèo: $2$. Ánh xạ Hénon: $1 + 0.4195/1.6235 = 1.258$. Hệ Lorenz: $2 + 0.908/14.57 = 2.062$.
2. Tổng riêng $S_j = \lambda_1 + \cdots + \lambda_j$ ít nhất bằng $0$, và $S_j + \lambda_{j+1} < 0$, nên $0 \le S_j / |\lambda_{j+1}| < 1$.
3. $j = 1$, và $D_{KY} = 1 + \lambda_1/|\lambda_2|$ với $0 < \lambda_1 < |\lambda_2|$. Diện tích co lại với tốc độ $\lambda_1 + \lambda_2 < 0$, nên tập hút có diện tích $0$.
:::

::: solution exr:chao-henon-basics
1. Từ $X = 1 - a x^2 + y$ và $Y = b x$ ta được $x = Y/b$ và $y = X - 1 + a Y^2/b^2$, nên nghịch đảo tồn tại và liên tục.
2. $DH = \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix}$ có định thức $-b$. Tích các phần tử đường chéo của $R_1, \ldots, R_n$ là $|\det DH^n| = |b|^n$, nên hai trung bình trong @eq:chao-qr có tổng đúng bằng $\log |b|$.
3. $x = 1 - a x^2 + bx$ cho $1.4 x^2 + 0.7 x - 1 = 0$, nên $x = 0.6314$ hoặc $x = -1.1314$, với $y = 0.3x$: các điểm $(0.6314, 0.1894)$ và $(-1.1314, -0.3394)$.
:::

::: solution exr:chao-lyapunov-compute
1. Từ $(0, 0)$ sau $1000$ bước, số mũ thứ nhất là $0.4083, 0.4267, 0.4180, 0.4195$ với $n = 10^3, \ldots, 10^6$. Nó ổn định chậm, như $n^{-1/2}$, tốc độ của một trung bình ngẫu nhiên. Tổng chỉ khác $\log 0.3$ do làm tròn, dưới $10^{-13}$, theo @exr:chao-henon-basics.
2. Với $h = 0.01$ và $T = 1000$: $0.9053, -0.0008, -14.571$. Với $h = 0.005$: $0.9019, -0.0012, -14.567$ với $T = 1000$ và $0.9080, -0.0001, -14.5745$ với $T = 4000$. Chỉ chữ số thập phân đầu tiên của $\lambda_1$ và hai chữ số của $\lambda_3$ là ổn định. Tổng bằng $-\frac{41}{3} = -13.6667$ tới $10^{-5}$ với $h = 0.005$ và tới $2 \cdot 10^{-4}$ với $h = 0.01$, tốt hơn nhiều, vì sai số của tổng chỉ đến từ bước Runge-Kutta.
3. $D_{KY} = 1.258$ với ánh xạ Hénon và $2.062$ với hệ Lorenz. Số đếm hộp $1.23$ thấp hơn $1.258$. Các số đếm hộp tiến tới giới hạn của chúng một cách chậm, và @eq:chao-kaplan-yorke là một giả thuyết đối với tập hút này.
:::

::: solution exr:chao-lean
```lean
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul

/-- The map `x ↦ 2x` on the real line. -/
def dbl (x : ℝ) : ℝ := 2 * x

theorem dbl_hasDerivAt (x : ℝ) : HasDerivAt dbl 2 x := by
  show HasDerivAt (fun y : ℝ => 2 * y) 2 x
  simpa using (hasDerivAt_id' x).const_mul (2 : ℝ)

/-- At the fixed point `0`, by the chain rule along the orbit. -/
theorem dbl_iterate_hasDerivAt_zero (n : ℕ) : HasDerivAt dbl^[n] (2 ^ n) 0 :=
  HasDerivAt.iterate (hf := dbl_hasDerivAt 0) (hx := by simp [dbl]) (n := n)

theorem dbl_iterate (n : ℕ) : dbl^[n] = fun x => 2 ^ n * x := by
  induction n with
  | zero => funext x; simp
  | succ n ih =>
    funext x
    rw [Function.iterate_succ_apply', ih]
    simp only [dbl]
    ring

/-- At every point. -/
theorem dbl_iterate_hasDerivAt (n : ℕ) (x : ℝ) : HasDerivAt dbl^[n] (2 ^ n) x := by
  rw [dbl_iterate]
  simpa using (hasDerivAt_id' x).const_mul ((2 : ℝ) ^ n)
```

Tệp đã được kiểm tra với Mathlib. `HasDerivAt.iterate` cần một điểm bất động, vì nó nhân cùng một đạo hàm $n$ lần; tại các điểm khác, công thức cho bước lặp làm việc này.
:::

::: solution exr:chao-banks-finite
1. Mọi điểm đều tuần hoàn, và mọi tập $\{ x \}$ đều mở. Vì $f$ là một chu trình duy nhất, một $f^n$ nào đó biến $x$ thành một $y$ cho trước bất kỳ, nên $f$ bắc cầu. Với $\varepsilon$ nhỏ hơn khoảng cách nhỏ nhất giữa hai điểm, điểm $y$ duy nhất cách $x$ không quá $\varepsilon$ là $x$, nên không có sự phụ thuộc nhạy cảm. Chứng minh không đúng ngay ở bước đầu tiên: $X$ hữu hạn, và chỉ có một quỹ đạo tuần hoàn.
2. $|2^n x - 2^n y| = 2^n |x - y|$ tăng không bị chặn. Ánh xạ $\log$ liên hợp nó với $u \mapsto u + \log 2$ trên $\mathbb{R}$, một phép đẳng cự.
3. Cho $h \colon X \to Y$ là một phép liên hợp từ $f$ tới $g$, và cho $\delta$ dùng được cho $f$. Ánh xạ $h^{-1}$ liên tục đều, nên có một $\delta' > 0$ với $d(h^{-1} u, h^{-1} v) < \delta$ khi $d(u, v) < \delta'$. Với $u \in Y$ và $\varepsilon > 0$, chọn $\eta$ với $d(h x, h y) < \varepsilon$ khi $d(x, y) < \eta$. Tính nhạy cảm của $f$ tại $x = h^{-1}(u)$ với $\eta$ cho $y$ và $n$, và khi đó $v = h(y)$ cách $u$ không quá $\varepsilon$ với $d(g^n u, g^n v) \ge \delta'$.
:::

::: solution exr:chao-entropy-power
1. Cố định $m$ và viết $n = qm + r$ với $0 \le r < m$. Khi đó $a_n \le q a_m + a_r$ (với $a_0 = 0$), và $\limsup a_n/n \le a_m/m$. Lấy cận dưới đúng theo $m$ cho $\limsup a_n / n \le \inf a_m/m \le \liminf a_n/n$.
2. Viết $g = f^k$, với các mêtric $d^g_n$ và $d^f_n$. Vì $d^g_n \le d^f_{nk}$, một tập $(n, \varepsilon)$-tách của $g$ là $(nk, \varepsilon)$-tách đối với $f$, nên $h(g) \le k h(f)$. Ngược lại, theo tính liên tục đều có một $\eta$ với $d(f^i x, f^i y) < \varepsilon$ với $i < k$ khi $d(x, y) < \eta$. Khi đó một tập $(n, \eta)$-phủ của $g$ là $(nk, \varepsilon)$-phủ đối với $f$. Cùng với @eq:chao-r-s, $s_f(nk, 2\varepsilon) \le r_f(nk, \varepsilon) \le r_g(n, \eta) \le s_g(n, \eta)$, nên $k h(f, 2\varepsilon) \le h(g, \eta) \le h(g)$.
3. $h(f_\mu^2) = 2 h(f_\mu)$ là một trường hợp của phần 2, và $h(L^3) = 3 \log 2$.
:::

::: solution exr:chao-doubling-shadowing
1. Chọn các phép nâng như trong @thm:chao-shadowing và đặt $e_k = 0$ với $k \ge N$. Khi đó $2u_k - e_k = \sum_{j \ge 1} 2^{-j} e_{k+j} = u_{k+1}$, nên $\tilde x_k = \tilde y_k + u_k$ thỏa mãn $\tilde x_{k+1} = 2 \tilde x_k$, và $|u_k| \le \delta \sum_{j \ge 0} 2^{-(j+1)} = \delta$.
2. Với một giả quỹ đạo hữu hạn, quỹ đạo bám đuổi của phần 1 có $|u_k| \le (1 - 2^{k-N}) \delta$, vì $e_j = 0$ với $j \ge N$. Một điểm cách $x_0$ không quá $2^{-N} \delta$ đi xa $y_k$ thêm nhiều nhất $2^{k-N} \delta$ cho tới bước $k \le N$. Vậy nó cũng $\delta$-bám đuổi giả quỹ đạo, và điểm bám đuổi không duy nhất. Với $k \ge 0$, hai điểm bám đuổi luôn cách nhau không quá $2\delta < \frac14$, và $D$ nhân đôi các khoảng cách như vậy, nên chúng trùng nhau.
3. Nhân đôi một số dấu phẩy động nhị phân và bỏ phần nguyên là phép tính chính xác. Vậy chương trình tính quỹ đạo thật của số được lưu, một số hữu tỉ nhị phân, quỹ đạo này đạt tới $0$ sau số bước bằng số chữ số nhị phân của số đó. Quỹ đạo này bám đuổi chính nó, và nó không điển hình.
:::

::: solution exr:chao-entropy-factor
1. Với $x \le \frac12$, $T(T x) = T(2x) = T(D x)$. Với $x \ge \frac12$, $T(T x) = T(2 - 2x) = T(2x - 1) = T(D x)$, vì $T(1 - y) = T(y)$. Ánh xạ $T$ liên tục trên đường tròn, vì $T(0) = T(1)$, và là toàn ánh.
2. $h(T) \le h(D) = \log 2$ theo @thm:chao-entropy-conjugacy và @ex:chao-doubling-entropy.
3. $\pi(s) = \sum_i s_i 2^{-i-1}$ liên tục, là toàn ánh, và $\pi \circ \sigma = D \circ \pi$, theo @eq:orb-doubling-binary. Nó không phải là một phép liên hợp, vì $\pi(0111\ldots) = \pi(1000\ldots)$.
:::

::: solution exr:chao-akm
1. Một phủ của $X$ bởi các tập của $\mathcal{U}_m$ và một phủ bởi các tập của $\mathcal{U}_n$, kéo lùi qua $f^m$, giao nhau thành một phủ bởi các tập của $\mathcal{U}_{m+n}$, nên $N(\mathcal{U}_{m+n}) \le N(\mathcal{U}_m) N(\mathcal{U}_n)$. Phần 1 của @exr:chao-entropy-power áp dụng cho $\log N(\mathcal{U}_n)$.
2. Cho $\mathcal{U}$ là một phủ bởi các tập mở có đường kính nhỏ hơn $\varepsilon$. Hai điểm của một tập $(n, \varepsilon)$-tách không bao giờ nằm trong cùng một tập của $\mathcal{U}_n$, nên $s(n, \varepsilon) \le N(\mathcal{U}_n)$. Ngược lại, cho $\varepsilon$ là một số Lebesgue của $\mathcal{U}$. Mỗi hình cầu theo $d_n$ bán kính $\frac\varepsilon3$ quanh một điểm của một tập $(n, \frac\varepsilon3)$-phủ nằm trong một tập của $\mathcal{U}_n$, nên $N(\mathcal{U}_n) \le r(n, \frac\varepsilon3)$. Lấy giới hạn ta được $h(f) = h_{AKM}(f)$.
3. Một phép liên hợp $h$ biến các phủ mở hữu hạn của $X$ thành các phủ mở hữu hạn của $Y$, và $h(\mathcal{U}_n) = (h \mathcal{U})_n$.
:::

::: solution exr:chao-lorenz-paper
1. Cho $x_0, \ldots, x_{p-1}$ là một chu trình. Theo quy tắc dây chuyền với các đạo hàm một phía tại các điểm góc, $|(g^p)'| > 1$ ở mỗi phía của $x_0$, nên các điểm gần đó đi ra xa, và chu trình đẩy. Khi đó mọi chu trình của ánh xạ Lorenz đều đẩy, điều này gợi ý rằng các nghiệm trên tập hút không tuần hoàn, như Lorenz đã lập luận.
2. Từ $(1, 1, 1)$, tọa độ $x$ của nghiệm Euler khác tọa độ đó của nghiệm Runge-Kutta nhiều hơn $1$ ngay tại $t = 0.23$, trong dao động nhanh đầu tiên. Phương pháp Heun, cấp hai như phương pháp của Lorenz, còn khớp trong phạm vi $1$ tới $t = 10.5$. Mỗi bước phạm một sai số, và các sai số tăng như các nhiễu của điểm đầu, với tốc độ $\lambda_1$.
3. Một nghiệm tính được là một giả quỹ đạo của ánh xạ thời gian $0.01$ với các sai số nhỏ. Nếu tính bám đuổi đúng, nó sẽ ở gần một nghiệm thật, và hình dạng của tập hút sẽ đúng. Tập hút Lorenz chứa điểm cân bằng tại gốc tọa độ và không phải là một tập hyperbolic, nên @thm:chao-shadowing và bổ đề của Bowen không áp dụng trực tiếp.
:::
