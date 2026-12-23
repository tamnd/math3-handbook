---
title: "Bất đẳng thức Slepian"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/03-gcp-slepian.md
source_hash: "e67cdf5a"
translator: agent
reviewed_by: ""
---

Cách so sánh mạnh nhất giữa hai giá trị lớn nhất ngẫu nhiên là so sánh các phân phối của chúng. Với các biến ngẫu nhiên $U$ và $V$, có thể nhận cả giá trị $\infty$, ta nói rằng $U$ *không vượt quá $V$ theo phân phối* nếu
$$ \mathbb{P}(U > \tau) \le \mathbb{P}(V > \tau) \qquad \text{với mọi } \tau \in \mathbb{R} . $$ {#eq:gcp-below}
Nếu cả hai kỳ vọng tồn tại thì $\mathbb{E} U \le \mathbb{E} V$. Thật vậy, ta có $\mathbb{E} U^+ = \int_0^\infty \mathbb{P}(U > \tau) \, d\tau$ (@prop:fub-layer-cake), còn $\mathbb{E} U^- = \int_0^\infty \mathbb{P}(U < -\tau) \, d\tau$ ít nhất là $\mathbb{E} V^-$.

::: theorem thm:gcp-slepian (Bất đẳng thức Slepian) {lean="none: không có trong Mathlib"}
Cho $X$ và $Y$ là các vectơ Gauss quy tâm trong $\mathbb{R}^n$ thỏa mãn $\mathbb{E} X_i^2 = \mathbb{E} Y_i^2$ với mọi $i$, và
$$ \lVert X_i - X_j \rVert_{L^2} \le \lVert Y_i - Y_j \rVert_{L^2} \qquad \text{với mọi } i, j . $$ {#eq:gcp-increments}
Khi đó với mọi số thực $\tau_1, \ldots, \tau_n$
$$ \mathbb{P}( X_i \le \tau_i \text{ với mọi } i ) \ge \mathbb{P}( Y_i \le \tau_i \text{ với mọi } i ) . $$ {#eq:gcp-slepian}
Nói riêng, $\max_i X_i$ không vượt quá $\max_i Y_i$ theo phân phối, và $\mathbb{E} \max_i X_i \le \mathbb{E} \max_i Y_i$.
:::

Đây là **bất đẳng thức Slepian**. Giả thiết còn có một dạng thứ hai. Vì $\lVert X_i - X_j \rVert_{L^2}^2 = \mathbb{E} X_i^2 + \mathbb{E} X_j^2 - 2 \, \mathbb{E} X_i X_j$, nên khi các phương sai bằng nhau, @eq:gcp-increments có nghĩa là $\mathbb{E} X_i X_j \ge \mathbb{E} Y_i Y_j$ với mọi $i$ và $j$. Các biến $X_i$ gắn kết với nhau chặt hơn các biến $Y_i$, nên giá trị lớn nhất của các biến $X_i$ nhỏ hơn.

::: proof
Khẳng định chỉ phụ thuộc vào phân phối của $X$ và phân phối của $Y$, nên ta có thể lấy $X$ và $Y$ độc lập. Cho $\chi : \mathbb{R} \to [0, 1]$ là một hàm khả vi liên tục hai lần và không tăng, với $\chi = 1$ trên $(-\infty, 0]$ và $\chi = 0$ trên $[1, \infty)$. Một ví dụ là $\chi(s) = 1 - 10 s^3 + 15 s^4 - 6 s^5$ trên $[0, 1]$. Với $k \ge 1$, đặt $\chi_i(s) = \chi(k(s - \tau_i))$ và
$$ f(x) = \prod_{i=1}^n \chi_i(x_i) . $$
Hàm này và các đạo hàm cấp $1$ và cấp $2$ của nó bị chặn. Với $i \ne j$, ta có
$$ \partial_i \partial_j f(x) = \chi_i'(x_i) \, \chi_j'(x_j) \prod_{l \ne i, j} \chi_l(x_l) \ge 0 , $$
vì đây là tích của hai số không dương và các số không âm. Trong @eq:gcp-interpolation, các số hạng với $i = j$ bằng $0$ vì các phương sai bằng nhau, và các số hạng còn lại đều không âm. Vậy $\phi' \ge 0$ và $\mathbb{E} f(X) \ge \mathbb{E} f(Y)$.

Cho $k \to \infty$. Khi đó $\chi(k(s - \tau_i))$ tiến tới $1$ với $s \le \tau_i$ và tiến tới $0$ với $s > \tau_i$. Vậy $f$ tiến tới hàm chỉ của tập $\{ x : x_i \le \tau_i \text{ với mọi } i \}$, và định lý hội tụ bị trội cho @eq:gcp-slepian. Khi $\tau_i = \tau$ với mọi $i$, bất đẳng thức này chính là @eq:gcp-below cho hai giá trị lớn nhất. Các kỳ vọng của chúng tồn tại, vì $\lvert \max_i X_i \rvert \le \sum_i \lvert X_i \rvert$.
:::

::: corollary cor:gcp-slepian-process (Các quá trình) {lean="none: dựa trên bất đẳng thức Slepian"}
Cho $(X_t)_{t \in T}$ và $(Y_t)_{t \in T}$ là các quá trình Gauss quy tâm với $\mathbb{E} X_t^2 = \mathbb{E} Y_t^2$ và $d_X \le d_Y$, và giả sử $T$ có một tập con đếm được trù mật đối với $d_Y$. Khi đó $\sup_T X_t$ không vượt quá $\sup_T Y_t$ theo phân phối.
:::

::: proof
Cho $T_0$ là một tập con đếm được trù mật đối với $d_Y$. Khi đó $T_0$ cũng trù mật đối với $d_X$, và cả hai cận trên đúng đều là cận trên đúng trên $T_0$ (@prop:gcp-suprema). Lấy các tập hữu hạn $F_1 \subseteq F_2 \subseteq \cdots$ có hợp là $T_0$. Các biến cố $\{ \max_{F_k} X > \tau \}$ tăng đến $\{ \sup_{T_0} X > \tau \}$, và điều tương tự cũng đúng với $Y$. Áp dụng @thm:gcp-slepian cho $F_k$ rồi cho $k \to \infty$.
:::

::: example ex:gcp-correlation (Một hệ số tương quan chung)
Cho $(X_1, \ldots, X_n)$ là một vectơ Gauss quy tâm mà các tọa độ có phương sai $1$ và mỗi cặp tọa độ có hệ số tương quan $\rho$, với $0 \le \rho \le 1$. Vectơ này có cùng phân phối với
$$ \sqrt\rho \, g_0 + \sqrt{1 - \rho} \; g_i , \qquad i = 1, \ldots, n , $$ {#eq:gcp-common}
trong đó $g_0, \ldots, g_n$ là các biến Gauss chuẩn tắc độc lập. Số hạng chung có kỳ vọng $0$, nên $\mathbb{E} \max_i X_i = \sqrt{1 - \rho} \; \mathbb{E} \max_i g_i$. Với $n = 10$ và $\rho = 0$, $\frac12$, $\frac9{10}$, kỳ vọng này lần lượt là $1.539$, $1.088$ và $0.487$. Theo bất đẳng thức Slepian, các phân phối cũng được sắp thứ tự, như trong @fig:gcp-slepian.
:::

::: figure fig:gcp-slepian {fig=p8-gcp-slepian width=0.85}
Các hàm $\tau \mapsto \mathbb{P}(\max_i X_i \le \tau)$ của mười biến Gauss chuẩn tắc có hệ số tương quan chung $\rho$. Đường nét liền ứng với $\rho = 0$, đường nét đứt ứng với $\rho = \frac12$ và đường nét chấm ứng với $\rho = \frac9{10}$. Một đường nằm phía trên một đường khác ứng với một giá trị lớn nhất nhỏ hơn theo phân phối.
:::

Trong chứng minh, các số hạng với $i = j$ triệt tiêu chỉ vì các phương sai bằng nhau. Hàm $\partial_i^2 f$ không có dấu cố định, và nếu thiếu giả thiết này thì định lý không còn đúng (@exr:gcp-variances).

::: pitfall pit:gcp-absolute (Các giá trị tuyệt đối)
Bất đẳng thức Slepian không so sánh $\max_i \lvert X_i \rvert$ với $\max_i \lvert Y_i \rvert$. Cho $X_1 = g_1 = - X_2$, và cho $Y_1 = g_1$ và $Y_2 = g_2$. Hệ số tương quan của $X$ là $-1$, nên $\max(Y_1, Y_2)$ không vượt quá $\max(X_1, X_2) = \lvert g_1 \rvert$ theo phân phối. Nhưng $\max(\lvert X_1 \rvert, \lvert X_2 \rvert) = \lvert g_1 \rvert$ lại không lớn hơn $\max(\lvert Y_1 \rvert, \lvert Y_2 \rvert)$.
:::

::: check chk:gcp-slepian
1. Cho $Y_1, \ldots, Y_n$ là các biến Gauss chuẩn tắc độc lập, và cho $X$ là một vectơ Gauss quy tâm thỏa mãn $\mathbb{E} X_i^2 = 1$ và $\mathbb{E} X_i X_j \ge 0$ với mọi $i$ và $j$. Hãy chặn dưới $\mathbb{P}(\max_i X_i \le \tau)$ theo $\Phi(\tau) = \mathbb{P}(Y_1 \le \tau)$.
2. Áp dụng @thm:gcp-slepian, ta được gì nếu mọi khoảng cách của $X$ bằng khoảng cách tương ứng của $Y$?
:::
