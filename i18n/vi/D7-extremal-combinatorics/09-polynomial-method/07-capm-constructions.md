---
title: "Các tập mũ lớn"
source: content/D7-extremal-combinatorics/09-polynomial-method/07-capm-constructions.md
source_hash: "57982304"
translator: agent
reviewed_by: ""
---

## Tích

Bây giờ ta xét các cận dưới. Ta viết một điểm của $\mathbb{F}_3^{m+n}$ thành một cặp $(x, y)$ với $x \in \mathbb{F}_3^m$ và $y \in \mathbb{F}_3^n$.

::: proposition prop:capm-product (Tích của các tập mũ)
Cho $A \subseteq \mathbb{F}_3^m$ và $B \subseteq \mathbb{F}_3^n$ là các tập mũ với $m, n \ge 1$. Khi đó $A \times B \subseteq \mathbb{F}_3^{m+n}$ là một tập mũ. Vậy $c(m + n) \ge c(m) \, c(n)$.
:::

::: proof
Cho ba điểm $(x, y), (x', y'), (x'', y'')$ của $A \times B$ có tổng bằng 0. Khi đó $x + x' + x'' = 0$ và $y + y' + y'' = 0$. Theo @eq:capm-all-equal cho $A$ và cho $B$, ta có $x = x' = x''$ và $y = y' = y''$. Vậy ba điểm này bằng nhau.
:::

Các tích cho ta giới hạn của tốc độ, và chúng loại bỏ thừa số 3 khỏi cận trên.

::: corollary cor:capm-limit (Giới hạn của các tốc độ)
Giới hạn $\gamma = \lim_{n \to \infty} c(n)^{1/n}$ tồn tại, và $c(n) \le \gamma^n \le 2.7552^n$ với mọi $n \ge 1$.
:::

::: proof
Gọi $\gamma$ là cận trên đúng của mọi tốc độ $c(n)^{1/n}$. Số này không vượt quá 3. Cho $\varepsilon > 0$, và chọn một $m$ với $c(m)^{1/m} \ge \gamma - \varepsilon$. Với $n \ge m$, viết $n = qm + s$ với $0 \le s < m$. Ta dùng @prop:capm-product $q$ lần, và với $s > 0$ ta dùng thêm $c(s) \ge 1$. Ta được $c(n) \ge c(m)^q$, nên $c(n)^{1/n} \ge c(m)^{q/n}$. Khi $n \to \infty$, ta có $\frac qn \to \frac 1m$. Do đó $c(n)^{1/n} \ge \gamma - 2 \varepsilon$ với mọi $n$ đủ lớn, và giới hạn là $\gamma$.

Theo định nghĩa của $\gamma$, ta có $c(n) \le \gamma^n$ với mỗi $n$. Theo @thm:capm-ellenberg-gijswijt, ta có $c(n)^{1/n} \le 3^{1/n} \cdot 2.7552$. Cho $n \to \infty$, ta được $\gamma \le 2.7552$.
:::

Vậy mỗi tập mũ trong một không gian có số chiều bất kỳ cho một cận dưới của $\gamma$: đó là tốc độ của nó. Hiện nay người ta biết các giá trị đúng cho đến số chiều 6.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $c(n)$ | 2 | 4 | 9 | 20 | 45 | 112 |
| tốc độ $c(n)^{1/n}$ | 2 | 2 | 2.0801 | 2.1147 | 2.1411 | 2.1955 |

Trong chương này, ta chứng minh các giá trị với $n \le 4$ (@ex:capm-plane, @prop:capm-small-caps, @exr:capm-dimension-four). Giá trị 45 là của Y. Edel, S. Ferret, I. Landjev và L. Storme [@edelferret2002], và giá trị 112 là của A. Potechin [@potechin2008]. Ta không chứng minh rằng đó là các giá trị lớn nhất. Tích của các tập mũ nhỏ hơn chỉ cho $2 \cdot 20 = 40$ điểm khi số chiều là 5 và $2 \cdot 45 = 90$ điểm khi số chiều là 6.

## Một tập mũ có 112 điểm

Cách xây dựng tiếp theo dùng *giá* của một điểm $x$, tức là tập mọi $i$ với $x_i \ne 0$, và [trọng số]{.idx} của điểm đó, tức là số phần tử của giá.

::: example ex:capm-dimension-six (112 điểm trong không gian 6 chiều)
Cho $\mathcal{B}$ là họ gồm mười bộ ba
$$ 123, \; 124, \; 135, \; 146, \; 156, \; 236, \; 245, \; 256, \; 345, \; 346 $$
trong $[6]$. Đây là một họ lớn nhất các bộ ba trong $[6]$ không có hoa hướng dương ba cánh, lấy từ @exr:sunf-six-points. Nhìn vào danh sách, ta thấy hai điều. Hai bộ ba bất kỳ đều có giao khác rỗng. Và mỗi tập trong 15 tập 4 phần tử chứa đúng hai bộ ba của họ.

