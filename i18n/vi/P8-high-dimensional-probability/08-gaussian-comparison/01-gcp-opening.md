---
title: "Điểm và biến ngẫu nhiên"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/01-gcp-opening.md
source_hash: "fceafcd1"
translator: agent
reviewed_by: ""
---

Cho $g$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$. Mỗi điểm $t \in \mathbb{R}^n$ cho một biến Gauss $\langle g, t \rangle$ có kỳ vọng $0$ và phương sai $\lvert t \rvert^2$. Với hai điểm, ta có
$$ \lVert \langle g, s \rangle - \langle g, t \rangle \rVert_{L^2} = \lvert s - t \rvert . $$ {#eq:gcp-isometry}
Vậy khoảng cách giữa hai biến trong $L^2$ bằng khoảng cách giữa hai điểm. Một tập hữu hạn điểm $T$ cho một họ hữu hạn các biến, và ta muốn biết kỳ vọng của biến lớn nhất. Với $N$ điểm $e_1, \ldots, e_N$ của một cơ sở trực chuẩn, các biến độc lập, và $\mathbb{E} \max_{i \le N} g_i$ bằng
$$ \frac{1}{\sqrt\pi} = 0.564 \ (N = 2), \qquad \frac{3}{2\sqrt\pi} = 0.846 \ (N = 3), \qquad 1.539 \ (N = 10) . $$ {#eq:gcp-small-maxima}

Mọi họ Gauss đều có dạng này. Cho $X = (X_1, \ldots, X_N)$ là một [[gaussian-random-vector|vectơ Gauss quy tâm]], tức là một vectơ Gauss (@def:lind-gaussian-vector) có kỳ vọng $0$. Ma trận hiệp phương sai của $X$ là $\Sigma = A A^{\mathsf T}$ với $A = \Sigma^{1/2}$ (@thm:spec-square-root), và $X$ có cùng phân phối với $Ag$ (@prop:lind-gaussian-linear). Nếu $t_i$ là hàng $i$ của $A$ thì $X_i$ tương ứng với $\langle g, t_i \rangle$.

::: definition def:gcp-canonical-metric (Mêtric chính tắc) {lean="none: Mathlib có quá trình Gauss, nhưng không có khoảng cách này trên tập chỉ số"}
Cho $(X_t)_{t \in T}$ là một [[gaussian-process|quá trình Gauss]] (@def:brown-gaussian-process) quy tâm trên một tập khác rỗng $T$. Hàm số
$$ d(s, t) = \lVert X_s - X_t \rVert_{L^2} = \big( \mathbb{E} (X_s - X_t)^2 \big)^{1/2} $$ {#eq:gcp-canonical-metric}
trên $T \times T$ được gọi là **mêtric chính tắc** của quá trình.
:::

Bất đẳng thức tam giác của $L^2$ cho bất đẳng thức tam giác của $d$. Hai chỉ số khác nhau có thể có $d(s, t) = 0$, và khi đó $X_s = X_t$ hầu chắc chắn. Ta vẫn dùng các từ mêtric, tập trù mật và số phủ cho $d$.

Kỳ vọng của giá trị lớn nhất chỉ phụ thuộc vào $d$. Với $t_0 \in T$ cố định, ta có $\mathbb{E} \max_t X_t = \mathbb{E} \max_t (X_t - X_{t_0})$ vì $\mathbb{E} X_{t_0} = 0$. Các hiệp phương sai của các hiệu là các hàm của $d$:
$$ \mathbb{E} (X_s - X_{t_0})(X_t - X_{t_0}) = \tfrac12 \big( d(s, t_0)^2 + d(t, t_0)^2 - d(s, t)^2 \big) . $$ {#eq:gcp-polar}

::: example ex:gcp-four-points (Cùng các khoảng cách, nhưng theo thứ tự khác)
Hình vuông có các đỉnh $(\pm\frac12, \pm\frac12)$ có bốn khoảng cách $1$ và hai khoảng cách $\sqrt2$. Ở đây $\max_t \langle g, t \rangle = \frac12 ( \lvert g_1 \rvert + \lvert g_2 \rvert )$, và kỳ vọng của số này là $\sqrt{2/\pi} = 0.798$.

Bốn điểm $0$, $e_1$, $\frac12 e_1 + \frac{\sqrt3}2 e_2$ và $e_3$ của $\mathbb{R}^3$ cũng có bốn khoảng cách $1$ và hai khoảng cách $\sqrt2$. Nhưng một phép tính tích phân bằng số cho kỳ vọng của giá trị lớn nhất là $0.829$. Vậy chỉ biết danh sách các khoảng cách thì chưa đủ, mà ta phải biết cặp nào có khoảng cách nào.
:::

## Cận trên đúng của các họ vô hạn {#sec:gcp-suprema}

Nếu $T$ vô hạn thì ta cần nói rõ $\mathbb{E} \sup_{t \in T} X_t$ có nghĩa là gì. Cận trên đúng của một họ không đếm được các biến ngẫu nhiên có thể không phải là một biến ngẫu nhiên, và mỗi $X_t$ chỉ được xác định sai khác một biến cố có xác suất $0$. Với mỗi quá trình Gauss quy tâm, ta đặt
$$ \mathbb{E} \sup_{t \in T} X_t = \sup \big\{ \mathbb{E} \max_{t \in F} X_t : F \subseteq T \text{ hữu hạn và khác rỗng} \big\} \in [0, \infty] . $$ {#eq:gcp-sup-finite}
Số này ít nhất là $0$, vì một tập $F$ gồm một điểm cho giá trị $0$.

::: proposition prop:gcp-suprema (Quy tắc cho cận trên đúng) {lean="none: Mathlib không có cận trên đúng của một quá trình Gauss trên một tập trù mật"}
Cho $(X_t)_{t \in T}$ là một quá trình Gauss quy tâm sao cho $T$ có một tập con đếm được trù mật đối với $d$.

1. Nếu $T_0$ và $T_1$ là các tập con đếm được trù mật của $T$ thì $\sup_{T_0} X_t = \sup_{T_1} X_t$ hầu chắc chắn.
2. Kỳ vọng của biến ngẫu nhiên này là số trong @eq:gcp-sup-finite.
:::

::: proof
1. Cho $t \in T_1$. Có các điểm $t_k \in T_0$ với $d(t_k, t) \to 0$. Vậy $X_{t_k} \to X_t$ trong $L^2$, và một dãy con hội tụ hầu chắc chắn (@thm:lsp-riesz-fischer). Do đó $X_t \le \sup_{T_0} X$ hầu chắc chắn. Tập $T_1$ đếm được, nên ta được $\sup_{T_1} X \le \sup_{T_0} X$ hầu chắc chắn. Đổi vai trò của $T_0$ và $T_1$, ta được bất đẳng thức ngược lại.
2. Với một tập hữu hạn $F \subseteq T$, tập $T_0 \cup F$ đếm được và trù mật, nên theo phần 1 ta có $\max_F X \le \sup_{T_0} X$ hầu chắc chắn. Đây là một trong hai bất đẳng thức. Để có bất đẳng thức còn lại, lấy các tập hữu hạn $F_1 \subseteq F_2 \subseteq \cdots$ có hợp là $T_0$, và lấy $t_0 \in F_1$. Các biến $\max_{F_k} X - X_{t_0} \ge 0$ tăng đến $\sup_{T_0} X - X_{t_0}$. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), $\mathbb{E} \max_{F_k} X \to \mathbb{E} \sup_{T_0} X$.
:::

Từ đây trở đi, $\sup_{t \in T} X_t$ là biến ngẫu nhiên trong phần 1. Với $T \subseteq \mathbb{R}^n$ và $X_t = \langle g, t \rangle$, biến này là cận trên đúng thông thường, vì $t \mapsto \langle g, t \rangle$ liên tục. Với quá trình này, $d$ là khoảng cách Euclid theo @eq:gcp-isometry.

Bây giờ cho hai quá trình $X$ và $Y$ trên cùng một tập, với các mêtric chính tắc $d_X \le d_Y$. Cận trên đúng của $X$ có nhỏ hơn cận trên đúng của $Y$ không?

::: check chk:gcp-opening
1. Giá trị của $\mathbb{E} \max(X_1, X_2)$ là bao nhiêu với một vectơ Gauss quy tâm thỏa mãn $\lVert X_1 - X_2 \rVert_{L^2} = a$?
2. Cho $T$ gồm một điểm $t \ne 0$ của $\mathbb{R}^n$. Các số $\mathbb{E} \sup_T \langle g, t \rangle$ và $\mathbb{E} \sup_T \lvert \langle g, t \rangle \rvert$ bằng bao nhiêu?
:::
