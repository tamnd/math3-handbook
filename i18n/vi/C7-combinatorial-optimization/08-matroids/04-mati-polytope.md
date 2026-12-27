---
title: "Đa diện matroid"
source: content/C7-combinatorial-optimization/08-matroids/04-mati-polytope.md
source_hash: "ccdc7de2"
translator: agent
reviewed_by: ""
---

Giả sử các cạnh $a, b, c$ của một tam giác có các trọng số 5, 3, 2. Ta tìm một rừng nặng nhất. Thuật toán tham lam lấy $a$, rồi lấy $b$, và nó phải từ chối $c$. Giá trị là 8. Vì sao không có rừng nào tốt hơn? D12 đã trả lời bằng một phép trao đổi. Bây giờ ta muốn một câu trả lời bằng số, như trong Chương 2.

Mỗi rừng $F$ có nhiều nhất 1 cạnh trong $\{a\}$, nhiều nhất 2 cạnh trong $\{a, b\}$ và nhiều nhất 2 cạnh trong $\{a, b, c\}$. Nhân ba bất đẳng thức này với 2, 1 và 2. Với vectơ liên thuộc $x$ của $F$, vế trái là
$$ 2 x_a + (x_a + x_b) + 2 (x_a + x_b + x_c) = 5 x_a + 3 x_b + 2 x_c , $$
và vế phải là $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 2 = 8$. Vậy không có rừng nào nặng hơn 8. Ba hệ số này là các hiệu $5 - 3$, $3 - 2$ và $2 - 0$ của các trọng số đã sắp thứ tự. Cách này dùng được cho mọi matroid.

## Thuật toán tham lam tìm một nghiệm đối ngẫu

