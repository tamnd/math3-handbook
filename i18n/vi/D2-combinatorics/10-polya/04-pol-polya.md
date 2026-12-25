---
title: Định lý Pólya
source: content/D2-combinatorics/10-polya/04-pol-polya.md
source_hash: "4ca95ebf"
translator: agent
reviewed_by: ""
---

Chỉ số chu trình tại $p_j = k$ đếm mọi cách tô màu sai khác $G$. Hàng hình của @fig:pol-opening đòi hỏi nhiều hơn: số các lớp có một số mặt cho trước của mỗi màu. Định lý Pólya tìm tất cả các số này cùng lúc, dưới dạng các hệ số của một đa thức. Ý tưởng là gán cho mỗi màu một biến, và đặt các tổng lũy thừa của các biến vào chỗ của các $p_j$.

## Trọng số và bảng kê

Cho $G$ là một nhóm hoán vị trên $X$, và cho các màu là $1, \dots, k$. Gán cho màu $i$ biến $y_i$, và gán cho cách tô màu $f : X \to [k]$ trọng số
$$ w(f) = \prod_{x \in X} y_{f(x)} = y_1^{a_1} y_2^{a_2} \cdots y_k^{a_k} , $$
trong đó $a_i$ là số điểm có màu $i$. Cách tô màu $g \cdot f = f \circ g^{-1}$ có cùng các màu ở những điểm khác, nên nó có cùng trọng số. Vậy mọi cách tô màu trong một quỹ đạo $O$ có chung một trọng số, $w(O)$.

::: definition def:pol-pattern-inventory (Bảng kê mẫu)
**Bảng kê mẫu** của $G$ với $k$ màu là đa thức $\sum_O w(O)$, lấy tổng trên các quỹ đạo $O$ của các cách tô màu $X \to [k]$ dưới $G$.
:::

::: lean def:pol-pattern-inventory
:::

Hệ số của $y_1^{a_1} \cdots y_k^{a_k}$ trong bảng kê mẫu là số các quỹ đạo mà các cách tô màu trong đó có $a_i$ điểm màu $i$ với mỗi $i$. Tại $y_1 = \dots = y_k = 1$, bảng kê là số của mọi quỹ đạo. Hai màu đen và trắng với các biến $b$ và $w$ cho bảng kê các mặt của hình lập phương
$$ b^6 + b^5 w + 2 b^4 w^2 + 2 b^3 w^3 + 2 b^2 w^4 + b w^5 + w^6 , $$
đọc ra từ @fig:pol-opening.

## Định lý

Chứng minh của bổ đề Burnside vẫn đúng với trọng số.

::: lemma lem:pol-weighted-burnside (Bổ đề Burnside có trọng số)
Cho $G$ tác động trên một tập hữu hạn $Y$, và cho $w$ là một hàm trên $Y$ lấy giá trị trong một vành chứa các số hữu tỉ, sao cho $w(g \cdot y) = w(y)$ với mọi $g$ và $y$. Viết $w(O)$ cho giá trị của nó trên một quỹ đạo $O$. Khi đó
$$ \sum_{O} w(O) = \frac{1}{\lvert G \rvert} \sum_{g \in G} \; \sum_{y \,:\, g \cdot y = y} w(y) . $$
:::

::: proof
Lấy tổng $w(y)$ trên các cặp $(g, y)$ với $g \cdot y = y$. Lấy tổng theo $g$, ta được $\sum_g \sum_{g \cdot y = y} w(y)$. Lấy tổng theo $y$, ta được $\sum_y \lvert G_y \rvert \, w(y)$. Như trong chứng minh của @thm:pol-burnside, các điểm của một quỹ đạo $O$ cho $\lvert O \rvert$ số hạng bằng $(\lvert G \rvert / \lvert O \rvert) \, w(O)$, và tổng của chúng là $\lvert G \rvert \, w(O)$.
:::

::: lean lem:pol-weighted-burnside
:::

Với $w \equiv 1$, bổ đề chính là @thm:pol-burnside.

