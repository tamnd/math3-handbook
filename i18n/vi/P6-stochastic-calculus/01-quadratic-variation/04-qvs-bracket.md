---
title: Móc của một martingale địa phương liên tục
source: content/P6-stochastic-calculus/01-quadratic-variation/04-qvs-bracket.md
source_hash: "ba5fc114"
translator: agent
reviewed_by: ""
---

Với một phân hoạch $\pi$ cho bởi $0 = t_0 < t_1 < \cdots < t_m$ và một quá trình $M$, đặt
$$ Q_s(M, \pi) = \sum_{k=1}^m \big( M_{t_k \wedge s} - M_{t_{k-1} \wedge s} \big)^2 , $$ {#eq:qvs-sums-process}
là tổng bình phương các số gia dọc theo $\pi$ cho đến thời điểm $s$. Với $s = t_m$, nó là $Q(M, \pi)$ của @eq:qvs-sums. Xét như một hàm của $s$, nó là một quá trình thích nghi liên tục khi $M$ là một quá trình như vậy.

::: theorem thm:qvs-bracket (Định lý về móc)
Cho $M$ là một martingale địa phương liên tục.

1. Có đúng một quá trình tăng, thích nghi, liên tục $\langle M \rangle$ với $\langle M \rangle_0 = 0$ sao cho $M^2 - \langle M \rangle$ là một martingale địa phương liên tục.
2. Với mỗi $t$ và mỗi dãy phân hoạch $\pi_n$ của $[0, t]$ có đường kính dần tới $0$,
$$ \sup_{s \le t} \big\lvert Q_s(M, \pi_n) - \langle M \rangle_s \big\rvert \to 0 \quad \text{theo xác suất.} $$ {#eq:qvs-bracket-limit}
3. Nếu $M$ là một martingale bị chặn, thì $M^2 - \langle M \rangle$ là một martingale, và sự hội tụ trong @eq:qvs-bracket-limit đúng trong $L^2$.
:::

Quá trình $\langle M \rangle$ là **quá trình biến phân bậc hai** của $M$, gọi ngắn là móc của $M$.

::: proof
*Tính duy nhất.* Nếu cả $A$ và $A'$ đều có các tính chất trong phần 1, thì $A - A' = (M^2 - A') - (M^2 - A)$ là một martingale địa phương liên tục. Nó cũng là một quá trình có biến phân hữu hạn, vì là hiệu của hai quá trình tăng, và giá trị của nó tại thời điểm $0$ là $0$. Theo @thm:qvs-fv-constant, $A = A'$.

*Bước 1: một martingale bị chặn với $M_0 = 0$.* Cho $\lvert M_t \rvert \le C$ với mọi $t$, và cố định $K > 0$. Với một phân hoạch $\pi$ của $[0, K]$ có các điểm chia $t_k$, đặt $\Delta_k = M_{t_k} - M_{t_{k-1}}$ và
$$ X^\pi_s = \sum_{k=1}^m M_{t_{k-1}} \big( M_{t_k \wedge s} - M_{t_{k-1} \wedge s} \big), \qquad 0 \le s \le K . $$
Mỗi số hạng là một biến bị chặn, $\mathcal{F}_{t_{k-1}}$-đo được, nhân với số gia của martingale $M$ trên $[t_{k-1}, t_k] \cap [0, s]$, nên theo quy tắc tháp $X^\pi$ là một martingale liên tục trên $[0, K]$. Đẳng thức $b^2 - a^2 = 2a(b - a) + (b - a)^2$, áp dụng cho từng số hạng của $M_s^2 = \sum_k (M_{t_k \wedge s}^2 - M_{t_{k-1} \wedge s}^2)$, cho
$$ M_s^2 = 2 X^\pi_s + Q_s(M, \pi) . $$ {#eq:qvs-square-split}
Với $j < k$, biến $\Delta_j$ là $\mathcal{F}_{t_{k-1}}$-đo được và $\mathbb{E}[\Delta_k \mid \mathcal{F}_{t_{k-1}}] = 0$. Vậy các số gia trực giao với nhau, và ta còn có $\mathbb{E}\big[\sum_{k > j} \Delta_k^2 \bigm| \mathcal{F}_{t_j}\big] = \mathbb{E}[(M_K - M_{t_j})^2 \mid \mathcal{F}_{t_j}] \le 4C^2$.

Trước hết ta tìm cận cho $Q = Q_K(M, \pi)$ trong $L^2$. Viết $Q^2 = \sum_k \Delta_k^4 + 2 \sum_j \Delta_j^2 \sum_{k > j} \Delta_k^2$. Lấy kỳ vọng có điều kiện theo $\mathcal{F}_{t_j}$ trong số hạng thứ $j$ của tổng thứ hai, ta được nhiều nhất $4C^2 \Delta_j^2$, và $\Delta_k^4 \le 4C^2 \Delta_k^2$. Vì $\mathbb{E}[\sum_k \Delta_k^2] = \mathbb{E}[M_K^2] \le C^2$,
$$ \mathbb{E}[Q_K(M, \pi)^2] \le 4C^4 + 8C^4 = 12 C^4 . $$ {#eq:qvs-q-bound}

Bây giờ cho $\pi$ và $\pi'$ là hai phân hoạch của $[0, K]$, và gọi $s_0 < s_1 < \cdots < s_r$ là các điểm của $\pi \cup \pi'$. Với mỗi $j$, gọi $a_j$ là điểm lớn nhất của $\pi$ và $a'_j$ là điểm lớn nhất của $\pi'$ không vượt quá $s_{j-1}$. Mỗi đoạn của $\pi$ là một hợp của các đoạn $(s_{j-1}, s_j]$, nên
$$ X^\pi_s - X^{\pi'}_s = \sum_{j=1}^r \big( M_{a_j} - M_{a'_j} \big) \big( M_{s_j \wedge s} - M_{s_{j-1} \wedge s} \big) . $$
Đây là một martingale cùng loại, với các số hạng trực giao. Bất đẳng thức Doob với $p = 2$ (@prop:ctm-doob), tính trực giao, bất đẳng thức Cauchy-Schwarz và @eq:qvs-q-bound áp dụng cho phân hoạch $\pi \cup \pi'$ cho ta
$$ \mathbb{E}\Big[\sup_{s \le K} \lvert X^\pi_s - X^{\pi'}_s \rvert^2\Big] \le 4 \, \mathbb{E}\big[ D \, Q_K(M, \pi \cup \pi') \big] \le 4 \sqrt{12} \, C^2 \, \big(\mathbb{E}[D^2]\big)^{1/2} , $$
trong đó $D = \max_j (M_{a_j} - M_{a'_j})^2$. Vì $\lvert a_j - a'_j \rvert \le \lvert \pi \rvert + \lvert \pi' \rvert$, tính liên tục đều của các quỹ đạo trên $[0, K]$ cho $D \to 0$ khi $\lvert \pi \rvert + \lvert \pi' \rvert \to 0$. Do $D \le 4C^2$, định lý hội tụ bị trội cho $\mathbb{E}[D^2] \to 0$.

Vậy với các phân hoạch $\pi_n$ của $[0, K]$ có đường kính dần tới $0$, các martingale $X^{\pi_n}$ tạo thành một dãy Cauchy đối với chuẩn $\lVert X \rVert = (\mathbb{E} \sup_{s \le K} \lvert X_s \rvert^2)^{1/2}$. Chọn $n_1 < n_2 < \cdots$ với $\lVert X^{\pi_{n_{i+1}}} - X^{\pi_{n_i}} \rVert \le 2^{-i}$. Khi đó $\mathbb{E} \sum_i \sup_{s \le K} \lvert X^{\pi_{n_{i+1}}}_s - X^{\pi_{n_i}}_s \rvert < \infty$, nên hầu chắc chắn $X^{\pi_{n_i}}$ hội tụ đều trên $[0, K]$. Giới hạn $Y$ của nó (đặt bằng $0$ trên tập có độ đo không mà ở đó sự hội tụ không xảy ra) liên tục và thích nghi, nhờ các điều kiện thông thường, và theo bổ đề Fatou $\lVert X^{\pi_n} - Y \rVert \to 0$. Với $s < t \le K$, $X^{\pi_n}_t \to Y_t$ và $X^{\pi_n}_s \to Y_s$ trong $L^2$, và kỳ vọng có điều kiện liên tục trên $L^2$, nên $Y$ là một martingale trên $[0, K]$. Hai dãy phân hoạch cho cùng một $Y$, vì dãy lấy xen kẽ các phần tử của hai dãy cũng là một dãy có đường kính dần tới $0$.

Đặt $A_s = M_s^2 - 2Y_s$ với $s \le K$. Nó liên tục, thích nghi và thỏa mãn $A_0 = 0$; $M^2 - A = 2Y$ là một martingale trên $[0, K]$, và theo @eq:qvs-square-split $\mathbb{E} \sup_{s \le K} \lvert Q_s(M, \pi_n) - A_s \rvert^2 \to 0$. Lấy $\pi_n$ với các điểm $jK 2^{-n}$. Nếu $s < t$ là các điểm của $\pi_m$, thì chúng là các điểm của $\pi_n$ với $n \ge m$, và $Q_t(M, \pi_n) - Q_s(M, \pi_n)$ là một tổng các bình phương, nên $A_t \ge A_s$ hầu chắc chắn. Điều này đúng đồng thời với mọi $s, t$ như vậy, và do tính liên tục $A$ tăng trên $[0, K]$ hầu chắc chắn; trên tập có độ đo không mà ở đó điều này sai, ta đặt $A = 0$.

Nếu $K < K'$ và $\pi$ là một phân hoạch của $[0, K']$ có $K$ là một điểm chia, thì $Q_s(M, \pi)$ với $s \le K$ chỉ phụ thuộc vào các điểm cho đến $K$, và các điểm này tạo thành một phân hoạch của $[0, K]$. Vậy các quá trình được dựng trên $[0, K]$ và trên $[0, K']$ trùng nhau trên $[0, K]$, và chúng xác định một quá trình tăng, thích nghi, liên tục $A$ trên $[0, \infty)$ với $M^2 - A$ là một martingale. Gọi quá trình này là $\langle M \rangle$; theo tính duy nhất đã chứng minh ở đầu chứng minh này, nó là quá trình duy nhất có các tính chất ấy. Một phân hoạch của $[0, t]$ với $t \le K$ được mở rộng, bằng các điểm giữa $t$ và $K$, thành một phân hoạch của $[0, K]$ có đường kính không lớn hơn, và $Q_s$ với $s \le t$ không thay đổi. Điều này chứng minh phần 2, trong $L^2$, cho $M$ này.

*Bước 2: một martingale địa phương liên tục.* Cho $N = M - M_0$, và cho $T_n$ là các thời điểm của @lem:qvs-reduce, sao cho $N^{T_n}$ là một martingale bị chặn bởi $n$ và có giá trị ban đầu $0$. Cho $A^n = \langle N^{T_n} \rangle$ từ Bước 1. Dừng martingale $(N^{T_{n+1}})^2 - A^{n+1}$ tại $T_n$ cho martingale $(N^{T_n})^2 - (A^{n+1})^{T_n}$ (@lem:qvs-stopped), nên $(A^{n+1})^{T_n} = A^n$ do tính duy nhất. Do đó có một quá trình tăng, thích nghi, liên tục $A$ với $A^{T_n} = A^n$ với mọi $n$, và $N^2 - A$ là một martingale địa phương liên tục với dãy địa phương hóa $(T_n)$. Đặt $S_n = T_n$ trên $\{\lvert M_0 \rvert \le n\}$ và $S_n = 0$ trên $\{\lvert M_0 \rvert > n\}$. Đó là các thời điểm dừng với $S_n \uparrow \infty$, và $(2 M_0 N)^{S_n} = 2 M_0 \mathbf{1}_{\{\lvert M_0 \rvert \le n\}} N^{T_n}$ là một martingale, vì thừa số đứng trước bị chặn và $\mathcal{F}_0$-đo được. Vậy $2 M_0 N$ là một martingale địa phương liên tục, và quá trình sau đây cũng vậy:
$$ M^2 - A = (N^2 - A) + 2 M_0 N + M_0^2 . $$
Điều này chứng minh phần 1. Với phần 3, nếu $\lvert M \rvert \le C$ thì $T_n = \infty$ với $n > 2C$, ba số hạng đều là martingale, và $Q(M, \pi) = Q(N, \pi)$, nên Bước 1 cho sự hội tụ trong $L^2$.

Với phần 2, cố định $t$, $\varepsilon > 0$ và $\delta > 0$, và chọn $n$ với $\mathbb{P}(T_n \le t) < \delta$. Trên $\{T_n > t\}$ ta có $Q_s(M, \pi) = Q_s(N^{T_n}, \pi)$ và $\langle M \rangle_s = A^n_s$ với mọi $s \le t$. Do đó
$$ \mathbb{P}\Big(\sup_{s \le t} \lvert Q_s(M, \pi_k) - \langle M \rangle_s \rvert > \varepsilon\Big) \le \delta + \mathbb{P}\Big(\sup_{s \le t} \lvert Q_s(N^{T_n}, \pi_k) - A^n_s \rvert > \varepsilon\Big) , $$
và số hạng cuối dần tới $0$ khi $k \to \infty$ theo Bước 1.
:::

Chứng minh cũng cho thấy $\langle M \rangle = \langle M - M_0 \rangle$ và $\langle (M - M_0)^{T_n} \rangle = \langle M \rangle^{T_n}$ với các thời điểm của @lem:qvs-reduce. @exr:qvs-stopped-bracket chứng minh $\langle M^\tau \rangle = \langle M \rangle^\tau$ với mọi thời điểm dừng $\tau$.

Với một chuyển động Brown, $B_t^2 - t$ là một martingale (@prop:brown-martingales), và $t$ liên tục, tăng và bằng $0$ tại thời điểm $0$. Do tính duy nhất,
$$ \langle B \rangle_t = t . $$ {#eq:qvs-bracket-brownian}
Đây là giới hạn trong @thm:brown-quadratic-variation, mà bây giờ @thm:qvs-bracket cho với mọi martingale địa phương liên tục, theo xác suất và đều trên $[0, t]$. @fig:qvs-bracket-convergence cho thấy sự hội tụ trên một quỹ đạo.

::: figure fig:qvs-bracket-convergence {fig=p6-qvs-bracket-convergence width=0.95}
Các tổng $Q_s(B, \pi_n)$ của @eq:qvs-sums-process trên một quỹ đạo Brown, xét như các hàm của $s \in [0, 1]$, với các phân hoạch của $[0, 1]$ thành $n = 4$, $16$, $64$ và $1024$ đoạn bằng nhau. Bên trong một đoạn, tổng bằng tổng của các đoạn trước cộng với bình phương khoảng cách mà quỹ đạo đã dời đi kể từ đầu đoạn đó. Khi $n$ tăng, các đường cong tiến gần tới móc $\langle B \rangle_s = s$ (đường nét đứt).
:::

::: corollary cor:qvs-bracket-zero (Một móc không tăng lên)
Cho $M$ là một martingale địa phương liên tục và $T$ là một thời điểm dừng (trên $\{T = \infty\}$, $\langle M \rangle_T = \lim_{t \to \infty} \langle M \rangle_t$, giới hạn này tồn tại trong $[0, \infty]$ vì $\langle M \rangle$ tăng). Khi đó $\langle M \rangle_T = 0$ hầu chắc chắn khi và chỉ khi, hầu chắc chắn, $M_t = M_0$ với mọi $t \le T$.
:::

::: proof
Nếu $M$ không đổi trên $[0, T]$, thì $Q_{s \wedge T}(M, \pi) = 0$ với mọi phân hoạch, và @eq:qvs-bracket-limit cho $\langle M \rangle_{T \wedge t} = 0$ với mỗi $t$, nên $\langle M \rangle_T = 0$. Ngược lại, cho $\langle M \rangle_T = 0$, và cho $N = M - M_0$ và $T_n$ như trong @lem:qvs-reduce. Theo phần 3 của @thm:qvs-bracket và nhận xét sau chứng minh, $(N^{T_n})^2 - \langle M \rangle^{T_n}$ là một martingale có giá trị ban đầu $0$. Dừng tùy chọn tại thời điểm bị chặn $T \wedge t$ (@thm:ctm-optional-stopping) cho
$$ \mathbb{E}\big[N_{T_n \wedge T \wedge t}^2\big] = \mathbb{E}\big[\langle M \rangle_{T_n \wedge T \wedge t}\big] = 0 . $$
Vậy $M_{T_n \wedge T \wedge t} = M_0$ hầu chắc chắn. Cho $n \to \infty$, lấy mọi $t$ hữu tỉ và dùng tính liên tục.
:::

Nói riêng, một martingale địa phương liên tục với $\langle M \rangle = 0$ là không đổi.

::: check chk:qvs-bracket
1. Hãy tìm $\langle 2B + 3 \rangle_t$.
2. Cho $\tau = \inf\{t : \lvert B_t \rvert = 1\}$. Dùng @lem:qvs-stopped để tìm $\langle B^\tau \rangle_t$.
:::
