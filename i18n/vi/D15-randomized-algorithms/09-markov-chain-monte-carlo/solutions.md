---
title: "Lời giải"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/solutions.md
source_hash: "c158e652"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcmc-opening

1. Các bước của $abcbc$ là $+1, +1, -1, +1, +1$, nên số vòng quấn là $1$. Các bước của $acbcb$ là $-1, -1, +1, -1, -1$, với số vòng quấn $-1$. Vậy quy tắc không thể đi từ cách tô màu này sang cách tô màu kia.
:::

::: answer chk:mcmc-rules

1. Với $M = 2$, mỗi láng giềng được đề xuất với xác suất $\frac12$, và tỉ số của các trọng số là $1$. Vậy xích là bước ngẫu nhiên đơn giản trên chu trình.
2. Xích chọn đỉnh $2$ với xác suất $\frac13$. Đỉnh này không bị chặn trong $\emptyset$, nên nó trở thành bị chiếm với xác suất $\frac{\lambda}{1 + \lambda}$. Đáp số là $\frac{\lambda}{3(1 + \lambda)}$.
:::

::: answer chk:mcmc-path-coupling

1. Cận $\mathbb{E} \rho(W_0, W_r) \le r(1 - \alpha)$ chứa độ dài $r$ của đường đi. Nó bằng $(1 - \alpha) \rho(x, y)$ chỉ nếu $r = \rho(x, y)$.
2. Trên biến cố $X_t \ne Y_t$, ta có $\rho(X_t, Y_t) \ge 1$, và $\rho \ge 0$ ở mọi nơi.
:::

::: answer chk:mcmc-colourings

1. Khi đó $A_w(y) \subseteq A_w(x)$, và với $|A_w(x)| \le |A_w(y)|$, hai tập bằng nhau. Luôn có $U \ne x(v)$, nên cả hai bản sao lấy $U$.
2. Ở đây $n = 100$, $\Delta = 2$ và $(q - \Delta)/(q - 2\Delta) = 2$, nên cận là $\lceil 200 \ln 400 \rceil = \lceil 1198.29 \rceil = 1199$.
:::

::: answer chk:mcmc-hardcore

1. Đỉnh $v$ bị chiếm trong $J$ và là một láng giềng của $w$, nên $w$ bị chặn trong $J$.
2. Một chu trình có $\Delta = 2$, nên điều kiện là $\lambda < 1$.
:::

::: answer chk:mcmc-bottleneck

1. Ta có $2((1 + \lambda)^n - 1) = Z - 1 < Z$.
2. Với $n = 2$ và $\lambda = 1$, $\Phi(A) = 1/(2 \cdot 2 \cdot 3) = \frac{1}{12}$.
:::

::: answer chk:mcmc-cftp

1. Định lý nói về trạng thái tại thời điểm $0$. Trạng thái nơi các bản sao gặp nhau lần đầu được chọn bởi chính sự gặp nhau, như trong phương pháp chạy tiến của @exr:mcmc-forward, và nó có thể bị lệch. Ở đây đó là trạng thái có mọi spin bằng $-1$.
2. Chứng minh viết $F^{0}_{-t} = F^{0}_{-M} \circ F^{-M}_{-t}$, nên mọi lượt phải dùng cùng các đầu vào. Với các đầu vào mới, việc một lượt dừng phụ thuộc vào sự thất bại của các lượt trước, và đầu ra có thể bị lệch.
:::

::: answer chk:mcmc-known

1. $\lambda_c(4) = \frac{27}{16}$ lớn gấp $\frac{81}{16} = 5.0625$ lần $\frac13$.
:::

::: answer chk:mcmc-large

1. Tỉ số là $g(1)/g(0) = e^{-1/2}$, nên nước đi được chấp nhận với xác suất $e^{-1/2} \approx 0.6065$.
:::

## Bài tập

::: solution exr:mcmc-c5-count
Đường đi $1, 2, 3, 4$ có $3 \cdot 2^3 = 24$ cách tô màu đúng. Trong $3 \cdot 2 \cdot 1 = 6$ cách trong số đó, các đỉnh $1$ và $4$ có cùng màu, vì khi đó đỉnh $3$ phải tránh hai màu khác nhau. Đỉnh $5$ có $2$ lựa chọn trong $6$ trường hợp này và $1$ lựa chọn trong $18$ trường hợp còn lại. Vậy có $12 + 18 = 30$ cách.
:::

