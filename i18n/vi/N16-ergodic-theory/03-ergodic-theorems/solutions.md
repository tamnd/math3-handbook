---
title: "Lời giải"
source: content/N16-ergodic-theory/03-ergodic-theorems/solutions.md
source_hash: "0ed5fe31"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bkh-opening
1. Các chữ số của $\frac15 = \frac{3}{15}$ là $0011$ lặp lại, nên tỉ lệ dần tới $\frac12$.
2. Mỗi tập là bất biến, nên $\mathcal{I} = \mathcal{B}$ và $\mathbb{E}[f \mid \mathcal{I}] = f$. Thật vậy, $A_N f = f$ với mỗi $N$.
3. Các tập bất biến là các tập đo được đối xứng qua $\frac12$. Vậy $\mathbb{E}[f \mid \mathcal{I}](x) = \frac{f(x) + f(1 - x)}{2} = \frac{x^2 + (1 - x)^2}{2}$. Hàm này đối xứng, và nó có cùng tích phân như $f$ trên mỗi tập đối xứng.
:::

::: answer chk:bkh-mean
1. Nếu $Uf = f$, thì $f_0 = 0$ và $f_{n+1} = f_n$, nên $f = 0$. Do đó $H^U = \{0\}$, và $A_N f \to 0$ với mỗi $f \in \ell^2$.
2. Chứng minh dùng $\lVert U^*f \rVert \le \lVert f \rVert$. Ma trận đưa $(1, 0)$ tới chính nó. Ma trận liên hợp của nó có các hàng $(1, 0)$ và $(1, 1)$ và đưa $(1, 0)$ tới $(1, 1)$. Ma trận này không phải là một toán tử co, vì nó đưa $(0, 1)$ tới $(1, 1)$.
3. Có. Ta có $e_k(x + \alpha) = e^{2 \pi i k \alpha} e_k(x)$, và $e^{2 \pi i k \alpha} \ne 1$ vì $\alpha$ vô tỉ. Vậy $h = \frac{1}{e^{2 \pi i k \alpha} - 1} e_k$ thỏa mãn $h \circ R_\alpha - h = e_k$.
:::

::: answer chk:bkh-khinchin
1. Ta có $\mu(A) = \frac12$, và $\mu(A \cap T^{-n}A)$ là $\frac12$ với $n$ chẵn và $0$ với $n$ lẻ. Cận là $\frac14 - \frac18 = \frac18$, nên điều kiện đúng với các $n$ chẵn. Trung bình là $\frac14$. Ở đây nó bằng $\mu(A)^2$, và $T$ không ergodic trên $[0, 1)$, nhưng nó đổi chỗ $A$ với phần bù của nó.
2. Điều này cho một $n$ tốt trong $N$ số nguyên đầu tiên. Muốn có các khoảng hở bị chặn, ta cần một $n$ tốt trong mỗi khối $[M, M + N)$ với cùng một $N$ cho mọi $M$.
:::

::: answer chk:bkh-maximal
1. Điều này có thể xảy ra. Lấy phép quay $R_\alpha$ theo một số vô tỉ $\alpha \in (0, 1)$ và $f = \alpha - 1_{[1 - \alpha, 1)}$, nên $\int f \, d\mu = 0$. Theo @ex:bkh-interval $S_N f(x) = R_\alpha^N x - x$ với $x \in [0, 1)$. Quỹ đạo của $x$ trù mật, nên nó có một điểm lớn hơn $x$. Vậy $S_N f(x) > 0$ với một $N$ nào đó, và $E = X$. Hàm $f = 0$ không phải là một ví dụ, vì khi đó $E$ rỗng.
2. Hàm $M_N \circ T$ không âm, nên tích phân của nó trên $E_N$ nhiều nhất là tích phân của nó trên $X$. Tích phân này là $\int_X M_N \, d\mu$, vì $T$ bảo toàn $\mu$.
3. Với $\lambda \le \lVert f \rVert_1$, vì khi đó vế phải ít nhất là $1$.
:::

