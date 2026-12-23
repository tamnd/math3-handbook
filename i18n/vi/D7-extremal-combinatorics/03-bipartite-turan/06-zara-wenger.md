---
title: "Đồ thị từ các điểm và các đường thẳng"
source: content/D7-extremal-combinatorics/03-bipartite-turan/06-zara-wenger.md
source_hash: "75668194"
translator: agent
reviewed_by: ""
---

Ta muốn có các đồ thị có khoảng $n^{1 + 1/k}$ cạnh và không chứa $C_{2k}$. Với $k = 2$, các điểm và các đường thẳng của một mặt phẳng làm được việc này. Trong một không gian có số chiều lớn hơn, các điểm và *mọi* đường thẳng cho quá nhiều chu trình, vì mỗi mặt phẳng trong không gian đều có các tam giác của nó. R. Wenger phát hiện rằng chỉ cần một ít phương là đủ [@wenger1991]. Ta mô tả các đồ thị của ông bằng các điểm và các đường thẳng.

## Cách dựng

Cho $p$ là một số nguyên tố và $k \ge 2$. Các điểm là $p^k$ vectơ của $\mathbb{F}_p^k$. Với $z \in \mathbb{F}_p$, đặt
$$ \gamma(z) = (1, z, z^2, \dots, z^{k-1}) . $$
Một đường thẳng có phương $\gamma(z)$ là một tập $\{x + t \, \gamma(z) : t \in \mathbb{F}_p\}$ với một điểm $x$. Mỗi đường thẳng có $p$ điểm, và qua mỗi điểm có một đường thẳng cho mỗi phương trong $p$ phương. Vậy có $p^{k-1}$ đường thẳng cho mỗi phương, và có tất cả $p^k$ đường thẳng. Đồ thị $W_k(p)$ có các đỉnh là các điểm và các đường thẳng, và một điểm kề với các đường thẳng đi qua nó. @fig:zara-wenger cho thấy các đường thẳng với $k = 2$ và $p = 3$.

::: figure fig:zara-wenger {fig=d7-zara-wenger width=1}
Chín điểm của $\mathbb{F}_3^2$ và các đường thẳng có phương $(1, 0)$ trong (a), $(1, 1)$ trong (b) và $(1, 2)$ trong (c). Mỗi khung có ba đường thẳng, vẽ bằng ba kiểu nét. Một đường thẳng đi ra khỏi hình vuông thì quay lại từ phía đối diện. Phương $(1, 2)$ cũng là phương $(1, -1)$, vì $2 = -1$ modulo 3. Phương $(0, 1)$ không được dùng.
:::

::: theorem thm:zara-wenger (Các điểm và các đường thẳng không có chu trình ngắn)
Cho $p$ là một số nguyên tố và $k \ge 2$. Đồ thị $W_k(p)$ là đồ thị hai phía, nó có $2 p^k$ đỉnh, mỗi đỉnh có bậc $p$, và có $p^{k+1}$ cạnh. Với $j \in \{2, 3, 5\}$ và $j \le k$, nó không có chu trình $C_{2j}$.
:::

Một chu trình trong đồ thị là một hành trình đóng trong không gian mà các bước có các phương đã cho. Các phương độc lập không thể triệt tiêu lẫn nhau. Vậy mỗi phương phải xuất hiện ít nhất hai lần, và với một số bước nhỏ và lẻ thì không có đủ chỗ cho điều này.

::: proof
Các phép đếm đã có ở trên: mỗi điểm trong $p^k$ điểm có bậc $p$, và mỗi đường thẳng trong $p^k$ đường thẳng cũng vậy.

*Tính độc lập.* Cho $w_1, \dots, w_r$ là các phần tử khác nhau của $\mathbb{F}_p$ với $r \le k$, và giả sử $s_1 \gamma(w_1) + \dots + s_r \gamma(w_r) = 0$ với $s_i \in \mathbb{F}_p$. Các tọa độ của phương trình này nói rằng $\sum_i s_i w_i^h = 0$ với $h = 0, \dots, k - 1$. Vậy $\sum_i s_i f(w_i) = 0$ với mỗi đa thức $f$ có bậc không quá $k - 1$. Lấy $f(X) = \prod_{l \ne i} (X - w_l)$, đa thức này có bậc $r - 1$. Chỉ còn lại số hạng $s_i f(w_i)$, và $f(w_i) \ne 0$. Vậy $s_i = 0$ với mỗi $i$.

