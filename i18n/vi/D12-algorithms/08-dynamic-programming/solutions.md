---
title: "Lời giải"
source: content/D12-algorithms/08-dynamic-programming/solutions.md
source_hash: "c785662c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dyp-subproblems
1. `FibNaive` thực hiện $2F_{11} - 1 = 177$ lời gọi khi $n = 10$. `FibTable` thực hiện 10 phép cộng, mỗi lượt của vòng lặp một phép.
2. Với $T_0$, $T_1$ và $T_2$ đã cho, các đỉnh là $T_0, \dots, T_5$. Mỗi đỉnh $T_3$, $T_4$ và $T_5$ có ba cung, nên có 9 cung.
3. Các bài toán con là các $\binom{m}{i}$ với $m \le n$ và $i \le k$. Có $O(nk)$ bài toán con, mỗi bài được tìm bằng một phép cộng, nên bảng mất $O(nk)$ bước. Đây là tam giác Pascal, cắt tại cột $k$.
:::

::: answer chk:dyp-intervals
1. Các yêu cầu đã được sắp theo thời điểm kết thúc. Khi đó $p = (0, 0, 1, 2)$ và bảng là $M = (0, 2, 5, 5, 10)$. Phép đi ngược lấy 4, đi tới $p(4) = 2$, lấy 2 và dừng. Tập tốt nhất là $\{[2, 5), [6, 9)\}$, có giá trị 10.
2. Chứng minh cần rằng các yêu cầu đứng trước $j$ và tương thích với $j$ tạo thành một tiền tố $1, \dots, p(j)$. Điều này đúng khi các thời điểm kết thúc tăng dần. Với thứ tự theo thời điểm bắt đầu, các yêu cầu kết thúc trước hoặc tại $s_j$ không nhất thiết tạo thành một tiền tố.
3. Nó cho một tập lớn nhất, nhưng không phải lúc nào cũng là cùng một tập. Với $[0, 2)$, $[1, 3)$, $[3, 4)$, quy tắc tham lam lấy $[0, 2)$ và $[3, 4)$. Phép đi ngược lấy $[3, 4)$, rồi lấy $[1, 3)$, vì $1 + M[0] \ge M[1]$.
:::

::: answer chk:dyp-sequences
1. $\ell = (1, 2, 1, 3, 2, 3)$. Bảng $T$ là $[2]$, $[2, 7]$, $[1, 7]$, $[1, 7, 8]$, $[1, 2, 8]$, $[1, 2, 8]$. Vậy $L = 3$, chẳng hạn $2, 7, 8$.
2. $\operatorname{lcs}(\text{ABCB}, \text{BACB}) = 3$, với hàng cuối $0, 1, 2, 2, 3$. ACB là một dãy con chung dài nhất, và BCB cũng vậy.
3. $d(\text{cat}, \text{act}) = 2$. Phép gióng hàng c, a, t trên a, c, t có chi phí 2. Một thay đổi là không đủ, vì hai từ có cùng độ dài và khác nhau ở hai chỗ.
:::

::: answer chk:dyp-knapsack
1. Các hàng là $0, 0, 0, 0, 0, 0$; rồi $0, 0, 3, 3, 3, 3$; rồi $0, 0, 3, 4, 4, 7$; rồi $0, 0, 3, 4, 5, 7$. Giá trị tốt nhất là 7, với hai vật đầu tiên.
2. Khi đi lên, mục $s - a_i$ có thể đã chứa hàng mới, nên một vật có thể được dùng hai lần. Với $a_1 = 2$, vòng lặp đặt $s = 2$ rồi đặt $s = 4$ từ $s = 2$, nên nó báo tổng 4.
3. Không. Đầu vào $n$ có khoảng $\log_2 n$ bit, và bảng mất $n$ bước, là hàm mũ theo độ dài đó. Bảng là giả đa thức.
:::

