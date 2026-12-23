---
title: "Cần bao nhiêu phần?"
source: content/D7-extremal-combinatorics/04-regularity-lemma/05-szrl-bounds.md
source_hash: "859a4298"
translator: agent
reviewed_by: ""
---

## Một tháp các số 2

Trong một bước của chứng minh, $k$ phần có thể trở thành $k \, 2^{k+1}$ phần, nên mỗi bước áp dụng hàm mũ một lần. Để viết kết quả, ta dùng *hàm tháp*, định nghĩa bởi $t(0) = 1$ và $t(j + 1) = 2^{t(j)}$ với mỗi số nguyên $j \ge 0$. Các giá trị đầu tiên của nó là $1, 2, 4, 16, 65536$, và $t(5) = 2^{65536}$ có 19729 chữ số.

::: proposition prop:szrl-tower (Cận thu được từ chứng minh)
Cho $0 < \varepsilon \le 1$. Mọi đồ thị có ít nhất một đỉnh đều có một phân hoạch $\varepsilon$-chính quy với không quá $t(\lfloor \varepsilon^{-5} \rfloor + 2)$ phần, trong đó $t$ là hàm tháp.
:::

::: proof
Chứng minh của @thm:szrl-regularity với $m_0 = 1$ cho cận $k_S$ với $S = \lfloor \varepsilon^{-5} \rfloor$, $k_0 = 1$ và $k_{s+1} = k_s \, 2^{k_s + 1}$. Ta chứng minh bằng quy nạp rằng $2 k_s + 2 \le t(s + 2)$. Với $s = 0$, cả hai vế đều là 4. Đặt $k = k_s$ và giả sử khẳng định đúng với $s$. Vì $k \le 2^{k-1}$, ta có $k_{s+1} \le 2^{2k}$. Khi đó $2 k_{s+1} + 2 \le 2^{2k + 2} \le 2^{t(s+2)} = t(s + 3)$. Vậy $k_S \le t(S + 2)$.
:::

::: example ex:szrl-tower (Con số khi sai số là một nửa)
Cho $\varepsilon = \frac{1}{2}$. Khi đó $\varepsilon^{-5} = 32$, nên có không quá 32 bước. Các cận của số phần bắt đầu với $k_0 = 1$, $k_1 = 4$, $k_2 = 4 \cdot 2^5 = 128$ và $k_3 = 128 \cdot 2^{129} = 2^{136}$. Số $k_3$ có 41 chữ số, và số các chữ số của $k_4 = 2^{136} \cdot 2^{k_3 + 1}$ lại là một số có 41 chữ số. Sau 32 bước, cận là một tháp gồm khoảng 32 số 2, chỉ để có một mô tả thô cho phép sai số $\frac{1}{2}$ trong các mật độ.
:::

Với một đồ thị có ít hơn $M$ đỉnh, định lý không cho biết gì, vì phân hoạch thành các đỉnh đơn lẻ là chính quy. Vì vậy bổ đề là một định lý về dáng điệu giới hạn của các đồ thị lớn. Các phát biểu như “mỗi đồ thị có $o(n^3)$ tam giác trở thành đồ thị không có tam giác sau khi xóa $o(n^2)$ cạnh” suy ra từ nó, và chúng không phụ thuộc vào độ lớn của $M$.

Tháp này không phải là một điểm yếu của chứng minh.

::: remark rem:szrl-lower-bounds (Cần phải có một tháp)
Ta phát biểu các kết quả này mà không chứng minh. Với mỗi $\varepsilon$ nhỏ, W. T. Gowers dựng một đồ thị mà mọi phân hoạch cân bằng $\varepsilon$-chính quy của nó có ít nhất $t(h)$ phần, trong đó $h$ ít nhất là một hằng số nhân với một lũy thừa của $\frac{1}{\varepsilon}$ [@gowers1997]. J. Fox và L. M. Lovász xác định được cấp $\varepsilon^{-2}$ của chiều cao cho một dạng của bổ đề [@foxlovasz2017]. Không chứng minh nào trong cuốn sách này dùng các kết quả đó.
:::

