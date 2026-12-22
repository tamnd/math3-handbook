---
title: "Các tích phân kỳ dị"
source: content/N13-harmonic-analysis/09-weights/06-hwt-singular.md
source_hash: "cd09775d"
translator: agent
reviewed_by: ""
---

Cho $T$ là một toán tử Calderón-Zygmund với các hằng số $A$ và $\delta$ và nhân $K$ (@def:hcz-operator), chẳng hạn biến đổi Hilbert. Toán tử $T$ có bị chặn trên $L^p(w)$ với $w \in A_p$ không? Các mảnh trong chứng minh của @thm:hcz-weak có trung bình bằng không đối với $dx$, chứ không phải đối với $w \, dx$. Vì vậy Coifman và Fefferman so sánh $T$ với $M$. Họ làm việc bên trong các hình lập phương nhỏ với độ đo $dx$, và @eq:hwt-a-infinity chuyển kết quả sang $w \, dx$.

## Bất đẳng thức lambda tốt

Ta làm việc với tích phân bị cắt cực đại $T^* f = \sup_{\varepsilon > 0} |T_\varepsilon f|$, ở đó $T_\varepsilon f(x) = \int_{|x - y| > \varepsilon} K(x, y) f(y) \, dy$ (@eq:hcz-maximal-truncation). Trong @fig:hwt-good-lambda ta vẽ các tập của bổ đề.

::: lemma lem:hwt-coifman-fefferman (Coifman-Fefferman) {lean="none: new; Mathlib has neither singular integrals nor classes of weights"}
Cho $w$ là một trọng $A_\infty$ với các hằng số $D \ge 1$ và $\theta > 0$ trong @eq:hwt-a-infinity. Có một hằng số $C_0$ chỉ phụ thuộc vào $n$ và $\delta$ sao cho với mọi $f \in L^1(\mathbb{R}^n)$, $\alpha > 0$ và $\gamma > 0$
$$ w(\{T^* f > 2\alpha, \ Mf \le \gamma \alpha\}) \le D \, (C_0 A \gamma)^\theta \, w(\{T^* f > \alpha\}) . $$ {#eq:hwt-good-lambda}
:::

::: figure fig:hwt-good-lambda {fig=n13-hwt-good-lambda width=0.95}
Các tập của @eq:hwt-good-lambda cho biến đổi Hilbert trên đường thẳng, với $f = 1$ trên $[-1, -\frac12]$ và trên $[\frac12, \frac32]$ (các khối xám), $\alpha = 0.3$ và $\gamma = 2$. Đường cong là $H^* f$. Các thanh bên dưới nó cho thấy $\{H^* f > \alpha\}$, $\{H^* f > 2 \alpha\}$ và phần của tập thứ hai mà trên đó $Mf \le \gamma \alpha$. Độ dài của chúng là $2.76$, $0.93$ và $0.54$.
:::

Ý tưởng là chia $U = \{T^* f > \alpha\}$ thành các hình lập phương $Q$ có một điểm $z \notin U$ ở gần. Phần của $f$ ở xa $Q$ cho gần như cùng một giá trị của $T^* f$ trên $Q$ như tại $z$, và ở đó giá trị này không quá $\alpha$. Vậy $T^* f > 2\alpha$ là do phần của $f$ ở gần $Q$. Phần này nhỏ trong $L^1$, vì $Mf \le \gamma \alpha$ tại một điểm nào đó trong $Q$.

::: proof
*Tập $U$.* Với $f \in L^1$ hàm $T_\varepsilon f$ liên tục. Thật vậy, khi $x' \to x$ điều kiện 3 của @def:hcz-kernel cho $K(x', y) \to K(x, y)$ với $y \ne x$. Các hàm dưới dấu tích phân bị chặn bởi $A \varepsilon^{-n} |f|$, và các hàm chỉ thị của $|x' - y| > \varepsilon$ hội tụ với $|x - y| \ne \varepsilon$. Vậy định lý hội tụ bị trội áp dụng được. Do đó $U$ mở, vì nó là hợp của các tập mở. Theo @eq:hcz-maximal-bounds, $|U| \le \frac{C A}{\alpha} \lVert f \rVert_1 < \infty$.

