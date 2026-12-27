---
title: "Bài tập"
source: content/C7-combinatorial-optimization/08-matroids/exercises.md
source_hash: "0499793a"
translator: agent
reviewed_by: ""
---

::: exercise exr:mati-double-edge-ranks {level=1}
Một đồ thị có các đỉnh 1, 2, 3, hai cạnh song song $a, b$ giữa 1 và 2, một cạnh $c = 23$ và một cạnh $d = 13$. Tìm hạng của cả 16 tập cạnh, mọi mạch và mọi cơ sở.
:::

::: exercise exr:mati-cycle-dual {level=1}
Cho $M$ là matroid của một chu trình có $n \ge 2$ cạnh. Tìm các cơ sở, hàm hạng và các mạch của $M^*$. $M^*$ là matroid của đồ thị nào?
:::

::: exercise exr:mati-not-a-matroid {level=1}
Một đường đi có ba cạnh $a, b, c$ theo thứ tự này. Gọi một tập cạnh là độc lập nếu nó là một cặp ghép. Chứng minh rằng đây không phải là một matroid. Tìm các trọng số khiến thuật toán tham lam thất bại, và viết họ tập này thành các tập độc lập chung của hai matroid phân hoạch.
:::

::: exercise exr:mati-arboricity-k7 {level=1}
Chứng minh rằng số rừng phủ của $K_7$ là 4, và tìm bốn rừng phủ nó. Số rừng phủ của $K_n$ là bao nhiêu?
:::

::: exercise exr:mati-circuit-elimination {level=2}
Cho $C_1 \neq C_2$ là hai mạch của một matroid có một phần tử chung $e$.

1. Chứng minh rằng $(C_1 \cup C_2) - e$ chứa một mạch.
2. Cho $f \in C_1 \setminus C_2$. Chứng minh rằng có một mạch trong $(C_1 \cup C_2) - e$ chứa $f$.
:::

::: exercise exr:mati-rank-to-independent {level=2}
Cho $r$ là một hàm có ba tính chất của @thm:mati-rank-axioms, và gọi $S$ là độc lập nếu $r(S) = \lvert S \rvert$. Chứng minh rằng ta được một matroid, và $r$ là hàm hạng của nó. Hãy bắt đầu với $r(S + e) \le r(S) + 1$, rồi chứng minh @lem:mati-no-gain từ ba tính chất này.
:::

::: exercise exr:mati-common-representatives {level=2}
Cho $A_1, \dots, A_n$ và $B_1, \dots, B_n$ là các tập con của $E$. Ta viết $A(I)$ cho hợp của các $A_i$ với $i \in I$, và viết $B(J)$ theo cùng cách đó. Ta tìm $n$ phần tử khác nhau đại diện cho các tập $A_i$, mỗi $i$ một phần tử, và theo một thứ tự khác nào đó, chúng cũng đại diện cho các tập $B_j$.

1. Dùng @prop:mati-rado và matroid của @exr:mati-transversal để chứng minh rằng các phần tử này tồn tại khi và chỉ khi $\lvert A(I) \cap B(J) \rvert \ge \lvert I \rvert + \lvert J \rvert - n$ với mọi $I, J \subseteq \{1, \dots, n\}$.
2. Một lớp học có $nd$ em được chia thành $n$ đội, mỗi đội $d$ em, để chơi thể thao, và được chia theo một cách khác thành $n$ đội, mỗi đội $d$ em, để chơi nhạc. Chứng minh rằng có thể chọn $n$ em sao cho mỗi đội, ở cả hai cách chia, đều có một em trong số đó.
:::

::: exercise exr:mati-arborescence {level=2}
Cho $D$ là một đồ thị có hướng với $n$ đỉnh và một gốc $r$. Hãy mô tả các cây có hướng từ gốc $r$ như các cơ sở chung của một matroid đồ thị và một matroid phân hoạch. Sau đó dùng @cor:mati-common-base để suy ra rằng có một cây có hướng như vậy nếu từ $r$ tới được mỗi đỉnh.
:::

