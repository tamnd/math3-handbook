---
title: "So sánh với một quá trình Gauss"
source: content/P8-high-dimensional-probability/12-generic-chaining/06-gnc-comparison.md
source_hash: "bfa31f55"
translator: agent
reviewed_by: ""
---

Cận trên đúng với các gia số dưới Gauss, còn cận dưới đúng với các quá trình Gauss. Kết hợp hai cận, ta so sánh được hai quá trình mà không cần tính $\gamma_2$.

::: theorem thm:gnc-comparison (Sự so sánh) {lean="none: dựa trên thm:gnc-majorizing"}
Cho $(X_t)_{t \in T}$ là một quá trình quy tâm, cho $(Y_t)_{t \in T}$ là một quá trình Gauss quy tâm, và cho $K \ge 0$ là một số với
$$ \lVert X_s - X_t \rVert_{\psi_2} \le K \, \big( \mathbb{E} (Y_s - Y_t)^2 \big)^{1/2} \qquad (s, t \in T) . $$ {#eq:gnc-comparison-increments}
Khi đó, với một hằng số tuyệt đối $C$
$$ \mathbb{E} \sup_{t \in T} X_t \le C K \, \mathbb{E} \sup_{t \in T} Y_t . $$ {#eq:gnc-comparison}
Nếu $(X_t)$ không quy tâm thì $\mathbb{E} \sup_{s, t \in T} \lvert X_s - X_t \rvert \le C K \, \mathbb{E} \sup_{t \in T} Y_t$ vẫn đúng.
:::

::: proof
Cho $d$ là mêtric chính tắc của $(Y_t)$. Theo @eq:gnc-comparison-increments, quá trình $(X_t)$ có gia số dưới Gauss đối với $d$ với hằng số $K$. Vậy @thm:gnc-upper và cận dưới của @thm:gnc-majorizing cho $\mathbb{E} \sup_t X_t \le 3.5 \, K \, \gamma_2(T, d) \le (3.5/c) \, K \, \mathbb{E} \sup_t Y_t$. Với một quá trình không quy tâm, ta dùng @eq:gnc-upper-pairs.
:::

Với một quá trình Gauss $(X_t)$, định lý của Sudakov và Fernique cho cùng kết luận với hằng số $1$.

::: example ex:gnc-signs (Dấu ngẫu nhiên và biến Gauss)
Cho $T \subseteq \mathbb{R}^n$ bị chặn, cho $\varepsilon_1, \ldots, \varepsilon_n$ là các dấu ngẫu nhiên độc lập, và đặt $X_t = \sum_i \varepsilon_i t_i$ và $Y_t = \sum_i g_i t_i$. Theo @prop:sgv-sum, các gia số thỏa mãn @eq:gnc-comparison-increments với một hằng số tuyệt đối $K$. Vậy @eq:gnc-comparison đúng. Phần mất đi lớn đến mức nào?

*Mặt cầu.* Với $T = S^{n-1}$, các cận trên đúng là độ dài của hai vectơ. Các dấu cho $\sqrt n$, và kỳ vọng trong trường hợp Gauss nằm giữa $\sqrt{n - 1}$ và $\sqrt n$. Ở đây không mất gì.

*Các vectơ tọa độ.* Với $T = \{e_1, \ldots, e_n\}$, giá trị lớn nhất của các dấu có kỳ vọng $1 - 2^{1-n} < 1$. Giá trị lớn nhất trong trường hợp Gauss tăng như $\sqrt{2 \log n}$. Vậy @eq:gnc-comparison không có chiều ngược lại.
:::

@fig:gnc-comparison cho thấy cả hai tập.

::: figure fig:gnc-comparison {fig=p8-gnc-comparison width=1.0 panels=2}
Kỳ vọng của cận trên đúng với các dấu ngẫu nhiên (nét đứt) và với các biến Gauss (nét liền) theo số chiều $n$. (a) Mặt cầu đơn vị, với hai đường cong gần như trùng nhau. (b) Các vectơ tọa độ, với đường cong của các dấu luôn nằm dưới $1$. Trục hoành của (b) có thang lôgarit.
:::

## Bất đẳng thức Chevet cho ma trận dưới Gauss

Chứng minh của @thm:gcp-chevet dùng các hiệp phương sai chính xác của một ma trận Gauss. Định lý so sánh chỉ cần một cận trên cho các gia số, nên cũng áp dụng được khi các phần tử có phân phối khác. Như trong Chương 8, $r(T) = \sup_{x \in T} \lvert x \rvert$.

::: corollary cor:gnc-chevet (Bất đẳng thức Chevet cho ma trận dưới Gauss) {lean="none: dựa trên thm:gnc-comparison"}
Cho $A$ là một ma trận $m \times n$ có các phần tử $a_{ij}$ độc lập, có kỳ vọng $0$ và $\lVert a_{ij} \rVert_{\psi_2} \le K$. Cho $T \subseteq \mathbb{R}^n$ và $S \subseteq \mathbb{R}^m$ bị chặn và khác rỗng. Khi đó
$$ \mathbb{E} \sup_{x \in T, \, y \in S} \langle Ax, y \rangle \le C K \big( r(S) \, w(T) + r(T) \, w(S) \big) . $$ {#eq:gnc-chevet}
:::

Để chứng minh, ta so sánh với $Y_{x,y} = r(S) \langle g, x \rangle + r(T) \langle h, y \rangle$, trong đó $g$ và $h$ là các vectơ Gauss chuẩn tắc độc lập (@exr:gnc-chevet). Khác với @thm:gcp-chevet, ở đây không cần điều kiện nào về điểm $0$ hay về các mặt cầu. Với hai mặt cầu đơn vị, @eq:gnc-chevet lại là $\mathbb{E} \lVert A \rVert \le CK(\sqrt n + \sqrt m)$.

::: example ex:gnc-sparse (Chuẩn trên các vectơ thưa)
Cho $n = 10000$ và $m = 100$, cho $T$ là tập các vectơ đơn vị trong $\mathbb{R}^n$ có nhiều nhất $s = 5$ tọa độ khác $0$, và cho $S = S^{m-1}$. Theo @prop:gcp-width-table, $w(T) \le \sqrt s + \sqrt{2 s \log(en/s)} < 11.6$. Vậy với một ma trận gồm các dấu ngẫu nhiên, $\mathbb{E} \sup_{x \in T} \lvert Ax \rvert \le CK (11.6 + 10)$, còn $\mathbb{E} \lVert A \rVert$ có cỡ $\sqrt n + \sqrt m = 110$.
:::

## Bao lồi của các biến nhỏ

Trong Mục 12.1, quá trình là một dãy biến có độ lệch chuẩn giảm như $1/\sqrt{\log k}$. Mọi quá trình Gauss bị chặn đều có thể nhận được từ một dãy như vậy.

::: proposition prop:gnc-hull (Bao lồi của một dãy) {lean="none: dựa trên thm:gnc-majorizing"}
Cho $(X_t)_{t \in T}$ là một quá trình Gauss quy tâm có $X_{t_0} = 0$ với một điểm $t_0$ và có $M = \mathbb{E} \sup_t X_t < \infty$. Có các biến $Y_1, Y_2, \ldots$, có phân phối Gauss đồng thời với quá trình và có kỳ vọng $0$, sao cho
$$ \lVert Y_k \rVert_{L^2} \le \frac{CM}{\sqrt{1 + \log k}} \qquad (k \ge 1) , $$ {#eq:gnc-hull}
và mỗi $X_t$ là giới hạn trong $L^2$ của các tổ hợp lồi của $0, Y_1, Y_2, \ldots$
:::

Nếu bỏ giả thiết về $t_0$ thì phát biểu đúng với các hiệu $X_t - X_{t_0}$. Các biến $Y_k$ là các mắt xích của một chuỗi, được nhân với các hệ số, và $X_t$ là tổng các mắt xích trong chuỗi của $t$ (@exr:gnc-hull). Ngược lại, giả sử @eq:gnc-hull đúng. Cận trên đúng trên một bao lồi là cận trên đúng trên dãy, nên $\mathbb{E} \sup_t X_t \le \mathbb{E} \sup_k \lvert Y_k \rvert \le 2.1 \, CM$ theo cận hợp của @prop:chn-gap.

::: check chk:gnc-comparison
1. Trong @thm:gnc-comparison, cho $T$ có hai điểm. Khi đó @eq:gnc-comparison là bất đẳng thức nào?
2. Có phải @thm:gnc-comparison đúng với một quá trình $(X_t)$ có $\mathbb{E}(X_s - X_t)^2 \le \mathbb{E}(Y_s - Y_t)^2$ mà không cần điều kiện nào khác? Hãy thử với $n$ biến độc lập có $\mathbb{P}(X_i = \sqrt n) = \frac1n$ và $X_i = 0$ trong trường hợp còn lại, mỗi biến được trừ đi kỳ vọng của biến đó.
:::