::: solution exr:mcmc-metropolis-uniform
Mọi tỉ số đều bằng $1$, nên $P(x, y) = 1/\Delta$ với mỗi láng giềng $y$ và $P(x, x) = 1 - \deg(x)/\Delta$. Bước ngẫu nhiên đơn giản có $P(x, y) = 1/\deg(x)$ và phân phối dừng $\deg(x)/(2|E|)$. Hai xích trùng nhau khi $G$ chính quy.
:::

::: solution exr:mcmc-hardcore-p3
Theo thứ tự $\emptyset, \{1\}, \{2\}, \{3\}, \{1, 3\}$, ma trận bằng $\frac16$ nhân với các hàng $(3, 1, 1, 1, 0)$, $(1, 4, 0, 0, 1)$, $(1, 0, 5, 0, 0)$, $(1, 0, 0, 4, 1)$ và $(0, 1, 0, 1, 4)$. Nó đối xứng, nên phân phối đều thỏa mãn cân bằng chi tiết. Chương trình tìm được $t_{\mathrm{mix}}(\frac14) = 8$.
:::

::: solution exr:mcmc-two-states
Cân bằng chi tiết cho $\pi(0) \cdot 1 = \pi(1) \cdot \frac12$, nên $\pi = (\frac13, \frac23)$.
:::

::: solution exr:mcmc-threshold-values
$\lambda_c(3) = 2^2/1^3 = 4$ và $\lambda_c(4) = 3^3/2^4 = \frac{27}{16}$. Thừa số là $\frac{27}{16} \cdot 3 = \frac{81}{16}$.
:::

::: solution exr:mcmc-lean
So sánh hai vectơ theo từng thành phần. Mỗi thành phần là một tổng của hai tích, và với $p + q \ne 0$, đó là một đồng nhất thức trong trường. Mã được viết cho Lean 4.36.0 và Mathlib ở commit của [@mathlib2026].

```lean
import Mathlib

theorem two_state_stationary (p q : ℝ) (h : p + q ≠ 0) :
    Matrix.vecMul ![q / (p + q), p / (p + q)] !![1 - p, p; q, 1 - q] =
      ![q / (p + q), p / (p + q)] := by
  ext j
  fin_cases j <;> simp [Matrix.vecMul, dotProduct, Fin.sum_univ_two] <;> field_simp <;> ring
```
:::

::: solution exr:mcmc-cycle-count
Cho $a_n$ và $b_n$ đếm các cách tô màu đúng của đường đi $1, \dots, n$ mà hai đầu khác màu hoặc cùng màu. Khi đó $a_n + b_n = q(q - 1)^{n-1}$ và $b_n = a_{n-1}$, vì khi đó đỉnh $n$ có màu của $1$, màu này khác màu của $n - 1$. Khẳng định $a_n = (q - 1)^n + (-1)^n (q - 1)$ đúng với $n = 2$, và
$$
a_n = q (q - 1)^{n-1} - (q - 1)^{n-1} - (-1)^{n-1} (q - 1) = (q - 1)^n
    + (-1)^n (q - 1).
$$
Các cách tô màu đúng của $C_n$ là các cách tô màu đúng của đường đi mà hai đầu khác màu.
:::

::: solution exr:mcmc-few-colours

1. Mỗi đỉnh thấy $\Delta$ màu còn lại, nên $A_v(x) = \{x(v)\}$.
2. Cho đường đi là $v_1, \dots, v_n$, và giả sử khẳng định đúng với $n - 1$ đỉnh. Theo dõi các nước đi từ $x$ tới $y$ trên $v_1, \dots, v_{n-1}$. Trước khi một nước đi cho $v_{n-1}$ một màu $c$ mà $v_n$ đang có, cho $v_n$ màu thứ ba, khác $c$ và khác màu hiện tại của $v_{n-1}$. Cuối cùng cho $v_n$ màu $y(v_n)$, màu này khác $y(v_{n-1})$.
:::

::: solution exr:mcmc-outside

