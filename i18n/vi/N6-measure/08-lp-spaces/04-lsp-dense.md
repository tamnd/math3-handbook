---
title: "Các lớp trù mật"
source: content/N6-measure/08-lp-spaces/04-lsp-dense.md
source_hash: "7a39f658"
translator: agent
reviewed_by: ""
---

Hàm $f(x) = x$ trên $[0, 1]$ gần trong $L^1$ với hàm bậc thang $s$ bằng $\frac{i}{n}$ trên $[\frac{i}{n}, \frac{i + 1}{n})$. Trên mỗi mảnh, $f - s$ tăng từ $0$ đến $\frac1n$, nên $\lVert f - s \rVert_1 = n \cdot \frac{1}{2n^2} = \frac{1}{2n}$. Mục này chỉ ra rằng mọi hàm của $L^p(\mathbb{R}^n)$ với $p < \infty$ đều xấp xỉ được theo cách này.

## Các lớp trù mật

Một hàm bậc thang trên $\mathbb{R}^n$ là một tổng hữu hạn $\sum_i c_i \mathbf{1}_{B_i}$ với các hộp bị chặn $B_i$. Một hàm có giá compact khi nó bằng $0$ bên ngoài một tập bị chặn.

::: theorem thm:lsp-dense (Các lớp trù mật)
Cho $1 \le p < \infty$.

1. Các hàm đơn giản $s$ với $\mu\{s \ne 0\} < \infty$ trù mật trong $L^p(\mu)$.
2. Các hàm bậc thang trù mật trong $L^p(\mathbb{R}^n)$, và các hàm liên tục có giá compact cũng vậy.
:::

::: proof
1. Cho $f \in L^p$. Các hàm bậc thang xấp xỉ của $f^+$ và $f^-$ (@thm:mfn-simple-approx) cho các hàm đơn giản $s_k \to f$ với $|s_k| \le |f|$. Mỗi giá trị khác không $c$ của $|s_k|$ được nhận trên một tập con của $\{|f| \ge c\}$, tập này có độ đo hữu hạn theo bất đẳng thức Markov áp dụng cho $|f|^p$. Vì $|s_k - f|^p \le 2^p |f|^p$, định lý hội tụ bị chặn cho $\lVert s_k - f \rVert_p \to 0$.
2. Theo phần 1 và bất đẳng thức Minkowski, chỉ cần xấp xỉ $\mathbf{1}_E$ với $m(E) < \infty$. Cho $\varepsilon > 0$. Theo @thm:omeas-regularity, vốn đúng trong $\mathbb{R}^n$ (@sec:omeas-rn), có một tập mở $U \supseteq E$ với $m(U \setminus E) < \varepsilon$. Tập $U$ là hợp của các hộp mở $B_1, B_2, \dots$ có các đỉnh hữu tỉ. Theo @thm:salg-continuity có một $K$ với $m(U \setminus V) < \varepsilon$ cho $V = B_1 \cup \dots \cup B_K$. Tập $V$ có thể cắt thành hữu hạn hộp rời nhau, như trong chứng minh của @prop:omeas-box, nên $\mathbf{1}_V$ là một hàm bậc thang. Vì $|\mathbf{1}_E - \mathbf{1}_V|$ là hàm chỉ thị của một tập con của $(U \setminus E) \cup (U \setminus V)$, ta được $\lVert \mathbf{1}_E - \mathbf{1}_V \rVert_p^p < 2 \varepsilon$.

Với một hộp $B$ và $\delta > 0$, hàm $g(x) = \max\big(0, 1 - \delta^{-1} \operatorname{dist}(x, B)\big)$ liên tục, có giá compact và nằm giữa $\mathbf{1}_B$ và $\mathbf{1}_{B_\delta}$, trong đó $B_\delta$ là tập các điểm cách $B$ một khoảng không quá $\delta$. Vậy $\lVert g - \mathbf{1}_B \rVert_p^p \le m(B_\delta \setminus B)$, đại lượng này dần về $0$ khi $\delta \to 0$, vì $B_\delta$ giảm về hộp đóng, có biên là một tập không.
:::

Với $p = \infty$ định lý sai. Một hàm bậc thang $s$ bằng $0$ bên ngoài một tập bị chặn, nên $\lVert 1 - s \rVert_\infty \ge 1$ với hằng số $1$ trên $\mathbb{R}$.

## Không gian $L^1$ của N3

