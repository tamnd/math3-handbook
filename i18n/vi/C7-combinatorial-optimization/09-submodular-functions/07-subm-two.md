---
title: "Hai hàm"
source: content/C7-combinatorial-optimization/09-submodular-functions/07-subm-two.md
source_hash: "77eecfa4"
translator: agent
reviewed_by: ""
---

Hai người thợ kiếm được $x_1$ và $x_2$. Hai văn phòng kiểm tra tiền công, và mỗi văn phòng có các giới hạn riêng. Văn phòng thứ nhất cho phép nhiều nhất 3 cho người thợ 1, nhiều nhất 2 cho người thợ 2, và nhiều nhất 4 cho cả hai. Văn phòng thứ hai cho phép nhiều nhất 1, 4 và 4. Tổng tiền công lớn nhất mà cả hai văn phòng chấp nhận là bao nhiêu?

Người thợ 1 được nhiều nhất 1 theo văn phòng thứ hai, và người thợ 2 được nhiều nhất 2 theo văn phòng thứ nhất. Vậy tổng nhiều nhất là 3, và $x = (1, 2)$ đạt được tổng này. Chứng minh chia những người thợ thành hai nhóm, và dùng một văn phòng cho mỗi nhóm. Các giới hạn dưới môđun luôn có một chứng minh như vậy.