*Các hình lập phương.* Gọi $Q_1, Q_2, \dots$ là các hình lập phương nhị phân tối đại $Q$ với $3 \bar Q \subset U$. Chúng tồn tại vì $|U| < \infty$, chúng rời nhau, và hợp của chúng là $U$, vì $U$ mở. Nhờ tổng theo $j$ và @eq:hwt-a-infinity, chỉ cần chứng minh với mỗi $Q = Q_j$ rằng
$$ |\{x \in Q : T^* f(x) > 2 \alpha, \ Mf(x) \le \gamma \alpha\}| \le C_0 A \gamma \, |Q| . $$ {#eq:hwt-local-lambda}
Ta có thể giả sử tập ở vế trái có một điểm $x_0$. Ta cũng có thể giả sử $C_0 A \gamma < 1$, vì $D \ge 1$ và trong trường hợp còn lại cả hai cận là hiển nhiên.

*Một điểm ngoài $U$.* Đặt $\ell = \ell(Q)$. Cha $P$ của $Q$ có cạnh $2 \ell$, và $3 \bar P$ chứa một điểm $z \notin U$. Vậy $T^* f(z) \le \alpha$. Đặt $\rho = 4 \sqrt n \, \ell$. Khi đó $|x - z| \le \rho$ và $|x - x_0| \le \rho$ với mọi $x \in Q$. Đặt $f_1 = f 1_{B_{3\rho}(z)}$ và $f_2 = f - f_1$.

*Phần ở gần.* Vì $B_{3\rho}(z) \subseteq B_{4\rho}(x_0)$, ta có $\lVert f_1 \rVert_1 \le \omega_n (4\rho)^n \, Mf(x_0) \le C \gamma \alpha \, |Q|$. Vậy @eq:hcz-maximal-bounds cho
$$ \big|\big\{ T^* f_1 > \tfrac\alpha2 \big\}\big| \le \frac{2 C A}{\alpha} \lVert f_1 \rVert_1 \le C A \gamma \, |Q| . $$ {#eq:hwt-near}

*Phần ở xa.* Ta khẳng định rằng với một hằng số $C_1$ chỉ phụ thuộc vào $n$ và $\delta$
$$ T^* f_2(x) \le T^* f(z) + C_1 A \, Mf(x_0) \qquad (x \in Q) . $$ {#eq:hwt-far}
Cho $\varepsilon > 0$ và $\varepsilon' = \max(\varepsilon, 3 \rho)$. Khi đó $T_\varepsilon f_2(x)$ là tích phân của $K(x, y) f(y)$ trên $G = \{|x - y| > \varepsilon, \ |y - z| \ge 3 \rho\}$. Ta so sánh nó với $T_{\varepsilon'} f(z)$, tích phân của $K(z, y) f(y)$ trên $G' = \{|y - z| > \varepsilon'\}$.

Trên $G \cap G'$ ta có $|y - z| \ge 3 \rho > 2 |x - z|$. Vậy theo điều kiện 3 hiệu của các nhân không quá $A \rho^\delta |y - z|^{-n-\delta}$. Ta cắt $\{|y - z| \ge 3\rho\}$ thành các lớp vỏ $3 \cdot 2^i \rho \le |y - z| < 3 \cdot 2^{i+1} \rho$, $i \ge 0$. Mỗi lớp vỏ nằm trong hình cầu $B_{2^{i+3} \rho}(x_0)$. Vậy tích phân của $A \rho^\delta |y - z|^{-n-\delta} |f(y)|$ không quá
$$ \sum_{i=0}^\infty \frac{A \rho^\delta}{(2^i \rho)^{n + \delta}} \, \omega_n (2^{i+3} \rho)^n \, Mf(x_0) = 8^n \omega_n A \, Mf(x_0) \sum_{i=0}^\infty 2^{-i\delta} . $$

Còn lại các điểm $y$ nằm trong đúng một trong hai tập $G$ và $G'$. Nếu $\varepsilon < 2 \rho$, thì $|y - z| \ge 3 \rho$ cho $|x - y| \ge 2 \rho > \varepsilon$. Vậy $G$ và $G'$ khác nhau một mặt cầu, là một tập có độ đo không. Cho $\varepsilon \ge 2 \rho$. Với $y \in G' \setminus G$ ta có $|y - z| > \varepsilon$ và $|y - z| \le |x - y| + \rho \le \frac32 \varepsilon$. Với $y \in G \setminus G'$ ta có $|y - z| \ge |x - y| - \rho > \frac12 \varepsilon$ và $|y - z| \le \varepsilon' \le \frac32 \varepsilon$. Trong cả hai trường hợp $|y - z| \ge 3 \rho$, nên $|x - y| \ge \frac23 |y - z| \ge \frac13 \varepsilon$. Theo điều kiện 1 giá trị tuyệt đối của nhân không quá $A \big( \frac3\varepsilon \big)^n$. Các điểm này nằm trong $B_{2 \varepsilon}(x_0)$. Vậy chúng đóng góp không quá $6^n \omega_n A \, Mf(x_0)$.

Gộp lại, $|T_\varepsilon f_2(x)| \le |T_{\varepsilon'} f(z)| + C_1 A \, Mf(x_0)$. Lấy cận trên đúng theo $\varepsilon$ ta được @eq:hwt-far.

*Kết thúc.* Vế phải của @eq:hwt-far không quá $\alpha + C_1 A \gamma \alpha$. Cho $C_0 \ge 2 C_1$. Khi đó $C_1 A \gamma < \frac12$, và $T^* f_2 \le \frac32 \alpha$ trên $Q$. Vậy $T^* f(x) > 2 \alpha$ kéo theo $T^* f_1(x) > \frac\alpha2$, và @eq:hwt-near cho @eq:hwt-local-lambda nếu $C_0$ ít nhất bằng hằng số ở đó.
:::

## Cận cho các tích phân kỳ dị

::: theorem thm:hwt-singular (Tích phân kỳ dị với hàm trọng) {lean="none: new; Mathlib has neither singular integrals nor classes of weights"}
Cho $T$ là một toán tử Calderón-Zygmund với các hằng số $A$ và $\delta$. Cho $1 < p < \infty$ và $w \in A_p$. Có một hằng số $C$ chỉ phụ thuộc vào $n$, $p$, $\delta$, $A$ và một cận trên của $[w]_{A_p}$ sao cho với mọi hàm bị chặn $f$ có giá compact
$$ \lVert T^* f \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)} , \qquad \lVert Tf \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)} . $$ {#eq:hwt-singular}
Vậy $T$ có đúng một thác triển liên tục lên $L^p(w)$. Thác triển này trùng với $T$ trên $L^p(w) \cap L^2(\mathbb{R}^n)$.
:::

::: proof
Cho $f$ bị chặn và $f = 0$ ở ngoài $B_R(0)$.

*Một tích phân hữu hạn.* Với $|x| \ge 2R$ và $|y| < R$ ta có $\frac12 |x| \le |x - y| < 2 |x|$. Vậy $T^* f(x) \le A \big( \frac{2}{|x|} \big)^n \lVert f \rVert_1$ và $Mf(x) \ge \frac{\lVert f \rVert_1}{\omega_n (2 |x|)^n}$, và do đó ở đó $T^* f \le 4^n \omega_n A \, Mf$. Với $N > 0$ đặt $I_N = \int_0^N p \, \alpha^{p-1} \, w(\{T^* f > \alpha\}) \, d\alpha$. Phần của tập nằm trong $B_{2R}(0)$ đóng góp không quá $N^p \, w(B_{2R}(0)) < \infty$. Phần ở ngoài đóng góp không quá $(4^n \omega_n A)^p \int (Mf)^p \, w \, dx$, và số này hữu hạn theo @thm:hwt-muckenhoupt. Vậy $I_N < \infty$.

*Phép trừ.* Tập $\{T^* f > 2\alpha\}$ nằm trong hợp của tập trong @eq:hwt-good-lambda và $\{Mf > \gamma \alpha\}$. Ta nhân với $p \alpha^{p-1}$ và lấy tích phân trên $(0, N)$. Ở vế trái ta dùng phép thế $2 \alpha$:
$$ 2^{-p} I_{2N} \le D \, (C_0 A \gamma)^\theta I_N + \gamma^{-p} \int (Mf)^p \, w \, dx . $$
Chọn $\gamma$ với $D (C_0 A \gamma)^\theta = 2^{-p-1}$. Vì $I_N \le I_{2N} < \infty$, ta có thể trừ và được $I_{2N} \le 2^{p+1} \gamma^{-p} \int (Mf)^p \, w \, dx$. Cho $N \to \infty$. Theo @eq:hmx-layer-cake và @thm:hwt-muckenhoupt
$$ \int (T^* f)^p \, w \, dx \le 2^{p+1} \gamma^{-p} \int (Mf)^p \, w \, dx \le C \int |f|^p \, w \, dx . $$ {#eq:hwt-t-by-m}

*Từ $T^*$ sang $T$.* Ta chứng minh rằng hầu khắp nơi
$$ |Tf| \le T^* f + C A \, Mf + 2^{n/2} A \, |f| . $$ {#eq:hwt-t-by-truncation}
Cố định $x$ và $\varepsilon > 0$, và đặt $f_1 = f 1_{B_\varepsilon(x)}$ và $f_2 = f - f_1$. Theo @prop:hcz-kernel-formula, $Tf_2(y) = \int K(y, u) f_2(u) \, du$ với hầu hết mọi $y \in B_{\varepsilon/2}(x)$. Với $|y - x| < \frac\varepsilon2$ điều kiện 3 và tổng trên các lớp vỏ, như trong chứng minh trên, cho $|Tf_2(y) - T_\varepsilon f(x)| \le C A \, Mf(x)$. Vậy $|Tf(y)| \le T^* f(x) + C A \, Mf(x) + |Tf_1(y)|$ với hầu hết mọi $y \in B_{\varepsilon/2}(x)$. Ta lấy trung bình trên hình cầu này. Theo bất đẳng thức Cauchy-Schwarz và cận của $T$ trên $L^2$, trung bình của $|Tf_1|$ không quá $\big( \frac{1}{|B_{\varepsilon/2}|} \int |Tf_1|^2 \, dy \big)^{1/2} \le 2^{n/2} A \, \big( \frac{1}{|B_\varepsilon|} \int_{B_\varepsilon(x)} |f|^2 \, dy \big)^{1/2}$. Cho $\varepsilon \to 0$. Theo định lý vi phân Lebesgue cho $|Tf|$ và $|f|^2$ (@thm:ldiff-lebesgue-differentiation) ta được @eq:hwt-t-by-truncation với hầu hết mọi $x$. Vì $|f| \le Mf$ hầu khắp nơi, @eq:hwt-singular suy ra từ đó.

*Thác triển.* Cho $f \in L^p(w)$, và đặt $g_i = f$ ở nơi $|x| \le i$ và $|f(x)| \le i$, và $g_i = 0$ ở nơi khác. Theo định lý hội tụ bị trội $g_i \to f$ trong $L^p(w)$. Vậy các hàm bị chặn có giá compact trù mật, và toán tử tuyến tính $T$ có đúng một thác triển liên tục $\tilde T$. Nếu cũng có $f \in L^2$, thì $g_i \to f$ cả trong $L^2$. Vậy $Tg_i \to \tilde T f$ trong $L^p(w)$ và $Tg_i \to Tf$ trong $L^2$. Các dãy con hội tụ hầu khắp nơi, và $w \, dx$ và $dx$ có cùng các tập có độ đo không. Do đó $\tilde T f = Tf$ hầu khắp nơi.
:::

Bất đẳng thức thứ nhất của @eq:hwt-t-by-m đúng với mỗi trọng $A_\infty$.

Với biến đổi Hilbert điều kiện $A_p$ cũng là điều kiện cần.

::: proposition prop:hwt-necessary (Điều kiện cần với biến đổi Hilbert) {lean="none: new; Mathlib has no Hilbert transform"}
Cho $1 < p < \infty$, cho $w$ là một hàm trọng trên $\mathbb{R}$, và giả sử $\int |Hf|^p \, w \, dx \le B^p \int |f|^p \, w \, dx$ với mọi hàm bị chặn $f$ có giá compact. Khi đó $w \in A_p$ với $[w]_{A_p} \le (2\pi B)^{2p}$.
:::

Chứng minh là @exr:hwt-necessary. Nếu $f \ge 0$ triệt tiêu ở ngoài một khoảng $I$, thì nhân có một dấu trên một khoảng $J$ kề với nó, nên ở đó $|Hf|$ ít nhất bằng một bội của $f_I$. Về các phép biến đổi Riesz, xem @exr:hwt-riesz.

::: check chk:hwt-singular
1. Vì sao ta chứng minh @eq:hwt-good-lambda cho $T^*$ chứ không cho $T$?
2. Trong chứng minh của @thm:hwt-singular, ở đâu ta dùng $w \in A_p$, và ở đâu $w \in A_\infty$ là đủ?
3. Biến đổi $H$ có bị chặn trên $L^2(|x| \, dx)$ không?
:::