## Đồ thị nửa

Ta có thể chọn phân hoạch khéo đến mức mọi cặp đều chính quy không? Đồ thị sau đây cho thấy là không.

::: definition def:szrl-half-graph (Đồ thị nửa)
Cho $n \ge 1$. **Đồ thị nửa** (half graph) $H_n$ là đồ thị hai phía có $2n$ đỉnh $a_1, \dots, a_n$ và $b_1, \dots, b_n$, trong đó $a_i$ và $b_j$ kề nhau khi và chỉ khi $i \le j$.
:::

@fig:szrl-half-graph cho thấy ma trận của cặp $(A, B)$, với $A = \{a_1, \dots, a_n\}$ và $B = \{b_1, \dots, b_n\}$. Nó là một tam giác đen.

::: figure fig:szrl-half-graph {fig=d7-szrl-half-graph width=0.9}
Ma trận của cặp $(A, B)$ trong đồ thị nửa với $n = 24$. Các hàng là $a_1, \dots, a_{24}$ từ trên xuống dưới, các cột là $b_1, \dots, b_{24}$ từ trái sang phải. (a) Có 300 cạnh. (b) Mỗi phía được cắt thành 6 đoạn, mỗi đoạn 4 đỉnh. Cả 30 khối nằm ngoài đường chéo đều có mật độ 0 hoặc 1. Cả 6 khối trên đường chéo đều có mật độ $\frac{5}{8}$ và không $\varepsilon$-chính quy với $\varepsilon \le \frac{1}{2}$.
:::

::: example ex:szrl-half-graph (Mỗi phía tám đỉnh)
Cho $n = 8$. Đỉnh $a_i$ có $9 - i$ đỉnh kề $b_i, \dots, b_8$. Vậy có $8 + 7 + \dots + 1 = 36$ cạnh, và $d(A, B) = \frac{36}{64} = \frac{9}{16}$. Bây giờ chia $A$ thành $A_1 = \{a_1, \dots, a_4\}$ và $A_2 = \{a_5, \dots, a_8\}$, và chia $B$ theo cùng cách. Với $i \le 4 < j$ thì luôn có $i \le j$, nên $d(A_1, B_2) = 1$ và $d(A_2, B_1) = 0$. Trên đường chéo, mỗi khối có $4 + 3 + 2 + 1 = 10$ cạnh, nên $d(A_1, B_1) = d(A_2, B_2) = \frac{10}{16} = \frac{5}{8}$. Trung bình của bốn mật độ là $\frac{1}{4} \left( 1 + 0 + \frac{5}{8} + \frac{5}{8} \right) = \frac{9}{16}$, đúng như phải có.

Cặp $(A_2, B_1)$ là một nhân chứng cho thấy $(A, B)$ không $\frac{1}{2}$-chính quy, vì $\left\lvert 0 - \frac{9}{16} \right\rvert > \frac{1}{2}$. Các khối $(A_1, B_1)$ và $(A_2, B_2)$ cho thấy cùng bức hình đó ở kích thước nhỏ hơn.
:::

::: proposition prop:szrl-half-graph (Không thể tránh được các cặp không chính quy)
Cho $0 < \varepsilon < \frac{1}{8}$, cho $k \ge 1$, và cho $n \ge \frac{2k}{1 - 8 \varepsilon}$. Khi đó với mọi phân hoạch của tập đỉnh của đồ thị nửa $H_n$ thành không quá $k$ phần, có một cặp có thứ tự gồm hai phần, có thể trùng nhau, sao cho cặp này không $\varepsilon$-chính quy.
:::

::: proof
Kế hoạch: ta tìm một số $x$ cắt các đỉnh $a$ của một phần $P$ và các đỉnh $b$ của một phần $Q$. Ở mỗi bên của nhát cắt phải có nhiều đỉnh trong số đó. Khi đó $(P, Q)$ chứa một khối đen và một khối trắng, và cả hai đều lớn.