::: theorem thm:subm-polymatroid-intersection (Edmonds: hai hàm dưới môđun) {lean="none: Mathlib không có polymatroid; được các phép thử Go kiểm tra"}
Cho $f_1$ và $f_2$ là các hàm dưới môđun trên các tập con của một tập hữu hạn $E$ với $f_1(\emptyset) = f_2(\emptyset) = 0$. Khi đó
$$ \max \{x(E) : x \in P(f_1) \cap P(f_2)\} = \min_{S \subseteq E} \bigl( f_1(S) + f_2(E \setminus S) \bigr) . $$ {#eq:subm-two}
Nếu $f_1$ và $f_2$ có giá trị nguyên, thì có một vectơ nguyên $x$ đạt giá trị lớn nhất. Nếu $f_1$ và $f_2$ đơn điệu, thì giá trị lớn nhất đạt được tại một $x \ge 0$ nào đó, và trong trường hợp nguyên thì tại một $x \ge 0$ nguyên.
:::

::: proof
Với $x \in P(f_1) \cap P(f_2)$ và mỗi $S$, ta có $x(E) = x(S) + x(E \setminus S) \le f_1(S) + f_2(E \setminus S)$. Vậy giá trị lớn nhất không vượt quá giá trị nhỏ nhất.

*Bài toán đối ngẫu.* Cho $w$ có các tọa độ nguyên $w_e \ge 0$. Xét bài toán quy hoạch $\max wx$ trên $P(f_1) \cap P(f_2)$, trong đó các tọa độ của $x$ không bị ràng buộc dấu. Nó có nghiệm, vì một vectơ có các tọa độ đủ nhỏ thỏa mãn mọi bất đẳng thức. Nó bị chặn bởi $\sum_e w_e f_1(\{e\})$. Bài toán đối ngẫu có các số $y^1_S \ge 0$ và $y^2_S \ge 0$ cho các tập khác rỗng $S$. Nó cực tiểu hóa $\sum_S y^1_S f_1(S) + \sum_S y^2_S f_2(S)$ sao cho với mỗi $e$, tổng của mọi $y^1_S$ và $y^2_S$ có $e \in S$ là $w_e$.

*Hai xích.* Cho $(y^1, y^2)$ là một nghiệm đối ngẫu tối ưu, và đặt $w^1_e = \sum_{S \ni e} y^1_S \ge 0$. Các số $y^1_S$ là một nghiệm đối ngẫu của $\max w^1 x$ trên $P(f_1)$. Theo Mục 9.3, bài toán này có một nghiệm đối ngẫu tối ưu chỉ dùng các tập của một xích. Nghiệm ấy cho mỗi $e$ cùng tổng $w^1_e$, và giá trị của nó không lớn hơn. Vậy ta có thể thay $y^1$ bằng nghiệm ấy. Làm như thế với $y^2$. Bây giờ $y^1$ chỉ dùng các tập của một xích $\mathcal{C}_1$, và $y^2$ chỉ dùng các tập của một xích $\mathcal{C}_2$.

*Số nguyên.* Chỉ giữ lại các bất đẳng thức của $f_1$ cho các tập trong $\mathcal{C}_1$, và các bất đẳng thức của $f_2$ cho các tập trong $\mathcal{C}_2$. Bài toán đối ngẫu của bài toán nhỏ hơn này có cùng giá trị tối ưu. Các hàng của bài toán nhỏ hơn là các vectơ liên thuộc của hai xích, nên ma trận của nó unimodular hoàn toàn (@ex:tuni-star-path, @thm:tuni-network). Theo @cor:tuni-both-integer, bài toán đối ngẫu nhỏ hơn có một nghiệm tối ưu nguyên. Khi cho mọi tập khác số 0, nghiệm này tối ưu cho cả bài toán đối ngẫu.

*Tập $S$.* Lấy $w = (1, \dots, 1)$, và cho $(y^1, y^2)$ là một nghiệm tối ưu nguyên trên hai xích. Mỗi $e$ nằm trong đúng một tập có số dương, và số này là 1. Hai tập khác rỗng của một xích có một phần tử chung. Vậy mỗi xích có nhiều nhất một tập có số 1. Gọi $S$ là tập này trong $\mathcal{C}_1$, hoặc $S = \emptyset$ nếu không có tập nào. Khi đó tập trong $\mathcal{C}_2$ là $E \setminus S$, hoặc không có tập nào và $S = E$. Giá trị đối ngẫu là $f_1(S) + f_2(E \setminus S)$. Theo tính đối ngẫu, nó là giá trị lớn nhất, và @eq:subm-two suy ra từ đó.

*$x$ nguyên.* Ta đã chứng minh rằng với mỗi $w$ nguyên mà $\max wx$ hữu hạn, có một nghiệm đối ngẫu tối ưu nguyên. (Nếu có một $w_e < 0$, thì giá trị lớn nhất là vô hạn.) Vậy với $f_1$ và $f_2$ nguyên, hệ gồm mọi bất đẳng thức là nguyên đối ngẫu hoàn toàn, và tập đa diện của nó nguyên theo @thm:pldy-tdi. Do đó có một điểm nguyên đạt giá trị lớn nhất.

*Hàm đơn điệu.* Cho $x$ đạt giá trị lớn nhất, và cho $x^+$ có các tọa độ $\max(x_e, 0)$. Với một tập $S$, gọi $S'$ là tập các $e \in S$ có $x_e > 0$. Khi đó $x^+(S) = x(S') \le f_i(S') \le f_i(S)$ với $i = 1, 2$. Vậy $x^+$ cũng được phép, và $x^+(E) \ge x(E)$.
:::

Cho $f_1$ và $f_2$ là các hàm hạng của hai matroid trên $E$. Chúng nguyên và đơn điệu. Vậy có một $x \ge 0$ nguyên đạt giá trị lớn nhất, và $x_e \le r_1(\{e\}) \le 1$. Do đó $x = \chi^I$ với một tập $I$. Bất đẳng thức cho $S = I$ nói rằng $\lvert I \rvert \le r_i(I)$, nên $I$ độc lập trong cả hai matroid. Ngược lại, $\chi^I$ nằm trong cả hai tập đa diện với mỗi tập độc lập chung $I$, nên ta lại có @thm:mati-intersection. Với ba hàm, định lý sai, vì nó sai với ba matroid (@ex:mati-three-polytopes).

Vế phải của @eq:subm-two là một bài toán mà ta đã biết. Hàm $S \mapsto f_1(S) + f_2(E \setminus S)$ là dưới môđun. Vậy một phương pháp tìm giá trị nhỏ nhất cũng tìm được cách chia tốt nhất.

## Một đường thẳng giữa hai hàm

Trong C4, một siêu phẳng tách hai tập lồi. Vì thế giữa một hàm lồi và một hàm lõm nhỏ hơn có một hàm afin. Có một dạng như vậy cho các hàm trên tập hợp không?

::: theorem thm:subm-discrete-separation (Frank: tách rời rạc) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra"}
Cho $f$ là một hàm dưới môđun và $g$ là một hàm trên môđun trên các tập con của một tập hữu hạn $E$, với $g(S) \le f(S)$ với mọi $S$. Khi đó có một số $c$ và một vectơ $x \in \mathbb{R}^E$ với
$$ g(S) \le c + x(S) \le f(S) \qquad \text{với mọi } S \subseteq E . $$ {#eq:subm-separation}
Nếu $f$ và $g$ có giá trị nguyên, thì có thể chọn $c$ và $x$ nguyên.
:::

Đây là **định lý tách rời rạc** (discrete separation theorem). Từ “rời rạc” nói đến câu cuối: hàm tách cũng có giá trị nguyên.

::: proof
Đặt $c = g(\emptyset)$, và đổi giá trị $f(\emptyset)$ thành $c$. Giá trị của $f$ không tăng, và $f$ vẫn dưới môđun. Thật vậy, vế trái của @eq:subm-submodular không tăng. Vế phải chỉ thay đổi nếu $S$ hoặc $T$ rỗng, và khi đó có dấu bằng. Một nghiệm cho hàm $f$ mới là một nghiệm cho hàm cũ. Bây giờ trừ $c$ khỏi cả hai hàm. Vậy ta có thể giả sử $f(\emptyset) = g(\emptyset) = 0$, và ta tìm $x$ với $g(S) \le x(S) \le f(S)$.

Đặt $h(S) = g(E) - g(E \setminus S)$. Hàm $h$ dưới môđun, vì $-g$ dưới môđun và phép lấy phần bù đổi chỗ hợp và giao. Ngoài ra $h(\emptyset) = 0$ và $h(E) = g(E)$. Áp dụng @thm:subm-polymatroid-intersection cho $f$ và $h$. Với mỗi $S$,
$$ f(S) + h(E \setminus S) = f(S) + g(E) - g(S) \ge g(E) , $$
với dấu bằng khi $S = \emptyset$. Vậy giá trị nhỏ nhất là $g(E)$, và có một vectơ $x$ với $x(E) = g(E)$, $x(S) \le f(S)$ và $x(S) \le h(S)$ với mọi $S$. Nó nguyên nếu $f$ và $g$ nguyên. Cuối cùng
$$ x(S) = g(E) - x(E \setminus S) \ge g(E) - h(E \setminus S) = g(S) . $$
:::

::: example ex:subm-line (Một đường thẳng nguyên)
Cho $E = \{1, 2\}$, và giả sử các giá trị trên $\emptyset$, 1, 2, 12 là $0, 3, 2, 4$ với $f$ và $0, 1, 0, 3$ với $g$. Khi đó $f$ dưới môđun, vì $3 + 2 \ge 4 + 0$, và $g$ trên môđun, vì $1 + 0 \le 3 + 0$. Ta cần $c = 0$ và
$$ 1 \le x_1 \le 3, \qquad 0 \le x_2 \le 2, \qquad 3 \le x_1 + x_2 \le 4 . $$
Các vectơ này tạo thành tứ giác của @fig:subm-separation. Nó có năm điểm nguyên: $(1, 2)$, $(2, 1)$, $(2, 2)$, $(3, 0)$ và $(3, 1)$. Với $x = (2, 1)$, các giá trị $0, 2, 1, 3$ nằm giữa hai hàm.
:::

::: figure fig:subm-separation {fig=c7-subm-separation}
(a) Bốn tập với các giá trị của $f$ (hình vuông) và của $g$ (hình tam giác). Đường gấp khúc nối các giá trị của hàm môđun $x = (2, 1)$. (b) Mọi vectơ $x$ thỏa mãn điều kiện. Các điểm lớn là điểm nguyên, và điểm được đánh dấu là $(2, 1)$.
:::

::: pitfall pit:subm-separation-roles (Hàm dưới môđun phải nằm ở trên)
Nói rằng luôn có một hàm môđun nằm giữa mỗi cặp gồm một hàm dưới môđun và một hàm trên môđun là không đúng. Nếu hàm *trên môđun* nằm ở trên, điều này có thể sai. Lấy hàm dưới môđun $f$ có các giá trị $0, 1, 0, 0, 1, 1, 1, 0$ và hàm trên môđun $g$ có các giá trị $1, 1, 0, 0, 1, 1, 1, 1$ cho các tập $\emptyset$, 1, 2, 12, 3, 13, 23, 123. Khi đó $f \le g$. Với một hàm môđun $m$, các tổng $m(\{1\}) + m(\{2, 3\})$ và $m(\{2\}) + m(\{1, 3\})$ bằng nhau. Nhưng $f$ buộc tổng thứ nhất ít nhất bằng 2, và $g$ buộc tổng thứ hai nhiều nhất bằng 1.
:::

Theo định lý tách rời rạc, ta có thể xem các hàm dưới môđun là các hàm lồi trong số các hàm trên tập hợp. Ta đã thấy điều này trong Mục 9.4, nơi một hàm dưới môđun có một hàm mở rộng lồi. Nhưng sự giống nhau này có giới hạn. Giá trị lớn nhất của một hàm lồi trên một hình lập phương nằm ở một góc, và mục tiếp theo cho thấy tìm giá trị ấy khó đến mức nào.

::: check chk:subm-two
1. Cho $f_1$ có các giá trị $0, 2, 2, 3$ và $f_2$ có các giá trị $0, 3, 1, 3$ cho $\emptyset$, 1, 2, 12. Tìm giá trị lớn nhất của $x_1 + x_2$ trên $P(f_1) \cap P(f_2)$ kèm một chứng minh.
2. @eq:subm-two nói gì nếu $f_1 = f_2 = f$?
3. Với $f$ và $g$ trong @ex:subm-line, tìm một hàm tách có $x_1 = x_2$. Có một hàm nguyên như vậy không?
4. Chứng minh của @thm:subm-discrete-separation dùng giả thiết $f$ dưới môđun ở chỗ nào, và giả thiết $g$ trên môđun ở chỗ nào?
:::
