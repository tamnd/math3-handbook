---
title: "Bài toán giao có trọng số"
source: content/C7-combinatorial-optimization/08-matroids/08-mati-weighted.md
source_hash: "f139040f"
translator: agent
reviewed_by: ""
---

Lấy bốn làng và năm con đường với các đầu, các công ty và các trọng số sau:

| Cạnh | a | b | c | d | e |
| --- | --- | --- | --- | --- | --- |
| Hai đầu | 12 | 13 | 23 | 24 | 34 |
| Màu | 3 | 1 | 2 | 2 | 1 |
| Trọng số $w$ | 1 | 6 | 2 | 1 | 2 |

Ta tìm một cây khung nặng nhất có ba màu khác nhau. Tập $\{a, b, d\}$ là một cây như vậy với trọng số 8. Có cây nào nặng hơn không? Cây khung nặng nhất có trọng số 10, và tập nặng nhất có ba màu có trọng số 9. Vậy từng quy tắc riêng lẻ không chứng minh được số 8. Nhưng hãy tách mỗi trọng số thành hai phần:

| Cạnh | a | b | c | d | e |
| --- | --- | --- | --- | --- | --- |
| $w_1$ | 1 | 1 | 1 | 0 | 0 |
| $w_2$ | 0 | 5 | 1 | 1 | 2 |

Với $w_1$, không cây nào nặng hơn 2, vì $a, b, c$ tạo thành một tam giác. Với $w_2$, không có tập ba màu nào nặng hơn $0 + 5 + 1 = 6$. Vậy một cây có ba màu có trọng số nhiều nhất là $2 + 6 = 8$. Trong mục này ta chứng minh rằng luôn có một cách tách như vậy.

## Đa diện lồi của các tập độc lập chung

