---
title: "Bài tập"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/exercises.md
source_hash: "1c1f37fe"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcmc-c5-count {level=1}
Hãy chỉ ra rằng chu trình $C_5$ có đúng $30$ cách tô màu đúng bằng $3$ màu. Tô màu các đỉnh $1, 2, 3, 4$ trước, và đếm các trường hợp mà các đỉnh $1$ và $4$ có cùng màu.
:::

::: exercise exr:mcmc-metropolis-uniform {level=1}
Cho $G$ là một đồ thị liên thông có bậc lớn nhất $\Delta$. Hãy viết xích Metropolis (@def:mcmc-metropolis) cho phân phối đều trên các đỉnh của $G$, với $H = G$ và $M = \Delta$. Nó khác bước ngẫu nhiên đơn giản trên $G$ ở chỗ nào, và phân phối nào là phân phối dừng của bước ngẫu nhiên đơn giản?
:::

::: exercise exr:mcmc-hardcore-p3 {level=1}
Hãy viết ma trận chuyển của động lực học Glauber cho mô hình hạt cứng với $\lambda = 1$ trên đường đi $1, 2, 3$. Hãy kiểm tra rằng phân phối đều trên $5$ tập độc lập thỏa mãn cân bằng chi tiết.
:::

::: exercise exr:mcmc-two-states {level=1}
Một xích trên $\{0, 1\}$ có $P(0, 1) = 1$ và $P(1, 0) = P(1, 1) = \frac12$. Hãy tìm phân phối dừng của nó.
:::

::: exercise exr:mcmc-threshold-values {level=1}
Hãy chỉ ra rằng $\lambda_c(3) = 4$ và $\lambda_c(4) = \frac{27}{16}$. Với $\Delta = 4$, $\lambda_c(\Delta)$ lớn hơn cận $1/(\Delta - 1)$ của @prop:mcmc-hardcore-fast bao nhiêu lần?
:::

::: exercise exr:mcmc-lean {level=2 lean=true}
Cho $0 \le p, q \le 1$ với $p + q > 0$. Xích trên hai trạng thái với $P(0, 1) = p$ và $P(1, 0) = q$ có phân phối dừng $\big(\frac{q}{p + q}, \frac{p}{p + q}\big)$. Hãy chứng minh điều này trong Lean. Phát biểu Lean là phương trình $\pi P = \pi$ với vectơ này; việc các thành phần của nó không âm và có tổng bằng $1$ là hiển nhiên.

```lean
import Mathlib

theorem two_state_stationary (p q : ℝ) (h : p + q ≠ 0) :
    Matrix.vecMul ![q / (p + q), p / (p + q)] !![1 - p, p; q, 1 - q] =
      ![q / (p + q), p / (p + q)] := by
  sorry
```
:::

::: exercise exr:mcmc-cycle-count {level=2}
Hãy chỉ ra rằng $C_n$ với $n \ge 3$ có $(q - 1)^n + (-1)^n (q - 1)$ cách tô màu đúng bằng $q$ màu. Đếm các cách tô màu đúng của đường đi có $n$ đỉnh mà hai đầu có màu khác nhau, và dùng quy nạp theo $n$.
:::

::: exercise exr:mcmc-few-colours {level=2}
Với $q = \Delta + 1$ màu, tính tối giản phụ thuộc vào đồ thị.

1. Hãy chỉ ra rằng mỗi cách tô màu đúng của đồ thị đầy đủ $K_{\Delta + 1}$ bằng $\Delta + 1$ màu đều bị đóng băng: $P(x, x) = 1$.
2. Hãy chỉ ra rằng động lực học Glauber trên các cách tô màu đúng bằng $3$ màu của một đường đi là tối giản. Dùng quy nạp theo số đỉnh, và đổi màu đỉnh cuối cùng trước để nó không cản đường khi láng giềng của nó phải đổi màu.
:::

::: exercise exr:mcmc-outside {level=2}
Cho $\Omega$ là tập các cách tô màu đúng bằng $3$ màu của $C_5$, và cho $H$ nối hai ánh xạ khác nhau tại một đỉnh.

1. Hãy chỉ ra rằng $ababc$ và $acbac$ khác nhau tại $3$ đỉnh, nhưng không đường đi nào trong $H$ nằm bên trong $\Omega$ nối chúng.
2. Hãy giải thích vì sao @thm:mcmc-path-coupling cho phép các cạnh của $H$ rời khỏi $\Omega$, và vì sao chứng minh của @thm:mcmc-colourings cần điều này ngay cả khi xích tối giản trên $\Omega$.
:::

::: exercise exr:mcmc-knn {level=2}
Xét mô hình hạt cứng với $\lambda = 1$ trên $K_{n, n}$.

1. Với $n = 1$, hãy tính $d(t)$ với $t = 1, 2, 3$, và chỉ ra rằng $t_{\mathrm{mix}}(\frac14) = 3$.
2. Hãy tìm $n$ nhỏ nhất sao cho cận của @prop:mcmc-bipartite-bottleneck lớn hơn $10^6$.
3. Với một $\lambda > 0$ tổng quát và $n \ge 1$, hãy chỉ ra rằng cận đó ít nhất bằng $\frac12 (1 + \lambda)^n$.
:::