1. Chúng khác nhau tại các đỉnh $2$, $3$ và $4$. Một cạnh của $H$ giữa hai cách tô màu đúng là một nước đi của xích, và các nước đi giữ nguyên số vòng quấn, số này bằng $1$ với $ababc$ và bằng $-1$ với $acbac$.
2. Chứng minh dán các phép ghép cặp dọc theo một đường đi ngắn nhất của $H$, và nó so sánh $\mathbb{E} \rho$ với khoảng cách Hamming. Trên $[q]^V$, các đường đi này tồn tại và có độ dài Hamming. Bên trong $\Omega$, chúng có thể dài hơn, như với $ab$ và $ba$ trong @sec:mcmc-colourings, hoặc không tồn tại.
:::

::: solution exr:mcmc-knn

1. Các trạng thái là $\emptyset, \{1\}, \{2\}$, và $\pi$ là phân phối đều. Từ $\{1\}$, các phân phối tại các thời điểm $1, 2, 3$ là $(\frac14, \frac34, 0)$, $(\frac{5}{16}, \frac{10}{16}, \frac{1}{16})$ và $(\frac{21}{64}, \frac{35}{64}, \frac{8}{64})$, với các khoảng cách $\frac{5}{12}$, $\frac{7}{24} \approx 0.2917$ và $\frac{41}{192} \approx 0.2135$. Điểm xuất phát $\emptyset$ gần hơn. Vậy $t_{\mathrm{mix}}(\frac14) = 3$.
2. Ta cần $2^n - 1 > 10^6$, nên $n = 20$.
3. Đặt $u = (1 + \lambda)^n$, khi đó cận là $B = (1 + \lambda)(u - 1)/(2\lambda)$. Ta có $B \ge \frac12 u$ khi và chỉ khi $(1 + \lambda)(u - 1) \ge \lambda u$, tức là $u \ge 1 + \lambda$, và điều này đúng với $n \ge 1$.
:::

::: solution exr:mcmc-forward

1. Từ $(0, 1)$, cặp tiếp theo là $(1, u)$. Nếu $u = 1$, chúng gặp nhau tại $1$. Nếu không, cặp là $(1, 0)$, và cặp tiếp theo là $(u, 1)$. Vậy lần gặp nhau đầu tiên luôn ở tại $1$.
2. Ánh xạ $F^{0}_{-1}$ là hằng khi $U_{-1} = 1$, và xích tối giản và không tuần hoàn. @thm:mcmc-cftp cho phân phối $\pi$. Với `rand.NewPCG(2026, 96)` trong `TestNumbersTwoStates`, ghép cặp từ quá khứ cho $0$ trong một tỉ lệ $0.3329 \pm 0.0029$ của $10^5$ lần chạy, và phương pháp chạy tiến cho $1$ trong mọi lần chạy.
:::

::: solution exr:mcmc-compute

1. Chương trình `TestNumbersCycleMixing` tìm được $d(20) \approx 0.2601$ và $d(21) \approx 0.2435$, nên $t_{\mathrm{mix}}(\frac14) = 21$. Ở đây $q = 2\Delta$, nằm ngoài định lý.
2. Nó tìm được $13$, so với cận $45$.
3. Với `rand.NewPCG(2026, 95)`, chương trình `TestNumbersComputeSimulation` cho $0.5337 \pm 0.0031$, $0.3535 \pm 0.0030$ và $0.2382 \pm 0.0026$. Các giá trị chính xác là $0.5350$, $0.3539$ và $0.2379$, và giới hạn là $\frac15$.
:::

::: solution exr:mcmc-bipartite-monotone
Các tập $L$ và $R$ độc lập, và $R \preceq J \preceq L$ với mỗi $J$. Cho $I \preceq J$ và chọn $v$ và đồng xu. Chỉ $v$ có thể thay đổi. Cho $v \in L$. Khi ra ngửa, nếu $v$ không bị chặn trong $I$, thì nó không bị chặn trong $J$, vì các láng giềng của nó nằm trong $R$ và $J \cap R \subseteq I \cap R$. Vậy nếu $I$ nhận $v$, thì $J$ nhận $v$. Cho $v \in R$. Theo cùng cách, nếu $J$ nhận $v$, thì $I$ nhận $v$. Khi ra sấp, cả hai mất $v$. Trong mỗi trường hợp, các tập mới giữ thứ tự.
:::