::: answer chk:bkh-pointwise
1. Các trung bình dọc theo một chu trình hội tụ tới trung bình của $f$ trên chu trình đó. Các tập trong $\mathcal{I}$ là các hợp của các chu trình.
2. Không. Nó dùng định lý ergodic cực đại, và nó cho giới hạn trong $L^1$ mà không cần giới hạn trong $L^2$.
3. Theo định nghĩa của kỳ vọng có điều kiện với tập $X \in \mathcal{I}$ ta có $\int f \, d\mu = \int \mathbb{E}[f \mid \mathcal{I}] \, d\mu = 0$. Giả thiết $f \ge 0$ không được dùng.
:::

::: answer chk:bkh-ergodic
1. Từ $11$ có tần suất $\frac14$. Ở các vị trí chẵn ta dùng ánh xạ $\sigma^2$. Đó là phép dịch Bernoulli trên các cặp ký hiệu, nên nó là ergodic. Tần suất trong các vị trí chẵn cũng là $\frac14$, và trong mọi vị trí là $\frac18$.
2. Tỉ lệ là $\int_0^{1/4} \rho \, dm = \frac2\pi \arcsin \sqrt{\tfrac14} = \frac13$.
3. Không. Trong cơ số $4$ các chữ số là $1, 1, 1, \dots$. Số này là $\frac13$, và một số hữu tỉ không chuẩn tắc trong bất kỳ cơ số nào.
:::

::: answer chk:bkh-kingman
1. Có, vì $\sqrt{m + n} \le \sqrt m + \sqrt n$. Giới hạn là $0$, và nó là cận dưới đúng, nhưng không $n$ nào có $\frac{a_n}{n} = 0$.
2. Lấy một hệ bất kỳ và các hằng số $g_n = n - n^2$. Khi đó $g_1 = 0$ và $g_{m+n} = g_m + g_n - 2mn \le g_m + g_n$. Ngoài ra $\frac{g_n}{n} = 1 - n \to -\infty$.
3. Ta có $\lambda = \lim_n \frac1n \log \lVert A^n \rVert$. Số này là $\log r$ với bán kính phổ $r$ của $A$, theo @thm:man-gelfand. Nếu $A$ lũy linh, thì $r = 0$ và $\lambda = -\infty$.
:::

::: answer chk:bkh-speed
1. Nhiều nhất là như $\frac1N$. Cả hai sóng đều là đối bờ trong $L^2$ (@chk:bkh-mean), nên $\lVert A_N f \rVert_2 \le \frac CN$. Theo @prop:bkh-best-rate $N \lVert A_N f \rVert_2$ không dần tới $0$.
2. Ở đây $f = e_1 \circ T - e_1$, và $S_N f = e_{2^N} - e_1$. Hai sóng này trực giao, nên $\lVert A_N f \rVert_2 = \frac{\sqrt2}{N}$.
3. Rất ít. Từ $\lvert S_N f \rvert \le 10^3$ với $N = 10^6$ và $\lvert f \rvert \le 1$ ta chỉ được $\lvert A_{10^7} f \rvert \le \frac{10^3 + 9 \cdot 10^6}{10^7} = 0.9001$.
:::

::: answer chk:bkh-computing
1. Không. Mọi tổng riêng là số nguyên có giá trị tuyệt đối nhiều nhất $10^{15} < 2^{53}$, và các số dấu phẩy động $64$ bit biểu diễn chúng một cách chính xác.
2. Mỗi $W$ là trực giao với $\lVert W \rVert = 1$, nên mỗi $r = 1$ và đầu ra là $0$, sai khác sai số làm tròn.
3. Nếu $c \lVert W \rVert \le \lVert W \rVert' \le C \lVert W \rVert$ với $c > 0$, thì hai đầu ra khác nhau nhiều nhất $\frac1N \max(\lvert \log c \rvert, \lvert \log C \rvert)$. Mọi chuẩn trên một không gian ma trận đều tương đương.
:::

## Lời giải

::: solution exr:bkh-permutation
Cho $p$ là độ dài của chu trình chứa $x$, và cho $c = \sum_{n=0}^{p-1} f(T^n x)$ là tổng trên chu trình đó. Với $N = qp + r$ và $0 \le r < p$ ta có $\lvert S_N f(x) - qc \rvert \le p \max \lvert f \rvert$. Chia cho $N$. Vì $\frac qN \to \frac1p$, giới hạn là $\frac cp$, tức trung bình của $f$ trên chu trình.
:::

