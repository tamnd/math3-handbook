---
title: "Họ các phản xích và đồ thị hoàn hảo"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/08-dlw-families.md
source_hash: "34061771"
translator: agent
reviewed_by: ""
---

Hai định lý có một bản dịch ngắn sang lý thuyết đồ thị: chúng nói rằng hai lớp đồ thị là hoàn hảo. Chúng cũng có một mở rộng, từ một phản xích đến hợp của nhiều phản xích. Mục này chứng minh bản dịch ấy và nửa dễ của phần mở rộng, còn phần mở rộng đầy đủ thì chỉ phát biểu.

::: definition def:dlw-comparability-graph (Đồ thị so sánh) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. **Đồ thị so sánh** $G(P)$ của nó có tập đỉnh $P$ và có một cạnh $xy$ với mỗi cặp phần tử $x$ và $y$ khác nhau và so sánh được. Một đồ thị là một đồ thị so sánh nếu nó đẳng cấu với $G(P)$ với một tập sắp thứ tự $P$ nào đó.
:::

Một [[clique|clique]] của $G(P)$ là một xích của $P$, và một [[independent-set|tập độc lập]] là một phản xích. Vậy số clique của $G(P)$ là $h(P)$. Một cách tô màu đúng của $G(P)$ chỉ cho cùng một màu với các phần tử đôi một không so sánh được, nên các lớp màu của nó lập thành một phân hoạch thành phản xích. Trong [[complement-graph|đồ thị bù]] của $G(P)$, hai phần tử khác nhau kề nhau khi chúng không so sánh được. Một clique của đồ thị bù là một phản xích, và các lớp màu của một cách tô màu đúng của đồ thị bù lập thành một phân hoạch thành xích.

Đường đi $P_4$ là một đồ thị so sánh: thứ tự $a < b$, $c < b$, $c < d$ cho các cạnh $ab$, $bc$ và $cd$. Chu trình $C_4$ là đồ thị so sánh của $a < c$, $a < d$, $b < c$, $b < d$. Theo mệnh đề tiếp theo, chu trình $C_5$ không phải là một đồ thị so sánh, vì sắc số của nó là $3$ và số clique của nó là $2$.

::: proposition prop:dlw-perfect (Các đồ thị so sánh là hoàn hảo) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Đồ thị so sánh $G(P)$ và đồ thị bù của nó là [[perfect-graph|hoàn hảo]] (@def:vcol-perfect).
:::

::: proof
Cho $H$ là một đồ thị con cảm sinh của $G(P)$ với tập đỉnh $Q \subseteq P$. Hai phần tử của $Q$ so sánh được theo thứ tự của $P$ hạn chế trên $Q$ đúng khi chúng so sánh được trong $P$. Vậy $H = G(Q)$. Theo cùng cách, đồ thị con cảm sinh của đồ thị bù trên $Q$ là đồ thị bù của $G(Q)$. Vậy chỉ cần chỉ ra, với mỗi tập sắp thứ tự hữu hạn $Q$, rằng sắc số bằng số clique đối với $G(Q)$ và đối với đồ thị bù của nó.

Mỗi cách tô màu đúng cần số màu ít nhất bằng số đỉnh của một clique bất kỳ. Với $G(Q)$, các tầng của @thm:dlw-mirsky là $h(Q)$ phản xích, và tô mỗi tầng bằng một màu riêng cho một cách tô màu đúng với $h(Q)$ màu, bằng số clique. Với đồ thị bù, $w(Q)$ xích của @thm:dlw-dilworth cho một cách tô màu đúng với $w(Q)$ màu, và một phản xích có $w(Q)$ phần tử là một clique của đồ thị bù.
:::

Định lý đồ thị hoàn hảo của L. Lovász (@thm:vcol-perfect-graph, chỉ phát biểu trong D3, không có chứng minh) nói rằng đồ thị bù của mỗi đồ thị hoàn hảo là hoàn hảo. Với định lý ấy, từ mỗi khẳng định trong hai khẳng định trên ta suy ra khẳng định kia. Chứng minh ở trên không cần một định lý như vậy: Mirsky cho khẳng định thứ nhất và Dilworth cho khẳng định thứ hai.

Bây giờ cho $k \ge 0$. Ta viết $d_k(P)$ cho số phần tử lớn nhất của một hợp của $k$ phản xích của $P$. Vậy $d_0(P) = 0$ và $d_1(P) = w(P)$. Một hợp của $k$ phản xích có nhiều nhất $k$ phần tử trên mỗi xích. Ngoài ra $d_k(P) \le \lvert P \rvert$, và theo @thm:dlw-mirsky, $d_k(P) = \lvert P \rvert$ khi $k \ge h(P)$, vì các tầng là $h(P)$ phản xích phủ $P$.