::: answer chk:dyp-chains
1. Thứ tự tốt nhất là $(A_1 A_2)(A_3 A_4)$, với chi phí $150 + 180 + 75 = 405$.
2. $C_5 = 42$.
3. Gốc 3, với khóa 1 hoặc khóa 2 ở dưới nó và khóa còn lại ở dưới nữa, có chi phí $0.6 + 2 \cdot 0.2 + 3 \cdot 0.2 = 1.6$. Cây cân bằng có chi phí $0.2 + 2 \cdot 0.8 = 1.8$.
:::

::: answer chk:dyp-trees-subsets
1. Từ đầu xa, các cặp $\operatorname{in}/\operatorname{out}$ là $1/0$, $1/1$, $2/1$, $2/2$, $3/2$. Kết quả là 3.
2. $(n - 1) 2^{n-2}$: mỗi thành phố $j$ trong $n - 1$ thành phố nằm trong $2^{n-2}$ tập $S$.
3. Cung tiếp theo của đường đi bắt đầu tại thành phố cuối, nên độ dài của nó phụ thuộc vào $j$. Hai đường đi qua cùng một tập nhưng kết thúc tại hai thành phố khác nhau được kéo dài theo những cách khác nhau.
:::

::: answer chk:dyp-shortest-paths
1. Với $k = 0$, chỉ $d_0(s) = 0$ là hữu hạn. Mỗi vòng thêm một đỉnh: $d_k(a) = 1$ với $k \ge 1$, $d_k(b) = 2$ với $k \ge 2$, và $d_3(c) = 3$.
2. Ở bước bỏ một chu trình khỏi hành trình $P_1 Q P_3$. Một chu trình âm sẽ làm hành trình nhẹ hơn mọi đường đi có cùng hai đầu.
:::

## Bài tập

::: solution exr:dyp-lcs-hand
Hàng cuối của bảng là $0, 0, 1, 2, 2, 3, 3, 3$, nên $\operatorname{lcs} = 3$. Phép đi ngược tìm được ONE, và đó là dãy con chung duy nhất có độ dài 3.
:::

::: solution exr:dyp-knapsack-hand
Hàng cuối là $0, 1, 3, 4, 5, 7, 8, 9$, nên giá trị tốt nhất là 9. Phép đi ngược bỏ qua các vật 4 và 3, và lấy các vật 2 và 1. Tập $\{2, 3, 4\}$ cũng là tốt nhất.
:::

::: solution exr:dyp-edit-hand
Khoảng cách là 5. Một phép gióng hàng tối ưu là inte-ntion trên -execution, với một phép xóa, ba phép thay thế và một phép chèn.
:::

::: solution exr:dyp-stairs
Bước cuối là một bậc hoặc hai bậc, nên số cách $s_n$ thỏa mãn $s_n = s_{n-1} + s_{n-2}$ với $s_1 = 1$ và $s_2 = 2$. Đây là hệ thức truy hồi của $F_{n+1}$ với cùng giá trị đầu. Với các bước ba bậc, $t_n = t_{n-1} + t_{n-2} + t_{n-3}$ với $t_0 = 1$, và $t_0, \dots, t_{10}$ là $1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274$.
:::

::: solution exr:dyp-rod-cutting
Đoạn đầu tiên có một độ dài $i$ nào đó, và phần còn lại là một thanh có độ dài $n - i$. Vậy $r_n = \max_{1 \le i \le n} (p_i + r_{n-i})$ với $r_0 = 0$, và bảng mất $\sum_n n = O(n^2)$ bước. Các giá trị là $1, 5, 8, 10, 13, 17, 18, 22$. Vậy $r_8 = 22$, từ các đoạn 2 và 6.
:::

