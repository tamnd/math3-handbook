---
title: "Lời giải"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/solutions.md
source_hash: "f9b226db"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gcp-opening
1. Ta có $\max(X_1, X_2) = \frac12 (X_1 + X_2) + \frac12 \lvert X_1 - X_2 \rvert$, và $X_1 - X_2 \sim N(0, a^2)$. Vậy kỳ vọng là $\frac a2 \sqrt{2/\pi} = a/\sqrt{2\pi}$.
2. Kỳ vọng thứ nhất là $0$. Kỳ vọng thứ hai là $\mathbb{E} \lvert \langle g, t \rangle \rvert = \lvert t \rvert \sqrt{2/\pi}$.
:::

::: answer chk:gcp-interpolation
1. Với $f(x) = x^3$ ta được $\mathbb{E} g^4 = 3 \, \mathbb{E} g^2$, và $f(x) = x$ cho $\mathbb{E} g^2 = 1$. Vậy $\mathbb{E} g^4 = 3$.
2. Số $\mathbb{E} f(X)$ ít nhất bằng $\mathbb{E} f(Y)$. Ma trận $H$ gồm các đạo hàm cấp $2$ của $f$ nửa xác định dương, và $D = \Sigma^X - \Sigma^Y$ cũng vậy. Khi đó $\sum_{i,j} D_{ij} H_{ij} = \operatorname{tr}(D^{1/2} H D^{1/2}) \ge 0$, và $\phi' \ge 0$.
:::

::: answer chk:gcp-slepian
1. Các giả thiết của @thm:gcp-slepian được thỏa mãn, nên xác suất này ít nhất là $\mathbb{P}(Y_i \le \tau \text{ với mọi } i) = \Phi(\tau)^n$.
2. Ta có thể đổi chỗ $X$ và $Y$, nên trong @eq:gcp-slepian dấu bằng xảy ra với mọi $\tau_i$. Vậy hai phân phối bằng nhau. Kết quả này phù hợp với việc hai ma trận hiệp phương sai bằng nhau.
:::

::: answer chk:gcp-sudakov-fernique
1. Các biến $\frac a{\sqrt2} g_i$ có các khoảng cách bằng $a$. Vậy $\mathbb{E} \max_i X_i \le \frac a{\sqrt2} \mathbb{E} \max_i g_i$.
2. Khi viết $p_i$ thành $\sum_j p_i p_j$. Bước này biến các số hạng đường chéo $D_{ii} p_i$ thành các số hạng theo cặp, và chỉ còn lại các khoảng cách.
:::

::: answer chk:gcp-gordon
1. Các bảng $-X$ và $-Y$ thỏa mãn cùng các giả thiết, và $\min_i \max_j (-X_{ij}) = - \max_i \min_j X_{ij}$. Vậy $\mathbb{E} \max_i \min_j X_{ij} \ge \mathbb{E} \max_i \min_j Y_{ij}$.
2. Cho $X_{11} \sim N(0, \sigma^2)$ và $Y_{11} \sim N(0, \eta^2)$. Nếu $\sigma > \eta$ thì @eq:gcp-gordon-law sai với mọi $\tau > 0$. Nếu $\sigma < \eta$ thì bất đẳng thức này sai với mọi $\tau < 0$.
:::

::: answer chk:gcp-matrices
1. Hai cơ sở chính tắc. Các vectơ của chúng nằm trên các mặt cầu đơn vị, nên kỳ vọng của phần tử lớn nhất không vượt quá $\mathbb{E} \max_{j \le n} g_j + \mathbb{E} \max_{i \le m} h_i \le \sqrt{2 \log n} + \sqrt{2 \log m}$. Cận $\sqrt{2 \log(mn)}$ cho $mn$ biến độc lập tốt hơn cận này.
2. Chứng minh lấy giá trị lớn nhất trên cả hai mặt cầu và không bao giờ lấy giá trị nhỏ nhất. Ngoài ra, $s_1(G) = s_1(G^{\mathsf T})$, nên $m$ và $n$ có vai trò như nhau.
:::