::: exercise exr:mcmc-forward {level=2}
Dùng xích của @exr:mcmc-two-states với ánh xạ ngẫu nhiên $f(0, u) = 1$, $f(1, u) = u$, trong đó $u$ bằng $0$ hoặc $1$ với xác suất $\frac12$ cho mỗi giá trị.

1. Chạy tiến hai bản sao từ $0$ và $1$ với cùng các đầu vào cho tới khi chúng gặp nhau lần đầu. Hãy chỉ ra rằng chúng luôn gặp nhau tại $1$, nên đầu ra này không có phân phối dừng.
2. Hãy chỉ ra rằng @alg:mcmc-cftp với ánh xạ này đưa ra $0$ với xác suất $\frac13$.
:::

::: exercise exr:mcmc-compute {level=2 compute=true}
Hãy viết một chương trình dựng động lực học Glauber trên các cách tô màu đúng của một chu trình thành một ma trận chính xác và tính $d(t)$ bằng các số hữu tỉ chính xác.

1. Hãy tìm $t_{\mathrm{mix}}(\frac14)$ với $C_6$ và $4$ màu. Trường hợp này có được @thm:mcmc-colourings bao hàm không?
2. Hãy tìm $t_{\mathrm{mix}}(\frac14)$ với $C_5$ và $5$ màu, và so sánh nó với cận của @thm:mcmc-colourings.
3. Chạy xích trên $C_5$ với $5$ màu $10^5$ lần từ $abcde$ với một hạt giống cố định. Hãy ước lượng xác suất để đỉnh $1$ có màu $a$ tại các thời điểm $5$, $10$ và $20$, với các khoảng tin cậy $95\%$, và so sánh với các giá trị chính xác.
:::

::: exercise exr:mcmc-bipartite-monotone {level=2}
Cho $G$ là một đồ thị hai phía với hai phía $L$ và $R$. Với các tập độc lập, đặt $I \preceq J$ nếu $I \cap L \subseteq J \cap L$ và $I \cap R \supseteq J \cap R$. Hãy chỉ ra rằng thứ tự này có phần tử nhỏ nhất $R$ và phần tử lớn nhất $L$. Hãy chỉ ra rằng động lực học Glauber cho mô hình hạt cứng, với cùng một đỉnh và cùng một đồng xu trong cả hai bản sao, là một ánh xạ ngẫu nhiên đơn điệu.
:::

::: exercise exr:mcmc-metropolis-colouring {level=3}
Xích Metropolis cho các cách tô màu chọn một đỉnh $w$ và một màu $c \in [q]$ theo phân phối đều, và cho $w$ màu $c$ nếu không láng giềng nào của $w$ có màu $c$. Nó chạy trên toàn bộ $[q]^V$. Cho $x$ và $y$ chỉ khác nhau tại $v$. Ghép cặp các bước bằng cùng $w$ và $c$, trừ khi $w$ là một láng giềng của $v$: khi đó bản sao $y$ dùng màu nhận được từ $c$ bằng cách hoán đổi hai màu $x(v)$ và $y(v)$. Hãy chỉ ra rằng $\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac{q - 2\Delta}{qn}$, và kết luận rằng $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{qn}{q - 2\Delta} \ln \frac{n}{\varepsilon} \rceil$ với $q > 2\Delta$.
:::

::: exercise exr:mcmc-cftp-time {level=3}
Cho $f$ là một ánh xạ ngẫu nhiên đơn điệu trên $S$ với $\hat 0$ và $\hat 1$. Cho $h(x)$ là độ dài của xích (dãy tăng ngặt) dài nhất $\hat 0 = x_0 \prec x_1 \prec \dots \prec x_m = x$, và $\ell = h(\hat 1)$. Cho $T^{*}$ là $t$ nhỏ nhất sao cho $f_t \circ \dots \circ f_1$ là hằng, với các ánh xạ độc lập $f_1, f_2, \dots$. Cho $T_{\mathrm{mix}}$ là $k$ nhỏ nhất sao cho $\bar d(k) \le 1/e$.

1. Cho $X_k$ và $Y_k$ là các bản sao chạy tiến từ $\hat 0$ và $\hat 1$. Hãy chỉ ra rằng $\mathbb{P}(X_k \ne Y_k) \le \mathbb{E}[h(Y_k) - h(X_k)] \le \ell \, \bar d(k)$.
2. Hãy chỉ ra rằng $\mathbb{P}(T^{*} > k_1 + k_2) \le \mathbb{P}(T^{*} > k_1) \, \mathbb{P}(T^{*} > k_2)$.
3. Đặt $k = T_{\mathrm{mix}} \lceil 1 + \ln \ell \rceil$. Hãy chỉ ra rằng $\mathbb{P}(T^{*} > k) \le 1/e$ và $\mathbb{E} T^{*} < 2k$.
:::