::: solution exr:bkh-axis
Một phép quay theo $\varphi \in (0, 2\pi)$ chỉ cố định các điểm của trục. Vậy $H^U = \mathbb{R}u$ và $Pf = \langle u, f \rangle u$. Vectơ $h = f - Pf$ nằm trong mặt phẳng trực giao với $u$. Đồng nhất mặt phẳng này với $\mathbb{C}$ sao cho $U$ là phép nhân với $e^{i\varphi}$. Khi đó
$$ \lVert A_N f - Pf \rVert = \lVert A_N h \rVert = \frac{\lVert h \rVert}{N} \Big\lvert \frac{e^{iN\varphi} - 1}{e^{i\varphi} - 1} \Big\rvert = \frac{\lvert \sin (N\varphi/2) \rvert}{N \lvert \sin (\varphi/2) \rvert} \, \lVert f - Pf \rVert . $$
Sai số là $0$ nếu $N\varphi$ là một bội của $2\pi$. Trong mọi trường hợp nó nhiều nhất là $\frac{\lVert f - Pf \rVert}{N \lvert \sin (\varphi/2) \rvert}$.
:::

::: solution exr:bkh-no-limit
Cho chữ số thứ $n$ là $1$ nếu $(2j)! \le n < (2j + 1)!$ với một $j \ge 1$ nào đó, và là $0$ nếu không. Dãy này không kết thúc bằng toàn số một, nên đây là các chữ số của một số.

Trong $N = (2j + 1)! - 1$ chữ số đầu tiên có ít nhất $(2j + 1)! - (2j)!$ số một. Vậy tỉ lệ ít nhất là $1 - \frac{1}{2j + 1}$, và số này dần tới $1$. Trong $N = (2j)! - 1$ chữ số đầu tiên, mọi số một ở các vị trí trước $(2j - 1)!$. Vậy tỉ lệ nhiều nhất là $\frac{(2j - 1)!}{(2j)! - 1}$, và số này dần tới $0$.
:::

::: solution exr:bkh-third
Một tập $A$ là bất biến khi và chỉ khi $A + \frac13 = A$ trên đường tròn: $R_{1/3}^{-1}A = A - \frac13$. Vậy $\mathcal{I}$ gồm các tập Borel có chu kỳ $\frac13$. Ta khẳng định rằng
$$ \mathbb{E}[f \mid \mathcal{I}](x) = \frac{f(x) + f(x + \frac13) + f(x + \frac23)}{3} . $$
Vế phải là bất biến, nên nó đo được theo $\mathcal{I}$ theo @lem:bkh-invariant. Với $A \in \mathcal{I}$ mỗi số hạng trong ba số hạng có tích phân $\int_A f \, dm$ trên $A$, vì phép quay bảo toàn $m$ và $A$.

Với $f = e_k$ tổng là $\frac13 (1 + \omega^k + \omega^{2k}) e_k$ với $\omega = e^{2 \pi i / 3}$. Hàm này là $e_k$ nếu $3$ là ước của $k$, và là $0$ nếu không.
:::

::: solution exr:bkh-lp
Với $K > 0$ đặt $f_K = f$ ở những chỗ $\lvert f \rvert \le K$, và $f_K = 0$ ở những chỗ khác. Theo định lý hội tụ bị trội $\lVert f - f_K \rVert_p \to 0$ khi $K \to \infty$. Theo bất đẳng thức Minkowski và vì $T$ bảo toàn tích phân, $\lVert A_N(f - f_K) \rVert_p \le \lVert f - f_K \rVert_p$. Kỳ vọng có điều kiện cũng là một toán tử co của $L^p$. Với các hàm thực đây là @prop:cexp-contraction, còn với các hàm phức ta áp dụng nó cho cả hai phần và được thừa số nhiều nhất $2$. Vậy
$$ \lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_p \le 3 \lVert f - f_K \rVert_p + \lVert D_N \rVert_p , \qquad D_N = A_N f_K - \mathbb{E}[f_K \mid \mathcal{I}] . $$
Cố định $K$. Hàm $f_K$ bị chặn, nên $\lVert D_N \rVert_2 \to 0$ theo @thm:bkh-von-neumann. Nếu $p \le 2$, thì $\lVert D_N \rVert_p \le \lVert D_N \rVert_2$ trên một không gian xác suất. Nếu $p > 2$, ta dùng $\lvert D_N \rvert \le 4K$ và được $\int \lvert D_N \rvert^p \, d\mu \le (4K)^{p-2} \int \lvert D_N \rvert^2 \, d\mu \to 0$. Vậy giới hạn trên của vế trái nhiều nhất là $3 \lVert f - f_K \rVert_p$ với mỗi $K$, và nó là $0$. Trong một hệ ergodic, phần 4 của @lem:bkh-invariant cho giới hạn $\int f \, d\mu$.
:::