::: answer chk:gcp-sudakov
1. Mọi khoảng cách bằng $\sqrt2$. Vậy một hình cầu bán kính $1$ chỉ chứa tâm của nó, và $N(T, d, 1) = \infty$.
2. Không. Hình cầu này chứa một dãy trực chuẩn vô hạn với các khoảng cách bằng $\sqrt2$. Theo @prop:rmn-packing, $N(B, \varepsilon) = \infty$ với $\varepsilon \le \frac1{\sqrt2}$.
:::

::: answer chk:gcp-width
1. Phép tịnh tiến theo $y$ cộng cùng một số $\langle g, y \rangle$ vào mọi biến, và số này có kỳ vọng $0$. Khi có giá trị tuyệt đối, ta không làm được bước này. Chẳng hạn, $\{0\}$ và $\{y\}$ cho $0$ và $\lvert y \rvert \sqrt{2/\pi}$.
2. Ta cần $a_m - 5 \ge \sqrt{2 \log 100} = 3.035$. Vì $a_{65} = 8.031$ và $a_{66} = 8.093$, điều kiện này được thỏa mãn với $m \ge 66$.
:::

::: answer chk:gcp-computing
1. Ta cần $K \ge 2 \log(200) \cdot 10^4$, tức là $K = 105967$ mẫu.
2. Kỳ vọng vẫn là $w(T)$, vì $\mathbb{E} \langle g, y \rangle = 0$. Nhưng khi đó cận sai số cần $\max_i \lvert t_i \rvert$ thay cho $r$. Với các điểm xa $0$, số hạng chung $\langle g, y \rangle$ gây ra một sai số cỡ $\lvert y \rvert / \sqrt K$.
:::

## Bài tập

::: solution exr:gcp-segment
Một hàm tuyến tính trên một đoạn thẳng đạt giá trị lớn nhất tại một đầu mút. Vậy cả hai tập có độ rộng $\mathbb{E} \max(\langle g, x \rangle, \langle g, y \rangle) = \lvert x - y \rvert/\sqrt{2\pi}$, theo câu trả lời đầu tiên ở trên.
:::

::: solution exr:gcp-opposite
Trong cả hai trường hợp, cận trên đúng là $\lvert \langle g, x \rangle \rvert$, có kỳ vọng $\lvert x \rvert \sqrt{2/\pi}$. Kết quả này phù hợp với @exr:gcp-segment với khoảng cách $2 \lvert x \rvert$.
:::

::: solution exr:gcp-two
Với $a \ge b$, vế phải là $\frac12(a + b) + \frac12(a - b) = a$, và vế phải đối xứng theo $a$ và $b$. Vì $g_1 - g_2 \sim N(0, 2)$, kỳ vọng của giá trị lớn nhất là $\frac12 \sqrt2 \sqrt{2/\pi} = 1/\sqrt\pi$.
:::

::: solution exr:gcp-sum
1. Ta có $\sup_{s, t} \langle g, s + t \rangle = \sup_s \langle g, s \rangle + \sup_t \langle g, t \rangle$, vì $s$ và $t$ thay đổi độc lập. Cả hai cận trên đúng lớn hơn $-\infty$, và được chặn dưới bởi các biến khả tích. Vậy kỳ vọng của tổng bằng tổng các kỳ vọng, kể cả khi các kỳ vọng là vô cực.
2. Tập này là tổng của các đoạn thẳng từ $-v_i$ đến $v_i$. Theo phần 1 và @exr:gcp-opposite, độ rộng là $\sqrt{2/\pi} \sum_i \lvert v_i \rvert$. Cơ sở chính tắc cho hình lập phương và độ rộng $n \sqrt{2/\pi}$.
:::