Cho $A_1 \subseteq \mathbb{F}_3^6$ gồm mọi điểm mà giá là một bộ ba của $\mathcal{B}$, và mọi điểm có trọng số 6 với một số chẵn tọa độ bằng 1. Tổng cộng có $10 \cdot 2^3 + 2^5 = 112$ điểm. Ta chứng minh rằng $A_1$ là một tập mũ. Cho $x, y, z \in A_1$ với $x + y + z = 0$. Tại mỗi tọa độ, ba giá trị bằng nhau, hoặc chúng là $0, 1, 2$ theo một thứ tự nào đó. Vậy không có tọa độ nào mà đúng một giá trị khác 0.

- *Cả ba điểm có trọng số 6.* Khi đó không có giá trị nào bằng 0, nên ba giá trị bằng nhau tại mỗi tọa độ, và $x = y = z$.
- *Hai điểm có trọng số 6*, chẳng hạn $x$ và $y$, *và $z$ có trọng số 3.* Trên giá của $z$, ta có $x_i = y_i$, và tại ba tọa độ còn lại, ta có $x_i = -y_i$. Tại mỗi tọa độ trong ba tọa độ này, đúng một trong hai số $x_i, y_i$ bằng 1. Vậy số các số 1 của $x$ và số các số 1 của $y$ có tổng bằng $3$ cộng với một số chẵn. Nhưng cả hai số đó đều chẵn.
- *Một điểm có trọng số 6*, chẳng hạn $x$. Tại mỗi tọa độ, $y$ hoặc $z$ khác 0. Vậy hai bộ ba của $y$ và $z$ phủ $[6]$ và rời nhau. Nhưng hai bộ ba bất kỳ của $\mathcal{B}$ có giao khác rỗng.
- *Cả ba điểm có trọng số 3.* Không có điểm nào của $[6]$ thuộc đúng một trong ba bộ ba. Nếu hai bộ ba bằng nhau, thì bộ ba còn lại cũng bằng chúng. Khi đó cả ba giá trị đều khác 0 trên bộ ba này, nên $x = y = z$. Nếu các bộ ba đôi một khác nhau, thì các điểm trong hợp của chúng được đếm tổng cộng $9$ lần, và mỗi điểm được đếm ít nhất hai lần. Vậy hợp có không quá 4 điểm, và ba bộ ba của $\mathcal{B}$ nằm trong một tập 4 phần tử. Điều này không thể xảy ra.
:::

Tốc độ $112^{1/6} = 2.1955$ tốt hơn tốc độ ứng với mọi số chiều nhỏ hơn. Các tích của tập mũ này với chính nó có cùng tốc độ. Nhưng một hợp của các tích có thể lớn hơn.

::: proposition prop:capm-union (Một hợp của các tích)
Cho $A_0, A_1, A_2 \subseteq \mathbb{F}_3^n$ là các tập mũ sao cho $x + y + z \ne 0$ trong hai trường hợp sau:

1. Ta có $x, y \in A_0$ và $z \in A_1 \cup A_2$;
2. Ta có $x \in A_0$, $y \in A_1$ và $z \in A_2$.

Cho $m \ge 1$. Với $1 \le i \le m$, đặt $U_i = A_1^{\,i-1} \times A_0 \times A_2^{\,m-i} \subseteq \mathbb{F}_3^{mn}$. (Thừa số có số mũ 0 được bỏ đi.) Khi đó các tập $U_1, \dots, U_m$ đôi một rời nhau, và hợp của chúng là một tập mũ.
:::

::: proof
Ta viết một điểm của $\mathbb{F}_3^{mn}$ thành một từ gồm $m$ chữ cái trong $\mathbb{F}_3^n$. Điều kiện 1 với $x = y = z$ cho thấy $A_0$ rời với $A_1 \cup A_2$, vì $3x = 0$. Với $i < j$, chữ cái thứ $i$ thuộc $A_0$ với các từ của $U_i$ và thuộc $A_1$ với các từ của $U_j$. Vậy $U_i \cap U_j = \emptyset$.

Cho $x \in U_i$, $y \in U_j$ và $z \in U_k$ với $x + y + z = 0$ và $i \le j \le k$.

- Nếu $i = j = k$, thì tại mỗi vị trí, ba chữ cái thuộc cùng một tập mũ và có tổng bằng 0. Vậy chúng bằng nhau, và $x = y = z$.
- Nếu $i = j < k$, thì các chữ cái tại vị trí $i$ lần lượt thuộc $A_0$, $A_0$ và $A_1$. Tổng của chúng khác 0 theo điều kiện 1.
- Nếu $i < j = k$, thì các chữ cái tại vị trí $j$ lần lượt thuộc $A_2$, $A_0$ và $A_0$. Điều này mâu thuẫn với điều kiện 1.
- Nếu $i < j < k$, thì các chữ cái tại vị trí $j$ lần lượt thuộc $A_2$, $A_0$ và $A_1$. Điều này mâu thuẫn với điều kiện 2.