::: solution exr:bkh-zero
Theo @thm:bkh-birkhoff $\mathbb{E}[f \mid \mathcal{I}] = 0$ hầu khắp nơi. Vậy $\int f \, d\mu = 0$, và $f \ge 0$ cho $f = 0$ hầu khắp nơi.

Điều kiện $f$ khả tích là không cần thiết. Cho $f \ge 0$ đo được và $f_1 = \min(f, 1)$. Hàm này khả tích, và $0 \le A_N f_1 \le A_N f \to 0$. Vậy $f_1 = 0$ hầu khắp nơi, và khi đó $f = 0$ hầu khắp nơi.
:::

::: solution exr:bkh-next-term
Ta có $f(T^n x) = S_{n+1} f(x) - S_n f(x)$. Vậy
$$ \frac{f(T^n x)}{n} = \frac{n + 1}{n} A_{n+1} f(x) - A_n f(x) . $$
Theo @thm:bkh-birkhoff cả hai số hạng có cùng một giới hạn hữu hạn với hầu mọi $x$, và hiệu dần tới $0$.
:::

::: solution exr:bkh-infinite
Cho $K \ge 1$ là một số nguyên và $f_K = \min(f, K)$. Hàm này bị chặn, và hệ là ergodic. Vậy $A_N f \ge A_N f_K \to \int f_K \, d\mu$ bên ngoài một tập không $Z_K$. Bên ngoài tập không $\bigcup_K Z_K$ ta được $\liminf_N A_N f \ge \int f_K \, d\mu$ với mọi $K$. Theo định lý hội tụ đơn điệu, vế phải dần tới $\int f \, d\mu = \infty$.
:::

::: solution exr:bkh-every-base
Với mỗi $b \ge 2$ các số không chuẩn tắc trong cơ số $b$ tạo thành một tập không $Z_b$, theo @cor:bkh-normal. Có đếm được cơ số, nên $\bigcup_{b \ge 2} Z_b$ là một tập không. Mỗi số bên ngoài tập này là chuẩn tắc trong mọi cơ số.
:::

::: solution exr:bkh-past
Ánh xạ $T^{-1}$ bảo toàn $\mu$, vì $\mu(TA) = \mu(T^{-1}(TA)) = \mu(A)$. σ-đại số bất biến của nó là $\{ A : TA = A \}$. Nếu $TA = A$, thì $A = T^{-1}(TA) = T^{-1}A$, và nếu $T^{-1}A = A$, thì $TA = A$. Vậy cả hai ánh xạ có cùng một σ-đại số bất biến $\mathcal{I}$. Theo @thm:bkh-birkhoff cho $T$ và cho $T^{-1}$ cả hai giới hạn là $\mathbb{E}[f \mid \mathcal{I}]$ hầu khắp nơi.
:::