::: exercise exr:mcmc-ising-high {level=3}
Xét động lực học Glauber cho mô hình Ising với $\beta \ge 0$ trên một đồ thị có $n$ đỉnh và bậc lớn nhất $\Delta$.

1. Hãy chỉ ra rằng $p_v = \frac12 (1 + \tanh(\beta s_v))$. Nếu $\sigma$ và $\tau$ chỉ khác nhau tại một láng giềng của $w$, hãy chỉ ra rằng $|p_w(\sigma) - p_w(\tau)| \le \tanh \beta$.
2. Ghép cặp một bước bằng cùng một đỉnh và cùng một $K$. Hãy chỉ ra rằng nếu $\Delta \tanh \beta < 1$, thì $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{n}{1 - \Delta \tanh \beta} \ln \frac{n}{\varepsilon} \rceil$. Đây là Định lý 15.1 của [@levin2017].
:::

::: exercise exr:mcmc-star {level=3}
Xét hình sao $K_{1, n}$ với $n \ge 2$ lá và $3$ màu.

1. Hãy chỉ ra rằng động lực học Glauber trên $3 \cdot 2^n$ cách tô màu đúng của nó là tối giản, mặc dù $q < \Delta + 2$.
2. Cho $A$ là tập các cách tô màu có màu $1$ tại tâm. Hãy chỉ ra rằng $\pi(A) = \frac13$ và $\Phi(A) = \frac{1}{(n + 1) 2^n}$, và kết luận rằng $t_{\mathrm{mix}}(\frac14) \ge (n + 1) 2^{n} / 4$.
:::

::: exercise exr:mcmc-trees {level=4}
Lucier và Molloy đã chứng minh một cận với $k \ge 4$ màu và mỗi $\Delta$ cố định [@luciermolloy2011]. Động lực học Glauber trong thời gian liên tục trên các cách tô màu bằng $k$ màu của một cây có $n$ đỉnh và bậc lớn nhất $\Delta$ trộn trong thời gian $n^{O(1 + \Delta/(k \ln \Delta))}$. Hình sao cho thấy rằng cần phải chặn $\Delta$. Bài tập này chứng minh cận dưới của họ. Trong thời gian liên tục, mỗi đỉnh có một đồng hồ reo với cường độ $1$, và khi đồng hồ reo, đỉnh đó nhận một màu được phép theo phân phối đều. Cho $T$ là cây đầy đủ có chiều cao $h$ trong đó mỗi đỉnh không phải là lá có $b$ con, cho $k \ge 3$, và bắt đầu từ một cách tô màu đúng theo phân phối đều. Đặt
$$
\gamma = \frac{1}{20 (k - 1)^2} \Big(1 - \frac{9}{10 (k - 1)}\Big)^{-b},
    \qquad T_i = \frac{\gamma^i}{10 (k - 1)} .
$$

1. Hãy chỉ ra rằng cách tô màu tại mỗi thời điểm có phân phối đều, và khi biết màu của một đỉnh $v$, các cây con của các con của nó có các cách tô màu độc lập, với mỗi con có phân phối đều trên $k - 1$ màu còn lại.
2. Ta nói rằng các con của $v$ tránh một màu tại thời điểm $t$ nếu có một màu khác màu của $v$ mà không con nào của $v$ có. Cho $v$ có chiều cao $i \ge 1$, và cho $\gamma > 1$. Hãy chỉ ra bằng quy nạp theo $i$ rằng, khi biết màu của $v$ lúc bắt đầu, các con của $v$ tránh một màu trong một khoảng thời gian có độ dài $T_i$ với xác suất không quá $\frac{1}{10(k - 1)}$. Cắt khoảng đó thành các mảnh có độ dài $T_{i-1}$, chặn xác suất với một mảnh và một màu bằng một tích trên các con, và dùng bất đẳng thức Markov cho số các mảnh xấu.
3. Hãy kết luận rằng gốc giữ màu của nó cho tới thời điểm $T_h$ với xác suất ít nhất $1 - \frac{1}{10(k - 1)}$, và rằng $d(T_h) > \frac13$. Hãy chỉ ra rằng $T_h$ ít nhất bằng một lũy thừa của $n$ mà số mũ tăng như $9b/(10 (k - 1) \ln b)$.
:::

## Cùng trao đổi

- Xích của @sec:mcmc-opening thất bại với $3$ màu trên $C_5$ và hoạt động với $5$ màu. Bước nào của chứng minh @thm:mcmc-colourings cần $q > 2\Delta$, và bước nào chỉ cần $q \ge \Delta + 2$?
- Ghép cặp từ quá khứ cho các mẫu chính xác. Tại sao người ta vẫn chạy các xích trong một số bước cố định?
- *Dạy lại cho người khác.* Hãy giải thích trên bảng, trong mười phút, vì sao ghép cặp từ quá khứ phải giữ các đầu vào cũ của nó, với xích của @exr:mcmc-forward làm ví dụ.