*Một chu trình.* Cho một chu trình độ dài $2j$ với $2 \le j \le k$ đi qua các điểm $x_1, \dots, x_j$ và các đường thẳng $L_1, \dots, L_j$, sao cho $L_i$ chứa $x_i$ và $x_{i+1}$, với các chỉ số modulo $j$. Gọi $\gamma(z_i)$ là phương của $L_i$. Khi đó $x_{i+1} - x_i = t_i \, \gamma(z_i)$ với $t_i \ne 0$. Tổng của tất cả các hiệu bằng 0:
$$ t_1 \gamma(z_1) + \dots + t_j \gamma(z_j) = 0 . $$ {#eq:zara-closed}
Các đường thẳng $L_i$ và $L_{i+1}$ khác nhau và có chung điểm $x_{i+1}$, nên $z_i \ne z_{i+1}$ với mỗi $i$ modulo $j$. Gộp các số hạng của @eq:zara-closed có chung một phương. Có nhiều nhất $j \le k$ phương khác nhau, nên theo tính độc lập, tổng các $t_i$ của mỗi phương bằng 0. Vì không $t_i$ nào bằng 0, mỗi giá trị trong $z_1, \dots, z_j$ xuất hiện ít nhất hai lần.

*Các trường hợp.* Với $j = 2$, hai giá trị $z_1$ và $z_2$ khác nhau, nên không giá trị nào xuất hiện hai lần. Với $j = 3$, hai vị trí bất kỳ trong ba vị trí nằm cạnh nhau theo thứ tự vòng, nên ba giá trị khác nhau. Với $j = 5$, có nhiều nhất hai giá trị khác nhau, vì mỗi giá trị xuất hiện ít nhất hai lần. Hai vị trí cạnh nhau có hai giá trị khác nhau, nên hai giá trị đó xen kẽ nhau quanh một chu trình gồm 5 vị trí. Điều này không thể xảy ra vì 5 là số lẻ.
:::

Với $j = 4$, các giá trị có thể xen kẽ nhau, và điều đó thực sự xảy ra: $W_k(p)$ chứa $C_8$ với mọi $k \ge 2$ (@exr:zara-eight-cycle). Với $j \ge 6$, các giá trị có thể có dạng $a, b, c, a, b, c$ và các dạng tương tự, nên lập luận cũng dừng lại ở đó.

::: example ex:zara-wenger-three (Hai đồ thị)
Với $k = 2$ và $p = 3$, có 9 điểm, 9 đường thẳng, 18 đỉnh và 27 cạnh, và không có $C_4$. Theo ngôn ngữ của @sec:zara-opening, đây là một ma trận có 9 hàng và 9 cột, có 27 số 1 và không có hình chữ nhật. Số lớn nhất là $z(9, 9; 2, 2) = 29$.

Với $k = 3$ và $p = 5$, có 250 đỉnh và 625 cạnh, và không có $C_4$ cũng như không có $C_6$. Cận của @thm:zara-bondy-simonovits là $24 \cdot 250^{4/3} \approx 37\,798$. Một đồ thị có 250 đỉnh có nhiều nhất 31 125 cạnh, nên cận này không nói lên điều gì với $n$ này. Định lý đó nói về cấp với $n$ lớn, và hằng số của nó còn xa hằng số tốt nhất.
:::

::: corollary cor:zara-three-orders (Cấp cho ba chu trình chẵn)
Cho $k \in \{2, 3, 5\}$. Khi $n \to \infty$, ta có
$$ \left( 2^{-1 - 1/k} - o(1) \right) n^{1 + 1/k} \le \operatorname{ex}(n, C_{2k}) < 8k \, n^{1 + 1/k} . $$
:::

::: proof
Cận trên là @thm:zara-bondy-simonovits. Với $n = 2p^k$, đồ thị $W_k(p)$ có $p^{k+1} = (n/2)^{1 + 1/k} = 2^{-1 - 1/k} \, n^{1 + 1/k}$ cạnh. Với các $n \ge 2^{k+1}$ khác, lấy số nguyên tố $p$ lớn nhất với $2p^k \le n$ và thêm các đỉnh cô lập. Như trong chứng minh của @cor:zara-k33, ta có $p \ge (1 - o(1)) (n/2)^{1/k}$.
:::

## Những gì đã biết với các k khác

Ngay từ năm 1966, C. T. Benson đã tìm ra các đồ thị có chu vi vòng 8 và chu vi vòng 12 với đúng các cấp $n^{4/3}$ và $n^{6/5}$ [@benson1966]. Đồ thị có chu vi vòng 12 của ông không có chu trình nào trong các chu trình $C_4, C_6, C_8, C_{10}$, nên nó tốt hơn $W_5(p)$, đồ thị có một $C_8$. Nó cũng cho cận dưới tốt nhất đã biết với $C_8$:
$$ c_1 \, n^{6/5} \le \operatorname{ex}(n, C_8) \le c_2 \, n^{5/4} \qquad (n \ge 2) $$
với các hằng số $c_1, c_2 > 0$. Số mũ đúng cho $C_8$ vẫn còn mở. Với $k$ tổng quát, các đồ thị tốt nhất đã biết là của F. Lazebnik, V. A. Ustimenko và A. J. Woldar [@lazebnik1995]. Chúng có chu vi vòng lớn hơn $2k$ và có số cạnh ít nhất bằng một hằng số nhân với $n^{1 + 2/(3k - 3 + \varepsilon)}$, trong đó $\varepsilon = 0$ với $k$ lẻ và $\varepsilon = 1$ với $k$ chẵn. Ta phát biểu các kết quả này mà không chứng minh.

::: check chk:zara-wenger
1. Đồ thị $W_2(5)$ có bao nhiêu đỉnh và bao nhiêu cạnh? So sánh số cạnh với cận của @thm:zara-reiman với $n = 25$.
2. Vì sao chứng minh cần điều kiện $j \le k$?
3. Đồ thị $W_5(p)$ không có $C_{10}$. Nó có $C_6$ không? Nó có chu vi vòng lớn hơn 10 không?
:::