::: solution exr:bkh-transfer
Đặt $f^* = \mathbb{E}[f \mid \mathcal{I}]$. Các số hạng ở giữa của tổng triệt tiêu nhau, nên $A_N f = \frac1N (g \circ T^N - g)$ hầu khắp nơi, và theo @thm:bkh-birkhoff hàm này dần tới $f^*$ hầu khắp nơi. Cho $\varepsilon > 0$. Vì $T^N$ bảo toàn $\mu$,
$$ \mu \{ \lvert g \circ T^N \rvert > \varepsilon N \} = \mu \{ \lvert g \rvert > \varepsilon N \} \to 0 , $$
bởi vì $\lvert g \rvert$ hữu hạn khắp nơi. Vậy $\mu \{ \lvert A_N f \rvert > 2 \varepsilon \} \to 0$. Theo @prop:lsp-modes một giới hạn hầu khắp nơi là một giới hạn theo độ đo, nên $\mu \{ \lvert f^* \rvert > 3 \varepsilon \} \le \mu \{ \lvert f^* - A_N f \rvert > \varepsilon \} + \mu \{ \lvert A_N f \rvert > 2 \varepsilon \} \to 0$. Do đó $f^* = 0$ hầu khắp nơi, và $\int f \, d\mu = \int f^* \, d\mu = 0$.
:::

::: solution exr:bkh-differences
Đặt $h_k = \frac1k \sum_{i=1}^{k} 1_{T^{-n_i}A}$. Khi đó $\int h_k \, d\mu = \mu(A)$, và theo bất đẳng thức Cauchy-Schwarz $\int h_k^2 \, d\mu \ge \mu(A)^2$. Với $i < j$ ta có
$$ \mu(T^{-n_i}A \cap T^{-n_j}A) = \mu \big( T^{-n_i}(A \cap T^{-(n_j - n_i)}A) \big) = \mu(A \cap T^{-(n_j - n_i)}A) . $$
Giả sử mọi số này nhiều nhất là $c = \mu(A)^2 - \varepsilon$. Khi đó $c \ge 0$. Trong tổng kép cho $k^2 \int h_k^2 \, d\mu$, $k$ số hạng có $i = j$ nhiều nhất là $1$, nên
$$ \mu(A)^2 \le \int h_k^2 \, d\mu \le \frac1k + c = \frac1k + \mu(A)^2 - \varepsilon . $$
Điều này sai với $k > \frac1\varepsilon$.

Bây giờ cho $R$ là tập các $n \ge 1$ có @eq:bkh-khinchin, và giả sử $R$ không syndetic. Khi đó với mỗi $L$ có một khối gồm $L$ số nguyên dương liên tiếp nằm ngoài $R$. Cho $n_1 = 1$. Nếu $n_1 < \dots < n_j$ đã được chọn, hãy lấy $M \ge 1$ sao cho $M, M + 1, \dots, M + n_j$ nằm ngoài $R$, và đặt $n_{j+1} = M + n_j$. Các hiệu $n_{j+1} - n_i$ với $i \le j$ nằm trong khối này. Vậy không hiệu $n_j - n_i$ nào với $i < j$ thuộc $R$. Điều này mâu thuẫn với phần thứ nhất.
:::

::: solution exr:bkh-return-to-zero
Đặt $A = \{ x : S_n f(x) \ne 0 \text{ với mọi } n \ge 1 \}$. Cho $x \in X$, và cho $i < j$ là hai thời điểm có $T^i x \in A$ và $T^j x \in A$. Theo @eq:bkh-cocycle $S_j f(x) - S_i f(x) = S_{j-i} f(T^i x) \ne 0$. Vậy các số nguyên $S_i f(x)$ tại các thời điểm $i < N$ có $T^i x \in A$ đều khác nhau. Chúng nằm giữa $-m_N$ và $m_N$ với $m_N = \max_{n \le N} \lvert S_n f(x) \rvert$. Vậy
$$ S_N 1_A(x) \le 2 m_N + 1 . $$
Theo @thm:bkh-birkhoff và tính ergodic $\frac{S_n f(x)}{n} \to 0$ với hầu mọi $x$. Với một $x$ như vậy ta cũng có $\frac{m_N}{N} \to 0$: cho trước $\varepsilon > 0$, ta có $\lvert S_n f(x) \rvert \le \varepsilon n$ với mọi $n \ge n_0$, nên $m_N \le \varepsilon N + m_{n_0}$. Do đó $A_N 1_A \to 0$ hầu khắp nơi. Giới hạn là $\mu(A)$, nên $\mu(A) = 0$.