*Chứng minh @thm:leb-l1-complete.* Trước hết, không gian $L^1[a, b]$ của N3 là $L^1$ của độ đo Lebesgue trên $[a, b]$. Theo @sec:lint-riemann, mỗi hàm khả tích Lebesgue của N3 thuộc $L^1[a, b]$ với cùng tích phân. Ngược lại, cho $f \in L^1[a, b]$. Mở rộng $f$ bằng $0$ lên $\mathbb{R}$, và cắt các hàm bậc thang của @thm:lsp-dense xuống $[a, b]$. Cùng với chứng minh của @thm:lsp-riesz-fischer điều này cho các hàm bậc thang $t_k$ trên $[a, b]$ với $\lVert t_{k+1} - t_k \rVert_1 \le 2^{-k}$ và $t_k \to f$ hầu khắp nơi. Đặt
$$ u_k = t_1^+ + \sum_{j < k} (t_{j+1} - t_j)^+ , \qquad v_k = t_1^- + \sum_{j < k} (t_{j+1} - t_j)^- . $$
Đây là các hàm bậc thang tăng theo $k$, và tích phân của chúng không quá $\int |t_1| + 1$. Vậy các giới hạn $u$ và $v$ của chúng là các hàm trên (@def:leb-upper-function), và $f = u - v$ hầu khắp nơi. Vậy $f$ khả tích Lebesgue theo nghĩa của N3 (@def:leb-integrable).

Hai không gian là một, nên @thm:lsp-riesz-fischer nói rằng $L^1[a, b]$ đầy đủ với $d_1(f, g) = \lVert f - g \rVert_1$, và @thm:lsp-dense nói rằng các hàm bậc thang trên $[a, b]$ trù mật trong nó. Vậy $L^1[a, b]$ là một bổ sung đầy đủ của các hàm bậc thang (@def:cmpl-completion), như N3 đã phát biểu. $\square$

## Phép tịnh tiến là liên tục

Với $h \in \mathbb{R}^n$, cho $\tau_h f$ là hàm $x \mapsto f(x + h)$. Theo @prop:lint-translation áp dụng cho $|f|^p$, $\lVert \tau_h f \rVert_p = \lVert f \rVert_p$. Lấy $f = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$. Khi đó $\tau_h f = \mathbf{1}_{[-h, 1 - h]}$, và với $|h| \le 1$ hai khoảng khác nhau ở hai mảnh có độ dài $|h|$. Vậy
$$ \lVert \tau_h f - f \rVert_p = (2 |h|)^{1/p} \to 0 \quad (h \to 0), \qquad \lVert \tau_h f - f \rVert_\infty = 1 \quad (h \ne 0) . $$

::: proposition prop:lsp-translation (Tính liên tục của phép tịnh tiến)
Cho $1 \le p < \infty$ và $f \in L^p(\mathbb{R}^n)$. Khi đó $\lVert \tau_h f - f \rVert_p \to 0$ khi $h \to 0$.
:::

::: proof
Cho $g$ liên tục và bằng $0$ bên ngoài hình cầu $|x| \le R$. Nó liên tục đều, nên $\omega(\delta) = \sup \{ |g(x) - g(y)| : |x - y| \le \delta \} \to 0$ khi $\delta \to 0$. Với $|h| \le 1$, hàm $\tau_h g - g$ bằng $0$ bên ngoài hình cầu $B = \{|x| \le R + 1\}$, và $|\tau_h g - g| \le \omega(|h|)$. Vậy $\lVert \tau_h g - g \rVert_p \le \omega(|h|) \, m(B)^{1/p} \to 0$. Bây giờ cho $\varepsilon > 0$, và chọn một $g$ như vậy với $\lVert f - g \rVert_p < \varepsilon$ (@thm:lsp-dense). Theo bất đẳng thức Minkowski,
$$ \lVert \tau_h f - f \rVert_p \le \lVert \tau_h (f - g) \rVert_p + \lVert \tau_h g - g \rVert_p + \lVert g - f \rVert_p < 2 \varepsilon + \lVert \tau_h g - g \rVert_p , $$
đại lượng này nhỏ hơn $3 \varepsilon$ khi $|h|$ nhỏ.
:::

::: check chk:lsp-dense
1. Với $f(x) = x$ trên $[0, 1]$, hàm bậc thang của đoạn đầu cần bao nhiêu mảnh để $\lVert f - s \rVert_1 \le 0.01$?
2. Tìm $\lVert \tau_h f - f \rVert_1$ với $f = \mathbf{1}_{[0, 2]}$ và $|h| \le 2$.
3. Trong chứng minh của @thm:leb-l1-complete, vì sao $u_k - v_k = t_k$?
:::
