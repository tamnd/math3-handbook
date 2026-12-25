---
title: Định lý Hall
source: content/D1-discrete-mathematics/12-matchings/02-hall-theorem.md
source_hash: "b9df5255"
translator: agent
reviewed_by: ""
---

## Điều kiện

Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$. Với một tập $S \subseteq X$, cho $N(S)$ là tập các đỉnh kề với ít nhất một đỉnh của $S$. Nếu một cặp ghép phủ $X$ thì nó cho mỗi đỉnh của $S$ một bạn ghép riêng trong $N(S)$, nên
$$ \lvert N(S) \rvert \ge \lvert S \rvert \quad \text{với mọi } S \subseteq X . $$ {#eq:match-hall-condition}
Đây là [điều kiện Hall]{.idx}. Trong @fig:hall-violator điều kiện này không thỏa mãn: ba đỉnh của $X$ cộng lại chỉ có hai đỉnh kề.

::: figure fig:hall-violator {fig=d1-hall-violator width=0.45}
Đồ thị của @fig:matching. Tập $S = \{x_2, x_4, x_5\}$ có lân cận $N(S) = \{y_1, y_3\}$, chỉ có hai phần tử. Mọi cặp ghép đều để một đỉnh của $S$ tự do.
:::

Năm 1935 Hall đã chứng minh rằng điều kiện này cũng là đủ [@hall1935]. Chứng minh bằng quy nạp dưới đây là chứng minh mà Halmos và Vaughan công bố năm 1950 [@halmos1950].

::: theorem thm:hall (Định lý Hall)
Một đồ thị hai phía với hai phía $X$ và $Y$ có một cặp ghép phủ $X$ khi và chỉ khi $\lvert N(S) \rvert \ge \lvert S \rvert$ với mọi $S \subseteq X$.
:::

::: proof
Ở trên ta đã chứng minh rằng điều kiện là cần. Với chiều ngược lại, ta dùng quy nạp mạnh theo $\lvert X \rvert$. Nếu $\lvert X \rvert = 1$ thì đỉnh của $X$ có một đỉnh kề, và cạnh này là cặp ghép. Cho $\lvert X \rvert \ge 2$, và giả sử @eq:match-hall-condition đúng. Có hai trường hợp.

Trường hợp 1: $\lvert N(S) \rvert \ge \lvert S \rvert + 1$ với mọi tập $S$ có $\emptyset \ne S \subsetneq X$. Chọn $x \in X$ và một đỉnh kề $y$ của $x$, rồi xóa cả hai khỏi $G$. Trong đồ thị nhỏ hơn, một tập khác rỗng $S \subseteq X \setminus \{x\}$ mất nhiều nhất là đỉnh kề $y$, nên nó còn giữ ít nhất $\lvert S \rvert + 1 - 1 = \lvert S \rvert$ đỉnh kề. Theo giả thiết quy nạp, đồ thị nhỏ hơn có một cặp ghép phủ $X \setminus \{x\}$. Cùng với cạnh $xy$, cặp ghép đó phủ $X$.

Trường hợp 2: có một tập $S_0$ với $\emptyset \ne S_0 \subsetneq X$ có $\lvert N(S_0) \rvert = \lvert S_0 \rvert$. Cho $G_1$ là đồ thị trên $S_0 \cup N(S_0)$ với các cạnh của $G$ nối hai tập này. Các đỉnh kề của một tập $S \subseteq S_0$ đều nằm trong $N(S_0)$, nên $G_1$ thỏa mãn điều kiện Hall, và theo giả thiết quy nạp nó có một cặp ghép $M_1$ phủ $S_0$. Cho $G_2$ là đồ thị trên $(X \setminus S_0) \cup (Y \setminus N(S_0))$ với các cạnh của $G$ nối hai tập này. Với $T \subseteq X \setminus S_0$, lân cận của $T$ trong $G_2$ là $N(T) \setminus N(S_0)$, và
$$ \lvert N(T) \setminus N(S_0) \rvert = \lvert N(T \cup S_0) \rvert - \lvert N(S_0) \rvert \ge \lvert T \rvert + \lvert S_0 \rvert - \lvert S_0 \rvert = \lvert T \rvert . $$
Vậy $G_2$ thỏa mãn điều kiện Hall, và theo giả thiết quy nạp nó có một cặp ghép $M_2$ phủ $X \setminus S_0$. Hai đồ thị $G_1$ và $G_2$ không có đỉnh chung, nên $M_1 \cup M_2$ là một cặp ghép. Nó phủ $X$.
:::

::: lean thm:hall
:::

Định lý này thường được kể như một câu chuyện về hôn nhân. Mỗi người trong một nhóm phụ nữ quen một số người đàn ông, và mọi người phụ nữ đều có thể kết hôn với người đàn ông mình quen đúng khi mỗi $k$ người phụ nữ cộng lại quen ít nhất $k$ người đàn ông. Hall phát biểu định lý cho các họ tập hợp. Các tập $A_1, \dots, A_n$ có [hệ đại diện phân biệt]{.idx} khi có các phần tử $a_i \in A_i$ với $a_i \ne a_j$ khi $i \ne j$. Điều này xảy ra khi và chỉ khi mỗi $k$ tập trong số đó có ít nhất $k$ phần tử trong hợp của chúng. Đây là @thm:hall cho đồ thị nối $i$ với các phần tử của $A_i$.

::: pitfall pit:match-hall-all-sets (Phải kiểm tra mọi tập)
Điều kiện Hall nói về cả $2^{\lvert X \rvert}$ tập con của $X$, không chỉ các đỉnh đơn lẻ và không chỉ bản thân $X$. Trong @fig:hall-violator mỗi đỉnh của $X$ có một đỉnh kề, và $\lvert N(X) \rvert = 5 = \lvert X \rvert$, nhưng tập $S$ ở giữa không thỏa mãn điều kiện. Kiểm tra mọi tập con mất quá nhiều thời gian với một đồ thị lớn; @sec:augmenting-paths tìm ra hoặc một cặp ghép phủ $X$ hoặc một tập không thỏa mãn điều kiện, trong thời gian đa thức.
:::

## Đồ thị chính quy

::: corollary cor:match-regular (Đồ thị hai phía chính quy)
Cho $k \ge 1$. Mỗi đồ thị hai phía $k$-chính quy có một cặp ghép hoàn hảo.
:::

::: proof
Cho hai phía là $X$ và $Y$. Mỗi cạnh có một đầu mút trong $X$, nên đồ thị có $k \lvert X \rvert$ cạnh, và theo cùng cách đó có $k \lvert Y \rvert$ cạnh. Vậy $\lvert X \rvert = \lvert Y \rvert$. Cho $S \subseteq X$. $k \lvert S \rvert$ cạnh tại các đỉnh của $S$ đều kết thúc trong $N(S)$, và các đỉnh của $N(S)$ cộng lại chỉ có $k \lvert N(S) \rvert$ cạnh. Vậy $k \lvert S \rvert \le k \lvert N(S) \rvert$, và điều kiện Hall đúng. Cặp ghép phủ $X$ cũng phủ $Y$, vì $\lvert X \rvert = \lvert Y \rvert$.
:::

::: lean cor:match-regular
:::

Khi bỏ đi một cặp ghép hoàn hảo, ta còn lại một đồ thị hai phía $(k-1)$-chính quy. Vậy các cạnh của một đồ thị hai phía $k$-chính quy chia được thành $k$ cặp ghép hoàn hảo. Điều này được Kőnig chứng minh năm 1916.

## Hình chữ nhật Latin

Một [hình vuông Latin]{.idx} cấp $n$ là một bảng $n \times n$ gồm các ký hiệu $1, \dots, n$ trong đó mỗi ký hiệu xuất hiện một lần trong mỗi hàng và một lần trong mỗi cột. Một [hình chữ nhật Latin]{.idx} là một bảng gồm $r \le n$ hàng như vậy, trong đó không ký hiệu nào xuất hiện hai lần trong một cột. Một hình chữ nhật Latin có luôn mở rộng được thành một hình vuông Latin không?

Nối mỗi cột $j$ với các ký hiệu chưa xuất hiện trong cột $j$, như trong @fig:latin-rectangle. Một cột chứa $r$ ký hiệu, nên nó thiếu $n - r$ ký hiệu. Một ký hiệu xuất hiện một lần trong mỗi hàng, nên nó nằm trong $r$ cột và vắng mặt ở $n - r$ cột. Vậy đồ thị là $(n - r)$-chính quy và hai phía. Với $r < n$, @cor:match-regular cho một cặp ghép hoàn hảo, và bạn ghép của cột $j$ có thể đứng ở cột $j$ của một hàng mới. Hàng mới dùng mỗi ký hiệu một lần và không lặp lại ký hiệu nào trong một cột. Từng bước một, hình chữ nhật trở thành một hình vuông (@exr:match-latin-square).

::: figure fig:latin-rectangle {fig=d1-latin-rectangle width=0.8}
Bên trái: một hình chữ nhật Latin có các hàng $1\,2\,3\,4\,5$ và $3\,1\,4\,5\,2$, và một hàng thứ ba mới $2\,3\,5\,1\,4$. Bên phải: cột $c_j$ được nối với ba ký hiệu mà cột $j$ còn thiếu. Đồ thị là 3-chính quy, và cặp ghép hoàn hảo tô màu cho hàng mới.
:::

::: check chk:match-hall
1. Trong @fig:hall-violator, hãy tìm một tập $S \subseteq X$ có bốn phần tử với $\lvert N(S) \rvert < \lvert S \rvert$.
2. Cho $X = \{a, b, c\}$ và $Y = \{1, 2, 3\}$, với $N(a) = \{1, 2\}$, $N(b) = \{2, 3\}$ và $N(c) = \{1, 3\}$. Dùng @cor:match-regular để chứng minh rằng đồ thị có một cặp ghép hoàn hảo, và tìm hai cặp ghép như vậy.
3. Hãy cho một đồ thị hai phía với $\lvert X \rvert = \lvert Y \rvert = 3$ trong đó mỗi đỉnh có bậc ít nhất 1, nhưng không có cặp ghép hoàn hảo.
:::
