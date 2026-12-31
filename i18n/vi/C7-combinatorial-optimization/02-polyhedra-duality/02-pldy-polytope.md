---
title: "Đa diện lồi của một bài toán"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/02-pldy-polytope.md
source_hash: "6a99416e"
translator: agent
reviewed_by: ""
---

Lấy bốn thị trấn 1, 2, 3, 4 và sáu con đường giữa chúng. Một cặp ghép hoàn hảo xếp các thị trấn thành hai cặp. Có ba cách: $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$. Cho các con đường có các chi phí sau.

| con đường | 12 | 13 | 14 | 23 | 24 | 34 |
| --- | --- | --- | --- | --- | --- | --- |
| chi phí | 3 | 2 | 5 | 1 | 2 | 4 |

Ba cặp ghép có chi phí 7, 4 và 6, nên cặp ghép thứ hai là tốt nhất. Để dùng quy hoạch tuyến tính cho một câu hỏi như thế, ta biến mỗi cặp ghép thành một điểm.

## Tập hợp là các điểm

::: definition def:pldy-incidence-vector (Vectơ liên thuộc)
Cho $E$ là một tập hữu hạn và $F \subseteq E$. **Vectơ liên thuộc** của $F$ là vectơ $\chi^F \in \mathbb{R}^E$ với $\chi^F_e = 1$ khi $e \in F$ và $\chi^F_e = 0$ khi $e \in E \setminus F$. Với $x \in \mathbb{R}^E$ ta viết $x(F) = \sum_{e \in F} x_e$.
:::

::: lean def:pldy-incidence-vector
:::

Các tọa độ của $\mathbb{R}^E$ mang tên là các phần tử của $E$. Trong ví dụ, $E$ là tập sáu con đường, và ba cặp ghép là
$$ (1, 0, 0, 0, 0, 1), \qquad (0, 1, 0, 0, 1, 0), \qquad (0, 0, 1, 1, 0, 0) $$
theo thứ tự $12, 13, 14, 23, 24, 34$. Ta viết các chi phí, các hệ số nhân và các vectơ hệ số khác thành hàng, và viết các điểm thành cột. Vậy $cx = \sum_e c_e x_e$ là một số, và
$$ c \chi^F = c(F) = \sum_{e \in F} c_e $$
là chi phí của $F$. *Chi phí của một tập là một hàm tuyến tính của vectơ liên thuộc của nó.* Mọi điều tiếp theo đều dựa vào đây.

::: definition def:pldy-polytope-of-problem (Đa diện lồi của một bài toán)
Cho $\mathcal{F}$ là một họ tập con của một tập hữu hạn $E$, gồm các tập chấp nhận được của một thể hiện của một bài toán (@def:gopt-problem). *Đa diện lồi của bài toán* là
$$ P_{\mathcal{F}} = \operatorname{conv} \{ \chi^F : F \in \mathcal{F} \} \subseteq \mathbb{R}^E . $$
Nó rỗng nếu $\mathcal{F}$ rỗng.
:::

::: lean def:pldy-polytope-of-problem
:::

Đây là một [[polytope|đa diện lồi]] như trong C4, vì $\mathcal{F}$ là một họ hữu hạn. Mệnh đề tiếp theo nói rằng nó là đối tượng thích hợp cho một bài toán có chi phí tuyến tính.

::: proposition prop:pldy-linear-over-hull (Hàm tuyến tính trên một bao lồi)
1. Cho $S \subseteq \mathbb{R}^n$ là một tập hữu hạn khác rỗng, và $c$ là một vectơ hàng. Khi đó $\min \{cx : x \in \operatorname{conv} S\}$ tồn tại, và nó bằng $\min \{cs : s \in S\}$. Các điểm của $\operatorname{conv} S$ có giá trị nhỏ nhất tạo thành bao lồi của các điểm của $S$ có giá trị này. Điều tương tự đúng với giá trị lớn nhất.
2. Cho $\mathcal{F}$ là một họ tập con của một tập hữu hạn $E$. Các góc của $P_{\mathcal{F}}$ là các vectơ liên thuộc $\chi^F$ với $F \in \mathcal{F}$, và mỗi vectơ như thế là một góc.
:::