::: proposition prop:dlw-greene-kleitman-easy (Một phân hoạch thành xích chặn các hợp của phản xích) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $C_1, \dots, C_m$ là một phân hoạch thành xích của một tập sắp thứ tự hữu hạn $P$, và cho $k \ge 0$. Khi đó
$$ d_k(P) \le \sum_{i=1}^{m} \min(k, \lvert C_i \rvert) . $$ {#eq:dlw-gk-bound}
:::

::: proof
Cho $U = A_1 \cup \dots \cup A_k$ là một hợp của $k$ phản xích. Với mỗi $i$, tập $U \cap C_i$ có nhiều nhất $\lvert C_i \rvert$ phần tử, và có nhiều nhất $k$ phần tử, vì mỗi $A_j$ gặp $C_i$ nhiều nhất một lần (@prop:dlw-easy). Các xích rời nhau và phủ $P$, nên
$$ \lvert U \rvert = \sum_{i=1}^{m} \lvert U \cap C_i \rvert \le \sum_{i=1}^{m} \min(k, \lvert C_i \rvert) . $$
:::

Với một phủ có các phần chung, đẳng thức $\lvert U \rvert = \sum_i \lvert U \cap C_i \rvert$ trở thành bất đẳng thức $\le$, và cận vẫn đúng. Nhưng @prop:dlw-partition làm cho các xích nhỏ đi, nên một phân hoạch cho một cận ít nhất cũng tốt bằng. Với $k = 1$, cận là $w(P) \le m$, tức là cận của @prop:dlw-easy, và định lý Dilworth nói rằng một phân hoạch nào đó đạt được cận này.

Một phân hoạch thành xích là *$k$-bão hòa* nếu nó cho dấu bằng trong @eq:dlw-gk-bound. **Định lý Greene-Kleitman** nói rằng với mỗi $k \ge 0$, có một phân hoạch thành xích vừa $k$-bão hòa vừa $(k + 1)$-bão hòa. Định lý mang tên C. Greene và D. J. Kleitman, hai người đã công bố “The structure of Sperner $k$-families” năm 1976 [@greenekleitman1976b]. Một bài báo của M. Saks từ năm 1979 có nhan đề “A short proof of the existence of $k$-saturated partitions of partially ordered sets” [@saks1979]. Chương này không chứng minh các kết quả ấy, và không chứng minh nào trong cuốn sách này dựa vào chúng.

::: example ex:dlw-ten-saturated (Một phân hoạch bão hòa với mọi k)
Với các số từ 1 đến 10, một chương trình cho $d_k = 0, 5, 8, 9, 10$ với $k = 0, 1, 2, 3, 4$. Phân hoạch @eq:dlw-five-chains có các xích với $4, 2, 2, 1, 1$ phần tử. Vậy cận @eq:dlw-gk-bound là
$$ 5, \quad 2 + 2 + 2 + 1 + 1 = 8, \quad 3 + 2 + 2 + 1 + 1 = 9, \quad 10 $$
với $k = 1, 2, 3, 4$. Phân hoạch này là $k$-bão hòa với mỗi $k$. Các hợp của các tầng tính từ trên xuống, $\{6, \dots, 10\}$, rồi $\{3, 4, 5\}$, rồi $\{2\}$, đạt các giá trị $5, 8, 9$.
:::

::: remark rem:dlw-not-all-k (Không có phân hoạch cho mọi k cùng lúc)
Không phải tập sắp thứ tự nào cũng có một phân hoạch là $k$-bão hòa với mọi $k$. Tập sắp thứ tự có sáu phần tử của @exr:dlw-six có $d_k = 0, 2, 4, 5, 6$. Một phân hoạch 1-bão hòa có hai xích, với tổng cộng sáu phần tử. Một phân hoạch 3-bão hòa phải chứa một xích có bốn phần tử, và trong tập sắp thứ tự ấy không có phân hoạch thành hai xích nào như vậy.
:::

Phần tiếp theo. Các xích và phản xích của chương này nhìn một tập sắp thứ tự theo từng phần. Chương 2 nhìn mọi phần tử cùng một lúc. Chương ấy xếp chúng thành một hàng, theo một thứ tự tôn trọng thứ tự của $P$, và đếm số cách làm như vậy.

::: check chk:dlw-families

1. Đồ thị so sánh của một xích có $n$ phần tử là gì, và của một phản xích có $n$ phần tử là gì?
2. Tính $d_1$ và $d_2$ của hợp rời của hai xích có ba phần tử, và so sánh chúng với cận mà phân hoạch thành hai xích ấy cho.
3. Vẽ đồ thị so sánh của các ước của $12$, và tìm một cách tô màu đúng với bốn màu và một clique có bốn đỉnh.
:::