::: solution exr:dyp-palindrome
Cho $P(i, j)$ là kết quả cho $x_i \cdots x_j$. Khi đó $P(i, i) = 1$, $P(i, i - 1) = 0$, và $P(i, j) = P(i + 1, j - 1) + 2$ nếu $x_i = x_j$, ngược lại bằng $\max(P(i + 1, j), P(i, j - 1))$. Chứng minh là chứng minh của @thm:dyp-lcs. Có $O(n^2)$ khoảng. Với “character”, kết quả là 5, từ “carac”. Một dãy con palindrome của $x$ cũng là một dãy con của $x^R$, nên kết quả nhiều nhất là $\operatorname{lcs}(x, x^R)$. Ngược lại, cho $z$ có độ dài $L$ là một dãy con chung, nằm tại các vị trí $i_1 < \dots < i_L$ trong $x$ và, khi đọc trong $x^R$, tại các vị trí $j_1 > \dots > j_L$ của $x$. Cho $k$ là chỉ số cuối cùng có $i_k \le j_k$, hoặc 0. Khi đó $z_1 \cdots z_k z_k \cdots z_1$ tại các vị trí $i_1, \dots, i_k, j_k, \dots, j_1$ là một palindrome có độ dài $2k$, hoặc $2k - 1$ nếu $i_k = j_k$. Ngoài ra, $z_L \cdots z_{k+1} z_{k+1} \cdots z_L$ tại các vị trí $j_L, \dots, j_{k+1}, i_{k+1}, \dots, i_L$ là một palindrome có độ dài $2(L - k)$. Một trong hai có độ dài ít nhất là $L$.
:::

::: solution exr:dyp-coin-change
$N(0) = 0$ và $N(W) = 1 + \min\{N(W - c_i) : c_i \le W\}$, vì đồng xu cuối cùng có một trong các mệnh giá. Có $W$ mục, mỗi mục có $k$ số hạng. Với các đồng xu $1, 3, 4$, các giá trị $N(0), \dots, N(6)$ là $0, 1, 2, 1, 1, 2, 2$, nên $N(6) = 2$, từ $3 + 3$. Để đếm số cách không kể thứ tự, xét các đồng xu theo từng mệnh giá một: với mỗi $c_i$ và mỗi $w \ge c_i$ theo thứ tự tăng dần, cộng số đếm tại $w - c_i$ vào số đếm tại $w$. Với các đồng xu $1, 3, 4$ và $W = 6$, có 4 cách.
:::

::: solution exr:dyp-path-independent
1. $\lceil n/2 \rceil$, bằng các đỉnh lẻ. Mỗi cạnh $\{2i - 1, 2i\}$ chứa nhiều nhất một đỉnh của tập.
2. Một tập tốt nhất trong $1, \dots, j$ hoặc không chứa $j$, hoặc chứa $j$, không chứa $j - 1$, và phần còn lại là tốt nhất trong $1, \dots, j - 2$.
3. Với các trọng số $3, 1, 1, 3$, các đỉnh lẻ có tổng trọng số 4 và các đỉnh chẵn có tổng trọng số 4, nhưng $\{1, 4\}$ có trọng số 6.
4. Giữ $\operatorname{in}(v)$ và $\operatorname{out}(v)$ cho các phủ của $T_v$ có chứa $v$ hoặc không. Khi đó $\operatorname{in}(v) = 1 + \sum \min(\operatorname{in}(u), \operatorname{out}(u))$ và $\operatorname{out}(v) = \sum \operatorname{in}(u)$, vì mỗi cạnh tới một con phải được phủ bởi con đó.
:::

::: solution exr:dyp-longest-path
Đường đi đơn dài nhất từ $a$ tới $b$ là $a, d, c, b$, và từ $a$ tới $d$ là $a, b, c, d$. Phần $a, d$ của đường đi thứ nhất không phải là đường đi dài nhất từ $a$ tới $d$. Một đường đi dài nhất từ $d$ tới $b$ là $d, c, b$ hoặc $d, a, b$. Mỗi đường đi này có chung với $a, b, c, d$ một đỉnh khác $d$, nên chúng không nối thành một đường đi đơn. Vậy một bảng có chỉ số là hai đầu mút không thể kết hợp các mục của nó: phần tốt nhất phụ thuộc vào các đỉnh đã dùng ở bên ngoài nó.
:::

::: solution exr:dyp-bst-weights
Trong một cây có gốc $r$, cây con trái chứa các khóa $i, \dots, r - 1$ và các lá $i - 1, \dots, r - 1$, và cây con phải chứa các khóa $r + 1, \dots, j$ và các lá $r, \dots, j$. Mỗi khóa và mỗi lá của một cây con ở sâu hơn một mức trong toàn cây. Vậy chi phí là $p_r$ cộng chi phí của các cây con cộng trọng số của mọi khóa và lá của chúng, tức là $w(i, j)$ cộng chi phí của các cây con. Cây rỗng trên $i, \dots, i - 1$ là lá $i - 1$ ở độ sâu 1, có chi phí 0. Phần còn lại của chứng minh là chứng minh của @thm:dyp-optimal-bst.
:::