Khi đó $\bigcup_{k \ge 0} T^{-k}A$ là một tập không. Cho $x$ nằm ngoài tập này. Có một $n_1 \ge 1$ với $S_{n_1} f(x) = 0$. Vì $T^{n_1}x \notin A$, có một $m \ge 1$ với $S_m f(T^{n_1}x) = 0$, và $S_{n_1 + m} f(x) = S_{n_1} f(x) + S_m f(T^{n_1}x) = 0$. Theo cách này ta tìm được vô hạn thời điểm mà tổng bằng không. Tính ergodic chỉ được dùng cho $\frac{S_n f}{n} \to 0$.
:::

::: solution exr:bkh-zero-exponent
Gọi ma trận thứ nhất là $D$ và ma trận thứ hai là $J$. Khi đó $J^2$ là ma trận đơn vị và $D J = J D^{-1}$. Cho $\eta_k = 1$ nếu số thừa số $J$ trong $M_1, \dots, M_{k-1}$ là chẵn, và $\eta_k = -1$ nếu số đó là lẻ. Cho $B_k$ là biến cố $M_k = D$. Bằng quy nạp theo $n$,
$$ M_n \cdots M_1 = J^{s_n} D^{W_n} , \qquad W_n = \sum_{k=1}^{n} \eta_k 1_{B_k} , $$
trong đó $s_n$ là số thừa số $J$: một thừa số $D$ mới cho $D J^{s_n} D^{W_n} = J^{s_n} D^{W_n \pm 1}$ với dấu $\eta_{n+1}$. Ma trận $J$ bảo toàn chuẩn, và $D^w$ có các phần tử $2^w$ và $2^{-w}$ trên đường chéo. Vậy $\log \lVert M_n \cdots M_1 \rVert = \lvert W_n \rvert \log 2$.

Ta tính $\mathbb{E}[W_n^2]$. Các số hạng có $k = l$ có tổng $\frac n2$. Cho $k < l$ và cho $\tau_i = -1$ nếu $M_i = J$ và $\tau_i = 1$ nếu $M_i = D$. Khi đó $\eta_l = \eta_k \tau_k \tau_{k+1} \cdots \tau_{l-1}$, và $\tau_k = 1$ trên $B_k$. Vậy
$$ \mathbb{E}[\eta_k 1_{B_k} \eta_l 1_{B_l}] = \mathbb{E}[1_{B_k} \tau_{k+1} \cdots \tau_{l-1} 1_{B_l}] = \tfrac12 \cdot \mathbb{E}[\tau_{k+1}] \cdots \mathbb{E}[\tau_{l-1}] \cdot \tfrac12 . $$
Vì $\mathbb{E}[\tau_i] = 0$, giá trị này là $\frac14$ với $l = k + 1$ và $0$ với $l > k + 1$. Vậy $\mathbb{E}[W_n^2] = \frac n2 + 2 (n - 1) \frac14 = n - \frac12$.

Theo @eq:bkh-exponent-inf và bất đẳng thức Cauchy-Schwarz
$$ \lambda \le \frac1n \, \mathbb{E}\big[ \log \lVert M_n \cdots M_1 \rVert \big] = \frac{\log 2}{n} \, \mathbb{E}[\lvert W_n \rvert] \le \frac{\log 2}{\sqrt n} $$
với mỗi $n$. Vậy $\lambda \le 0$. Mọi chuẩn ít nhất là $1$, nên $\lambda \ge 0$. Một mình ma trận $D$ thì có số mũ $\log 2$.
:::

::: solution exr:bkh-no-rate
Đặt $c_j = 20^{-j}$. Ta chọn các số nguyên $k_1, k_2, \dots \ge 1$ và các thời điểm $N_1 < N_2 < \dots$ và đặt
$$ f = \sum_{j=1}^{\infty} c_j e_{k_j} . $$
Chuỗi này hội tụ đều với mỗi cách chọn. Vậy $f$ liên tục với $\int f \, dm = 0$, và $A_N f = \sum_j c_j A_N e_{k_j}$.