::: solution exr:gcp-parts
1. Các tích của $f$ và $f'$ với $\varphi$ và với $x \varphi$ khả tích, và $f(x) \varphi(x) \to 0$ khi $x \to \pm\infty$, vì $f$ và $f'$ tăng vừa phải. Vậy $\int x f(x) \varphi(x) \, dx = - \int f(x) \varphi'(x) \, dx = \int f'(x) \varphi(x) \, dx$.
2. Cố định mọi tọa độ của $g$ trừ tọa độ thứ $i$. Phần 1 đúng cho hàm của tọa độ này. Lấy tích phân theo các tọa độ khác. Mọi tích phân hội tụ tuyệt đối, vì các hàm tăng vừa phải, nên định lý Fubini (@thm:fub-fubini) cho khẳng định.
3. Đặt $A = \Sigma^{1/2}$ và $h(z) = f(Az)$. Vì $\lvert Az \rvert \le \lVert A \rVert \lvert z \rvert$, hàm $h$ và các đạo hàm $\partial_l h(z) = \sum_j A_{jl} \, \partial_j f(Az)$ của nó tăng vừa phải. Vectơ $X$ có cùng phân phối với $Ag$ (@prop:lind-gaussian-linear). Theo phần 2, ta có
$$ \mathbb{E} X_i f(X) = \sum_l A_{il} \, \mathbb{E} g_l h(g) = \sum_l \sum_j A_{il} A_{jl} \, \mathbb{E} \, \partial_j f(Ag) = \sum_j \Sigma_{ij} \, \mathbb{E} \, \partial_j f(X) , $$
vì $A A^{\mathsf T} = \Sigma$.
:::

::: solution exr:gcp-mean-length
1. Ta có $a_k a_{k+1} = 2 \, \Gamma(\frac k2 + 1)/\Gamma(\frac k2) = k$. Theo bất đẳng thức Jensen, $a_k^2 \le \mathbb{E} \lvert g^{(k)} \rvert^2 = k$. Thêm một tọa độ thì vectơ dài hơn, nên $a_{k-1} \le a_k$ và $a_k^2 \ge a_{k-1} a_k = k - 1$ với $k \ge 2$. Với $k = 1$, cận dưới là $0$.
2. Đặt $x = k - \frac12$ và $y = k + \frac12$. Khi đó $b_k = x + \frac1{8x}$, $b_{k+1} = y + \frac1{8y}$, $xy = k^2 - \frac14$ và $x^2 + y^2 = 2xy + 1$. Vậy
$$ b_k b_{k+1} = xy + \frac{x^2 + y^2}{8xy} + \frac1{64xy} = k^2 - \frac14 + \frac14 + \frac18 \cdot \frac1{xy} + \frac1{64xy} = k^2 + \frac9{64k^2 - 16} . $$
Do đó $q_k q_{k+1} = k^2/(b_k b_{k+1}) = \big( 1 + \frac9{k^2(64k^2 - 16)} \big)^{-1}$. Số này tăng theo $k$, nên $q_{k+1} q_{k+2} > q_k q_{k+1}$ và $q_{k+2} > q_k$. Theo phần 1, $a_k^2/k \to 1$, nên $q_k \to 1$. Một dãy tăng $q_k, q_{k+2}, q_{k+4}, \ldots$ có giới hạn $1$ thì mọi số hạng đều nhỏ hơn $1$. Vậy $a_k^2 < b_k$.
3. Theo phần 1, $a_{k+1} - a_k = (k - a_k^2)/a_k$. Số này lớn hơn $(k - b_k)/\sqrt{b_k}$. Với $x = k - \frac12$, ta có $k - b_k = \frac12 - \frac1{8x} = \frac{4x - 1}{8x}$. Mặt khác, $\sqrt{k+1} - \sqrt k = 1/(\sqrt{k+1} + \sqrt k)$ và $(\sqrt{k+1} + \sqrt k)^2 \ge 4k + 1 = 4x + 3$. Vậy chỉ cần chứng tỏ rằng $(4x - 1)^2 (4x + 3) \ge 64 x^2 b_k = 64x^3 + 8x$, tức là $16x^2 - 28x + 3 \ge 0$. Bất đẳng thức này đúng với $x \ge \frac52$, tức là với $k \ge 3$. Các số $\sqrt k - a_k$ với $k = 1, 2, 3$ là $0.202$, $0.161$ và $0.136$.
:::

