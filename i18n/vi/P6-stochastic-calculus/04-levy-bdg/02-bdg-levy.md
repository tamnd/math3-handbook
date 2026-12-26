---
title: Đặc trưng Lévy
source: content/P6-stochastic-calculus/04-levy-bdg/02-bdg-levy.md
source_hash: "118332fc"
translator: agent
reviewed_by: ""
---

Một chuyển động Brown $B$ trong $\mathbb{R}^d$ đối với $(\mathcal{F}_t)$ cho các martingale liên tục $B^1, \dots, B^d$ với $B_0 = 0$ và $\langle B^i, B^j \rangle_t = \delta_{ij} t$: các quá trình $B^i$ và $(B^i)^2 - t$ là các martingale theo @prop:brown-martingales. Với $i \ne j$, tích $B^i B^j$ cũng là một martingale, vì hai thừa số độc lập với nhau. Định lý của mục này là chiều ngược lại. Không cần giả thiết nào về các phân phối, chỉ cần tính liên tục và các móc.

::: theorem thm:bdg-levy (Đặc trưng Lévy)
Cho $M = (M^1, \dots, M^d)$, trong đó $M^1, \dots, M^d$ là các martingale địa phương liên tục với $M_0 = 0$ và
$$ \langle M^i, M^j \rangle_t = \delta_{ij} \, t \qquad \text{với mọi } t \ge 0 \text{ và } i, j \le d . $$ {#eq:bdg-levy-brackets}
Khi đó $M$ là một chuyển động Brown trong $\mathbb{R}^d$ đối với $(\mathcal{F}_t)$.
:::

::: proof
Cố định $u \in \mathbb{R}^d$ và đặt $f(t, x) = \exp(i \, u \cdot x + \frac12 \lvert u \rvert^2 t)$ với $t \ge 0$ và $x \in \mathbb{R}^d$. Phần thực và phần ảo của nó thuộc $C^{1,2}$, với $\partial_t f = \frac12 \lvert u \rvert^2 f$, $\partial_j f = i u_j f$ và $\partial_{jk} f = -u_j u_k f$. Áp dụng @cor:itof-time cho hai phần này, cùng với @eq:bdg-levy-brackets, ta được
$$ f(t, M_t) = 1 + \sum_{j=1}^d \int_0^t i u_j f(s, M_s) \, dM^j_s + \int_0^t \frac{\lvert u \rvert^2}{2} f(s, M_s) \, ds - \frac12 \sum_{j=1}^d u_j^2 \int_0^t f(s, M_s) \, ds . $$
Hai số hạng cuối triệt tiêu nhau. Vậy phần thực và phần ảo của $X_t = f(t, M_t)$ là các martingale địa phương liên tục. Với $T$ cố định, ta có $\lvert X^T_t \rvert = e^{\lvert u \rvert^2 (t \wedge T)/2} \le e^{\lvert u \rvert^2 T/2}$, nên phần thực và phần ảo của $X^T$ là các martingale theo @prop:qvs-supermartingale. Với $s < t \le T$, tính chất martingale, sau khi chia cho $X_s$, trở thành
$$ \mathbb{E} \bigl[ e^{i u \cdot (M_t - M_s)} \bigm| \mathcal{F}_s \bigr] = e^{-\lvert u \rvert^2 (t - s)/2} . $$ {#eq:bdg-levy-chf}
Lấy $A \in \mathcal{F}_s$ với $\mathbb{P}(A) > 0$. Nhân @eq:bdg-levy-chf với $\mathbf{1}_A$ rồi lấy trung bình: dưới $\mathbb{P}(\cdot \mid A)$, số gia $M_t - M_s$ có hàm đặc trưng $e^{-\lvert u \rvert^2 (t - s)/2}$ của phân phối chuẩn $\gamma_{t - s}$ với trung bình $0$ và ma trận hiệp phương sai $(t - s) I$. Theo @prop:chf-vector-uniqueness,
$$ \mathbb{P}(A \cap \{M_t - M_s \in C\}) = \mathbb{P}(A) \, \gamma_{t - s}(C) $$
với mỗi tập Borel $C \subseteq \mathbb{R}^d$. Với $A = \Omega$, đẳng thức này cho phân phối của số gia, và sau đó nó nói rằng $M_t - M_s$ độc lập với $\mathcal{F}_s$.

Bây giờ lấy $0 = t_0 < t_1 < \dots < t_n$. Số gia $M_{t_n} - M_{t_{n-1}}$ độc lập với $\mathcal{F}_{t_{n-1}}$, trong đó đã có các số gia trước, nên bằng quy nạp theo $n$ các số gia độc lập với nhau, với các phân phối $\gamma_{t_k - t_{k-1}}$. Vậy $nd$ tọa độ của các số gia là các biến chuẩn độc lập, và biến $M^j_{t_k} - M^j_{t_{k-1}}$ có phương sai $t_k - t_{k-1}$. Do đó mỗi $M^j$ là một quá trình Gauss với trung bình $0$ và hiệp phương sai $\min(s, t)$, và nó có quỹ đạo liên tục: nó là một chuyển động Brown (@def:brown-brownian). Các vectơ $(M^j_{t_1}, \dots, M^j_{t_n})$ với $j = 1, \dots, d$ là các hàm của những nhóm rời nhau gồm các tọa độ độc lập, nên chúng độc lập với nhau. Vì các phân phối hữu hạn chiều xác định phân phối của một quá trình, $M^1, \dots, M^d$ độc lập với nhau, và $M$ là một chuyển động Brown trong $\mathbb{R}^d$ (@def:bmc-brownian-rd). Nó là một chuyển động Brown đối với $(\mathcal{F}_t)$ nhờ tính độc lập đã chứng minh ở trên.
:::

Định lý này là **đặc trưng Lévy của chuyển động Brown**. Với $d = 1$, nó nói: một martingale địa phương liên tục $M$ với $M_0 = 0$ là một chuyển động Brown khi và chỉ khi $M_t^2 - t$ là một martingale địa phương. Thật vậy, $M_t^2 - t$ là một martingale địa phương đúng khi $\langle M \rangle_t = t$, theo tính duy nhất của móc (@thm:qvs-bracket), và một chuyển động Brown có tính chất này theo @prop:brown-martingales. Không thể bỏ tính liên tục: quá trình Poisson bù $N_t - t$ là một martingale, và $(N_t - t)^2 - t$ cũng vậy (@prop:qvs-poisson-brackets), nhưng các quỹ đạo của nó có bước nhảy (@exr:bdg-poisson).

::: example ex:bdg-sgn-bm (Tích phân dấu là một chuyển động Brown)
Quá trình $Y$ của @eq:bdg-sgn là một martingale địa phương liên tục với $Y_0 = 0$ và $\langle Y \rangle_t = t$. Theo @thm:bdg-levy, nó là một chuyển động Brown đối với $(\mathcal{F}_t)$. Điều này trả lời câu hỏi thứ nhất của Mục 4.1 và giải thích @fig:bdg-histogram: $Y_1$ là một biến chuẩn tắc. Quá trình $Y$ của @ex:itoi-sign là $Y$ ở đây, dừng tại $T$. Cặp $(B, Y)$ không phải là một chuyển động Brown trong $\mathbb{R}^2$, vì $\langle B, Y \rangle_t = \int_0^t \operatorname{sgn}(B_s) \, ds$ không bằng $0$ (@exr:bdg-sgn-pair).
:::

::: example ex:bdg-bessel-w (Chuyển động Brown của một quá trình Bessel)
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ xuất phát từ $x \ne 0$, với $d \ge 2$. Quá trình $W$ của @eq:itof-bessel là một martingale địa phương liên tục với $W_0 = 0$ và $\langle W \rangle_t = t$. Theo @thm:bdg-levy, nó là một chuyển động Brown. Vậy quá trình Bessel $R = \lvert B \rvert$ là nghiệm của $dR_t = dW_t + \frac{d - 1}{2 R_t} \, dt$ với một chuyển động Brown thực $W$, như Chương 3 đã báo trước.
:::

Cùng lập luận đó chứng minh rằng các phép quay bảo toàn chuyển động Brown. Nếu $Q$ là một ma trận trực giao $d \times d$ và $B$ là một chuyển động Brown trong $\mathbb{R}^d$, thì $QB$ có các thành phần $\sum_k Q_{ik} B^k$ và các móc $\sum_k Q_{ik} Q_{jk} t = \delta_{ij} t$. Vậy $QB$ là một chuyển động Brown; đó là @prop:bmc-rotation (@exr:bdg-rotation).

::: check chk:bdg-levy
1. Cho $B^1, B^2$ là các chuyển động Brown độc lập. $M = B^1 \cos \theta + B^2 \sin \theta$ có phải là một chuyển động Brown với $\theta$ cố định không? Với $\theta = B^1_1$ thì sao?
2. Quá trình $M_t = B_{2t}/\sqrt{2}$ là một chuyển động Brown. Nó có phải là một martingale địa phương đối với bộ lọc $(\mathcal{F}_t)$ của $B$ không?
:::
