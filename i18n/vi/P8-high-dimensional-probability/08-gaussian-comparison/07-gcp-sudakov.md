---
title: "Cận dưới Sudakov"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/07-gcp-sudakov.md
source_hash: "a61178fd"
translator: agent
reviewed_by: ""
---

Nếu nhiều điểm của một tập nằm xa nhau thì cận trên đúng lớn. Phép so sánh với các biến độc lập làm cho nhận xét này trở nên chính xác. Cho $N(T, d, \varepsilon)$ là [[covering-number|số phủ]] trong @def:rmn-covering ứng với mêtric chính tắc $d$ của một quá trình.

::: theorem thm:gcp-sudakov (Cận dưới Sudakov) {lean="none: không có trong Mathlib"}
Có một hằng số tuyệt đối $c > 0$ sao cho với mỗi quá trình Gauss quy tâm $(X_t)_{t \in T}$ trên một tập khác rỗng $T$ và mỗi $\varepsilon > 0$
$$ \mathbb{E} \sup_{t \in T} X_t \ge c \, \varepsilon \sqrt{\log N(T, d, \varepsilon)} . $$ {#eq:gcp-sudakov}
Nếu $N(T, d, \varepsilon) = \infty$ với một $\varepsilon > 0$ nào đó thì vế trái là $\infty$.
:::

Cận này được gọi là **cận dưới Sudakov**.

::: proof
Giả sử $t_1, \ldots, t_N \in T$ thỏa mãn $d(t_i, t_j) \ge \varepsilon$ với $i \ne j$. Với các biến Gauss chuẩn tắc độc lập $g_i$, các biến $Y_i = \frac{\varepsilon}{\sqrt2} \, g_i$ có các khoảng cách $\varepsilon \le d(t_i, t_j)$. Theo @thm:gcp-sudakov-fernique, ta có
$$ \mathbb{E} \sup_{t \in T} X_t \ge \mathbb{E} \max_{i \le N} X_{t_i} \ge \frac{\varepsilon}{\sqrt2} \, \mathbb{E} \max_{i \le N} g_i . $$ {#eq:gcp-separated}
Với $N \ge 2$, tỉ số $\mathbb{E} \max_{i \le N} g_i / \sqrt{\log N}$ dương, và tỉ số này tiến tới $\sqrt2$ khi $N \to \infty$ (@prop:sgv-gaussian-maximum). Vậy tỉ số này ít nhất bằng một hằng số tuyệt đối $c_1 > 0$. Với $N = 1$, cả $\mathbb{E} g_1$ và $\log N$ đều bằng $0$. Do đó vế phải của @eq:gcp-separated ít nhất là $c \, \varepsilon \sqrt{\log N}$ với $c = c_1/\sqrt2$.

Nếu $N(T, d, \varepsilon)$ hữu hạn thì có ít nhất $N(T, d, \varepsilon)$ điểm mà khoảng cách giữa hai điểm khác nhau bất kỳ ít nhất là $\varepsilon$ (@prop:rmn-packing), và ta được @eq:gcp-sudakov. Nếu số phủ này vô hạn thì với mỗi $N$ có $N$ điểm như vậy, và vế trái ít nhất là $c \, \varepsilon \sqrt{\log N}$ với mọi $N$.
:::

Một phép tính tích phân bằng số cho tỉ số $0.678$ với $N = 2$, và các tỉ số lớn hơn với $3 \le N \le 1000$. @fig:gcp-sudakov so sánh cận @eq:gcp-separated với cận trên đúng.

::: figure fig:gcp-sudakov {fig=p8-gcp-sudakov width=0.95 panels=2}
(a) Một hình elip có các bán trục $1$ và $\frac12$, và $13$ điểm trong hình này với các khoảng cách ít nhất là $\varepsilon = 0.4$. Các đường tròn có bán kính $0.2$. (b) Cận @eq:gcp-separated theo $\varepsilon$, với các tập điểm xa nhau mà một phép tìm ngẫu nhiên đã tìm được. Đường nét đứt là kỳ vọng của cận trên đúng trên hình elip, bằng $0.966$.
:::

::: example ex:gcp-ball-covering (Hình cầu)
Với hình cầu đơn vị $B$ của $\mathbb{R}^n$, cận trên đúng là $\lvert g \rvert$, và kỳ vọng của số này không vượt quá $\sqrt n$. Vậy @thm:gcp-sudakov cho $\log N(B, \varepsilon) \le n/(c\varepsilon)^2$. Khi so sánh các thể tích, ta được $n \log(1/\varepsilon) \le \log N(B, \varepsilon) \le n \log(1 + 2/\varepsilon)$ (@prop:rmn-volume). Với một hằng số $\varepsilon < 1$, cả ba cận có cỡ $n$. Khi $\varepsilon \to 0$, cận thứ nhất lớn hơn $\log N(B, \varepsilon)$ rất nhiều.
:::

Muốn chặn trên cận trên đúng bằng các số phủ thì cần đến mọi tỉ lệ $\varepsilon$ cùng một lúc. Đây là chủ đề của Chương 10.

## Đa diện lồi có ít đỉnh {#sec:gcp-maurey}

Khi số chiều lớn, còn có một cách trực tiếp để tìm các phủ nhỏ.

::: lemma lem:gcp-maurey (Bổ đề Maurey) {lean="none: không có trong Mathlib"}
Cho $K \subseteq \mathbb{R}^n$ là bao lồi của $V$ điểm, và giả sử đường kính của $K$ không vượt quá $1$. Khi đó với mỗi $\varepsilon > 0$
$$ N(K, \varepsilon) \le V^{\lceil 1/\varepsilon^2 \rceil} . $$ {#eq:gcp-maurey}
:::

Mỗi điểm $x \in K$ có dạng $x = \sum_i \lambda_i v_i$ với các đỉnh $v_i$ và các số $\lambda_i \ge 0$ có tổng bằng $1$. Vậy $x = \mathbb{E} Z$ với đỉnh ngẫu nhiên $Z$ nhận giá trị $v_i$ với xác suất $\lambda_i$. Trung bình của $k = \lceil 1/\varepsilon^2 \rceil$ bản sao độc lập của $Z$ nằm gần $x$ với xác suất dương, và trung bình này có thể nhận nhiều nhất $V^k$ giá trị. Chứng minh là @exr:gcp-maurey. Cận này không phụ thuộc vào số chiều $n$. @fig:gcp-maurey cho thấy các giá trị này với một tam giác.

::: figure fig:gcp-maurey {fig=p8-gcp-maurey width=0.95 panels=2}
(a) Các trung bình của ba đỉnh của một tam giác, được phép lặp lại. Chấm lớn là trung bình của $v_1$, $v_1$ và $v_2$. (b) Cũng như vậy với các trung bình của tám đỉnh. Các đường tròn có tâm là một điểm $x$ của tam giác và có bán kính $1/\sqrt{2k}$ với $k = 3$ và $k = 8$, khi các cạnh có độ dài $1$.
:::

Một đa diện lồi nằm trong hình cầu đơn vị và có ít đỉnh thì có thể tích nhỏ. Nếu đa diện có $V$ đỉnh và $4 \log V \le n$ thì @exr:gcp-polytope-volume chứng tỏ rằng
$$ \frac{\operatorname{vol}(K)}{\operatorname{vol}(B)} \le \Big( 4 \sqrt{e} \, \sqrt{\frac{\log V}{n}} \Big)^n . $$ {#eq:gcp-polytope-volume}
Với một triệu đỉnh trong không gian có số chiều $1000$, biểu thức trong ngoặc bằng $0.775$, và lũy thừa của nó nhỏ hơn $10^{-110}$.

::: check chk:gcp-sudakov
1. Cho $e_1, e_2, \ldots$ là một cơ sở trực chuẩn của một không gian Hilbert, và cho $X_i = g_i$. Vì sao từ @eq:gcp-sudakov ta được $\mathbb{E} \sup_i g_i = \infty$?
2. Số tâm trong @lem:gcp-maurey hữu hạn với bao lồi của một tập hữu hạn, dù số chiều là bao nhiêu. Điều này có đúng với hình cầu đơn vị của một không gian Hilbert vô hạn chiều không?
:::