::: solution exr:gcp-width-rules
1. Cận trên đúng trên một tập lớn hơn thì lớn hơn. Với mỗi $g$, hàm $t \mapsto \langle g, t \rangle$ liên tục, nên các cận trên đúng của hàm này trên $T$ và trên bao đóng bằng nhau. Với một tổ hợp lồi, $\sum_i \lambda_i \langle g, t_i \rangle \le \max_i \langle g, t_i \rangle$, nên bao lồi không cho giá trị nào lớn hơn.
2. Ta có $\sup_{t \in T} \langle g, Ut + y \rangle = \sup_{t \in T} \langle U^{\mathsf T} g, t \rangle + \langle g, y \rangle$. Vectơ $U^{\mathsf T} g$ có cùng phân phối với $g$, và $\mathbb{E} \langle g, y \rangle = 0$. Với $a \ge 0$, cận trên đúng trên $aT$ là $a \sup_T \langle g, t \rangle$, còn với $a < 0$ cận trên đúng là $\lvert a \rvert \sup_T \langle -g, t \rangle$, trong đó $-g$ có cùng phân phối với $g$.
3. Cận trên đúng theo $s$ và $t$ là $\sup_t \langle g, t \rangle + \sup_s \langle -g, s \rangle$. Cả hai số hạng có kỳ vọng $w(T)$.
4. Với hai điểm $s, t \in T$, ta có $w(T) \ge w(\{s, t\}) = \lvert s - t \rvert/\sqrt{2\pi}$ theo quy tắc 1 và @exr:gcp-segment. Lấy cận trên đúng theo $s$ và $t$. Theo quy tắc 3 và $\langle g, s - t \rangle \le \lvert g \rvert \Delta(T)$, ta có $w(T) \le \frac12 \Delta(T) \, \mathbb{E} \lvert g \rvert \le \frac{\sqrt n}2 \Delta(T)$.
5. Cho $g'$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$. Các quá trình $\langle g', \psi(t) \rangle$ và $\langle g, t \rangle$ trên $T$ có các mêtric chính tắc $\lvert \psi(s) - \psi(t) \rvert$ và $\lvert s - t \rvert$. Vậy khẳng định là @thm:gcp-sudakov-fernique.
:::

::: solution exr:gcp-sparse
1. Với một tập $J$ cố định, cận trên đúng của $\langle g, x \rangle$ trên các vectơ đơn vị có mọi tọa độ ngoài $J$ bằng $0$ là $\lvert g_J \rvert$. Một vectơ có ít hơn $s$ tọa độ khác $0$ cũng thuộc về một tập $J$ nào đó.
2. Với $0 < q \le 1$, công thức nhị thức cho $\binom ns q^s \le (1 + q)^n \le e^{nq}$. Đặt $q = s/n$, ta được cận cần chứng minh. Hàm $g \mapsto \lvert g_J \rvert$ là $1$-Lipschitz và có kỳ vọng $a_s \le \sqrt s$. Theo @thm:lsi-herbst, các biến $\lvert g_J \rvert - a_s$ thỏa mãn giả thiết của @prop:sgv-maximum với $\sigma = 1$. Vậy $w(T_s) \le a_s + \sqrt{2 \log \tbinom ns} \le \sqrt s + \sqrt{2 s \log(en/s)}$.
3. Vì $s \le n$, ta có $\log(en/s) \ge 1$ và $\sqrt s \le \sqrt{s \log(en/s)}$. Vậy có thể lấy $C = 1 + \sqrt2$.
:::

