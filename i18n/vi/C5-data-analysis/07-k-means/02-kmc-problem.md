---
title: "Bài toán k-means"
source: content/C5-data-analysis/07-k-means/02-kmc-problem.md
source_hash: "1b34f37a"
translator: agent
reviewed_by: ""
---

Một cụm tốt có các điểm nằm gần tâm của nó. Bài toán k-means biến ý này thành một con số cần làm cho nhỏ.

::: definition def:kmc-objective (Bài toán k-means)
Cho $x_1, \dots, x_n \in \mathbb{R}^p$ và $1 \le k \le n$. Với một tập chỉ số khác rỗng $C$, trung bình là $\bar x_C = \frac{1}{|C|} \sum_{i \in C} x_i$, và
$$ W(C) = \sum_{i \in C} \lVert x_i - \bar x_C \rVert^2 , $$
với $W(\emptyset) = 0$. **Tổng bình phương trong cụm** của một phân hoạch $\mathcal{C} = \{C_1, \dots, C_k\}$ thành nhiều nhất $k$ cụm là $W(\mathcal{C}) = W(C_1) + \dots + W(C_k)$. Với các tâm $M = (m_1, \dots, m_k)$ trong $\mathbb{R}^p$, ta cũng viết
$$ W(\mathcal{C}, M) = \sum_{j=1}^{k} \sum_{i \in C_j} \lVert x_i - m_j \rVert^2 . $$
**Bài toán k-means** tìm một phân hoạch thành nhiều nhất $k$ cụm có giá trị $W_k$ nhỏ nhất của $W(\mathcal{C})$.
:::

Ta cho phép các cụm rỗng để các nhãn $\ell_i \in \{1, \dots, k\}$ luôn cho một phân hoạch. Điều này không làm thay đổi $W_k$, vì tách một cụm không bao giờ làm tăng $W$, như ta sẽ thấy dưới đây.

## Trung bình là tâm tốt nhất