Giả sử $k_i$ và $N_i$ đã được chọn với $i < j$. Với $k \ne 0$ tổng cấp số nhân cho $\lvert A_N e_k(x) \rvert \le \frac{1}{N \lvert \sin \pi k \alpha \rvert}$ với mọi $x$. Vậy ta có thể chọn $N_j > N_{j-1}$ sao cho
$$ a_{N_j} \le \frac{c_j}{j} , \qquad \sum_{i < j} c_i \, \lvert A_{N_j} e_{k_i}(x) \rvert \le \frac{c_j}{10} \quad \text{với mọi } x . $$
Theo @thm:dirichlet-approximation có một $k_j \ge 1$ mà khoảng cách $\delta$ từ $k_j \alpha$ tới số nguyên gần nhất thỏa mãn $2 \pi N_j \delta \le \frac{1}{10}$. Với $0 \le n < N_j$ ta có $\lvert e_{k_j}(x + n\alpha) - e_{k_j}(x) \rvert \le 2 \pi n \delta \le \frac{1}{10}$. Vậy $\lvert A_{N_j} e_{k_j}(x) \rvert \ge \frac{9}{10}$ với mọi $x$.

Các số hạng về sau nhỏ: $\sum_{i > j} c_i = \frac{c_j}{19}$. Gộp lại, với mỗi $x$ và mỗi $j$,
$$ \lvert A_{N_j} f(x) \rvert \ge \Big( \frac{9}{10} - \frac{1}{10} - \frac{1}{19} \Big) c_j \ge \frac{c_j}{2} \ge \frac j2 \, a_{N_j} . $$
Vậy giới hạn trên là $\infty$ tại mỗi $x$. Với mỗi $x$, điều này cũng đúng cho phần thực hoặc cho phần ảo của $f$. @thm:bkh-krengel cho một hàm thực dùng được với hầu mọi $x$, và nó đúng cho mỗi ánh xạ ergodic khả nghịch của khoảng, miễn là ánh xạ ấy bảo toàn $m$.
:::

::: solution exr:bkh-wiener-wintner
*Bất đẳng thức.* Đặt $u_n = 0$ với $n < 0$ và với $n \ge N$, và đặt $s = \sum_n u_n$. Mỗi $u_n$ xuất hiện $H$ lần trong $\sum_m \sum_{h=0}^{H-1} u_{m-h}$, và tổng bên trong là $0$ trừ khi $0 \le m \le N + H - 2$. Theo bất đẳng thức Cauchy-Schwarz
$$ H^2 \lvert s \rvert^2 \le (N + H) \sum_m \Big\lvert \sum_{h=0}^{H-1} u_{m-h} \Big\rvert^2 \le (N + H) \bigg( H \sum_n \lvert u_n \rvert^2 + 2 \sum_{h=1}^{H-1} (H - h) \Big\lvert \sum_n u_{n+h} \overline{u_n} \Big\rvert \bigg) , $$
bởi vì một cặp chỉ số có hiệu $h$ xuất hiện trong $H - h$ tổng bên trong. Dùng $\sum_n \lvert u_n \rvert^2 \le N$ và $H - h \le H$, rồi chia cho $N^2 H^2$.

*Các sóng.* Cho $T$ là ánh xạ nhân đôi, $k \ne 0$ và $u_n = e^{2 \pi i n \theta} e_k(T^n x)$. Khi đó $u_{n+h} \overline{u_n} = e^{2 \pi i h \theta} \, e_{k(2^h - 1)}(T^n x)$. Giá trị tuyệt đối của $\sum_n u_{n+h} \overline{u_n}$ không phụ thuộc vào $\theta$. Theo @thm:bkh-birkhoff các trung bình của $e_{k(2^h - 1)}$ dần tới $0$ bên ngoài một tập không $Z_{k,h}$, với mỗi $h \ge 1$. Với $x$ bên ngoài $\bigcup_h Z_{k,h}$ bất đẳng thức cho
$$ \limsup_{N \to \infty} \ \sup_{\theta \in \mathbb{R}} \Big\lvert \frac1N \sum_{n=0}^{N-1} e^{2 \pi i n \theta} e_k(T^n x) \Big\rvert^2 \le \frac1H \quad \text{với mỗi } H , $$
nên các trung bình dần tới $0$ với mọi $\theta$. Với $k = 0$ các trung bình của $e^{2 \pi i n \theta}$ dần tới $1$ khi $\theta$ nguyên và tới $0$ với mỗi $\theta$ khác. Vậy có một tập không $Z$ sao cho các trung bình hội tụ với mọi $x \notin Z$, mọi $\theta$ và mọi đa thức lượng giác.

