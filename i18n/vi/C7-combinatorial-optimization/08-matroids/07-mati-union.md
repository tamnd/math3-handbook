---
title: "Hợp của các matroid: xếp và phủ"
source: content/C7-combinatorial-optimization/08-matroids/07-mati-union.md
source_hash: "3789413a"
translator: agent
reviewed_by: ""
---

Có thể chia các cạnh của $K_4$ thành hai cây khung: đường đi $1, 2, 3, 4$ và đường đi $3, 1, 4, 2$. Vậy một mạng trên $K_4$ chịu được việc mất một cạnh bất kỳ theo cách tốt nhất: ít nhất một trong hai cây vẫn nguyên vẹn. Có thể chia đồ thị Petersen như vậy không? Nó có 10 đỉnh và 15 cạnh. Hai cây khung cần $2 \cdot 9 = 18$ cạnh, nên câu trả lời là không. Nhưng hai rừng là đủ để phủ mọi cạnh, như ta sẽ thấy ở dưới.

Cả hai câu hỏi đều nói về nhiều tập độc lập cùng một lúc. Ta dựng một matroid từ các tập ấy.

## Định lý về hợp

::: theorem thm:mati-union (Hợp của các matroid) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra"}
Cho $M_1, \dots, M_k$ là các matroid trên $E$ với các hàm hạng $r_1, \dots, r_k$. Các tập $I_1 \cup \dots \cup I_k$, trong đó $I_i$ độc lập trong $M_i$, là các tập độc lập của một matroid trên $E$. Nó được gọi là **hợp của các matroid** $M_1 \vee \dots \vee M_k$. Hàm hạng của nó là
$$ r(S) = \min_{T \subseteq S} \Big( \lvert S \setminus T \rvert + \sum_{i=1}^{k} r_i(T) \Big) . $$ {#eq:mati-union-rank}
:::

Tiên đề trao đổi cần một cách chọn khéo. Công thức suy ra từ định lý về giao: ta cho mỗi $M_i$ một bản sao riêng của $E$, và một matroid phân hoạch cấm dùng một phần tử hai lần.

::: proof
*Một matroid.* Hai tiên đề đầu là rõ ràng. Với tiên đề trao đổi, gọi $I$ và $J$ là hai tập như vậy với $\lvert I \rvert < \lvert J \rvert$. Viết $I$ thành hợp của các tập rời nhau $I_1, \dots, I_k$ và viết $J$ thành hợp của các tập rời nhau $J_1, \dots, J_k$, trong đó $I_i$ và $J_i$ độc lập trong $M_i$. Trong mọi cách viết như vậy, chọn một cách có giá trị $\sum_i \lvert I_i \cap J_i \rvert$ lớn nhất. Có một $i$ với $\lvert I_i \rvert < \lvert J_i \rvert$. Vậy có một $e \in J_i \setminus I_i$ sao cho $I_i + e$ độc lập trong $M_i$. Nếu $e \notin I$, thì $I + e$ là tập ta tìm. Nếu $e \in I$, thì $e \in I_j$ với một $j \ne i$ nào đó. Chuyển $e$ từ $I_j$ sang $I_i$. Đây là một cách viết khác của $I$. Vì $e \in J_i$ và $e \notin J_j$, tổng trên tăng thêm một. Điều này mâu thuẫn với cách chọn.

*Hạng.* Chỉ cần xét $S = E$, vì ta có thể thu hẹp mọi matroid về $S$. Gọi $P$ là tập mọi cặp $(e, i)$ với $e \in E$ và $1 \le i \le k$. Trong matroid $N_1$, một tập các cặp là độc lập nếu với mỗi $i$, các phần tử $e$ của các cặp $(e, i)$ trong tập tạo thành một tập độc lập trong $M_i$. Trong matroid phân hoạch $N_2$, mỗi $e$ được xuất hiện trong nhiều nhất một cặp. Một tập độc lập chung cũng chính là một dãy các tập rời nhau $I_1, \dots, I_k$ với $I_i$ độc lập trong $M_i$. Vậy $r(E)$ là kích thước lớn nhất của một tập độc lập chung, và @thm:mati-intersection cho
$$ r(E) = \min_{Q \subseteq P} \Big( \sum_{i=1}^{k} r_i(Q_i) + \lvert \{ e : (e, i) \notin Q \text{ với một } i \text{ nào đó} \} \rvert \Big) , \qquad Q_i = \{ e : (e, i) \in Q \} . $$
Đặt $T = Q_1 \cap \dots \cap Q_k$. Số hạng thứ hai là $\lvert E \setminus T \rvert$. Nếu ta thay mỗi $Q_i$ bằng $T$, thì số hạng thứ hai giữ nguyên và số hạng thứ nhất không tăng. Vậy chỉ cần xét các $Q$ như thế, và ta được @eq:mati-union-rank với $S = E$.
:::

::: corollary cor:mati-pack-cover (Xếp các cơ sở và phủ bằng các tập độc lập) {lean="none: hai trường hợp của định lý về hợp"}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$, và cho $k \ge 1$.

1. $M$ có $k$ cơ sở đôi một không có phần tử chung khi và chỉ khi $\lvert E \setminus T \rvert \ge k \, (r(E) - r(T))$ với mỗi $T \subseteq E$.
2. $E$ là hợp của $k$ tập độc lập khi và chỉ khi $\lvert T \rvert \le k \, r(T)$ với mỗi $T \subseteq E$.
:::

::: proof
Lấy hợp của $k$ bản sao của $M$. Khẳng định thứ nhất nói rằng hạng của nó là $k \, r(E)$, và khẳng định thứ hai nói rằng hạng của nó là $\lvert E \rvert$. Hạng này không bao giờ lớn hơn các số ấy. Theo @eq:mati-union-rank, nó đạt đến các số ấy khi và chỉ khi $\lvert E \setminus T \rvert + k \, r(T)$ ít nhất bằng $k \, r(E)$, hoặc ít nhất bằng $\lvert E \rvert$, với mỗi $T$.
:::

## Xếp các cây khung

::: theorem thm:mati-tree-packing (Tutte và Nash-Williams: các cây khung rời nhau) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra"}
Cho $G = (V, E)$ là một đồ thị, trong đó được phép có các cạnh song song, và cho $k \ge 1$. $G$ có $k$ cây khung đôi một không có cạnh chung khi và chỉ khi với mỗi phân hoạch của $V$ thành $p \ge 1$ lớp, có ít nhất $k(p - 1)$ cạnh có hai đầu ở hai lớp khác nhau.
:::

::: proof
Giả sử các cây này tồn tại. Mỗi cây nối $p$ lớp, nên nó có ít nhất $p - 1$ cạnh giữa các lớp khác nhau. Không cạnh nào bị đếm hai lần.

Ngược lại, giả sử điều kiện đúng. Các phân hoạch thành hai lớp cho thấy $G$ liên thông. Đặt $n = \lvert V \rvert$, nên $r(E) = n - 1$ trong matroid của $G$. Với $T \subseteq E$, lấy các thành phần của $(V, T)$ làm các lớp, và gọi $p$ là số thành phần. Khi đó $r(T) = n - p$. Không cạnh nào của $T$ nối hai lớp. Vậy $\lvert E \setminus T \rvert \ge k(p - 1) = k(r(E) - r(T))$, và @cor:mati-pack-cover cho $k$ cơ sở đôi một không có phần tử chung.
:::

@fig:mati-packing cho thấy một đồ thị có hai cây như vậy. Phân hoạch là một chứng chỉ, như tập $S$ trước đây: phân hoạch thành hai hộp loại trừ khả năng có ba cây.

::: figure fig:mati-packing {fig=c7-mati-packing width=0.8}
Hai bản sao của $K_4$ được nối bằng hai cạnh. Các cạnh nét liền và các cạnh nét đứt là hai cây khung, và chúng dùng cả 14 cạnh. Không có ba cây khung đôi một không có cạnh chung: chỉ 2 cạnh chạy giữa hai hộp, còn ba cây cần 3 cạnh như vậy.
:::

Đếm tổng số cạnh thì chưa đủ. Hai bản sao của $K_5$ được nối bằng một cạnh duy nhất có 10 đỉnh và 21 cạnh, và hai cây khung chỉ cần 18 cạnh. Nhưng cạnh duy nhất đó sẽ thuộc cả hai cây. Phân hoạch thành hai bản sao cho thấy điều này: $1 < 2 \cdot 1$. Mặt khác, một đồ thị có nhiều cạnh trong mỗi lát cắt luôn có nhiều cây. Nếu $G$ là $2k$-liên thông cạnh, nó có $k$ cây khung đôi một không có cạnh chung (@exr:mati-edge-connected).

Với đồ thị có hướng, ta đã biết một định lý anh em của định lý này, @thm:spst-disjoint-arborescences. Ở đó chỉ cần xét các lát cắt. Với đồ thị vô hướng, ta cần các phân hoạch có nhiều hơn hai lớp. Một chu trình có 3 đỉnh có 2 cạnh trong mỗi lát cắt, nhưng nó không chứa hai cây khung không có cạnh chung.

## Phủ bằng các rừng

::: definition def:mati-arboricity (Số rừng phủ)
Cho $G$ là một đồ thị không có khuyên. **Số rừng phủ** (arboricity) của $G$ là số $k$ nhỏ nhất sao cho tập các cạnh của $G$ là hợp của $k$ rừng.
:::

::: theorem thm:mati-arboricity (Nash-Williams: số rừng) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra"}
Cho $G = (V, E)$ là một đồ thị không có khuyên và có ít nhất một cạnh. Được phép có các cạnh song song. Số rừng phủ của nó là
$$ \max_{U \subseteq V, \ \lvert U \rvert \ge 2} \left\lceil \frac{\lvert E[U] \rvert}{\lvert U \rvert - 1} \right\rceil , $$
trong đó $E[U]$ là tập các cạnh có cả hai đầu trong $U$.
:::

::: proof
Một rừng có nhiều nhất $\lvert U \rvert - 1$ cạnh trong $E[U]$. Vậy $k$ rừng phủ nhiều nhất $k(\lvert U \rvert - 1)$ cạnh trong số đó, và số rừng phủ ít nhất bằng giá trị lớn nhất trên.

Bây giờ gọi $k$ là giá trị lớn nhất này. Lấy $T \subseteq E$, và gọi $U_1, \dots, U_q$ là các tập đỉnh của những thành phần của $(V, T)$ có ít nhất hai đỉnh. Vì không có khuyên, mỗi cạnh của $T$ thuộc một $E[U_j]$ nào đó. Vậy
$$ \lvert T \rvert \le \sum_{j=1}^{q} \lvert E[U_j] \rvert \le \sum_{j=1}^{q} k \, (\lvert U_j \rvert - 1) = k \, r(T) , $$
và $E$ là hợp của $k$ rừng theo @cor:mati-pack-cover.
:::

::: example ex:mati-petersen (Đồ thị Petersen)
Cho chu trình ngoài có các đỉnh $1, \dots, 5$ và ngôi sao trong có các đỉnh $1', \dots, 5'$. Các cạnh là các cạnh ngoài $12, 23, 34, 45, 51$, năm nan hoa $ii'$, và các cạnh trong $1'3', 2'4', 3'5', 4'1', 5'2'$. Tập $U$ gồm mọi đỉnh cho $\lceil 15 / 9 \rceil = 2$, nên một rừng là không đủ. Hai rừng thì đủ. Rừng thứ nhất là một cây khung: năm nan hoa, đường đi $1, 2, 3, 4$ và cạnh $5'2'$. Sáu cạnh còn lại là đường đi $4, 5, 1$ và đường đi $2', 4', 1', 3', 5'$. Vậy số rừng phủ là 2. Theo @thm:mati-tree-packing với mười lớp, không có hai cây khung không có cạnh chung, vì $15 < 18$.
:::

Số rừng này là một thước đo tốt cho biết phần dày nhất của một đồ thị dày đến mức nào. Một đồ thị có thể có ít cạnh nói chung mà vẫn có số rừng phủ lớn, nếu một tập $U$ nhỏ chứa phần lớn các cạnh. Mỗi đồ thị phẳng không có khuyên và không có cạnh song song có số rừng phủ không quá 3, vì $\lvert E[U] \rvert \le 3 \lvert U \rvert - 6$ với $\lvert U \rvert \ge 3$.

Chứng minh của định lý về hợp cũng là một thuật toán. Ta chạy @alg:mati-intersection trên $k \lvert E \rvert$ cặp. Kết quả là $k$ tập rời nhau có hợp lớn nhất, và tập $T$ của công thức. Với các đồ thị, $T$ cho phân hoạch loại trừ khả năng có nhiều cây hơn. Mục 8.9 trình bày chương trình.

::: check chk:mati-union
1. Cho $M_1 = U_{1,4}$ và $M_2 = U_{2,4}$ trên cùng một tập. $M_1 \vee M_2$ là matroid nào?
2. Phân hoạch nào cho thấy $K_4$ không có ba cây khung đôi một không có cạnh chung?
3. Một đồ thị có 7 đỉnh và 13 cạnh. Vì sao nó không thể là hợp của hai rừng?
4. Vì sao @thm:mati-arboricity loại trừ các khuyên, và vì sao @thm:mati-tree-packing không cần làm vậy?
:::