Với một phần $P$, gọi $I_P$ là tập tất cả các $x$ có $a_x \in P$ sao cho $P$ chứa ít nhất $\varepsilon \lvert P \rvert$ đỉnh $a_i$ với $i \le x$, và ít nhất $\varepsilon \lvert P \rvert$ đỉnh $a_i$ với $i > x$. Liệt kê các số $x$ có $a_x \in P$ theo thứ tự tăng dần. Điều kiện thứ nhất sai với ít hơn $\varepsilon \lvert P \rvert$ số trong đó, là các số đầu tiên. Điều kiện thứ hai sai với ít hơn $\varepsilon \lvert P \rvert + 1$ số trong đó, là các số cuối cùng. Các tập $I_P$ của các phần khác nhau thì rời nhau. Các phần có tổng cộng $2n$ đỉnh, nên hợp $I$ của tất cả các $I_P$ có nhiều hơn $n - 2 \varepsilon \cdot 2n - k$ phần tử.

Tương tự, gọi $J_Q$ là tập tất cả các $x$ có $b_x \in Q$ sao cho $Q$ chứa ít nhất $\varepsilon \lvert Q \rvert$ đỉnh $b_j$ với $j \ge x$, và ít nhất $\varepsilon \lvert Q \rvert$ đỉnh $b_j$ với $j < x$. Hợp $J$ của tất cả các $J_Q$ cũng có nhiều hơn $n - 4 \varepsilon n - k$ phần tử. Khi đó $\lvert I \rvert + \lvert J \rvert > 2n - 8 \varepsilon n - 2k = n + \big( (1 - 8 \varepsilon) n - 2k \big) \ge n$. Cả hai tập đều là tập con của $\{1, \dots, n\}$, nên chúng có một phần tử chung $x$. Cho $x \in I_P$ và $x \in J_Q$. Xét các tập
$$ X = \{ a_i \in P : i \le x \}, \quad Y = \{ b_j \in Q : j \ge x \}, \quad X' = \{ a_i \in P : i > x \}, \quad Y' = \{ b_j \in Q : j < x \} . $$
Với $a_i \in X$ và $b_j \in Y$, ta có $i \le x \le j$, nên $d(X, Y) = 1$. Với $a_i \in X'$ và $b_j \in Y'$, ta có $i > x > j$, nên $d(X', Y') = 0$. Một trong hai số này khác $d(P, Q)$ ít nhất $\frac{1}{2} > \varepsilon$. Vì $\lvert X \rvert, \lvert X' \rvert \ge \varepsilon \lvert P \rvert$ và $\lvert Y \rvert, \lvert Y' \rvert \ge \varepsilon \lvert Q \rvert$, cặp $(P, Q)$ không $\varepsilon$-chính quy.
:::

Vậy các ngoại lệ trong @def:szrl-regular-partition là cần thiết. Chứng minh còn cho thấy nhiều hơn: với $\varepsilon$ nhỏ và $n$ lớn, hầu hết các số $x$ đều dẫn đến một cặp không chính quy. Theo @exr:szrl-half-graph-count, số cặp không chính quy ít nhất là một hằng số nhân với $k$, và một số phân hoạch có không quá $k$ cặp như thế.

::: pitfall pit:szrl-all-pairs (Mọi cặp hay hầu hết các cặp)
Đừng viết “chia $G$ thành các phần sao cho mọi cặp đều chính quy”. Một chứng minh đúng bằng tính chính quy phải nói rõ ta làm gì với các cặp không chính quy. Thông thường ta xóa các cạnh của chúng, và đếm các cạnh này bằng @prop:szrl-cleaning.
:::

::: check chk:szrl-bounds
1. Tính $k_1, k_2$ trong chứng minh của @thm:szrl-regularity với $m_0 = 2$.
2. Tìm mật độ của cặp $(A, B)$ của đồ thị nửa $H_n$ với mỗi $n$. Giới hạn của nó là bao nhiêu?
3. Trong đồ thị nửa với $n = 24$ và 12 phần của @fig:szrl-half-graph, tổng trọng số của 12 cặp phần có thứ tự nằm trên đường chéo là bao nhiêu?
:::