::: solution exr:gcp-cross-cover
1. Theo @thm:gcp-sudakov và phần 3 của @prop:gcp-width-table, $c \, \varepsilon \sqrt{\log N(K, \varepsilon)} \le \sqrt{2 \log(2n)}$, nên $\log N(K, \varepsilon) \le 2 \log(2n)/(c \varepsilon)^2$. Tập $\frac12 K$ có đường kính $1$ và $2n$ đỉnh, và $N(K, \varepsilon) = N(\frac12 K, \frac\varepsilon2)$. Vậy @lem:gcp-maurey cho $\log N(K, \varepsilon) \le \lceil 4/\varepsilon^2 \rceil \log(2n)$. Hai cận có cùng dạng.
2. Hai đỉnh khác nhau có khoảng cách ít nhất là $\sqrt2 \ge 2 \varepsilon$. Vậy @prop:rmn-packing cho $N(K, \varepsilon) \ge P(K, 2\varepsilon) \ge 2n$.
:::

::: solution exr:gcp-maurey
Cho $x = \sum_i \lambda_i v_i$ và cho $Z$ nhận giá trị $v_i$ với xác suất $\lambda_i$. Khi đó $\mathbb{E} Z = x$. Với một bản sao độc lập $Z'$, kỳ vọng của $\langle Z - x, Z' - x \rangle$ là $0$, nên $\mathbb{E} \lvert Z - Z' \rvert^2 = 2 \, \mathbb{E} \lvert Z - x \rvert^2$. Đường kính không vượt quá $1$, nên $\mathbb{E} \lvert Z - x \rvert^2 \le \frac12$. Đặt $k = \lceil 1/\varepsilon^2 \rceil$, và cho $Z_1, \ldots, Z_k$ là các bản sao độc lập của $Z$. Các số hạng hỗn hợp cũng có kỳ vọng $0$, nên
$$ \mathbb{E} \Big\lvert \frac1k \sum_{i=1}^k Z_i - x \Big\rvert^2 = \frac1k \, \mathbb{E} \lvert Z - x \rvert^2 \le \frac1{2k} \le \frac{\varepsilon^2}2 < \varepsilon^2 . $$
Vậy có một cách chọn $k$ đỉnh sao cho khoảng cách từ trung bình của chúng đến $x$ nhỏ hơn $\varepsilon$. Các trung bình của $k$ đỉnh là các điểm của $K$, và có nhiều nhất $V^k$ điểm như vậy. Các điểm này không phụ thuộc vào $x$, nên chúng là các tâm của một phủ của $K$.
:::

::: solution exr:gcp-variances
1. Với $n = 1$ thì không có điều kiện nào. Đặt $X_1 = 2 g_1$ và $Y_1 = g_1$. Khi đó $\mathbb{P}(X_1 \le \tau) < \mathbb{P}(Y_1 \le \tau)$ với $\tau > 0$. Với $n = 2$, đặt $X = (2g_1, 2g_2)$ và $Y = (g_1, g_2)$. Cả hai hiệp phương sai của cặp tọa độ bằng $0$, và các kỳ vọng của giá trị lớn nhất là $2/\sqrt\pi$ và $1/\sqrt\pi$.
2. Với $i \ne j$, ta có $\lVert X_i - X_j \rVert_{L^2}^2 = \mathbb{E} X_i^2 + \mathbb{E} X_j^2 - 2 \, \mathbb{E} X_i X_j \le \mathbb{E} Y_i^2 + \mathbb{E} Y_j^2 - 2 \, \mathbb{E} Y_i Y_j = \lVert Y_i - Y_j \rVert_{L^2}^2$. Vậy @thm:gcp-sudakov-fernique áp dụng được.
:::

::: solution exr:gcp-absolute
1. Bất đẳng thức thứ nhất đúng vì $a \le \lvert a \rvert$. Ta có $\sup_t \lvert \langle g, t \rangle \rvert = \max( \sup_t \langle g, t \rangle, \sup_t \langle -g, t \rangle )$. Nếu $0 \in T$ thì cả hai số không âm, nên số lớn hơn không vượt quá tổng của chúng. Tổng này có kỳ vọng $2 w(T)$.
2. Áp dụng phần 1 cho $T - t_0$, là tập có độ rộng $w(T)$, và dùng $\lvert \langle g, t \rangle \rvert \le \lvert \langle g, t - t_0 \rangle \rvert + \lvert \langle g, t_0 \rangle \rvert$.
3. Cho $T$ là đoạn thẳng từ $0$ đến $x \ne 0$. Khi đó $w(T) = \lvert x \rvert/\sqrt{2\pi}$, và $\overline w(T) = \mathbb{E} \lvert \langle g, x \rangle \rvert = \lvert x \rvert \sqrt{2/\pi} = 2 w(T)$.
:::

