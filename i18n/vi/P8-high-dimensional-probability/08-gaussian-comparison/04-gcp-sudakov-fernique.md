---
title: "Bất đẳng thức Sudakov-Fernique"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/04-gcp-sudakov-fernique.md
source_hash: "03d500a4"
translator: agent
reviewed_by: ""
---

Theo @eq:gcp-polar, kỳ vọng của giá trị lớn nhất chỉ phụ thuộc vào mêtric chính tắc. Vậy ta có thể đoán rằng khi so sánh các kỳ vọng thì không cần giả thiết nào về phương sai. Dự đoán này đúng, và chứng minh dùng một hàm trơn thay cho hàm lấy giá trị lớn nhất.

Với $\beta > 0$ và $x \in \mathbb{R}^n$, đặt
$$ F_\beta(x) = \frac1\beta \log \sum_{i=1}^n e^{\beta x_i} , \qquad \max_i x_i \le F_\beta(x) \le \max_i x_i + \frac{\log n}{\beta} . $$ {#eq:gcp-smooth}
Hai cận này đúng vì tổng ít nhất bằng số hạng lớn nhất và không vượt quá $n$ lần số hạng đó. @fig:gcp-smooth cho thấy $F_\beta$ với hai số.

::: figure fig:gcp-smooth {fig=p8-gcp-smooth width=0.8}
Giá trị lớn nhất của $x$ và $0$ (nét liền) và các hàm $F_\beta(x, 0) = \frac1\beta \log(e^{\beta x} + 1)$ với $\beta = 1$ (nét đứt) và $\beta = 3$ (nét chấm). Khoảng cách lớn nhất đạt được tại $x = 0$ và bằng $(\log 2)/\beta$.
:::

::: theorem thm:gcp-sudakov-fernique (Bất đẳng thức Sudakov-Fernique) {lean="none: không có trong Mathlib"}
Cho $X$ và $Y$ là các vectơ Gauss quy tâm trong $\mathbb{R}^n$ thỏa mãn $\lVert X_i - X_j \rVert_{L^2} \le \lVert Y_i - Y_j \rVert_{L^2}$ với mọi $i$ và $j$. Khi đó
$$ \mathbb{E} \max_i X_i \le \mathbb{E} \max_i Y_i . $$ {#eq:gcp-sudakov-fernique}
Nếu $(X_t)_{t \in T}$ và $(Y_t)_{t \in T}$ là các quá trình Gauss quy tâm trên một tập khác rỗng $T$ với $d_X \le d_Y$ thì $\mathbb{E} \sup_T X_t \le \mathbb{E} \sup_T Y_t$. Hai vế có thể bằng vô cực.
:::

Đây là **bất đẳng thức Sudakov-Fernique**.

::: proof
Ta có thể lấy $X$ và $Y$ độc lập. Đặt $p_i(x) = e^{\beta x_i} / \sum_l e^{\beta x_l}$. Khi đó $p_i > 0$ và $\sum_i p_i = 1$. Các đạo hàm của $F_\beta$ là
$$ \partial_i F_\beta = p_i , \qquad \partial_i \partial_i F_\beta = \beta (p_i - p_i^2) , \qquad \partial_i \partial_j F_\beta = - \beta p_i p_j \quad (i \ne j) . $$
Các đạo hàm này bị chặn, và $\lvert F_\beta(x) \rvert \le \lvert x \rvert + (\log n)/\beta$. Vậy có thể dùng @lem:gcp-interpolation cho $\phi(u) = \mathbb{E} F_\beta(Z_u)$. Với $D = \Sigma^X - \Sigma^Y$ và $p_i = \sum_j p_i p_j$, ta được
$$ \sum_{i,j} D_{ij} \, \partial_i \partial_j F_\beta = \beta \Big( \sum_i D_{ii} p_i - \sum_{i,j} D_{ij} p_i p_j \Big) = \frac\beta2 \sum_{i,j} ( D_{ii} + D_{jj} - 2 D_{ij} ) \, p_i p_j . $$
Biểu thức trong ngoặc cuối cùng là $\lVert X_i - X_j \rVert_{L^2}^2 - \lVert Y_i - Y_j \rVert_{L^2}^2 \le 0$. Vậy $\phi' \le 0$ trên $(0, 1)$, và $\mathbb{E} F_\beta(X) \le \mathbb{E} F_\beta(Y)$. Theo @eq:gcp-smooth, ta có
$$ \mathbb{E} \max_i X_i \le \mathbb{E} F_\beta(X) \le \mathbb{E} F_\beta(Y) \le \mathbb{E} \max_i Y_i + \frac{\log n}\beta , $$
và khi $\beta \to \infty$ ta được @eq:gcp-sudakov-fernique. Với các quá trình, bất đẳng thức đúng cho mỗi tập hữu hạn $F \subseteq T$, và @eq:gcp-sup-finite cho khẳng định.
:::

Định lý này chỉ so sánh các kỳ vọng. Nếu mọi biến $X_i$ đều bằng $2 g_1$ thì mọi khoảng cách của $X$ bằng $0$. Nhưng với $\tau$ lớn, biến cố $\{ 2 g_1 > \tau \}$ có xác suất lớn hơn biến cố $\{ \max(g_1, g_2) > \tau \}$. Vậy ta không so sánh được theo phân phối.

::: example ex:gcp-contraction (Phép co của các tọa độ)
Cho $T \subseteq \mathbb{R}^n$ khác rỗng, và giả sử $\psi_i : \mathbb{R} \to \mathbb{R}$ thỏa mãn $\lvert \psi_i(a) - \psi_i(b) \rvert \le \lvert a - b \rvert$. Khi đó
$$ \mathbb{E} \sup_{t \in T} \sum_{i=1}^n g_i \psi_i(t_i) \le \mathbb{E} \sup_{t \in T} \sum_{i=1}^n g_i t_i . $$ {#eq:gcp-contraction}
Thật vậy, bình phương khoảng cách giữa $s$ và $t$ ở vế trái là $\sum_i (\psi_i(s_i) - \psi_i(t_i))^2 \le \lvert s - t \rvert^2$. Chẳng hạn, ta có thể thay mỗi tọa độ $t_i$ bằng $\lvert t_i \rvert$ hoặc bằng $\min(t_i, 1)$.
:::

::: check chk:gcp-sudakov-fernique
1. Mọi khoảng cách của một vectơ Gauss quy tâm $X$ trong $\mathbb{R}^n$ đều không vượt quá $a$. Hãy chặn $\mathbb{E} \max_i X_i$ bằng kỳ vọng của giá trị lớn nhất của $n$ biến chuẩn tắc độc lập.
2. Chứng minh dùng đẳng thức $\sum_i p_i = 1$ ở chỗ nào?
:::