::: proposition prop:kmc-mean (Trung bình cực tiểu hóa tổng bình phương)
Cho $y_1, \dots, y_m \in \mathbb{R}^p$ có trung bình $\bar y$. Với mọi $c \in \mathbb{R}^p$,
$$ \sum_{i=1}^{m} \lVert y_i - c \rVert^2 = \sum_{i=1}^{m} \lVert y_i - \bar y \rVert^2 + m \lVert \bar y - c \rVert^2 . $$ {#eq:kmc-mean}
Vậy $c = \bar y$ là điểm duy nhất tại đó tổng ở vế trái nhỏ nhất.
:::

::: proof
Viết $y_i - c = (y_i - \bar y) + (\bar y - c)$ và khai triển bình phương:
$$ \lVert y_i - c \rVert^2 = \lVert y_i - \bar y \rVert^2 + 2 (\bar y - c)^{\mathsf T} (y_i - \bar y) + \lVert \bar y - c \rVert^2 . $$
Lấy tổng theo $i$. Các số hạng ở giữa cho $2 (\bar y - c)^{\mathsf T} \sum_i (y_i - \bar y) = 0$, vì $\sum_i y_i = m \bar y$. Đây chính là @eq:kmc-mean. Số hạng cuối của nó dương khi $c \ne \bar y$.
:::

Đây là đẳng thức của phương sai, $E(Y - c)^2 = \operatorname{Var} Y + (EY - c)^2$, với phân phối đều trên các điểm. Nó có ba công dụng trong chương này.

Thứ nhất, tổng bình phương của một cụm chỉ phụ thuộc vào các khoảng cách bên trong nó. Đặt $c = x_l$ trong @eq:kmc-mean cho các điểm của $C$, ta được $\sum_{i \in C} \lVert x_i - x_l \rVert^2 = W(C) + |C| \lVert \bar x_C - x_l \rVert^2$. Lấy tổng theo $l \in C$ cho $2 |C| W(C)$, nên
$$ W(C) = \frac{1}{2 |C|} \sum_{i \in C} \sum_{l \in C} \lVert x_i - x_l \rVert^2 . $$ {#eq:kmc-pairs}
Các bình phương khoảng cách đến từ ma trận Gram theo @thm:dmx-gram-distance. Vậy một chương trình có thể tìm $W$ từ một ma trận các bình phương khoảng cách Euclid, mà không cần các điểm.

Thứ hai, tổng bình phương toàn phần tách ra. Gọi $\bar x$ là trung bình của mọi điểm, và $T = \sum_i \lVert x_i - \bar x \rVert^2 = (n - 1) \operatorname{tr} S$ với ma trận hiệp phương sai mẫu $S$. Đặt $c = \bar x$ trong @eq:kmc-mean cho mỗi cụm rồi cộng lại:
$$ T = W(\mathcal{C}) + B(\mathcal{C}) , \qquad B(\mathcal{C}) = \sum_{j=1}^{k} |C_j| \, \lVert \bar x_{C_j} - \bar x \rVert^2 . $$ {#eq:kmc-total}
Tổng $T$ không phụ thuộc vào phân hoạch. Vậy phân hoạch có $W$ nhỏ nhất cũng là phân hoạch có các trung bình nằm xa $\bar x$ nhất, có trọng số theo kích thước. Với các con chim cánh cụt đã chuẩn hóa, $T = 341 \cdot 4 = 1364$. Các cụm của @fig:kmc-opening có $W = 378.28$ và $B = 985.72$, nên chúng giữ 72.3 phần trăm của tổng.

Thứ ba, đặt $c = \bar x_{A \cup B}$ trong @eq:kmc-mean cho các điểm của $A$ và cho các điểm của $B$, hai tập rời nhau. Điều này cho $W(A \cup B) \ge W(A) + W(B)$. Vậy tách một cụm không bao giờ làm tăng $W$, và $W_1 \ge W_2 \ge \dots \ge W_n = 0$.

## Phân hoạch tốt nhất cho các tâm đã cho

::: definition def:kmc-voronoi (Ô Voronoi và phân hoạch Voronoi)
Cho $M = (m_1, \dots, m_k)$ là các tâm trong $\mathbb{R}^p$. **Ô Voronoi** của $m_j$ là
$$ V_j = \{ x \in \mathbb{R}^p : \lVert x - m_j \rVert \le \lVert x - m_l \rVert \text{ for } l = 1, \dots, k \} . $$
**Phân hoạch Voronoi** của các điểm theo $M$ đặt $x_i$ vào cụm $C_j$ với $j$ nhỏ nhất sao cho $x_i \in V_j$. Vậy mỗi điểm đi về một tâm gần nhất, và khi hòa thì về tâm có chỉ số nhỏ nhất. Ta viết
$$ \varphi(M) = \sum_{i=1}^{n} \min_{1 \le j \le k} \lVert x_i - m_j \rVert^2 . $$ {#eq:kmc-phi}
:::

Bất đẳng thức $\lVert x - m_j \rVert^2 \le \lVert x - m_l \rVert^2$ được viết lại thành $2 (m_l - m_j)^{\mathsf T} x \le \lVert m_l \rVert^2 - \lVert m_j \rVert^2$. Khi $m_l \ne m_j$, đây là một nửa không gian đóng, giới hạn bởi siêu phẳng gồm các điểm cách đều $m_j$ và $m_l$. Vậy $V_j$ là giao của nhiều nhất $k - 1$ nửa không gian, một đa diện lồi. Trong mặt phẳng, biên của các ô nằm trên các đường trung trực của các cặp tâm, như trong @fig:kmc-voronoi.

::: figure fig:kmc-voronoi {fig=c5-kmc-voronoi width=0.8}
Sáu mươi điểm phân phối đều trong một hình chữ nhật và các ô Voronoi của ba tâm $c_1 = (1.5, 1)$, $c_2 = (4.5, 1.5)$ và $c_3 = (2.5, 3.2)$, vẽ bằng các chấm lớn. Mỗi điểm mang ký hiệu của ô chứa nó, và các ô chứa 20, 25 và 15 điểm. Các hình vuông rỗng là trung bình của các điểm trong mỗi ô. Chi phí theo các tâm là $W(\mathcal{C}, M) = 89.59$, và theo các trung bình thì nó giảm xuống $W(\mathcal{C}) = 81.07$.
:::

::: proposition prop:kmc-voronoi (Phân hoạch Voronoi là tốt nhất cho các tâm đã cho)
Cho $M = (m_1, \dots, m_k)$ là các tâm.

1. Mọi phân hoạch $\mathcal{C}$ thành nhiều nhất $k$ cụm có $W(\mathcal{C}, M) \ge \varphi(M)$, với dấu bằng xảy ra cho phân hoạch Voronoi của $M$.
2. Giá trị nhỏ nhất của $\varphi$ trên mọi $M \in (\mathbb{R}^p)^k$ là $W_k$, và các trung bình của các cụm của một phân hoạch tối ưu đạt được giá trị đó.
:::

::: proof
Với phần 1, so sánh các số hạng của từng điểm. Nếu $x_i$ nằm trong $C_j$, số hạng của nó trong $W(\mathcal{C}, M)$ là $\lVert x_i - m_j \rVert^2 \ge \min_l \lVert x_i - m_l \rVert^2$, số hạng của nó trong $\varphi(M)$. Phân hoạch Voronoi đặt mỗi điểm cùng với một tâm gần nhất, nên mọi số hạng bằng nhau.

Với phần 2, cho $\mathcal{C}$ là một phân hoạch bất kỳ và cho $M$ chứa các trung bình của các cụm của nó, với một điểm bất kỳ cho cụm rỗng. Khi đó $W(\mathcal{C}) = W(\mathcal{C}, M) \ge \varphi(M)$ theo phần 1. Vậy với một phân hoạch tối ưu, $W_k \ge \varphi(M)$. Bây giờ cho $M$ là các tâm bất kỳ và $\mathcal{V}$ là phân hoạch Voronoi của chúng. Theo phần 1 và @prop:kmc-mean, áp dụng cho từng cụm,
$$ \varphi(M) = W(\mathcal{V}, M) \ge W(\mathcal{V}) \ge W_k . $$
Hai bất đẳng thức cùng nhau cho $\min_M \varphi(M) = W_k$, đạt tại các trung bình của một phân hoạch tối ưu.
:::

Trong @fig:kmc-voronoi, các tâm không phải là trung bình của các ô của chúng, và dời chúng về các trung bình làm chi phí giảm từ 89.59 xuống 81.07. Các tâm mới có các ô mới, và một số điểm đổi ô. @sec:kmc-lloyd lặp lại hai bước này cho đến khi không còn gì thay đổi.

## Bài toán đầy đủ là khó

Với các tâm đã cho, phân hoạch tốt nhất dễ tìm (@prop:kmc-voronoi), và các tâm tốt nhất cho một phân hoạch đã cho cũng vậy (@prop:kmc-mean). Bài toán đầy đủ thì khó. Dasgupta đã chứng minh rằng bài toán k-means với $k = 2$ là NP-khó khi số chiều $p$ là một phần của đầu vào [@dasgupta2008]. Aloise, Deshpande, Hansen và Popat đưa ra một chứng minh ngắn cho cùng sự kiện đó [@aloise2009]. Một chứng minh trước đó của Drineas, Frieze, Kannan, Vempala và Vinay không đúng. Vậy chưa có chương trình nào được biết là tìm được $W_2$ trong thời gian đa thức theo $n$ và $p$ cho mọi dữ liệu.

Một vài trường hợp đặc biệt thì dễ. Trên đường thẳng, $p = 1$, mỗi ô Voronoi là một khoảng, nên một cụm tối ưu là một dãy các điểm liên tiếp theo thứ tự đã sắp. Khi đó quy hoạch động trên các điểm đã sắp tìm được $W_k$ trong $O(k n^2)$ phép toán. Trong thực hành, các chương trình dùng phép tìm kiếm cục bộ nhanh của mục tiếp theo.

::: check chk:kmc-problem
1. Ba điểm trên đường thẳng nằm tại 0, 1 và 5. Tìm $W$ của phân hoạch $\{0, 1\}, \{5\}$ theo hai cách, bằng trung bình và bằng @eq:kmc-pairs.
2. Chứng tỏ rằng $W(\mathcal{C})$ không thay đổi khi mọi điểm dời đi cùng một vectơ, và nó được nhân với $a^2$ khi mọi điểm được nhân với một số $a$.
3. Hai tâm là $m_1 = (0, 0)$ và $m_2 = (2, 0)$. Mô tả các ô Voronoi của chúng, và cho biết điểm $(1, 5)$ đi về đâu.
:::