::: solution exr:dyp-hirschberg
1. Tách một dãy con chung $z$ sau các số hạng đến từ $x_{\le h}$, và cho $j$ là vị trí trong $y$ của số hạng cuối cùng trong số đó. Khi đó $|z| \le c^{+}(j) + c^{-}(j)$. Ngược lại, hai dãy con chung cho hai nửa nối thành một dãy con chung cho $x$ và $y$.
2. Hàng $c^{+}$ là hàng cuối của bảng cho $x_{\le h}$ và $y$, được tính với hai hàng. Hàng $c^{-}$ cũng vậy, cho hai từ đọc ngược.
3. Hai nửa có kích thước $h \times j$ và $(m - h) \times (n - j)$. Tổng các tích $mn$ của chúng nhiều nhất là $mn/2$, rồi $mn/4$, và cứ thế, ở mỗi mức của phép đệ quy. Vậy tổng nhiều nhất là $2 c\, mn$. Bộ nhớ là bộ nhớ của hai hàng cộng ngăn xếp có độ sâu $O(\log m)$ và đầu ra.
:::

::: solution exr:dyp-lis-fast
Khi $a_j$ vào $T[k]$, lưu chỉ số của số hạng trong $T[k - 1]$, hoặc không lưu gì nếu $k = 1$. Số hạng này đứng trước $a_j$ và nhỏ hơn, nên các chỉ số đã lưu tạo thành một dãy con tăng đi ngược từ mỗi số hạng. Theo @prop:dyp-lis-patience, số hạng mà $a_j$ trỏ tới kết thúc một dãy con có độ dài $k - 1$, nên theo quy nạp, chuỗi từ $T[L]$ có độ dài $L$. Mỗi bước thêm $O(1)$ công việc vào phép tìm kiếm nhị phân.
:::

::: solution exr:dyp-tsp-table
1. Mỗi thành phố $j$ trong $n - 1$ thành phố nằm trong $2^{n-2}$ tập con của $\{1, \dots, n-1\}$.
2. Với $n = 30$ có $29 \cdot 2^{28}$ trạng thái, nên cần $8 \cdot 29 \cdot 2^{28}$ byte, tức là 58 GiB.
3. Khi $i$ tốt nhất được lưu tại mỗi trạng thái, bắt đầu tại $j$ cho giá trị nhỏ nhất với tập đầy đủ, và lùi về $(S \setminus \{j\}, i)$ cho tới khi $S$ chỉ còn một thành phố.
4. $2^n n^2$ vào khoảng $10^5$, $4 \cdot 10^8$ và $10^{12}$ khi $n = 10, 20, 30$. $(n - 1)!$ vào khoảng $3.6 \cdot 10^5$, $1.2 \cdot 10^{17}$ và $8.8 \cdot 10^{30}$.
:::

::: solution exr:dyp-subset-sum-pseudo
1. Mỗi vật trong $n$ vật chạy một lần qua $t + 1$ mục.
2. Mỗi số có nhiều nhất $n$ bit, nên đầu vào có $O(n^2)$ bit, nhưng $t + 1 = 2^n$.
3. Nếu mọi số đều nhiều nhất là $n^3$, thì có thể cắt $t$ tại $n \cdot n^3$, và bảng mất $O(n^5)$ bước. Trong hệ đơn phân, độ dài của đầu vào ít nhất là $t$, nên $O(nt)$ là một đa thức theo độ dài đó.
4. Để thuộc P, thời gian phải là một đa thức theo số bit của đầu vào, và $t$ có thể là hàm mũ theo số đó.
:::