Với một vectơ $x \in \mathbb{R}^E$, ta viết $x(S)$ cho tổng của các $x_e$ với $e \in S$, và viết $w(I)$ theo cùng cách đó cho các trọng số. Một tập độc lập $I$ thỏa mãn $\lvert I \cap S \rvert \le r(S)$ với mỗi $S$. Vậy vectơ liên thuộc của nó là một nghiệm của hệ
$$ x_e \ge 0 \ \ (e \in E), \qquad x(S) \le r(S) \ \ (S \subseteq E) . $$ {#eq:mati-system}

::: theorem thm:mati-polytope (Edmonds: đa diện matroid) {lean="none: Mathlib không có đa diện của matroid; được các phép thử Go kiểm tra"}
Cho $M$ là một matroid trên $E$ với hàm hạng $r$. Hệ @eq:mati-system là nguyên đối ngẫu hoàn toàn, và các nghiệm của nó tạo thành bao lồi của các vectơ liên thuộc của các tập độc lập. Đa diện lồi này được gọi là **đa diện matroid** của $M$.
:::

Chứng minh có hai bước. Ta đọc ra một nghiệm đối ngẫu nguyên từ thuật toán tham lam, rồi áp dụng các kết quả của Chương 2.

::: proof
*Bước 1: nghiệm đối ngẫu.* Cho mỗi phần tử một trọng số nguyên $w$. Sắp thứ tự các phần tử sao cho $w(e_1) \ge \dots \ge w(e_k) > 0$, còn các phần tử khác có trọng số không quá 0. Đặt $S_i = \{e_1, \dots, e_i\}$. Thuật toán tham lam duyệt $e_1, \dots, e_k$ và lấy một phần tử mỗi khi tập vẫn còn độc lập. Gọi $I$ là kết quả của nó. Sau bước $i$, tập $I \cap S_i$ là một tập con độc lập tối đại của $S_i$: một phần tử đã bị từ chối trước đó thì về sau cũng không thêm được. Vậy $\lvert I \cap S_i \rvert = r(S_i)$ với mỗi $i$. Đặt
$$ y_{S_i} = w(e_i) - w(e_{i+1}) \ \ (i < k), \qquad y_{S_k} = w(e_k) , $$ {#eq:mati-chain-dual}
và $y_S = 0$ với mọi tập khác. Các số này nguyên và không âm. Với $j \le k$, tổng của các $y_S$ với $e_j \in S$ là $y_{S_j} + \dots + y_{S_k} = w(e_j)$. Vậy
$$ w(I) = \sum_{j : \, e_j \in I} \ \sum_{i \ge j} y_{S_i} = \sum_{i=1}^{k} y_{S_i} \lvert I \cap S_i \rvert = \sum_{i=1}^{k} y_{S_i} \, r(S_i) . $$

Bây giờ gọi $x$ là một nghiệm bất kỳ của @eq:mati-system. Các phần tử đứng sau $e_k$ không thêm gì dương vào $w x$, nên
$$ w x \le \sum_{j=1}^{k} w(e_j) x_{e_j} = \sum_{i=1}^{k} y_{S_i} \, x(S_i) \le \sum_{i=1}^{k} y_{S_i} \, r(S_i) = w(I) . $$ {#eq:mati-greedy-bound}
Vậy $\chi^I$ là tối ưu. Các số $y_S$, cùng với $-w(e)$ làm hệ số của $-x_e \le 0$ với mỗi $e$ đứng sau $e_k$, là một nghiệm tối ưu của bài toán đối ngẫu. Chúng là các số nguyên. Vậy hệ này là nguyên đối ngẫu hoàn toàn.

*Bước 2: đa diện lồi.* Hệ này cho $0 \le x_e \le r(\{e\}) \le 1$, nên các nghiệm tạo thành một tập đa diện bị chặn trong $[0, 1]^E$. Các vế phải $r(S)$ là số nguyên, nên mọi góc của nó là điểm nguyên (@thm:pldy-tdi). Một điểm nguyên của $[0, 1]^E$ là $\chi^F$ với một tập $F$ nào đó, và @eq:mati-system với $S = F$ cho $\lvert F \rvert \le r(F)$. Vậy $F$ độc lập. Bây giờ @cor:pldy-right-system nói rằng tập đa diện này là bao lồi của các vectơ $\chi^F$ với $F$ độc lập.
:::

Các tập có $y_S > 0$ tạo thành một xích $S_1 \subset S_2 \subset \dots$, tập này nằm trong tập kế tiếp. Hãy nhớ điều này. Trong Mục 8.8, chính các xích làm cho hai matroid phối hợp được với nhau.

@fig:mati-polytope cho thấy đa diện matroid ứng với đồ thị là một tam giác.

::: figure fig:mati-polytope {fig=c7-mati-polytope width=0.6}
Đa diện matroid của một tam giác có các cạnh $a, b, c$. Nó là hình lập phương đơn vị thiếu góc $abc$, góc bị bất đẳng thức $x_a + x_b + x_c \le 2$ cắt bỏ. Bảy góc là các rừng. Mặt được tô màu ứng với các cây khung $ab$, $ac$, $bc$.
:::

Với tam giác, ta chỉ cần các bất đẳng thức $x_e \le 1$ và $x(E) \le 2$, cùng với $x \ge 0$. Bất đẳng thức cho $\{a, b\}$ là tổng của hai bất đẳng thức khác. Nói chung, nhiều bất đẳng thức trong số $2^{\lvert E \rvert}$ bất đẳng thức là thừa, nhưng vẫn có thể cần một số lượng cỡ hàm mũ. Điều này không gây hại, vì thuật toán tham lam tối ưu hóa trên đa diện này mà không cần nhìn vào danh sách. Theo @thm:pldy-gls, khi đó ta cũng tách được: với một $x$ cho trước, trong thời gian đa thức, ta có thể tìm một tập có $x(S) > r(S)$, hoặc biết rằng không có tập nào như vậy.

## Cơ sở

::: corollary cor:mati-bases (Đa diện cơ sở) {lean="none: một mặt của đa diện matroid"}
Bao lồi của các vectơ liên thuộc của các cơ sở của $M$ là tập các nghiệm của @eq:mati-system có $x(E) = r(E)$. Nó là một mặt của đa diện matroid. Với các trọng số có dấu bất kỳ, thuật toán tham lam không dừng ở các trọng số âm sẽ tìm được một cơ sở nặng nhất.
:::

::: proof
Bất đẳng thức $x(E) \le r(E)$ đúng trên đa diện matroid, nên dấu bằng cho một mặt (@thm:pldy-faces). Các góc của một mặt là các góc của đa diện, nên chúng là các vectơ $\chi^F$ với $F$ độc lập và $\lvert F \rvert = r(E)$. Đó là các cơ sở. Với câu cuối, hãy cộng một số $t$ vào mọi trọng số, sao cho tất cả đều dương. Trọng số của mỗi cơ sở tăng thêm $t \, r(E)$. Vậy các cơ sở nặng nhất vẫn là các cơ sở cũ, và thứ tự của các phần tử vẫn như cũ. Theo Bước 1, thuật toán tham lam tìm được một tập độc lập nặng nhất đối với các trọng số mới. Tập đó là một cơ sở, vì nó tối đại.
:::

Với matroid của một đồ thị liên thông có $n$ đỉnh, đây là đa diện cây khung của Chương 3 (@thm:spst-tree-polytope). Ở đó các bất đẳng thức là $x(E[U]) \le \lvert U \rvert - 1$ với các tập đỉnh $U$, còn ở đây ta có $x(S) \le r(S)$ với các tập cạnh $S$. Hai hệ này khớp nhau. Gọi $U_1, \dots, U_p$ là các thành phần của đồ thị $(V, S)$. Khi đó $r(S) = \sum_i (\lvert U_i \rvert - 1)$, và $S$ nằm trong hợp của các tập $E[U_i]$. Vậy bất đẳng thức cho $S$ là tổng của các bất đẳng thức cho các $U_i$ và của một số bất đẳng thức $-x_e \le 0$. Bất đẳng thức cho $U$ suy ra từ bất đẳng thức cho $S = E[U]$, vì $r(E[U]) \le \lvert U \rvert - 1$.

::: example ex:mati-base-weights (Một trọng số âm)
Giả sử các cạnh $a, b, c$ của tam giác có các trọng số $5, -1, -3$. Rừng nặng nhất là $\{a\}$ với giá trị 5. Cơ sở nặng nhất là $\{a, b\}$ với giá trị 4. Trong nghiệm đối ngẫu cho các cơ sở, số $y_E = -3$ của phương trình $x(E) = 2$ được phép âm. Hai số kia là $y_{\{a\}} = 5 - (-1) = 6$ và $y_{\{a, b\}} = -1 - (-3) = 2$. Tổng là $6 \cdot 1 + 2 \cdot 2 - 3 \cdot 2 = 4$.
:::

::: check chk:mati-polytope
1. Tìm nghiệm đối ngẫu của @eq:mati-chain-dual cho các trọng số $4, 4, 1$ của một tam giác. Những tập nào có số 0?
2. Hai cơ sở có cùng trọng số, và đó là trọng số lớn nhất. Nếu sắp thứ tự trọng số các phần tử của mỗi cơ sở, hai dãy có nhất thiết giống nhau không?
3. Những bất đẳng thức nào mô tả đa diện matroid của một matroid phân hoạch? Bạn có cần mọi tập $S$ không?
4. Điểm $x = (\tfrac{2}{3}, \tfrac{2}{3}, \tfrac{2}{3})$ nằm trong đa diện của tam giác. Hãy viết nó thành trung bình của các vectơ liên thuộc của các cây.
:::