Cho $M_1$ và $M_2$ là hai matroid trên $E$. Vectơ liên thuộc của một tập độc lập chung là một nghiệm của cả hai hệ của hai đa diện matroid:
$$ x_e \ge 0 \ \ (e \in E), \qquad x(S) \le r_1(S), \quad x(S) \le r_2(S) \ \ (S \subseteq E) . $$ {#eq:mati-two-systems}
Với các đa diện lồi tổng quát, giao của hai đa diện nguyên có thể có những góc mới không phải là điểm nguyên. Với các matroid, điều này không xảy ra.

::: theorem thm:mati-intersection-polytope (Edmonds: giao của hai đa diện matroid) {lean="none: Mathlib không có đa diện của matroid; được các phép thử Go kiểm tra"}
Hệ @eq:mati-two-systems là nguyên đối ngẫu hoàn toàn. Các nghiệm của nó tạo thành bao lồi của các vectơ liên thuộc của các tập độc lập chung của $M_1$ và $M_2$.
:::

Ý tưởng là thay một nghiệm đối ngẫu bằng một nghiệm chỉ dùng hai xích tập hợp. Khi đó ma trận là unimodular hoàn toàn. @fig:mati-chain cho thấy một phép thay như vậy.

::: figure fig:mati-chain {fig=c7-mati-chain width=0.95}
Hai nghiệm đối ngẫu cho đồ thị của bảng và hạng $r_1$ của nó, với các trọng số mới 2, 2, 5, 3, 3 cho $a, b, c, d, e$. (a) Các tập $S = \{a, b, c\}$ và $T = \{c, d, e\}$ chồng chéo nhau. Chúng có các hệ số 2 và 3, và giá trị là $2 \cdot 2 + 3 \cdot 2 = 10$. (b) Xích $S \cap T \subset T \subset S \cup T$ với các hệ số 2, 1, 2 cho mỗi cạnh cùng một tổng như trước, và giá trị là $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 3 = 10$.
:::

::: proof
Cho mỗi phần tử một trọng số nguyên $w$. Bài toán $\max wx$ trên @eq:mati-two-systems có nghiệm chấp nhận được và bị chặn. Bài toán đối ngẫu của nó có một số $y^1_S \ge 0$ và một số $y^2_S \ge 0$ cho mỗi tập $S$. Nó cực tiểu hóa $\sum_S y^1_S r_1(S) + \sum_S y^2_S r_2(S)$, và với mỗi $e$, tổng của mọi $y^1_S$ và $y^2_S$ với $e \in S$ phải ít nhất bằng $w(e)$.

*Hai xích.* Gọi $(y^1, y^2)$ là một nghiệm đối ngẫu tối ưu. Đặt $w_1(e) = \sum_{S \ni e} y^1_S$. Các số $y^1_S$ là một nghiệm đối ngẫu cho matroid $M_1$ với các trọng số $w_1$. Bước 1 trong chứng minh của @thm:mati-polytope, vốn cũng đúng cho các trọng số thực, cho một nghiệm đối ngẫu tối ưu $z$ với các trọng số này. Nó chỉ dùng các tập của một xích, và nó có $\sum_{S \ni e} z_S = w_1(e)$ với mỗi $e$, vì $w_1 \ge 0$. Vậy ta có thể thay $y^1$ bằng $z$: mọi điều kiện vẫn đúng, và giá trị không tăng. Làm như vậy với $y^2$. Ta được một nghiệm đối ngẫu tối ưu chỉ dùng các tập của một xích $\mathcal{C}_1$ cho $M_1$ và của một xích $\mathcal{C}_2$ cho $M_2$.

*Các số nguyên.* Chỉ giữ lại các bất đẳng thức của @eq:mati-two-systems cho các tập trong $\mathcal{C}_1$ và $\mathcal{C}_2$, cùng với $x \ge 0$. Bài toán đối ngẫu của bài toán nhỏ hơn này có cùng giá trị tối ưu. Ma trận của bài toán nhỏ hơn có các hàng là các vectơ liên thuộc của hai xích. Nó là một ma trận mạng (@ex:tuni-star-path), nên nó là unimodular hoàn toàn (@thm:tuni-network). Theo @cor:tuni-both-integer, bài toán đối ngẫu nhỏ hơn có một nghiệm tối ưu nguyên. Khi cho các tập khác số 0, đó là một nghiệm tối ưu nguyên của toàn bộ bài toán đối ngẫu. Vậy hệ này là nguyên đối ngẫu hoàn toàn.

*Đa diện lồi.* Các vế phải là số nguyên, nên mọi góc là điểm nguyên (@thm:pldy-tdi). Các nghiệm nằm trong $[0, 1]^E$, và các điểm nguyên trong số đó là các vectơ $\chi^F$ với $F$ độc lập trong cả hai matroid. Bây giờ áp dụng @cor:pldy-right-system.
:::

Với $w = (1, \dots, 1)$, một nghiệm đối ngẫu nguyên lại cho @thm:mati-intersection: hãy lấy $S$ là hợp của mọi tập $T$ có $y^1_T > 0$. Chứng minh đã dùng việc hai xích khớp được với nhau. Ba xích thì không.

::: example ex:mati-three-polytopes (Ba matroid có một góc mới)
Cho $E = \{a, b, c\}$, và lấy ba matroid phân hoạch. Matroid thứ nhất cho phép nhiều nhất một trong hai phần tử $a, b$, matroid thứ hai nhiều nhất một trong hai phần tử $b, c$, matroid thứ ba nhiều nhất một trong hai phần tử $a, c$. Mỗi tập độc lập chung có nhiều nhất một phần tử. Nhưng $x = (\tfrac12, \tfrac12, \tfrac12)$ thỏa mãn mọi bất đẳng thức của ba đa diện này, và $x(E) = \tfrac32$. Vậy giao của ba đa diện này không phải là bao lồi của các tập độc lập chung.
:::

## Phép tách trọng số

Nghiệm đối ngẫu chứa cách tách các trọng số mà ta đã thấy ở đầu mục.

::: theorem thm:mati-weight-splitting (Frank: phép tách trọng số) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra"}
Cho $M_1$ và $M_2$ là hai matroid trên $E$ có một cơ sở chung, và cho mỗi phần tử một trọng số thực $w$. Một cặp trọng số $w_1$, $w_2$ với $w_1 + w_2 = w$ được gọi là một **phép tách trọng số** (weight splitting). Một cơ sở chung $B$ là một cơ sở chung nặng nhất khi và chỉ khi có một phép tách trọng số làm cho nó là một cơ sở nặng nhất trong cả hai matroid: trong $M_1$ đối với $w_1$, và trong $M_2$ đối với $w_2$. Nếu $w$ có các giá trị nguyên, thì có thể chọn $w_1$ và $w_2$ có các giá trị nguyên.
:::

::: proof
Giả sử có phép tách như vậy, và gọi $B'$ là một cơ sở chung. Khi đó $w(B') = w_1(B') + w_2(B') \le w_1(B) + w_2(B) = w(B)$.