::: solution exr:mcmc-metropolis-colouring
Phép hoán đổi là một song ánh của $[q]$, nên mỗi bản sao thực hiện một bước của xích. Nếu $w = v$, cả hai bản sao cùng chấp nhận hoặc cùng từ chối, và chúng trùng nhau khi $c \in A_v(x)$, với xác suất ít nhất $(q - \Delta)/q$. Nếu $w$ là một láng giềng của $v$ và $c \notin \{x(v), y(v)\}$, cả hai quyết định theo cùng một cách. Nếu $c = x(v)$, thì $x$ từ chối $x(v)$ và $y$ từ chối $y(v)$. Chỉ $c = y(v)$, với xác suất $\frac1q$, có thể làm chúng khác nhau tại $w$. Các $w$ khác cho cùng một bước. Vậy
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac{q - \Delta}{qn} + \frac{\Delta}{qn}
    = 1 - \frac{q - 2\Delta}{qn} .
$$
Xích thực hiện cùng các nước đi như động lực học Glauber, nên nó tối giản trên các cách tô màu đúng, và ma trận của nó đối xứng. @thm:mcmc-path-coupling với $D \le n$ cho cận cần chứng minh.
:::

::: solution exr:mcmc-cftp-time

1. Theo tính đơn điệu, $X_k \preceq Y_k$. Nếu chúng khác nhau, thì $h(Y_k) \ge h(X_k) + 1$. Vì $0 \le h \le \ell$, hiệu của các trung bình của $h$ dưới $P^k(\hat 1, \cdot)$ và $P^k(\hat 0, \cdot)$ không quá $\ell$ lần khoảng cách giữa chúng.
2. Theo @prop:mcmc-monotone, $T^{*} > t$ có nghĩa là $f_t \circ \dots \circ f_1$ không là hằng. Nếu khối $f_{k_1 + k_2} \circ \dots \circ f_{k_1 + 1}$ là hằng, thì toàn bộ ánh xạ cũng là hằng. Hai khối độc lập với nhau.
3. Theo @prop:mixt-submultiplicative, $\bar d(k) \le e^{-\lceil 1 + \ln \ell \rceil} \le 1/(e \ell)$, nên phần 1 cho $\mathbb{P}(T^{*} > k) \le 1/e$. Theo phần 2, $\mathbb{P}(T^{*} > jk) \le e^{-j}$, và $\mathbb{E} T^{*} = \sum_{t \ge 0} \mathbb{P}(T^{*} > t) \le k \sum_{j \ge 0} e^{-j} = k/(1 - 1/e) < 2k$.
:::

::: solution exr:mcmc-ising-high

1. $p_v = e^{\beta s}/(e^{\beta s} + e^{-\beta s}) = \frac12 (1 + \tanh \beta s)$. Một lần lật spin thay đổi $s$ một lượng $2$. Hàm $g(a) = \tanh(a + 2\beta) - \tanh a$ dương, tiến tới $0$ tại $\pm \infty$, và chỉ có $g' = 0$ tại nơi $|a + 2\beta| = |a|$, tức là tại $a = -\beta$. Vậy $g \le g(-\beta) = 2 \tanh \beta$, và $|p_w(\sigma) - p_w(\tau)| = \frac12 g(\beta s) \le \tanh \beta$ với $s$ là tổng nhỏ hơn.
2. Cho $\sigma$ và $\tau$ chỉ khác nhau tại $u$. Tại $w = u$, các bản sao trùng nhau. Tại một láng giềng $w$ của $u$, chúng khác nhau với xác suất $|p_w(\sigma) - p_w(\tau)| \le \tanh \beta$. Ở những nơi khác, chúng làm cùng một việc. Vậy $\mathbb{E} \rho \le 1 - (1 - \Delta \tanh \beta)/n$, và @thm:mcmc-path-coupling với $D = n$ cho cận cần chứng minh.
:::

::: solution exr:mcmc-star

1. Để đổi màu của tâm từ $a$ sang $b$, cho mỗi lá màu thứ ba, rồi cho tâm màu $b$. Sau đó cho các lá các màu đích của chúng.
2. Theo tính đối xứng của các màu, $\pi(A) = \frac13$. Tâm chỉ có thể rời màu $1$ nếu mọi lá có màu $2$ hoặc mọi lá có màu $3$. Trong $2$ trạng thái này, tâm được chọn với xác suất $\frac{1}{n+1}$ và đổi màu với xác suất $\frac12$. Vậy $Q(A, A^c) = 2 \cdot \frac{1}{3 \cdot 2^n} \cdot \frac{1}{2(n+1)}$, và $\Phi(A) = 1/((n + 1) 2^n)$. @prop:mixt-bottleneck cho cận cần chứng minh. Với $n = 2, 3, 4, 5$, các cận là $3, 8, 20, 48$, và `TestNumbersStar` tìm được các giá trị chính xác $13, 33, 81, 184$.
:::

