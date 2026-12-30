---
title: "Các lượt song song và cận của Shearer"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/05-alll-beyond.md
source_hash: "a19f5044"
translator: agent
reviewed_by: ""
---

Chứng minh ở @sec:alll-entropy mất một thừa số hằng trong điều kiện. Mục này phát biểu, không chứng minh, hai cách mà thuật toán lấy mẫu lại làm tốt hơn. Thuật toán có thể chạy theo các lượt song song, và nó chạy được cho tới điều kiện tốt nhất có thể đối với mỗi đồ thị phụ thuộc.

## Các lượt song song

::: remark rem:alll-parallel (Thuật toán song song)
Moser và Tardos cũng đưa ra một dạng song song của @alg:lll-resample [@mosertardos2010]. Trong mỗi lượt, hãy lấy một tập cực đại các biến cố đang xảy ra và đôi một không là láng giềng của nhau, rồi rút giá trị mới cho mọi biến của chúng cùng một lúc. Định lý 1.3 của họ giả thiết một khoảng dư $\varepsilon > 0$: có các $x_i \in (0, 1)$ với $\mathbb{P}(A_i) \le (1 - \varepsilon)\, x_i \prod_{j \in \Gamma(i)} (1 - x_j)$ với mọi $i$. Khi đó số lượt trung bình là $O\big(\frac{1}{\varepsilon} \ln \sum_{i} \frac{x_i}{1 - x_i}\big)$.
:::

Với vòng của @ex:alll-ring và $x_i = 1/3$, khoảng dư là $1 - (1/8)/(4/27) = 5/32$. Một lượt lấy mẫu lại cùng lúc một tập cực đại các mệnh đề tuyển sai thì gần với thuật toán của @sec:alll-prs, thuật toán lấy mẫu lại tất cả các mệnh đề tuyển sai.

## Các số của Shearer

Cho $G$ là một đồ thị trên tập đỉnh $[n]$, và cho $p_1, \dots, p_n$ là các số trong $[0, 1]$. Gọi $\mathcal{I}$ là tập các [[independent-set|tập độc lập]] của $G$, kể cả tập rỗng. Với $I \subseteq [n]$, đặt

$$
q_I = \sum_{J \in \mathcal{I},\ J \supseteq I} (-1)^{|J| - |I|} \prod_{j \in J} p_j,
$$

để $q_I = 0$ khi $I$ không độc lập. Chúng ta viết $q_i$ thay cho $q_{\{i\}}$. Số $q_\emptyset$ là đa thức độc lập của $G$, với giá trị $-p_j$ được thay vào biến của mỗi đỉnh $j$.

::: theorem thm:alll-shearer (Bổ đề Shearer) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Cho $A_1, \dots, A_n$ là các biến cố có đồ thị phụ thuộc $G$ và có $\mathbb{P}(A_i) = p_i$. Nếu $q_I \ge 0$ với mọi $I \subseteq [n]$, thì