::: exercise exr:mati-greedy-half {level=2}
Cho $w \ge 0$ là các trọng số, và cho $M_1$, $M_2$ là hai matroid trên $E$. Duyệt các phần tử theo trọng số giảm dần, và lấy một phần tử nếu tập vẫn độc lập trong cả hai matroid. Chứng minh rằng kết quả có trọng số ít nhất bằng một nửa trọng số của một tập độc lập chung nặng nhất. Tìm một ví dụ trong đó trọng số này không lớn hơn một nửa bao nhiêu.
:::

::: exercise exr:mati-red-edges {level=2}
Mỗi cạnh của một đồ thị liên thông có màu đỏ hoặc màu xanh. Gọi $p$ là số cạnh đỏ nhỏ nhất và $q$ là số cạnh đỏ lớn nhất trong một cây khung. Chứng minh rằng với mỗi $k$ thỏa mãn $p \le k \le q$, có một cây khung với đúng $k$ cạnh đỏ. Tìm công thức cho $p$ và $q$ theo hàm hạng.
:::

::: exercise exr:mati-dual-minors {level=2}
Chứng minh rằng $(M \setminus S)^* = M^* / S$ và $(M / S)^* = M^* \setminus S$ với mỗi matroid $M$ trên $E$ và mỗi $S \subseteq E$. Điều này nói gì về cạnh $e$ của một đồ thị phẳng đã vẽ và cạnh $e^*$?
:::

::: exercise exr:mati-edge-connected {level=2}
Cho $G$ là một đồ thị $2k$-liên thông cạnh. Chứng minh rằng $G$ có $k$ cây khung đôi một không có cạnh chung, và điều này vẫn đúng sau khi bỏ $k$ cạnh bất kỳ. Với $k \ge 2$, tìm một đồ thị $(2k - 1)$-liên thông cạnh không có $k$ cây như vậy.
:::

::: exercise exr:mati-shannon {level=3 source=lehman1964}
Hai người chơi, Cắt và Nối, chơi trên một đồ thị liên thông có ít nhất hai đỉnh. Họ lần lượt đi, và Cắt đi trước. Cắt xóa một cạnh chưa được cố định. Nối cố định một cạnh, và về sau không ai được xóa cạnh đó. Nối thắng nếu cuối cùng các cạnh đã cố định chứa một cây khung. Chứng minh rằng Nối có một chiến lược thắng khi và chỉ khi đồ thị có hai cây khung không có cạnh chung.
:::

::: exercise exr:mati-base-exchange-edges {level=3}
Cho $B \neq B'$ là hai cơ sở của một matroid.