::: solution exr:mcmc-trees

1. Phân phối đều là phân phối dừng với mỗi bước, nên cũng là phân phối dừng với các đồng hồ. Tô màu cây từ gốc xuống: mỗi con nhận một màu bất kỳ trong $k - 1$ màu khác màu của cha nó, một cách độc lập.
2. Chúng ta chứng minh khẳng định khi biết màu của $v$ lúc bắt đầu khoảng thời gian. Một đỉnh chỉ có thể đổi màu sau khi các con của nó tránh một màu, và một lá chỉ có thể đổi màu sau khi đồng hồ của nó reo. Vậy $v$ giữ màu của nó cho tới thời điểm đầu tiên mà các con của nó tránh một màu. Cho tới thời điểm đó, lần chạy trùng với lần chạy trong đó $v$ bị giữ cố định ở màu của nó lúc bắt đầu. Trong lần chạy đó, theo phần 1, cách tô màu bên dưới $v$ tại mỗi thời điểm có phân phối đều khi biết màu của $v$. Vậy việc lấy một màu $c$ khác màu của $v$ lúc bắt đầu là hợp lệ. Đồng hồ của một lá reo trong một khoảng thời gian có độ dài $T_0$ với xác suất $1 - e^{-T_0} < \frac{1}{10(k-1)}$. Lấy một mảnh $[t, t + T_{i-1})$. Cho $E_j$ là biến cố con $u_j$ có màu $c$ tại thời điểm $t$ và các con của $u_j$ không tránh màu nào trong mảnh đó. Với một lá $u_j$, phần thứ hai có nghĩa là đồng hồ của nó không reo trong mảnh đó. Trên $E_j$, con $u_j$ giữ màu $c$ trong toàn bộ mảnh, nên các con của $v$ tránh $c$ trong mảnh đó chỉ nếu không $E_j$ nào xảy ra. Con $u_j$ giữ màu của nó cho tới thời điểm đầu tiên mà các con của nó tránh một màu. Vậy $E_j$ chỉ phụ thuộc vào cách tô màu của cây con của $u_j$ tại thời điểm $t$ và vào các đồng hồ trong cây con này. Khi biết màu của $v$, phần 1 làm cho các cách tô màu này độc lập, và các đồng hồ rời nhau, nên $E_1, \dots, E_b$ độc lập. Theo phần 1, con $u_j$ có màu $c$ với xác suất $\frac{1}{k-1}$, và khi biết màu này, theo giả thiết quy nạp, các con của nó tránh một màu trong mảnh đó với xác suất không quá $\frac{1}{10(k-1)}$. Vậy $E_j$ có xác suất ít nhất $\frac{1}{k-1} - \frac{1}{10(k-1)}$, và biến cố không $E_j$ nào xảy ra có xác suất không quá $(1 - \frac{9}{10(k-1)})^b$. Xét cả $k - 1$ màu, một mảnh là xấu với xác suất không quá $(k - 1)(1 - \frac{9}{10(k-1)})^b$. Có nhiều nhất $2 T_i/T_{i-1} = 2\gamma$ mảnh, nên số trung bình các mảnh xấu không quá $\frac{1}{10(k-1)}$. Bất đẳng thức Markov kết thúc bước quy nạp.
3. Lấy trung bình trên điểm xuất phát đều: có một điểm xuất phát $\eta_0$ giữ màu của gốc cho tới $T_h$ với xác suất ít nhất $1 - \frac{1}{10(k-1)}$. Dưới $\pi$, gốc có màu này với xác suất $\frac1k$. Vậy $d(T_h) \ge 1 - \frac{1}{20} - \frac13 > \frac13$. Vì $n < b^{h+1}$ và $-\ln(1 - x) \ge x$, ta có $T_h \ge n^{\ln \gamma/\ln b}/(10 (k-1) \gamma)$, với $\ln \gamma \ge \frac{9b}{10(k-1)} - \ln(20 (k-1)^2)$. Nếu $\gamma \le 1$, thì $T_h \le T_0$, và gốc đổi màu trước $T_h$ chỉ nếu đồng hồ của nó reo, với xác suất nhỏ hơn $\frac{1}{10(k-1)}$.
:::