::: solution exr:dyp-bellman-paper
Trạng thái của bài toán cái túi là sức chứa còn lại $w$ và số $i$ các vật còn phải quyết định. Quyết định là lấy vật $i$ hay không. Phương trình hàm là $f_i(w) = \max\bigl(f_{i-1}(w), v_i + f_{i-1}(w - w_i)\bigr)$, giá trị lớn nhất trên các quyết định của phần thưởng của quyết định cộng giá trị tốt nhất từ trạng thái mới. Đây là @thm:dyp-knapsack với $f_i(w) = K(i, w)$.
:::

::: solution exr:dyp-wagner-paper
Với các chi phí $\gamma(a \to b)$, $\gamma(a \to -)$ và $\gamma(- \to b)$, hệ thức truy hồi trở thành $d(i, j) = \min\bigl(d(i - 1, j) + \gamma(x_i \to -), d(i, j - 1) + \gamma(- \to y_j), d(i - 1, j - 1) + \gamma(x_i \to y_j)\bigr)$, với $\gamma(a \to a) = 0$. Chứng minh rằng dãy chỉnh sửa tốt nhất có chi phí bằng vết tốt nhất cần các điều kiện trên $\gamma$, mà bài báo nêu ra. Nếu không có một điều kiện kiểu bất đẳng thức tam giác, hai phép chỉnh sửa trên một chữ cái có thể có chi phí thấp hơn một phép chỉnh sửa trực tiếp, và một vết không thể ghi lại chúng.
:::

::: solution exr:dyp-needleman-paper
Với một điểm $s(a, b)$ cho một cặp chữ cái và một mức phạt $g$ cho một khoảng trống, điểm tốt nhất thỏa mãn $S(i, j) = \max\bigl(S(i - 1, j - 1) + s(x_i, y_j), S(i - 1, j) - g, S(i, j - 1) - g\bigr)$. Với $s(a, a) = 1$, $s(a, b) = 0$ khi $a \ne b$ và $g = 0$, một cột không khớp có cùng điểm với hai cột có khoảng trống. Khi đó $S(i, j)$ thỏa mãn hệ thức truy hồi của @thm:dyp-lcs, vì một chỗ khớp luôn đáng lấy, và nếu không thì có thể bỏ một trong hai chữ cái cuối. Vậy $S(m, n) = \operatorname{lcs}(x, y)$.
:::

::: solution exr:dyp-held-karp-paper
Cả hai bài báo đánh chỉ số trạng thái bằng một tập các thành phố và thành phố nơi đường đi kết thúc, và cả hai viết hệ thức truy hồi của @thm:dyp-held-karp. Held và Karp đặt nó giữa các bài toán sắp thứ tự khác. Điểm chính của bài tập là so sánh ký hiệu và số đếm công việc với $(n - 1) 2^{n-2}$ trạng thái và $O(2^n n^2)$ bước.
:::

::: solution exr:dyp-knuth-paper
Với $\ell$ cố định, gốc $\rho(i, j)$ nằm giữa $\rho(i, j - 1)$ và $\rho(i + 1, j)$, nên bước 4 thử $\rho(i + 1, j) - \rho(i, j - 1) + 1$ gốc. Với $j = i + \ell - 1$, tổng theo $i$ là một tổng lồng nhau: số hạng $\rho(i + 1, i + \ell - 1)$ triệt tiêu với số hạng $-\rho(i + 1, i + \ell - 1)$ của $i$ tiếp theo. Phần còn lại nhiều nhất là $\rho(n - \ell + 2, n) - \rho(1, \ell - 1) + n \le 2n$. Cộng trên $n$ giá trị của $\ell$, công việc là $O(n^2)$.
:::

::: solution exr:dyp-edit-compute
Có $499{,}500$ cặp, mỗi cặp có một bảng khoảng $8.5^2 \approx 72$ mục, nên tổng cộng khoảng $3.6 \cdot 10^7$ mục. Trong Go, việc này mất chưa tới một giây. Khi độ dài tăng gấp đôi, thời gian tăng khoảng 4 lần, vì bảng có $mn$ mục. Phần lớn các cặp từ ngẫu nhiên có khoảng cách gần bằng độ dài của từ dài hơn, và các cặp có khoảng cách 1 hoặc 2 thì hiếm.
:::