*Mọi hàm khả tích.* Các đa thức lượng giác trù mật trong $L^2(\mathbb{T})$ (@thm:hilb-trig-complete), và các hàm bị chặn trù mật trong $L^1(\mathbb{T})$. Vì $\lVert \cdot \rVert_1 \le \lVert \cdot \rVert_2$, có các đa thức lượng giác $p_j$ với $\lVert f - p_j \rVert_1 \le 4^{-j}$. Theo @cor:bkh-weak-bound cho $\lvert f - p_j \rvert$,
$$ m \Big\{ \sup_{N \ge 1} A_N \lvert f - p_j \rvert > 2^{-j} \Big\} \le 2^{-j} . $$
Theo @prop:mct-borel-cantelli hầu mọi $x$ chỉ thuộc hữu hạn tập trong các tập này. Cho $x \notin Z$ là một điểm như vậy và cho $\theta \in \mathbb{R}$. Với mọi $j$ lớn và mọi $N$, các trung bình của $e^{2 \pi i n \theta} f(T^n x)$ và của $e^{2 \pi i n \theta} p_j(T^n x)$ khác nhau nhiều nhất $2^{-j}$. Các trung bình thứ hai hội tụ khi $N \to \infty$. Vậy các trung bình thứ nhất là một dãy Cauchy, và chúng hội tụ. Tập các $x$ ngoại lệ không phụ thuộc vào $\theta$.
:::

::: solution exr:bkh-fibonacci-run
Gọi `TopExponent` của gói `averages` cho $100$ khối gồm $10^5$ bước với một bộ sinh ngẫu nhiên (PCG với hạt giống $(4, 16)$). Cho $l_1, \dots, l_{100}$ là các kết quả. Trung bình của chúng là $0.12395$. Độ lệch chuẩn của các $l_i$ chia cho $\sqrt{100}$ là sai số chuẩn, $0.000116$. Vậy có lẽ $\lambda$ nằm giữa $0.12372$ và $0.12418$, tức là trong phạm vi hai sai số chuẩn.

Giá trị đã biết $0.12398$ nằm trong phạm vi này, cao hơn $0.2$ sai số chuẩn so với trung bình. Ta không thể trông chờ điều này. Một phạm vi hai sai số chuẩn sai trong khoảng một trên hai mươi lần chạy. Nó sai với hạt giống $1$ của @sec:bkh-computing. Còn một sai số nữa, vì mỗi khối bắt đầu với ma trận đơn vị. Theo @eq:bkh-exponent-inf giá trị kỳ vọng của một khối ít nhất là $\lambda$, với chuẩn toán tử. Với $n$ bước, các cận của @ex:bkh-fibonacci cao hơn $\lambda$ khoảng $\frac{0.7}{n}$. Vậy độ chệch này khoảng $10^{-5}$. Chương trình lấy phần tử lớn nhất thay cho chuẩn toán tử. Điều này làm giảm một khối nhiều nhất $\frac{\log 2}{10^5} < 10^{-5}$. Cả hai sai số đều nhỏ so với sai số chuẩn.
:::

::: solution exr:bkh-lean
```lean
import Mathlib.Analysis.Subadditive

open Filter Topology

theorem fekete (a : ℕ → ℝ) (h0 : ∀ n, 0 ≤ a n)
    (h : ∀ m n, a (m + n) ≤ a m + a n) :
    ∃ l, Tendsto (fun n => a n / n) atTop (𝓝 l) := by
  have hs : Subadditive a := h
  have hb : BddBelow (Set.range fun n => a n / n) := by
    refine ⟨0, ?_⟩
    rintro _ ⟨n, rfl⟩
    exact div_nonneg (h0 n) n.cast_nonneg
  exact ⟨hs.lim, hs.tendsto_lim hb⟩
```

`Subadditive a` là bất đẳng thức với mọi $m, n$. Định lý `Subadditive.tendsto_lim` của Mathlib cần các số $\frac{a_n}{n}$ bị chặn dưới, và ở đây $0$ là một cận. Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