::: theorem thm:pol-polya (Định lý Pólya) {lean="none: rests on the weighted Burnside lemma and the count of fixed colourings by cycles"}
Cho $G$ là một nhóm hoán vị trên $X$. Bảng kê mẫu của $G$ với $k$ màu là chỉ số chu trình $Z(G)$ trong đó mỗi $p_j$ được thay bằng tổng lũy thừa
$$ p_j = y_1^j + y_2^j + \dots + y_k^j . $$ {#eq:pol-power-sum}
:::

::: proof
Áp dụng @lem:pol-weighted-burnside cho các cách tô màu, với trọng số $w(f)$. Cố định $g \in G$ với các chu trình $C_1, \dots, C_c$. Theo @lem:pol-fixed-colourings, các cách tô màu được $g$ giữ cố định là các cách tô mỗi chu trình $C_t$ bằng một màu $i_t$. Một cách tô màu như vậy có trọng số $y_{i_1}^{\lvert C_1 \rvert} \cdots y_{i_c}^{\lvert C_c \rvert}$. Các màu $i_1, \dots, i_c$ được chọn tự do, nên tổng của các trọng số này phân tích thành tích:
$$ \sum_{g \cdot f = f} w(f) = \prod_{t=1}^{c} \bigl( y_1^{\lvert C_t \rvert} + \dots + y_k^{\lvert C_t \rvert} \bigr) = p_1^{m_1(g)} p_2^{m_2(g)} \cdots p_n^{m_n(g)} . $$
Chia tổng trên $g$ cho $\lvert G \rvert$.
:::

Định lý còn được gọi là **định lý đếm Pólya**. Nó thay một phép đếm quỹ đạo, vốn cần đến nhóm, bằng một phép thế vào một đa thức. Nhóm chỉ tham gia qua chỉ số chu trình của nó, nên hai nhóm có cùng chỉ số chu trình thì có cùng các bảng kê. `Inventory` trong `examples/D2/polya` thực hiện phép thế cho hai màu, với $p_j = 1 + y^j$, và hệ số của $y^j$ đếm các lớp có $j$ điểm mang màu thứ hai.

## Hai ví dụ

Với các đỉnh của một hình vuông, đặt $p_j = b^j + w^j$ vào @eq:pol-square. Số hạng của phép đồng nhất là $(b + w)^4$, và hệ số của $b^2 w^2$ trong nó là 6. Số hạng $2 p_4$ không có đơn thức nào như vậy. Số hạng $3 p_2^2 = 3 (b^2 + w^2)^2$ cho $3 \cdot 2$, và số hạng $2 p_1^2 p_2$ cho $2 \cdot 2$. Vậy hệ số trong bảng kê là $(6 + 6 + 4)/8 = 2$. Theo cùng cách, toàn bộ bảng kê là
$$ b^4 + b^3 w + 2 b^2 w^2 + b w^3 + w^4 , $$
và @fig:pol-inventory vẽ 6 lớp cùng với các số hạng của chúng.

::: figure fig:pol-inventory {fig=d2-pol-inventory width=0.95}
6 cách tô các đỉnh của một hình vuông bằng hai màu, sai khác phép quay và phép phản xạ, đặt dưới các số hạng của bảng kê mẫu. Hai cách tô có hai đỉnh đen được tô màu: các đỉnh đen kề nhau trong một cách và đối diện nhau trong cách kia, nên $b^2 w^2$ có hệ số 2.
:::

Với các mặt của một hình lập phương và ba màu $r$, $s$ và $t$, có bao nhiêu lớp có hai mặt của mỗi màu? Đặt $p_j = r^j + s^j + t^j$ vào @eq:pol-cube và tìm hệ số của $r^2 s^2 t^2$ theo từng số hạng.

1. Trong $p_1^6$, đó là hệ số đa thức $6!/(2! \, 2! \, 2!) = 90$.
2. Trong $p_1^2 p_4$, đó là 0, vì $p_4$ tô 4 mặt bằng một màu.
3. Trong $p_1^2 p_2^2$, hai chu trình độ dài 2 phải nhận hai màu khác nhau và hai mặt cố định nhận màu thứ ba. Có $3 \cdot 2 = 6$ cách.
4. Trong $p_3^2$, đó là 0.
5. Trong $p_2^3$, ba chu trình độ dài 2 nhận ba màu, theo $3! = 6$ cách.

Vậy số cần tìm là $(90 + 3 \cdot 6 + 6 \cdot 6)/24 = 144/24 = 6$. Tổng của mọi hệ số là 57, số đã tìm ở @sec:pol-cycle-index.

::: check chk:pol-polya
1. Tìm bảng kê mẫu của $C_3$ trên 3 vị trí với hai màu $b$ và $w$, và liệt kê một vòng cổ cho mỗi số hạng.
2. Với bảng kê các mặt của hình lập phương, có bao nhiêu lớp có 3 mặt đen? Mô tả chúng.
3. Tìm hệ số của $b^4 w^4$ trong bảng kê các đỉnh của một hình lập phương với hai màu.
:::