1. Cho $x \in B \setminus B'$. Chứng minh rằng có một phần tử $y \in B' \setminus B$ sao cho cả $B - x + y$ và $B' - y + x$ đều là cơ sở.
2. Chứng minh rằng đoạn thẳng từ $\chi^B$ đến $\chi^{B'}$ là một cạnh của đa diện cơ sở trong @cor:mati-bases khi và chỉ khi $\lvert B \setminus B' \rvert = 1$.
:::

::: exercise exr:mati-transversal {level=3}
Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$. Hãy viết họ các tập $I \subseteq X$ được một cặp ghép nào đó phủ thành hợp của $\lvert Y \rvert$ matroid có hạng không quá 1. Từ đó kết luận rằng họ này là một matroid, tìm hàm hạng của nó, và suy ra định lý Hall.
:::

::: exercise exr:mati-weighted-algorithm {level=4}
Bài tập này chứng minh rằng thuật toán của Mục 8.8 là đúng. Cho $I$ là một tập độc lập chung có $k$ phần tử, và cho $w = w_1 + w_2$. Với $i = 1, 2$, giả sử $I$ có trọng số $w_i$ lớn nhất trong các tập độc lập của $M_i$ có $k$ phần tử. Với $I = \emptyset$, lấy $w_1 = w$. Cho mỗi cung $y \to x$ của $M_1$ độ dài $w_1(y) - w_1(x)$, và cho mỗi cung $x \to y$ của $M_2$ độ dài $w_2(y) - w_2(x)$.

1. Chứng minh rằng các độ dài này không âm. Với một đường đi từ một phần tử xuất phát $x_0$ đến một phần tử đích $x_m$, hãy cộng $-w_1(x_0) - w_2(x_m)$ vào tổng độ dài các cung của nó. Chứng minh rằng bạn được độ dài của Mục 8.8.
2. Gọi $d(e)$ là giá trị nhỏ nhất, trên mọi đường đi từ một phần tử xuất phát $x_0$ đến $e$, của $-w_1(x_0)$ cộng với tổng độ dài các cung. Nếu không có đường đi nào, lấy $d(e)$ là một số lớn. Đặt $w_1' = w_1 + d$ và $w_2' = w_2 - d$. Chứng minh rằng $w_1'(x) \le w_1'(y)$ với mỗi cung $y \to x$ và $w_2'(x) \le w_2'(y)$ với mỗi cung $x \to y$, và dấu bằng xảy ra trên đường đi của thuật toán.
3. Giả sử tới được một phần tử đích. Chứng minh rằng $w_1'(x) \le 0$ với mỗi phần tử xuất phát $x$, và $w_1'(y) \ge 0$ với mỗi $y \in I$. Từ đó kết luận rằng không có tập độc lập nào của $M_1$ có trọng số $w_1'$ lớn hơn trọng số $w_1'$ của $I$. Phát biểu tương ứng cho $M_2$ là gì?
4. Giả sử đường đi có độ dài nhỏ nhất, và có ít cung nhất trong số các đường đi như vậy. Dùng @lem:mati-exchange để chứng minh rằng $I'$ độc lập trong cả hai matroid.
5. Chứng minh rằng $I'$ là một tập nặng nhất trong các tập độc lập chung có $k + 1$ phần tử, và $w_1'$ cùng $w_2'$ chứng minh điều đó.
:::

::: exercise exr:mati-random-rainbow {level=2 compute=true}
Lấy các đồ thị ngẫu nhiên có 10 đỉnh và $m$ cạnh, và cho mỗi cạnh ngẫu nhiên một trong 9 màu. Với $m = 15, 20, 25, 30, 40$, đếm xem trong 1000 đồ thị có bao nhiêu đồ thị liên thông và có đủ 9 màu. Trong số đó, bao nhiêu đồ thị có một cây khung có đủ mọi màu? Cách chọn tham lam theo thứ tự của các cạnh tìm được một cây như vậy bao nhiêu lần?
:::

::: exercise exr:mati-lean-bound {level=2 lean=true}
Mathlib có hạng của một tập $S$ trong một matroid $M$ dưới dạng `M.eRk S`. Hãy phát biểu và chứng minh trong Lean nửa dễ của @thm:mati-intersection: $\lvert I \rvert \le r_1(S) + r_2(E \setminus S)$ với mỗi tập độc lập chung $I$ và mỗi $S$.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ đồ thị mở đầu với các màu của nó cho một người bạn. Hãy để bạn ấy chọn từng con đường một cho đến khi không thêm được con đường nào. Sau đó cùng nhau tìm một chuỗi các phép trao đổi.
- Một thị trấn muốn có các quy tắc để chọn các công ty một cách công bằng. Những quy tắc nào là các matroid phân hoạch? Những quy tắc nào là quá nhiều?
- Một chứng chỉ thuyết phục được cả người không tin chương trình của bạn. Bạn còn muốn có một chứng minh như vậy ở đâu nữa?
- Dự án: Lấy một mạng mà bạn biết, chẳng hạn các lối đi trong một công viên. Nó có bao nhiêu cây khung đôi một không có cạnh chung, và phân hoạch nào là lý do?