::: solution exr:gcp-chevet-norms
1. Lấy các mặt cầu đơn vị $T = S^{n-1}$ và $S = S^{m-1}$. Khi đó $r(T) = r(S) = 1$, và vế phải là $a_n + a_m \le \sqrt n + \sqrt m$.
2. Cột $j$ là $G e_j$, và độ dài của cột này là $\max_{\lvert y \rvert \le 1} \langle G e_j, y \rangle$. Cho $T$ là hình cầu đơn vị của $\ell^1$ trong $\mathbb{R}^n$ và $S$ là hình cầu đơn vị của $\mathbb{R}^m$. Cả hai tập chứa $0$, và $r(T) = r(S) = 1$. Vế phải là $\mathbb{E} \max_j \lvert g_j \rvert + a_m \le \sqrt{2 \log(2n)} + \sqrt m$. Cận trên đúng ở vế trái ít nhất bằng độ dài lớn nhất của một cột, vì $e_j \in T$.
3. Cả hai tập là các hình lập phương, với $r(T) = \sqrt n$ và $r(S) = \sqrt m$. Cận là $\sqrt m \, n \sqrt{2/\pi} + \sqrt n \, m \sqrt{2/\pi} = \sqrt{2/\pi} \, \sqrt{mn} \, (\sqrt n + \sqrt m)$.
:::

::: solution exr:gcp-polytope-volume
Tập $\frac12 K$ là bao lồi của $V$ điểm, và đường kính của tập này không vượt quá $1$. Với $\varepsilon > 0$, áp dụng @lem:gcp-maurey với $\frac\varepsilon2$ và $\lceil 4/\varepsilon^2 \rceil \le 4/\varepsilon^2 + 1$, ta thấy tập này nằm trong hợp của nhiều nhất $V^{4/\varepsilon^2 + 1}$ hình cầu bán kính $\frac\varepsilon2$. Vậy $K$ nằm trong hợp của cùng số lượng hình cầu bán kính $\varepsilon$, và
$$ \frac{\operatorname{vol}(K)}{\operatorname{vol}(B)} \le V^{4/\varepsilon^2 + 1} \varepsilon^n = \exp\Big( \frac{4 \log V}{\varepsilon^2} + \log V + n \log \varepsilon \Big) . $$
Chọn $\varepsilon = 4 \sqrt{(\log V)/n}$. Số hạng thứ nhất là $\frac n4$, và số hạng thứ hai không vượt quá $\frac n4$ theo giả thiết. Vậy vế phải không vượt quá $(\sqrt e \, \varepsilon)^n$, và đây là @eq:gcp-polytope-volume.
:::

::: solution exr:gcp-section
Đặt $T = \{ x \in S^{n-1} : \sum_i \lvert x_i \rvert \le 1/\rho \}$. Tập này đóng. Nếu $T$ khác rỗng thì $\rho T$ là một tập con của $K$, nên
$$ w(T) \le \frac1\rho \, w(K) \le \frac{\sqrt{2 \log(2n)}}\rho = \frac{a_m}2 . $$
Theo @thm:gcp-escape, $E$ không cắt $T$ với xác suất ít nhất là $1 - e^{-(a_m/2)^2/2} = 1 - e^{-a_m^2/8}$. Nếu $T$ rỗng thì khẳng định này là hiển nhiên. Giả sử $E$ không cắt $T$, và cho $x \in K \cap E$ với $x \ne 0$. Khi đó $x/\lvert x \rvert \in E$ không thuộc $T$, nên $\sum_i \lvert x_i \rvert > \lvert x \rvert/\rho$. Vế trái không vượt quá $1$, nên $\lvert x \rvert < \rho$.
:::