Ngược lại, gọi $B$ là một cơ sở chung nặng nhất. Đặt $K = \sum_e \lvert w(e) \rvert$, và cộng số $t = 2K + 1$, làm tròn lên thành một số nguyên, vào mọi trọng số. Gọi $w'$ là các trọng số mới, và gọi $r$ là kích thước của một cơ sở. Bây giờ một cơ sở chung có trọng số ít nhất bằng $rt - K$, và một tập độc lập chung nhỏ hơn có trọng số nhiều nhất bằng $(r - 1)t + K$, nhỏ hơn số trên. Vậy $B$ là một tập độc lập chung nặng nhất đối với $w'$. Theo @thm:mati-intersection-polytope, $\chi^B$ là một nghiệm tối ưu của bài toán $\max w'x$ trên @eq:mati-two-systems. Gọi $(y^1, y^2)$ là một nghiệm đối ngẫu tối ưu, có các giá trị nguyên nếu $w$ có các giá trị nguyên. Đặt
$$ w_1(e) = \sum_{S \ni e} y^1_S , \qquad w_2 = w' - w_1 . $$

*Matroid thứ nhất.* Với mỗi cơ sở $B'$ của $M_1$, ta có $w_1(B') = \sum_S y^1_S \lvert B' \cap S \rvert \le \sum_S y^1_S \, r_1(S)$. Với $B$ thì dấu bằng xảy ra, vì $\lvert B \cap S \rvert = r_1(S)$ với mỗi $S$ có $y^1_S > 0$ (@prop:pldy-slackness).

*Matroid thứ hai.* Đặt $u(e) = \sum_{S \ni e} y^2_S$. Tương tự, $u(B') \le u(B)$ với mỗi cơ sở $B'$ của $M_2$. Các điều kiện đối ngẫu nói rằng $w_2(e) \le u(e)$ với mỗi $e$, và dấu bằng xảy ra với $e \in B$ theo @prop:pldy-slackness. Vậy $w_2(B') \le u(B') \le u(B) = w_2(B)$.

Cuối cùng, trừ $t$ khỏi mỗi $w_1(e)$. Trọng số của mỗi cơ sở của $M_1$ giảm đi $rt$, nên $B$ vẫn là một cơ sở nặng nhất, và bây giờ $w_1 + w_2 = w$.
:::

Định lý này đổi một câu hỏi khó thành hai câu hỏi dễ. Để kiểm tra rằng $B$ là một cơ sở nặng nhất của $M_1$ đối với $w_1$, thuật toán tham lam là đủ.

## Một thuật toán

Thuật toán của Mục 8.6 cũng dùng được với các trọng số. Gán độ dài cho các phần tử của đồ thị trao đổi: $-w(x)$ với $x \notin I$ và $w(y)$ với $y \in I$. Khi đó một đường đi từ một phần tử xuất phát đến một phần tử đích có độ dài $w(I) - w(I')$. Lấy một đường đi có độ dài nhỏ nhất, và trong số các đường đi đó, lấy một đường đi có ít cung nhất. Nếu $I$ là một tập nặng nhất trong các tập độc lập chung có $\lvert I \rvert$ phần tử, thì $I'$ là một tập nặng nhất trong các tập độc lập chung có $\lvert I \rvert + 1$ phần tử. Lawler đưa ra các thuật toán cho bài toán này vào năm 1975 [@lawler1975], và Frank đưa ra một thuật toán dùng phép tách trọng số vào năm 1981 [@frank1981]. @exr:mati-weighted-algorithm hướng dẫn bạn chứng minh rằng thuật toán này đúng.

Với đồ thị của bảng, chương trình tìm được $\emptyset$, $\{b\}$, $\{b, c\}$ và $\{a, b, d\}$ với các trọng số 0, 6, 8, 8. Hãy xem bước cuối: $c$ đi ra, còn $a$ và $d$ đi vào. Các tập nặng nhất ứng với các kích thước khác nhau không lồng vào nhau. Vậy không quy tắc tham lam nào chỉ thêm phần tử mà tìm được tất cả các tập này.

::: check chk:mati-weighted
1. Dùng bảng để kiểm tra rằng $\{a, b, d\}$ là một cơ sở nặng nhất đối với $w_1$ trong đồ thị và đối với $w_2$ trong matroid phân hoạch.
2. Với những tập $S$ nào và với các $y^1_S$ nào, bạn được các trọng số $w_1$ của bảng?
3. Với bài toán cây ba màu của bảng, tìm một nghiệm $x$ của @eq:mati-two-systems không phải là vectơ liên thuộc. Giá trị $wx$ của nó có thể lớn hơn 8 không?
4. Giả sử $M_1 = M_2$. Phép tách trọng số nào luôn dùng được?
:::