::: proof
1. Đặt $\mu = \min \{cs : s \in S\}$. Đây là giá trị nhỏ nhất của hữu hạn số. Một điểm $x \in \operatorname{conv} S$ là một tổ hợp lồi $x = \sum_{s \in S} \lambda_s s$, với $\lambda_s \ge 0$ và $\sum_s \lambda_s = 1$. Vậy
$$ cx - \mu = \sum_{s \in S} \lambda_s (cs - \mu) \ge 0 , $$
vì mỗi số hạng là tích của hai số ít nhất bằng 0. Giá trị $\mu$ đạt được tại một điểm của $S$. Tổng bằng 0 khi và chỉ khi $\lambda_s = 0$ với mỗi $s$ có $cs > \mu$. Khi đó $x$ nằm trong bao lồi của các điểm có $cs = \mu$. Ngược lại, $cx = \mu$ với mỗi $x$ trong bao lồi này. Với giá trị lớn nhất, hãy lấy $-c$.
2. Trước hết cho $F \in \mathcal{F}$, và cho $\chi^F$ là trung điểm của hai điểm $p, q \in P_{\mathcal{F}}$. Mọi điểm của $P_{\mathcal{F}}$ có các tọa độ từ 0 đến 1. Trung bình của hai số như thế chỉ bằng 0 khi cả hai bằng 0, và chỉ bằng 1 khi cả hai bằng 1. Vậy $p = q = \chi^F$, và $\chi^F$ là một góc. Bây giờ cho $x$ là một góc, và viết $x = \sum_F \lambda_F \chi^F$ dưới dạng một tổ hợp lồi. Lấy một tập $G$ với $\lambda_G > 0$. Nếu $\lambda_G = 1$ thì $x = \chi^G$. Nếu $\lambda_G < 1$ thì $x = \lambda_G \chi^G + (1 - \lambda_G) r$ với $r = \sum_{F \ne G} \frac{\lambda_F}{1 - \lambda_G} \chi^F \in P_{\mathcal{F}}$. Vì $x$ là một góc, $\chi^G = r = x$.
:::

::: lean prop:pldy-linear-over-hull
:::

@fig:pldy-hull cho thấy ví dụ này. Hai vectơ liên thuộc bất kỳ trong số đó khác nhau 1 đơn vị ở bốn tọa độ, nên khoảng cách giữa chúng là $\sqrt{4} = 2$. Đa diện lồi nằm trong một không gian sáu chiều, nhưng nó là một tam giác phẳng.

::: figure fig:pldy-hull {fig=c7-pldy-hull width=0.9}
Ba cặp ghép hoàn hảo của đồ thị đầy đủ có bốn đỉnh, vẽ thành ba góc của một tam giác cạnh 2 trong $\mathbb{R}^6$. Các đường nét đứt nối những điểm có cùng chi phí. Chi phí 7 ở góc bên trái, và chi phí giảm theo hướng mũi tên cho đến khi đường cuối cùng chạm tam giác tại cặp ghép $\{13, 24\}$, với chi phí 4.
:::

## Hệ bất đẳng thức đúng

Bây giờ ta tìm giá trị nhỏ nhất của $cx$ trên một đa diện lồi. Một bài toán quy hoạch tuyến tính làm được việc này nếu ta biết một hệ bất đẳng thức của đa diện lồi. Theo @prop:cvxs-minkowski-weyl-bounded, có một hệ như thế với hữu hạn hàng, nhưng làm sao tìm được nó cho cả một họ bài toán? Có một nửa dễ và một nửa khó. Hãy viết ra các điều kiện tuyến tính mà mỗi tập chấp nhận được đều thỏa mãn, và gọi $Q$ là tập mọi $x$ thỏa mãn các điều kiện đó. Khi đó $Q$ chứa mỗi $\chi^F$, và vì $Q$ lồi nên $P_{\mathcal{F}} \subseteq Q$. Vậy giá trị nhỏ nhất của $cx$ trên $Q$ là giá trị của một bài toán nới lỏng (@def:gopt-relaxation). Nửa khó là $Q \subseteq P_{\mathcal{F}}$, tức là “không thiếu bất đẳng thức nào”. Với các tập đa diện của tập sách này, ta dùng các góc.