::: solution exr:gcp-dvoretzky
1. Tập $L$ là giao của các nửa không gian đóng, và $0 \in L$. Với $y \in L$, ta có $\lvert y \rvert^2 = \langle y, y \rangle \le \lVert y \rVert \le b \lvert y \rvert$, nên $\lvert y \rvert \le b$. Vậy $L$ đóng và bị chặn, tức là $L$ compact.
2. Dùng @lem:gcp-product cho ma trận $G$ kích thước $n \times k$, với $\lvert x \rvert = 1$, $x \in \mathbb{R}^k$ và $y \in L$. Ở đây $g \in \mathbb{R}^k$ và $h \in \mathbb{R}^n$, nên $A_{xy} = \langle Gx, y \rangle + \lvert y \rvert \gamma$ và $B_{xy} = \lvert y \rvert \langle g, x \rangle + \langle h, y \rangle$. Như trong chứng minh của @thm:gcp-chevet, ta có
$$ \mathbb{E} \max_x \lVert Gx \rVert \le \mathbb{E} \max_{x, y} B_{xy} \le \mathbb{E} ( b \lvert g \rvert + \lVert h \rVert ) \le b \sqrt k + M . $$
Với giá trị nhỏ nhất, dùng @thm:gcp-gordon cho các tập hữu hạn rồi lấy giới hạn như trong chứng minh của @thm:gcp-gaussian-matrix, ta được $\mathbb{E} \min_x \max_y B_{xy} \le \mathbb{E} \min_x \max_y A_{xy}$. Vế phải không vượt quá $\mathbb{E} \min_x \lVert Gx \rVert + b \, \mathbb{E} \max(\gamma, 0) = \mathbb{E} \min_x \lVert Gx \rVert + b/\sqrt{2\pi}$. Ở vế trái, lấy $y$ thỏa mãn $\langle h, y \rangle = \lVert h \rVert$. Khi đó $B_{xy} \ge \lVert h \rVert - b \lvert g \rvert$ với mọi $x$, nên vế trái ít nhất là $M - b \sqrt k$. Vì $1/\sqrt{2\pi} < 1 \le \sqrt k$, ta được khẳng định.
3. Các hàm $G \mapsto \min_x \lVert Gx \rVert$ và $G \mapsto \max_x \lVert Gx \rVert$ là $b$-Lipschitz, vì $\big\lvert \lVert Gx \rVert - \lVert G'x \rVert \big\rvert \le b \lvert (G - G')x \rvert \le b \lVert G - G' \rVert_F$. Theo @thm:lsi-herbst với độ lệch $b \sqrt k$, ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-k/2}$, ta có
$$ (1 - \varepsilon) M \le M - 3b \sqrt k \le \lVert Gx \rVert \le M + 2b \sqrt k \le (1 + \varepsilon) M \qquad (\lvert x \rvert = 1) . $$
Ngoài ra, $M \le b \, \mathbb{E} \lvert g \rvert \le b \sqrt n$, nên $\sqrt k \le \frac\varepsilon3 \sqrt n$ và $k \le n$. Theo @thm:gcp-gaussian-matrix với $\tau = \sqrt k$, ta có $(1 - \varepsilon) \sqrt n \le \lvert Gx \rvert \le (1 + \varepsilon) \sqrt n$ với mọi vectơ đơn vị $x$, ngoại trừ một biến cố có xác suất không vượt quá $2 e^{-k/2}$. Vì $4 e^{-3/2} < 1$, có một ma trận $G$ có cả hai tính chất. Ảnh $E$ của $G$ có số chiều $k$. Với $z = Gx \in E$, lấy các bất đẳng thức của $\lVert Gx \rVert$ chia cho các bất đẳng thức của $\lvert Gx \rvert$.
4. Ta có $\sum_i \lvert x_i \rvert \le \sqrt n \lvert x \rvert$, nên $b = \sqrt n$, và $M = n \sqrt{2/\pi}$. Vậy được phép lấy $k \le \frac{2}{9\pi} \varepsilon^2 n$. Số chiều của các lát cắt tròn tỉ lệ với $n$.
:::

