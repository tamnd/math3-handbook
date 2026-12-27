---
title: "Định lý về giao của hai matroid"
source: content/C7-combinatorial-optimization/08-matroids/05-mati-intersection.md
source_hash: "be971904"
translator: agent
reviewed_by: ""
---

Trở lại chín con đường, với con đường $f$ có màu 4. Chương trình nói rằng chỉ lấy được bốn con đường. Chia các cạnh thành $S = \{a, b, c, e, h\}$ và phần còn lại $T = \{d, f, g, i\}$. Một tập không có chu trình có nhiều nhất $r_1(S) = 3$ cạnh trong $S$, vì $S$ chỉ nối bốn làng. Một tập có các màu khác nhau có nhiều nhất $r_2(T) = 1$ cạnh trong $T$. Vậy một tập tốt cho cả hai quy tắc có nhiều nhất $3 + 1 = 4$ cạnh. Tổng nhỏ này chứng minh giá trị lớn nhất, và @fig:mati-certificate cho thấy nó.

## Một cận luôn đạt được

Cho $M_1$ và $M_2$ là hai matroid trên cùng một tập $E$, với các hàm hạng $r_1$ và $r_2$. Bài toán về **giao của hai matroid** (matroid intersection) yêu cầu tìm một tập lớn nhất độc lập trong cả hai matroid. Ta gọi các tập độc lập trong cả hai matroid là *tập độc lập chung*. Với mỗi tập $I$ như vậy, và với mỗi $S \subseteq E$, ta có
$$ \lvert I \rvert = \lvert I \cap S \rvert + \lvert I \setminus S \rvert \le r_1(S) + r_2(E \setminus S) . $$ {#eq:mati-weak}

::: theorem thm:mati-intersection (Edmonds: giao của hai matroid) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra, nửa dễ ở exr:mati-lean-bound"}
Cho $M_1$ và $M_2$ là hai matroid trên $E$ với các hàm hạng $r_1$ và $r_2$. Khi đó
$$ \max \{ \lvert I \rvert : I \text{ độc lập trong } M_1 \text{ và } M_2 \} = \min_{S \subseteq E} \big( r_1(S) + r_2(E \setminus S) \big) . $$
:::

::: figure fig:mati-certificate {fig=c7-mati-certificate width=0.72}
Một chứng chỉ. Các cạnh nét liền là $S = \{a, b, c, e, h\}$, và các cạnh nét đứt là mọi cạnh có màu 4. Các cạnh nét liền để lại ba phần, nên $r_1(S) = 6 - 3 = 3$. Các cạnh nét đứt có một màu, nên $r_2(E \setminus S) = 1$. Không có cây khung nào với các màu khác nhau, và bốn cạnh là số lớn nhất.
:::

Chứng minh bỏ đi một phần tử theo hai cách, bằng phép xóa và bằng phép co, rồi kết hợp hai kết quả nhờ tính dưới môđun.

::: proof
Bất đẳng thức $\le$ là @eq:mati-weak. Ta chứng minh bằng quy nạp theo $\lvert E \rvert$ rằng có một tập độc lập chung và một tập $S$ cho cùng một số. Với $E = \emptyset$, cả hai số bằng 0.

Trước hết giả sử mỗi phần tử là một phần tử khuyên trong $M_1$ hoặc trong $M_2$. Gọi $S$ là tập các phần tử khuyên của $M_1$. Khi đó $r_1(S) = 0$, và các phần tử của $E \setminus S$ là phần tử khuyên của $M_2$, nên $r_2(E \setminus S) = 0$. Tập rỗng có kích thước 0.

Bây giờ gọi $e$ là một phần tử không phải là phần tử khuyên của cả $M_1$ lẫn $M_2$. Gọi $k$ là giá trị nhỏ nhất của $r_1(S) + r_2(E \setminus S)$ trên mọi $S \subseteq E$. Giả sử không có tập độc lập chung nào có $k$ phần tử. Ta tìm một mâu thuẫn. Đặt $E' = E - e$.

*Phép xóa.* Các matroid $M_1 \setminus e$ và $M_2 \setminus e$ không có tập độc lập chung nào gồm $k$ phần tử. Theo giả thiết quy nạp, có một tập $S \subseteq E'$ với
$$ r_1(S) + r_2(E' \setminus S) \le k - 1 . $$

*Phép co.* Nếu $I$ là một tập độc lập chung của $M_1 / e$ và $M_2 / e$, thì $I + e$ là một tập độc lập chung của $M_1$ và $M_2$. Vậy $\lvert I \rvert \le k - 2$. Theo giả thiết quy nạp, và theo công thức hạng @eq:mati-contraction-rank với $r_i(\{e\}) = 1$, có một tập $T \subseteq E'$ với
$$ \big( r_1(T + e) - 1 \big) + \big( r_2((E' \setminus T) + e) - 1 \big) \le k - 2 . $$
Vì $(E' \setminus T) + e = E \setminus T$, điều này nói rằng $r_1(T + e) + r_2(E \setminus T) \le k$.

*Kết hợp lại.* Cộng hai kết quả. Tính dưới môđun của $r_1$ với các tập $S$ và $T + e$, và của $r_2$ với các tập $E' \setminus S$ và $E \setminus T$, cho
$$ \big[ r_1(S \cap T) + r_2(E \setminus (S \cap T)) \big] + \big[ r_1((S \cup T) + e) + r_2(E \setminus ((S \cup T) + e)) \big] \le 2k - 1 . $$
Thật vậy, $S \cap (T + e) = S \cap T$ và $S \cup (T + e) = (S \cup T) + e$. Hợp của $E' \setminus S$ và $E \setminus T$ là $E \setminus (S \cap T)$, và giao của chúng là $E' \setminus (S \cup T)$. Nhưng giá trị của mỗi ngoặc vuông ít nhất bằng $k$, do cách chọn $k$. Đây là một mâu thuẫn.
:::

Chứng minh này không cho ta biết cách tìm tập đó. Mục sau làm điều này, và nó cho một chứng minh thứ hai.

::: corollary cor:mati-common-base (Một cơ sở chung) {lean="none: một trường hợp của định lý"}
Giả sử $r_1(E) = r_2(E) = r$. Hai matroid có một cơ sở chung khi và chỉ khi $r_1(S) + r_2(E \setminus S) \ge r$ với mỗi $S \subseteq E$.
:::

## Trả lời câu hỏi mở đầu

::: corollary cor:mati-rainbow (Cây có các màu khác nhau) {lean="none: được các phép thử Go kiểm tra"}
Cho $G$ là một đồ thị liên thông có các cạnh được tô màu. Nó có một cây khung trong đó không màu nào xuất hiện hai lần khi và chỉ khi, với mỗi $k \ge 0$, việc bỏ mọi cạnh của $k$ màu bất kỳ để lại nhiều nhất $k + 1$ thành phần.
:::

::: proof
Gọi $M_1$ là matroid của đồ thị và $M_2$ là matroid phân hoạch của các màu với các giới hạn 1. Gọi $n$ là số đỉnh. Ta cần một tập độc lập chung có $n - 1$ phần tử. Theo @thm:mati-intersection, tập này tồn tại khi và chỉ khi $r_1(S) + r_2(E \setminus S) \ge n - 1$ với mỗi $S$. Gọi $k$ là số màu trong $E \setminus S$. Nếu ta bỏ khỏi $S$ mọi cạnh còn lại của $k$ màu này, thì $r_2(E \setminus S)$ vẫn là $k$, và $r_1(S)$ không tăng. Vậy chỉ cần xét các tập $S$ nhận được khi bỏ mọi cạnh của $k$ màu. Với các tập này, điều kiện là $(n - c(S)) + k \ge n - 1$, tức là $c(S) \le k + 1$.
:::

Đây là điều đã hứa trong Mục 8.1: nếu không có cây khung nào với các màu khác nhau, thì có một tập màu chứng minh điều đó.

## Trở lại với Kőnig và Hall

::: example ex:mati-bipartite (Hai matroid phân hoạch)
Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$. Trên tập cạnh của nó, ta có hai matroid phân hoạch. Trong $M_1$, một tập được dùng mỗi đỉnh của $X$ nhiều nhất một lần, và trong $M_2$, mỗi đỉnh của $Y$ nhiều nhất một lần. Các tập độc lập chung chính là các cặp ghép.

Lấy $X = \{1, 2, 3\}$, $Y = \{p, q, s\}$ và các cạnh $1p, 2p, 3p, 3q, 3s$. Cặp ghép lớn nhất có hai cạnh, chẳng hạn $1p, 3q$. Lấy $S = \{3p, 3q, 3s\}$. Các cạnh này có chung đầu 3 trong $X$, nên $r_1(S) = 1$. Hai cạnh còn lại có chung đầu $p$ trong $Y$, nên $r_2(E \setminus S) = 1$. Tổng là 2, và hai đỉnh 3 và $p$ phủ mọi cạnh.
:::

Đây không phải là ngẫu nhiên. Nói chung, gọi $X'$ là tập các đầu trong $X$ của các cạnh thuộc $S$, và $Y'$ là tập các đầu trong $Y$ của các cạnh thuộc $E \setminus S$. Khi đó $r_1(S) + r_2(E \setminus S) = \lvert X' \rvert + \lvert Y' \rvert$, và mỗi cạnh có một đầu thuộc $X' \cup Y'$. Vậy giá trị nhỏ nhất của tổng này ít nhất bằng kích thước $\beta(G)$ của một phủ đỉnh nhỏ nhất. Theo @thm:mati-intersection, có một cặp ghép có kích thước bằng giá trị nhỏ nhất ấy, và một cặp ghép không bao giờ lớn hơn một phủ đỉnh. Vậy $\nu(G) = \beta(G)$, và ta đã chứng minh lại định lý Kőnig (@thm:konig). Như vậy, với hai matroid phân hoạch có các giới hạn 1, ta có thể đọc tập $S$ như một tập đỉnh.

Định lý Hall (@thm:hall) cũng suy ra được, và ta có thể chứng minh nhiều hơn. Rado tìm ra dạng sau đây vào năm 1942 [@rado1942]. Các phần tử mà ta chọn không những phải khác nhau. Chúng còn phải tạo thành một tập độc lập.

::: proposition prop:mati-rado (Rado: các phần tử đại diện độc lập) {lean="none: Mathlib có định lý Hall, không có định lý Rado"}
Cho $A_1, \dots, A_n$ là các tập con của $E$, và cho $M$ là một matroid trên $E$ với hàm hạng $r$. Có các phần tử đôi một khác nhau $a_1 \in A_1, \dots, a_n \in A_n$ sao cho $\{a_1, \dots, a_n\}$ độc lập khi và chỉ khi
$$ r \Big( \bigcup_{i \in J} A_i \Big) \ge \lvert J \rvert \qquad \text{với mỗi } J \subseteq \{1, \dots, n\} . $$
:::

::: proof
Nếu các phần tử này tồn tại, thì hợp ứng với $J$ chứa tập độc lập gồm các $a_i$ với $i \in J$, và điều kiện đúng.

Với chiều ngược lại, gọi $P$ là tập mọi cặp $(i, e)$ với $e \in A_i$. Trên $P$ ta lấy hai matroid. Trong $M_1$, mỗi số $i$ được xuất hiện trong nhiều nhất một cặp. Trong $M_2$, một tập các cặp là độc lập nếu các thành phần thứ hai của chúng đều khác nhau và tạo thành một tập độc lập của $M$. Đây là một matroid: ta đã thay mỗi phần tử $e$ bằng các bản sao song song, và hạng của một tập các cặp bằng $r$ của tập các thành phần thứ hai của nó. Ta tìm một tập độc lập chung có $n$ cặp.

Lấy $S \subseteq P$, và gọi $J$ là tập các số $i$ không xuất hiện trong $S$. Khi đó $r_1(S) = n - \lvert J \rvert$. Tập $P \setminus S$ chứa mọi cặp $(i, e)$ với $i \in J$, nên $r_2(P \setminus S) \ge r(\bigcup_{i \in J} A_i) \ge \lvert J \rvert$. Tổng ít nhất bằng $n$, và @thm:mati-intersection cho ta $n$ cặp đó.
:::

Nếu mọi tập con của $E$ đều độc lập, thì $r(S) = \lvert S \rvert$, và đây là định lý Hall. Nếu chính $M$ là một matroid phân hoạch hoặc một matroid ngang, ta được các điều kiện cho hai họ tập cùng một lúc (@exr:mati-common-representatives).

::: check chk:mati-intersection
1. Tìm một tập $S$ chứng minh rằng đồ thị mở đầu không có tập độc lập chung nào gồm sáu phần tử.
2. Giả sử $M_1 = M_2$. Định lý nói gì, và $S$ nào cho giá trị nhỏ nhất?
3. Giả sử $M_2 = M_1^*$. Chứng minh rằng có một cơ sở chung khi và chỉ khi $E$ là hợp của hai cơ sở rời nhau của $M_1$.
4. Trong đồ thị của @fig:mati-certificate, $k$ nào và những màu nào vi phạm điều kiện của @cor:mati-rainbow?
:::