::: corollary cor:pldy-right-system (Khi nào một hệ là đúng)
Cho $Q = \{x \in \mathbb{R}^E : Ax \le b\}$ bị chặn, và cho các góc của $Q$ là đúng các vectơ $\chi^F$ với $F \in \mathcal{F}$. Khi đó $Q = P_{\mathcal{F}}$. Nếu mỗi góc của $Q$ là một điểm nguyên, $Q \subseteq [0, 1]^E$, và các điểm nguyên của $Q$ là các vectơ $\chi^F$ với $F \in \mathcal{F}$, thì ta cũng có $Q = P_{\mathcal{F}}$.
:::

::: proof
Một tập đa diện bị chặn là bao lồi của các góc của nó theo @prop:cvxs-minkowski-weyl-bounded. Từ đó có khẳng định thứ nhất. Trong trường hợp thứ hai, mỗi góc của $Q$ là một điểm nguyên của $Q$, nên nó là một $\chi^F$ nào đó, và $Q \subseteq P_{\mathcal{F}}$. Bao hàm còn lại đúng vì $Q$ lồi và chứa mỗi $\chi^F$.
:::

::: lean cor:pldy-right-system
:::

::: example ex:pldy-k4 (Các cặp ghép hoàn hảo của bốn thị trấn)
Một cặp ghép hoàn hảo có đúng một cạnh tại mỗi đỉnh $v$. Gọi $\delta(v)$ là tập các cạnh tại $v$. Khi đó các vectơ liên thuộc thỏa mãn
$$ x(\delta(v)) = 1 \quad (v = 1, 2, 3, 4), \qquad x \ge 0 . $$
Hệ này có đúng không? Các phương trình là
$$ \begin{aligned} x_{12} + x_{13} + x_{14} &= 1, & \quad x_{12} + x_{23} + x_{24} &= 1, \\ x_{13} + x_{23} + x_{34} &= 1, & \quad x_{14} + x_{24} + x_{34} &= 1 . \end{aligned} $$
Cộng hai phương trình đầu rồi trừ đi hai phương trình cuối. Ta được $2x_{12} - 2x_{34} = 0$, nên $x_{12} = x_{34}$. Tương tự, $x_{13} = x_{24}$ và $x_{14} = x_{23}$. Vậy một nghiệm chỉ có ba số tự do $\alpha = x_{12}$, $\beta = x_{13}$ và $\gamma = x_{14}$, cả ba đều ít nhất bằng 0 và có tổng bằng 1. Khi đó
$$ x = \alpha\, \chi^{\{12, 34\}} + \beta\, \chi^{\{13, 24\}} + \gamma\, \chi^{\{14, 23\}} $$
là một tổ hợp lồi của ba cặp ghép. Hệ này đúng.
:::

Cũng hệ đó lại sai với đồ thị đầy đủ có 6 đỉnh. Lấy hai tam giác không có đỉnh chung, rồi đặt $x_e = 1/2$ trên sáu cạnh của chúng và $x_e = 0$ trên chín cạnh còn lại. Khi đó mỗi đỉnh có tổng bằng 1. Nhưng một cặp ghép hoàn hảo của 6 đỉnh có một số lẻ cạnh nối hai tam giác, tức là ít nhất một. Vậy $x(D) \ge 1$ đúng với tập $D$ gồm chín cạnh nối chúng, còn điểm của ta có $x(D) = 0$. Chương 6 tìm ra các bất đẳng thức còn thiếu.

::: check chk:pldy-polytope
1. Cho $E = \{1, 2, 3\}$, và cho $\mathcal{F}$ là họ các tập có đúng hai phần tử. Hãy viết ba vectơ liên thuộc, và tìm một hệ phương trình và bất đẳng thức cho đa diện lồi.
2. Với những chi phí nào của các con đường thì cả ba cặp ghép của bốn thị trấn cùng tối ưu? Hãy cho một ví dụ với các chi phí khác nhau.
3. Họ $\mathcal{F}$ khác rỗng và $c(F) \ge 5$ với mỗi $F \in \mathcal{F}$. Vì sao $cx \ge 5$ với mỗi $x \in P_{\mathcal{F}}$?
:::
