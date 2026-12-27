---
title: "Các số một nửa trên hai tam giác"
source: content/C7-combinatorial-optimization/06-matching-polytope/01-mpol-opening.md
source_hash: "374354c0"
translator: agent
reviewed_by: ""
---

Hãy trở lại với sáu người chơi. Đồ thị có các tam giác $abc$ và $def$ cùng các cạnh $ad$, $be$, $cf$. Trước khi đọc tiếp, hãy viết ra mọi cặp ghép hoàn hảo của nó, và tìm cặp ghép rẻ nhất nếu một cạnh trong một tam giác có chi phí 1 và một cạnh giữa hai tam giác có chi phí 10.

Một cặp ghép hoàn hảo chứa ít nhất một cạnh giữa hai tam giác. Nếu nó chứa $ad$, thì $b$ được ghép với $c$ hoặc với $e$. Trong trường hợp thứ nhất, $e$ đi với $f$; trong trường hợp thứ hai, $c$ đi với $f$. Vậy có bốn cặp ghép hoàn hảo:
$$ \{ad, be, cf\}, \qquad \{ad, bc, ef\}, \qquad \{be, ac, df\}, \qquad \{cf, ab, de\} . $$
Cặp ghép đầu tiên có chi phí 30, ba cặp ghép còn lại có chi phí 12.

## Các phương trình chưa đủ

Bây giờ hãy để một bài toán quy hoạch tuyến tính chọn. Nó có một ẩn $x_e \ge 0$ cho mỗi cạnh trong chín cạnh, và phương trình $x(\delta(v)) = 1$ cho mỗi đỉnh $v$. Điểm $h$ với $h_e = \frac12$ trên sáu cạnh của hai tam giác và $h_e = 0$ trên ba cạnh còn lại thỏa tất cả các điều kiện này. Nó có chi phí 3.