::: solution exr:gcp-compute
1. Phương sai của $\sum_i X_i$ là $n + n(n-1) \rho \ge 0$, nên $\rho \ge -\frac1{n-1} = -\frac19$, và $\rho \le 1$. Với $\rho$ như vậy, đặt $\bar g = \frac1n \sum_i g_i$ và
$$ X_i = \sqrt{1 - \rho} \, (g_i - \bar g) + \sqrt{\tfrac{1 + (n-1)\rho}n} \; g_0 . $$
Các phương sai là $(1 - \rho)(1 - \frac1n) + \frac{1 + (n-1)\rho}n = 1$, và các hiệp phương sai là $-\frac{1-\rho}n + \frac{1 + (n-1)\rho}n = \rho$. Vì $\bar g$ và $g_0$ có kỳ vọng $0$ và không phụ thuộc vào $i$, kỳ vọng của giá trị lớn nhất là $\sqrt{1 - \rho} \; \mathbb{E} \max_i g_i$.
2. Công thức cho $1.622$, $1.539$, $1.333$, $1.088$, $0.769$ và $0$. Giá trị lớn nhất có phương sai không vượt quá $1$ (@thm:lsi-poincare), nên độ lệch chuẩn của trung bình của $100000$ mẫu không vượt quá $0.0032$. Một lần chạy cho các ước lượng $1.624$, $1.544$, $1.326$, $1.091$, $0.770$ và $0.002$.
:::

::: solution exr:gcp-lean-smooth
Số $M$ là một trong các $x_i$, nên tổng ít nhất là $e^{\beta M}$, và mỗi số hạng không vượt quá $e^{\beta M}$. Lôgarit giữ nguyên các bất đẳng thức này.

```lean
example {n : ℕ} (x : Fin n → ℝ) (β M : ℝ) (hβ : 0 < β)
    (hM : IsGreatest (Set.range x) M) :
    M ≤ 1 / β * Real.log (∑ i, Real.exp (β * x i)) ∧
      1 / β * Real.log (∑ i, Real.exp (β * x i)) ≤ M + Real.log n / β := by
  obtain ⟨⟨k, hk⟩, h⟩ := hM
  have hx : ∀ i, x i ≤ M := fun i => h ⟨i, rfl⟩
  have hn : (0 : ℝ) < n := by exact_mod_cast k.pos
  have h1 : Real.exp (β * M) ≤ ∑ i, Real.exp (β * x i) := by
    rw [← hk]
    exact Finset.single_le_sum (f := fun i => Real.exp (β * x i))
      (fun i _ => (Real.exp_pos _).le) (Finset.mem_univ k)
  have h2 : ∑ i, Real.exp (β * x i) ≤ n * Real.exp (β * M) := by
    calc ∑ i, Real.exp (β * x i) ≤ ∑ _i : Fin n, Real.exp (β * M) :=
          Finset.sum_le_sum fun i _ =>
            Real.exp_le_exp.2 (mul_le_mul_of_nonneg_left (hx i) hβ.le)
      _ = n * Real.exp (β * M) := by simp
  have h3 : β * M ≤ Real.log (∑ i, Real.exp (β * x i)) := by
    rw [← Real.log_exp (β * M)]
    exact Real.log_le_log (Real.exp_pos _) h1
  have h4 : Real.log (∑ i, Real.exp (β * x i)) ≤ Real.log n + β * M := by
    rw [← Real.log_exp (β * M), ← Real.log_mul hn.ne' (Real.exp_pos _).ne']
    exact Real.log_le_log ((Real.exp_pos _).trans_le h1) h2
  constructor
  · rw [one_div, ← div_eq_inv_mul, le_div_iff₀ hβ]; linarith
  · rw [one_div, ← div_eq_inv_mul, div_le_iff₀ hβ, add_mul,
      div_mul_cancel₀ _ hβ.ne']; linarith
```
:::