Vậy hợp là một tập mũ theo @eq:capm-all-equal.
:::

::: example ex:capm-dimension-150 (Một tốc độ tốt hơn khi số chiều là 150)
Lấy $A_1$ từ @ex:capm-dimension-six. Gọi $A_2$ là tập gồm mọi điểm mà giá là một trong mười bộ ba không thuộc $\mathcal{B}$, cùng với 32 điểm có trọng số 6 như trên. Gọi $A_0$ là tập gồm 12 điểm có trọng số 1.

Mười bộ ba kia là các phần bù của các bộ ba trong $\mathcal{B}$, vì hai bộ ba bất kỳ của $\mathcal{B}$ có giao khác rỗng. Vậy không có hai bộ ba nào trong số đó là phần bù của nhau, và hai bộ ba bất kỳ có giao khác rỗng. Mỗi tập 4 phần tử chứa bốn bộ ba, nên nó chứa đúng hai bộ ba trong số mười bộ ba kia. Do đó chứng minh cho $A_1$ cũng dùng được cho $A_2$. Tập $A_0$ là một tập mũ: tổng của ba điểm có trọng số 1 chỉ bằng 0 khi ba điểm ấy bằng nhau.

*Điều kiện 1.* Tổng của hai điểm có trọng số 1 có trọng số không vượt quá 2. Vậy tổng này không thể là $-z$ với một điểm $z$ có trọng số 3 hoặc 6.

*Điều kiện 2.* Cho $y \in A_1$ và $z \in A_2$. Ta chứng minh rằng $y + z$ không có trọng số 1. Nếu một điểm có trọng số 6 và điểm kia có trọng số 3, thì $y + z$ khác 0 tại ít nhất ba tọa độ. Nếu cả hai có trọng số 3, thì hai bộ ba của chúng khác nhau, và $y + z$ khác 0 tại các điểm chỉ thuộc một trong hai bộ ba, tức là tại ít nhất hai điểm. Giả sử cả hai có trọng số 6, và giả sử $y_i = -z_i$ với mọi $i$ trừ một chỉ số. Tại năm tọa độ, đúng một trong hai số $y_i, z_i$ bằng 1, và tại tọa độ còn lại thì cả hai số bằng 1 hoặc không số nào bằng 1. Vậy tổng của hai số lượng số 1 là một số lẻ, nhưng cả hai số lượng ấy đều chẵn.

Theo @prop:capm-union, hợp của $m$ tích này có $m \cdot 12 \cdot 112^{m-1}$ điểm trong không gian $6m$ chiều. Với $m = 1$ và $m = 2$, số này nhỏ hơn $112^m$. Với $m = 9$, tốc độ là $2.1940$, và với $m = 10$, tốc độ là $2.1980$, tốt hơn $2.1955$. Cách chọn tốt nhất là $m = 25$: trong không gian $150$ chiều, tốc độ là
$$ \big( 25 \cdot 12 \cdot 112^{24} \big)^{1/150} = 2.2099\ldots $$
:::

Y. Edel dùng ba tập như trên, cùng với một cách chọn các tích tốt hơn, và đạt được tốc độ $2.2173$ vào năm 2004 [@edel2004]. Kỷ lục này đứng vững gần hai mươi năm. F. Tyrrell cải thiện nó thành $2.2180$ vào năm 2023 [@tyrrell2023]. Năm 2024, B. Romera-Paredes và các đồng tác giả công bố $2.2202$ [@romeraparedes2024]. Họ để máy tính tìm một chương trình tạo ra các tập, và một mô hình ngôn ngữ dẫn dắt việc tìm kiếm. Ta phát biểu ba tốc độ này mà không chứng minh.

::: pitfall pit:capm-rate-not-size (Một tốc độ tốt hơn cần số chiều lớn)
Tốc độ 2.2099 không nói rằng có một tập mũ với $2.2099^6 = 116$ điểm trong không gian 6 chiều. Tốc độ này nói rằng có các tập mũ với ít nhất $2.2099^n$ điểm khi $n$ là bội của 150. Tập mũ lớn nhất trong không gian 6 chiều có 112 điểm. Với $n$ nhỏ, số $c(n)$ có thể nhỏ hơn $\gamma^n$ rất nhiều.
:::

::: check chk:capm-constructions
1. Các tích lấy từ bảng cho những cận dưới nào của $c(7)$ và của $c(10)$?
2. Tìm mười bộ ba của $[6]$ không thuộc $\mathcal{B}$.
3. Tại sao trong @prop:capm-union, điều kiện 1 được đòi hỏi cho cả $A_1$ và $A_2$? Mỗi phần của điều kiện được dùng ở chỗ nào?
:::