Các phương trình cho phép những gì? Có sáu phương trình cho chín ẩn. Hãy chọn tùy ý $p = x_{ad}$, $q = x_{be}$ và $r = x_{cf}$. Các phương trình tại $a$, $b$, $c$ là
$$ x_{ab} + x_{ac} = 1 - p, \qquad x_{ab} + x_{bc} = 1 - q, \qquad x_{ac} + x_{bc} = 1 - r . $$
Cộng hai phương trình đầu rồi trừ đi phương trình thứ ba. Ta được $x_{ab} = \frac12 (1 - p - q + r)$, và tương tự ta được $x_{ac}$ và $x_{bc}$. Tam giác $def$ có cùng ba phương trình ấy, nên $x_{de} = x_{ab}$, $x_{df} = x_{ac}$ và $x_{ef} = x_{bc}$. Chín điều kiện $x_e \ge 0$ trở thành sáu điều kiện cho ba số:
$$ p, q, r \ge 0, \qquad p + q \le 1 + r, \qquad p + r \le 1 + q, \qquad q + r \le 1 + p . $$ {#eq:mpol-double-pyramid}

Sáu mặt phẳng này giới hạn một hình chóp kép. Các góc $(p, q, r)$ của nó là
$$ (1, 1, 1), \qquad (1, 0, 0), \qquad (0, 1, 0), \qquad (0, 0, 1), \qquad (0, 0, 0) . $$
Bốn góc trong số đó là bốn cặp ghép hoàn hảo, theo thứ tự của danh sách ở trên. Góc thứ năm là $h$. Nó không phải là một tổ hợp lồi của các góc kia, vì một góc không bao giờ là một tổ hợp lồi của những điểm khác.

## Một lát cắt loại bỏ góc ấy

Một bất đẳng thức duy nhất tách $h$ khỏi các cặp ghép. Đặt $U = \{a, b, c\}$. Lát cắt $\delta(U)$ gồm $ad$, $be$ và $cf$. Mỗi cặp ghép hoàn hảo có một cạnh trong đó, vì $U$ có một số lẻ đỉnh. Vậy mỗi cặp ghép hoàn hảo thỏa $x(\delta(U)) = p + q + r \ge 1$. Nhưng $h(\delta(U)) = 0$. Mặt phẳng $p + q + r = 1$ đi qua các góc $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$. Nó cắt hình chóp kép thành hai hình chóp, và bỏ đi hình chóp có góc $h$. Phần còn lại là hình chóp có bốn góc là bốn cặp ghép. Vậy với đồ thị này, không còn thiếu gì nữa.

Với bất đẳng thức mới, chi phí tốt nhất là 12. Thật vậy, chi phí của $x$ là $10(p + q + r)$ cộng với các giá trị trên sáu cạnh còn lại. Các giá trị ấy có tổng $3 - (p + q + r)$, vì cả chín giá trị cộng lại bằng một nửa tổng của sáu phương trình. Vậy chi phí là $3 + 9(p + q + r) \ge 12$.

## Đa diện lồi và hệ bất đẳng thức

::: definition def:mpol-perfect (Đa diện cặp ghép hoàn hảo) {lean="none: Mathlib có cặp ghép hoàn hảo của đồ thị đơn, nhưng không có bao lồi của các vectơ liên thuộc của chúng"}
Cho $G = (V, E)$ là một đồ thị. **Đa diện cặp ghép hoàn hảo** của $G$ là bao lồi của các vectơ liên thuộc của các cặp ghép hoàn hảo của $G$ trong $\mathbb{R}^E$. Ta viết $\operatorname{PM}(G)$ cho nó.
:::

Nó là đa diện lồi của một bài toán theo nghĩa của @def:pldy-polytope-of-problem. Vậy một cặp ghép hoàn hảo rẻ nhất có chi phí $\min \{cx : x \in \operatorname{PM}(G)\}$, và các góc của đa diện lồi là các vectơ $\chi^M$ của các cặp ghép hoàn hảo $M$ (@prop:pldy-linear-over-hull). Nếu $G$ không có cặp ghép hoàn hảo thì đa diện lồi này rỗng. Trong chương này, một đồ thị có thể có cạnh song song, nhưng không có khuyên: một khuyên không nằm trong cặp ghép nào.

Một tập $U \subseteq V$ là *lẻ* nếu nó có một số lẻ đỉnh. Mỗi cặp ghép hoàn hảo cho một nghiệm của hệ
$$ x_e \ge 0 \ (e \in E), \qquad x(\delta(v)) = 1 \ (v \in V), \qquad x(\delta(U)) \ge 1 \ (U \subseteq V \text{ lẻ}) . $$ {#eq:mpol-system}
Phần thứ ba có một bất đẳng thức cho mỗi [[odd-cut|lát cắt lẻ]] $\delta(U)$. Ta gọi nó là *bất đẳng thức lát cắt lẻ* của $U$.

Một số bất đẳng thức không cho biết điều gì mới:

- Nếu $U = \{v\}$ thì bất đẳng thức suy ra từ phương trình của $v$.
- Nếu $n$ chẵn thì $U$ và $V \setminus U$ đều lẻ và có cùng một lát cắt. Vậy với $n = 4$, mỗi lát cắt lẻ là hình sao của một đỉnh, và không có gì mới.
- Nếu $n$ lẻ thì $U = V$ là một tập lẻ và có lát cắt rỗng. Bất đẳng thức nói rằng $0 \ge 1$. Vậy hệ không có nghiệm, và như thế là đúng: đồ thị không có cặp ghép hoàn hảo.

::: example ex:mpol-k4 (Bốn đỉnh)
Đồ thị đầy đủ $K_4$ trên 1, 2, 3, 4 có ba cặp ghép hoàn hảo, $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$. Ba điểm $\chi^M$ không thẳng hàng. Vậy $\operatorname{PM}(K_4)$ là một tam giác trong không gian $\mathbb{R}^6$, như @ex:pldy-k4 cũng đã tìm ra. Lấy tổng các phương trình tại 1 và 2 trừ đi các phương trình tại 3 và 4. Ta được $2 x_{12} = 2 x_{34}$. Tương tự, $x_{13} = x_{24}$ và $x_{14} = x_{23}$. Cùng với $x \ge 0$ và phương trình $x_{12} + x_{13} + x_{14} = 1$, đó chính là tam giác ấy, mà không cần đến lát cắt lẻ nào.
:::

::: pitfall pit:mpol-convex (Một tổ hợp lồi không phải là một lựa chọn)
Điểm $h$ cho mỗi người chơi “trung bình” một bạn cặp. Nhưng không cách rút thăm nào dùng được nó. Một cách rút thăm chọn ra một cặp ghép hoàn hảo cho mỗi cạnh $e$ một xác suất $x_e$, và $x$ này nằm trong $\operatorname{PM}(G)$. Buổi tối nào cũng có ít nhất một cặp nối hai thị trấn, nên ba cặp nối hai thị trấn có các xác suất với tổng ít nhất bằng 1.
:::

::: check chk:mpol-opening
1. Tìm điểm của hình chóp kép với $p = q = r = \frac13$. Sáu giá trị còn lại là bao nhiêu? Nó có phải là một tổ hợp lồi của bốn cặp ghép không?
2. Các cạnh trong hai tam giác có chi phí 1 và các cạnh giữa hai tam giác có chi phí 0. Chi phí nhỏ nhất là bao nhiêu đối với các phương trình cùng với $x \ge 0$, và đối với các cặp ghép hoàn hảo?
3. Nối hai tam giác bằng đúng một cạnh. Bất đẳng thức lát cắt lẻ cho biết gì về cạnh này?
4. Một đồ thị có các đỉnh $a, b, c, d, e, f, g$ và một số cạnh. Vì sao hệ @eq:mpol-system không có nghiệm?
:::