$$
\mathbb{P}\Big(\bigcap_{i=1}^{n} A_i^c\Big) \ge q_\emptyset.
$$ {#eq:alll-shearer}
:::

Đây là Định lý 2 của [@guojerrumliu2019], lấy từ [@shearer1985]; chúng tôi không chứng minh nó. Guo, Jerrum và Liu gọi điều kiện của Shearer là điều kiện tối ưu cho bổ đề địa phương với một đồ thị phụ thuộc cố định [@guojerrumliu2019]. Ngưỡng đối xứng $(d-1)^{d-1}/d^d$ của @rem:lll-shearer là một cận duy nhất dùng được cho mọi đồ thị có bậc không quá $d$.

::: example ex:alll-triangle (Tam giác)
Cho $G$ là tam giác $K_3$. Các tập độc lập của nó là $\emptyset$ và ba tập một đỉnh. Vậy $q_i = p_i$ và $q_\emptyset = 1 - p_1 - p_2 - p_3$. Điều kiện của Shearer là $p_1 + p_2 + p_3 \le 1$, và với các giá trị bằng nhau, điều kiện là $p \le 1/3$.

Hãy so sánh điều này với các cận trước đây cho bậc $2$. Bổ đề đối xứng (@cor:lll-symmetric) cho phép $p \le 1/(3e) \approx 0.1226$. Bổ đề tổng quát với các trọng số bằng nhau cho phép $p \le 4/27 \approx 0.1481$. Cận của Shearer cho mọi đồ thị bậc $2$ trong @rem:lll-shearer là $p < 1/4$. Tam giác cho phép nhiều hơn. Với ba biến cố đôi một là láng giềng, $q_\emptyset = 1 - p_1 - p_2 - p_3$, nên điều kiện của Shearer chỉ không thỏa khi tổng các xác suất lớn hơn $1$, như với cận hợp.
:::

::: example ex:alll-path (Đường đi ba đỉnh)
Cho $G$ là đường đi với các đỉnh $1, 2, 3$ và các cạnh $12$ và $23$. Các tập độc lập của nó là $\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$ và $\{1, 3\}$. Vậy

$$
\begin{gathered} q_\emptyset = 1 - p_1 - p_2 - p_3 + p_1 p_3 = (1 - p_1)(1 - p_3) - p_2, \\ q_1 = p_1 (1 - p_3), \quad q_2 = p_2, \quad q_3 = p_3 (1 - p_1), \quad q_{13} = p_1 p_3. \end{gathered}
$$

Với các giá trị bằng nhau, $q_\emptyset = 1 - 3p + p^2$, số này dương khi $p < (3 - \sqrt{5})/2 \approx 0.3820$. Tại $p = 1/10$, tam giác có $q_\emptyset = 7/10$, đường đi có $71/100$, và chu trình $C_4$ có $1 - 4p + 2p^2 = 62/100$.
:::

@fig:alll-shearer vẽ $q_\emptyset$ cho ba đồ thị này với mọi $p_i = p$.

::: figure fig:alll-shearer {fig=d15-alll-shearer width=0.8}
Số $q_\emptyset$ với mọi $p_i = p$, khi $0 \le p \le 0.45$. Số này là $1 - 3p$ với tam giác (nét liền), $1 - 3p + p^2$ với đường đi ba đỉnh (nét đứt) và $1 - 4p + 2p^2$ với chu trình $C_4$ (nét gạch chấm), với các nhãn $K_3$, $P_3$ và $C_4$. Các nghiệm của chúng, được đánh dấu bằng các chấm, là $1/3$, $0.382$ và $0.293$. Các đường thẳng đứng nét chấm nằm tại $1/(3e)$ và $4/27$, các cận của @cor:lll-symmetric và của @thm:lll-general với các trọng số bằng nhau.
:::

## Thời gian của thuật toán lấy mẫu lại

Kolipaka và Szegedy đã chứng minh rằng thuật toán lấy mẫu lại chạy được cho tới điều kiện của Shearer [@kolipakaszegedy2011]. Chúng tôi phát biểu kết quả của họ theo dạng của [@guojerrumliu2019].

::: theorem thm:alll-kolipaka-szegedy (Kolipaka và Szegedy) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Trong khung cảnh của @def:lll-resampling, cho $G$ là đồ thị phụ thuộc của @lem:lll-variables và đặt $p_i = \mathbb{P}(A_i)$.

1. Nếu $q_I \ge 0$ với mọi $I$ và $q_\emptyset > 0$, thì số lần lấy mẫu lại trung bình của @alg:lll-resample không quá $\sum_{i=1}^{n} q_i / q_\emptyset$.
2. Cho $d \ge 2$, và đặt $p_c = (d-1)^{d-1}/d^d$. Nếu $G$ có bậc lớn nhất $d$ và $p_i \le p < p_c$ với mọi $i$, thì $\sum_{i=1}^{n} q_i / q_\emptyset \le n p/(p_c - p)$.
:::

Phần 1 là Định lý 4 của [@guojerrumliu2019], và phần 2 là Định lý 14 của họ, cũng là Định lý 5 của [@kolipakaszegedy2011]. Chúng tôi không chứng minh chúng ở đây. Cận của phần 1 tính được cho các đồ thị nhỏ.

Chương trình `TestNumbersRing` tính chính xác các số của Shearer cho chu trình $C_8$ với mọi $p_i = 1/8$, bằng phân số. Nó tìm được $q_\emptyset = 577/2048$, và

$$
\sum_{i=1}^{8} \frac{q_i}{q_\emptyset} = \frac{956}{577} \approx 1.657.
$$

Vậy với vòng, cận của phần 1 là $1.657$, so với $1.6541 \pm 0.0104$ trong mô phỏng của @sec:alll-opening và với $4$ từ @thm:lll-moser-tardos. Phần 2 với $d = 2$, $p_c = 1/4$ và $p = 1/8$ cho $8 \cdot (1/8)/(1/8) = 8$. Với tam giác và $p = (1/5, 1/3, 1/4)$, phần 1 cho $q_\emptyset = 13/60$ và cận $(47/60)/(13/60) = 47/13$.

Số $q_\emptyset = 577/2048$ cũng là giá trị chính xác của xác suất để công thức vòng đúng, theo @ex:alll-ring. Đây không phải là sự trùng hợp. @sec:alll-prs chỉ ra rằng $q_\emptyset$ là xác suất để không biến cố nào xảy ra, khi các láng giềng không bao giờ cùng xảy ra được.

::: check chk:alll-beyond

1. Tính $q_\emptyset$ cho đồ thị có hai đỉnh và một cạnh, và cho đồ thị có hai đỉnh và không có cạnh nào.
:::
