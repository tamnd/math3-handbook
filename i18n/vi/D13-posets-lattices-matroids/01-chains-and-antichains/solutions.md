---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/solutions.md
source_hash: "c64c69df"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dlw-opening

1. Một đáp án là $\{1, 3, 9\}$, $\{2, 4, 8\}$, $\{5, 10\}$, $\{6\}$, $\{7\}$. Mỗi tập là một xích, vì $1 \mid 3 \mid 9$, $2 \mid 4 \mid 8$ và $5 \mid 10$.
2. Một đáp án là $\{5, 6, 7, 8, 9\}$. Không số nào của tập này chia hết một số khác của tập, vì bội nhỏ nhất của mỗi số, sau chính số đó, ít nhất là $10$.
3. Không có hai số nào trong các số $7, 8, \dots, 12$ mà số này chia hết số kia, vì $2 \cdot 7 > 12$. Một xích chứa nhiều nhất một trong các số đó, nên một phủ bằng xích cần ít nhất sáu xích. Xích $1, 2, 4, 8$ có bốn phần tử, và một phản xích chứa nhiều nhất một trong các phần tử đó, nên một phủ bằng phản xích cần ít nhất bốn phản xích.
:::

::: answer chk:dlw-width

1. Cho xích là $x < y < z$, và cho $p$ và $q$ là hai điểm. Khi đó $w(P) = 3$ và $h(P) = 3$. Phản xích $\{x, p, q\}$ chỉ ra rằng $w(P) \ge 3$, và phủ $\{x, y, z\}$, $\{p\}$, $\{q\}$ chỉ ra rằng $w(P) \le 3$. Xích $\{x, y, z\}$ chỉ ra rằng $h(P) \ge 3$, và phủ bằng phản xích $\{x, p, q\}$, $\{y\}$, $\{z\}$ chỉ ra rằng $h(P) \le 3$.
2. Theo @prop:dlw-easy, $w(P) \le 6$. Phủ không cho cận dưới nào.
3. Quy tắc cho $\{1, 5, 10\}$, rồi $\{2, 4, 8\}$, rồi $\{3, 6\}$, rồi $\{7\}$ và $\{9\}$. Số $1$ chỉ còn lại trong xích thứ nhất. Kết quả là một phân hoạch thành xích với năm thành viên.
:::

::: answer chk:dlw-mirsky

1. Các tầng là $\{1\}$, $\{2, 3\}$, $\{4, 6\}$ và $\{12\}$. Chẳng hạn, $h(6) = 3$ nhờ xích $1, 2, 6$, và không có xích nào với bốn phần tử kết thúc tại $6$.
2. Với một xích $x_1 < x_2 < \dots < x_n$, tầng $L_k$ là $\{x_k\}$, nên có $n$ tầng, mỗi tầng một phần tử. Với một phản xích, mỗi phần tử có chiều cao $1$, nên có một tầng, và nó chứa cả $n$ phần tử.
3. Với $rs$ phần tử, phát biểu không còn đúng. Lấy hợp rời của $s$ xích, mỗi xích có $r$ phần tử. Một xích nằm trong một trong $s$ xích này, nên nó có nhiều nhất $r$ phần tử. Một phản xích gặp mỗi xích trong $s$ xích nhiều nhất một lần, nên nó có nhiều nhất $s$ phần tử.
:::

::: answer chk:dlw-dilworth

1. Phản xích $\{b_2, c_1, a\}$. Các xích của phủ là $C_1 = \{b_1, b_2, b_3\}$, $C_2 = \{c_1, c_2\}$ và $\{a\}$.
2. Các xích $C_1, \dots, C_{w'}$ rời nhau và phủ $P'$, và một phản xích gặp mỗi xích nhiều nhất một lần. Một phản xích có $w'$ phần tử đặt $w'$ phần tử của nó vào $w'$ xích, mỗi xích nhiều nhất một phần tử. Vậy mỗi xích nhận đúng một phần tử.
3. Các xích $\{1, 2, 4, 12\}$ và $\{3, 6\}$ phủ các ước của $12$. Tập $\{4, 6\}$ là một phản xích có hai phần tử. Vậy độ rộng là $2$.
:::

::: answer chk:dlw-sequences

1. Chiều cao là $2$, chẳng hạn nhờ dãy con tăng $4, 8$. Không dãy con tăng nào có ba số hạng, vì mỗi khối trong hai khối $4, 3, 2, 1$ và $8, 7, 6, 5$ đều giảm. Độ rộng là $4$, nhờ $4, 3, 2, 1$. Một dãy con giảm có nhiều nhất một số hạng từ mỗi cặp trong bốn cặp $\{4, 8\}$, $\{3, 7\}$, $\{2, 6\}$, $\{1, 5\}$, vì trong mỗi cặp số hạng đứng trước là số nhỏ hơn.
2. $[0, 2] < [4, 5]$ và $[1, 3] < [4, 5]$, vì $2 < 4$ và $3 < 4$. Hai đoạn $[0, 2]$ và $[1, 3]$ có chung các điểm của $[1, 2]$, nên chúng không so sánh được.
3. Một xích là một dãy con không giảm, $a_{i_1} \le a_{i_2} \le \dots \le a_{i_k}$. Trong một phản xích, hai chỉ số $i < j$ có $a_i \not\le a_j$, tức là $a_i > a_j$. Vậy một phản xích là một dãy con giảm ngặt.
:::

::: answer chk:dlw-matchings

1. Đồ thị tách có một cạnh $x^- y^+$ với mỗi cặp $x < y$, nên nó có $\binom{4}{2} = 6$ cạnh. Với xích $1 < 2 < 3 < 4$, các cạnh $1^- 2^+$, $2^- 3^+$, $3^- 4^+$ lập thành một cặp ghép. Không cặp ghép nào có bốn cạnh, vì $4^-$ và $1^+$ không nằm trên cạnh nào. Vậy một cặp ghép lớn nhất có $3$ cạnh, và nó cho $4 - 3 = 1$ xích, tức là toàn bộ xích đã cho.
2. Đồ thị tách có $2n$ đỉnh và không có cạnh nào. Cặp ghép lớn nhất của nó là rỗng, và @prop:dlw-split cho một phủ nhỏ nhất với $n - 0 = n$ xích, mỗi phần tử một xích.
3. Các xích là $\{1, 3, 9\}$, $\{2, 6\}$, $\{4, 8\}$, $\{5, 10\}$ và $\{7\}$. Có $10 - 5 = 5$ xích, nên phủ này cũng là một phủ nhỏ nhất.
:::

::: answer chk:dlw-maximum

1. Độ rộng là $2$, và các phản xích có hai phần tử là $\{2, 3\}$, $\{3, 4\}$ và $\{4, 6\}$. Theo thứ tự $\preceq$, chúng lập thành xích $\{2, 3\} \preceq \{3, 4\} \preceq \{4, 6\}$. Chẳng hạn, $\{2, 3\} \preceq \{3, 4\}$ vì $2 \le 4$ và $3 \le 3$.
2. Nó không phải là một phản xích cực đại, vì nó có $4$ phần tử còn độ rộng là $5$. Nó là một phản xích tối đại. Mỗi số khác so sánh được với một trong các phần tử của nó: $1$ chia hết tất cả các phần tử đó, $2$ chia hết $4, 6, 8, 10$, và $3$ chia hết $9$.
3. $A \cup B = \{4, 5, 6, 7, 8, 9, 10\}$. Các số $4$ và $5$ nằm dưới $8$ và $10$, nên $\operatorname{Max}(A \cup B) = \{6, 7, 8, 9, 10\} = A$. Các số $8$ và $10$ nằm trên $4$ và $5$, nên $\operatorname{Min}(A \cup B) = \{4, 5, 6, 7, 9\} = B$. Vậy $B \preceq A$.
:::

::: answer chk:dlw-families

1. Đồ thị so sánh của một xích có $n$ phần tử là đồ thị đầy đủ $K_n$. Đồ thị so sánh của một phản xích có $n$ phần tử có $n$ đỉnh và không có cạnh nào.
2. Độ rộng là $2$, nên $d_1 = 2$. Hai phản xích chứa nhiều nhất hai phần tử của mỗi xích, nên $d_2 \le 4$, và hai tầng thấp nhất cho $d_2 = 4$. Cận @eq:dlw-gk-bound cho hai xích là $1 + 1 = 2$ với $k = 1$ và $2 + 2 = 4$ với $k = 2$. Vậy phân hoạch này là $1$-bão hòa và $2$-bão hòa.
3. Đồ thị có các đỉnh $1, 2, 3, 4, 6, 12$. Trong $15$ cặp, chỉ có $\{2, 3\}$, $\{3, 4\}$ và $\{4, 6\}$ không phải là cạnh, nên đồ thị có $12$ cạnh. Xích $1, 2, 4, 12$ là một clique có bốn đỉnh. Các tầng $\{1\}$, $\{2, 3\}$, $\{4, 6\}$, $\{12\}$ là các phản xích, tức là các tập không có cạnh nào, nên chúng cho một cách tô màu đúng với bốn màu.
:::

## Bài tập

::: solution exr:dlw-divisors-36
Các ước là $1, 2, 3, 4, 6, 9, 12, 18, 36$. Viết mỗi ước là $2^i 3^j$ với $0 \le i, j \le 2$. Khi đó $2^i 3^j$ chia hết $2^{i'} 3^{j'}$ đúng khi $i \le i'$ và $j \le j'$.

Độ rộng là $3$. Tập $\{4, 6, 9\}$ là một phản xích, và các xích $\{1, 2, 4, 12, 36\}$, $\{3, 6, 18\}$, $\{9\}$ lập thành một phân hoạch thành xích. Theo @prop:dlw-easy, không phản xích nào có nhiều hơn ba phần tử.

Chiều cao là $5$. Xích $1, 2, 4, 12, 36$ có năm phần tử. Dọc theo một xích, số $i + j$ tăng ít nhất $1$ ở mỗi bước, và nó nằm giữa $0$ và $4$, nên một xích có nhiều nhất năm phần tử. Các tầng là các tập có $i + j = 0, 1, 2, 3, 4$:
$$ \{1\}, \quad \{2, 3\}, \quad \{4, 6, 9\}, \quad \{12, 18\}, \quad \{36\} . $$
:::

::: solution exr:dlw-subsets-three
Độ rộng là $3$, và chiều cao là $4$. Ba tập $\{1\}$, $\{2\}$, $\{3\}$ lập thành một phản xích. Ba xích
$$ \emptyset \subset \{1\} \subset \{1, 2\} \subset \{1, 2, 3\}, \qquad \{2\} \subset \{2, 3\}, \qquad \{3\} \subset \{1, 3\} $$
phủ $B_3$, nên $w(B_3) \le 3$ theo @prop:dlw-easy. Xích thứ nhất có bốn phần tử. Dọc theo một xích, số phần tử của các tập tăng ngặt và nằm giữa $0$ và $3$, nên không xích nào có nhiều hơn bốn phần tử.
:::

::: solution exr:dlw-ten-elements
Áp dụng @cor:dlw-chain-or-antichain với $r = s = 3$. Một tập sắp thứ tự có $10 = 3 \cdot 3 + 1$ phần tử có một xích với bốn phần tử hoặc một phản xích với bốn phần tử.

Cho $P$ là hợp rời của ba xích, mỗi xích có ba phần tử, nên $\lvert P \rvert = 9$. Các phần tử thuộc các xích khác nhau không so sánh được, nên một xích của $P$ nằm trong một trong ba xích và có nhiều nhất ba phần tử. Một phản xích gặp mỗi xích trong ba xích nhiều nhất một lần, nên nó có nhiều nhất ba phần tử.
:::

::: solution exr:dlw-minimal
Cho $P$ hữu hạn. Trước hết ta chỉ ra rằng một phần tử $x$ không phủ phần tử nào đúng khi $x$ là tối tiểu. Nếu $x$ là tối tiểu, thì không có $z < x$ nào, nên $x$ không phủ phần tử nào. Nếu $x$ không phải là tối tiểu, tập $\{z : z < x\}$ hữu hạn và khác rỗng. Gọi $z$ là một phần tử tối đại của tập này. Khi đó không có $u$ nào thỏa mãn $z < u < x$, nên $x$ phủ $z$.

Các phần tử tối tiểu lập thành một phản xích: nếu $x < y$ với hai phần tử tối tiểu, thì $y$ không phải là tối tiểu. Theo cùng cách, $x$ không bị phần tử nào phủ đúng khi $x$ là tối đại, và không thể có hai phần tử tối đại $x < y$, vì khi đó $x$ không phải là tối đại. Vậy câu trả lời cho câu hỏi thứ hai là có.
:::

::: solution exr:dlw-two-level-partitions
Trong thứ tự đảo ngược, tầng của $x$ là số phần tử lớn nhất của một xích có phần tử nhỏ nhất là $x$. Các tầng là
$$ \{6, 7, 8, 9, 10\}, \quad \{3, 4, 5\}, \quad \{2\}, \quad \{1\} . $$
Chẳng hạn, xích $1, 2, 4, 8$ bắt đầu tại $1$, và các xích $3, 6$ và $4, 8$ bắt đầu tại $3$ và $4$. Phân hoạch này khác với @eq:dlw-four-antichains: chẳng hạn, $2$ và $3$ nằm trong cùng một tầng ở đó và nằm trong hai tầng khác nhau ở đây.

Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $P^{\mathrm{op}}$ là $P$ với thứ tự đảo ngược. Một tập là một xích của $P^{\mathrm{op}}$ đúng khi nó là một xích của $P$, nên $h(P^{\mathrm{op}}) = h(P)$. Theo @thm:dlw-mirsky cho $P$ và cho $P^{\mathrm{op}}$, cả hai phân hoạch có $h(P)$ thành viên. Một phản xích của $P^{\mathrm{op}}$ là một phản xích của $P$, nên cả hai là các phân hoạch của $P$ thành phản xích.
:::

::: solution exr:dlw-one-to-2n
*Một phản xích có $n$ phần tử.* Cho $n + 1 \le a < b \le 2n$. Nếu $a$ chia hết $b$, thì $b \ge 2a \ge 2n + 2$, điều này không thể xảy ra. Vậy $\{n + 1, \dots, 2n\}$ là một phản xích có $n$ phần tử.

*Một phủ bằng $n$ xích.* Mỗi số $x$ với $1 \le x \le 2n$ bằng $2^k m$ với một $k \ge 0$ và một số lẻ $m$, và $m \le x \le 2n$. Các số $m, 2m, 4m, \dots$ không vượt quá $2n$ lập thành một xích. Có $n$ số lẻ $m \le 2n$, nên $n$ xích này phủ tập sắp thứ tự. Theo @prop:dlw-easy, độ rộng là $n$.
:::

::: solution exr:dlw-infinite-width
Với $k = 1, 2, 3, \dots$, cho $A_k$ là một tập có $k$ phần tử, và cho các tập $A_k$ rời nhau. Cho $P$ là hợp của chúng, với $x < y$ khi $x \in A_j$ và $y \in A_k$ với $j < k$. Quan hệ này có tính bắc cầu, nên $P$ là một tập sắp thứ tự.

Hai phần tử thuộc hai tập khác nhau $A_j$ và $A_k$ so sánh được. Vậy một phản xích nằm trong một tập $A_k$, và nó hữu hạn. Một xích gặp mỗi $A_k$ nhiều nhất một lần. Vậy $m$ xích chứa nhiều nhất $m$ phần tử của $A_{m+1}$, và chúng không phủ $A_{m+1}$, tập có $m + 1$ phần tử. Vậy không họ hữu hạn các xích nào phủ $P$.

*Tập sắp thứ tự đếm được.* Nếu $P$ hữu hạn, @thm:dlw-dilworth cho khẳng định. Nếu không, viết $P = \{p_1, p_2, \dots\}$. Với mỗi $n$, tập sắp thứ tự hữu hạn $\{p_1, \dots, p_n\}$ có một phủ bằng nhiều nhất $w$ xích, theo @thm:dlw-dilworth. Vậy có một ánh xạ $f_n$ từ $\{p_1, \dots, p_n\}$ đến $\{1, \dots, w\}$ sao cho hai phần tử bất kỳ có cùng giá trị thì so sánh được.

Một giá trị $c_1$ nào đó bằng $f_n(p_1)$ với vô hạn $n$. Trong các $n$ này, một giá trị $c_2$ nào đó bằng $f_n(p_2)$ với vô hạn $n$. Tiếp tục như vậy. Khi đó với mỗi $k$, có vô hạn $n$ thỏa mãn $f_n(p_l) = c_l$ với mọi $l \le k$. Đặt $f(p_k) = c_k$. Cho $i < j$ với $c_i = c_j$. Một $n \ge j$ nào đó có $f_n(p_i) = c_i$ và $f_n(p_j) = c_j$, nên $p_i$ và $p_j$ so sánh được. Vậy các tập $\{x : f(x) = c\}$ với $c = 1, \dots, w$ là nhiều nhất $w$ xích, và chúng phủ $P$.
:::

::: solution exr:dlw-product
*Độ rộng.* Với $i$ cố định, các cặp $(i, 1), \dots, (i, b)$ lập thành một xích, nên $a$ hàng cho một phủ bằng $a$ xích. Tương tự, $b$ cột cho một phủ bằng $b$ xích. Vậy $w \le \min(a, b)$ theo @prop:dlw-easy. Đặt $m = \min(a, b)$. Các cặp $(i, m + 1 - i)$ với $i = 1, \dots, m$ có $i \le a$ và $m + 1 - i \le b$. Hai cặp khác nhau có cùng tổng $i + j$ không so sánh được: nếu $i \le i'$ và $j \le j'$ và $i + j = i' + j'$, thì $i = i'$ và $j = j'$. Vậy $m$ cặp này lập thành một phản xích, và $w = m$.

*Chiều cao.* Các cặp $(1, 1), (1, 2), \dots, (1, b), (2, b), \dots, (a, b)$ lập thành một xích có $b + a - 1$ phần tử. Dọc theo một xích, tổng $i + j$ tăng ít nhất $1$ ở mỗi bước, và nó nằm giữa $2$ và $a + b$. Vậy một xích có nhiều nhất $a + b - 1$ phần tử.
:::

::: solution exr:dlw-hall
Dùng tập sắp thứ tự trên $V = X \cup Y$ với $x < y$ khi $x \in X$, $y \in Y$ và $xy$ là một cạnh, như trong @prop:dlw-konig.

*Độ rộng là $\lvert Y \rvert$.* Không có hai phần tử nào của $Y$ so sánh được, nên $Y$ là một phản xích, và $w \ge \lvert Y \rvert$. Cho $A$ là một phản xích, và đặt $S = A \cap X$. Một phần tử của $A \cap Y$ không nằm trên phần tử nào của $S$, nên nó không nằm trong $N(S)$. Vậy $A \cap Y \subseteq Y \setminus N(S)$, và
$$ \lvert A \rvert \le \lvert S \rvert + \lvert Y \rvert - \lvert N(S) \rvert \le \lvert Y \rvert $$
theo điều kiện $\lvert N(S) \rvert \ge \lvert S \rvert$.

*Cặp ghép.* Theo @thm:dlw-dilworth và @prop:dlw-partition, $V$ có một phân hoạch thành $\lvert Y \rvert$ xích. Như trong chứng minh của @prop:dlw-konig, mỗi xích là một đỉnh hoặc hai đầu mút của một cạnh. Một phân hoạch của $\lvert X \rvert + \lvert Y \rvert$ phần tử thành $\lvert Y \rvert$ xích như vậy có đúng $\lvert X \rvert$ xích với hai phần tử. Các cạnh này rời nhau, và mỗi cạnh có một đầu mút trong $X$. Vậy chúng lập thành một cặp ghép phủ $X$, và đó là phát biểu của @thm:hall.
:::

::: solution exr:dlw-two-chains
Cho hai xích là $c_1 < \dots < c_a$ và $d_1 < \dots < d_b$, không có quan hệ nào giữa chúng. Một phản xích gặp mỗi xích nhiều nhất một lần, và mỗi cặp $\{c_i, d_j\}$ là một phản xích. Vậy độ rộng là $2$, và các phản xích cực đại là $ab$ tập $\{c_i, d_j\}$.

Theo định nghĩa của $\preceq$, $\{c_i, d_j\} \preceq \{c_{i'}, d_{j'}\}$ đúng khi mỗi phần tử $c_i$ và $d_j$ nhỏ hơn hoặc bằng một phần tử nào đó của tập thứ hai. Phần tử $c_i$ không nằm dưới phần tử $d_j$ nào, nên điều này cần $c_i \le c_{i'}$, và theo cùng cách $d_j \le d_{j'}$. Vậy điều kiện là $i \le i'$ và $j \le j'$. Ánh xạ $\{c_i, d_j\} \mapsto (i, j)$ là một phép đẳng cấu từ $\mathfrak{A}(P)$ đến tích của các xích $1 < \dots < a$ và $1 < \dots < b$.
:::

::: solution exr:dlw-hundred
Chương trình tìm được $50$ xích và chiều cao $7$, và phản xích của nó là $\{51, 52, \dots, 100\}$. Các xích đầu tiên là $1, 2, 4, \dots, 64$ và $3, 6, 12, 24, 48, 96$.

Theo @exr:dlw-one-to-2n với $n = 50$, độ rộng là $50$, và phản xích $\{51, \dots, 100\}$ là phản xích của bài tập đó. Với chiều cao, xích $1, 2, 4, 8, 16, 32, 64$ có bảy phần tử. Trong một xích $x_1 < x_2 < \dots < x_k$, mỗi phần tử ít nhất gấp đôi phần tử đứng trước nó, nên $x_k \ge 2^{k-1}$. Cùng với $x_k \le 100 < 128 = 2^7$, điều này cho $k \le 7$.
:::

::: solution exr:dlw-finite-height
Với $x \in P$, các xích có phần tử lớn nhất là $x$ có nhiều nhất $h$ phần tử, nên số phần tử của chúng có một giá trị lớn nhất $h(x)$, với $1 \le h(x) \le h$. Đặt $L_k = \{x : h(x) = k\}$ với $k = 1, \dots, h$. Đoạn đầu của chứng minh @thm:dlw-mirsky chỉ ra rằng $x < y$ cho $h(x) < h(y)$. Vậy mỗi $L_k$ là một phản xích, và $P = L_1 \cup \dots \cup L_h$. Một số tập $L_k$ có thể rỗng, và một tập rỗng là một phản xích.

Chứng minh của @thm:dlw-mirsky dùng tính hữu hạn của $P$ chỉ để biết rằng các xích nằm dưới $x$ có một số phần tử lớn nhất. Ở đây cận $h$ cho trực tiếp điều này. Phần chứng minh rằng mỗi tầng khác rỗng đã dùng một xích dài nhất, thứ không nhất thiết tồn tại ở đây, nhưng bài tập không hỏi điều đó.
:::

::: solution exr:dlw-six
Cho $P$ có các phần tử $a, b, c, d, e, f$ và các quan hệ phủ $a \lessdot b \lessdot d \lessdot e$, $b \lessdot f$ và $c \lessdot d$.

Các xích $\{a, b, f\}$ và $\{c, d, e\}$ phủ $P$, và $c$ và $f$ không so sánh được, nên $w(P) = 2$. Phần tử $c$ chỉ so sánh được với $d$ và $e$, và $f$ chỉ so sánh được với $a$ và $b$. Vậy một xích chứa $c$ nằm trong $\{c, d, e\}$, một xích chứa $f$ nằm trong $\{a, b, f\}$, và mỗi xích khác nằm trong $\{a, b, d, e\}$. Vậy $h(P) = 4$, và $\{a, b, d, e\}$ là xích dài nhất duy nhất.

Một phủ chứa xích này phải phủ $c$ và $f$ bằng các xích khác. Chúng không so sánh được, nên chúng cần thêm hai xích, và phủ có ít nhất ba thành viên. Vậy không phủ nhỏ nhất bằng xích nào chứa một xích dài nhất.

*Bốn phần tử trở xuống.* Cho $1 \le \lvert P \rvert \le 4$, và cho $C$ là một xích dài nhất. Ta tìm một phủ nhỏ nhất bằng xích có chứa một xích dài nhất.

1. Nếu $h(P) = 1$, thì $P$ là một phản xích, và các tập một phần tử lập thành một phủ nhỏ nhất. Mỗi tập một phần tử là một xích dài nhất.
2. Nếu $P \setminus C$ rỗng, thì riêng xích $C$ là một phủ nhỏ nhất. Nếu $P \setminus C = \{y\}$, thì $P$ không phải là một xích, nên $w(P) \ge 2$, và $C$ và $\{y\}$ lập thành một phủ nhỏ nhất.
3. Trong trường hợp còn lại, $h(P) \ge 2$ và $\lvert P \setminus C \rvert \ge 2$, nên $\lvert P \rvert = 4$ và $h(P) = 2$. Khi đó $w(P) \ne 1$ và $w(P) \ne 4$, vì $P$ không phải là một xích và cũng không phải là một phản xích. Nếu $w(P) = 3$, thì $C$ và hai tập một phần tử còn lại lập thành một phủ nhỏ nhất. Nếu $w(P) = 2$, thì $P$ có một phân hoạch thành hai xích, theo @thm:dlw-dilworth. Mỗi xích có nhiều nhất $h(P) = 2$ phần tử, và cả hai cùng nhau có bốn phần tử, nên mỗi xích có hai phần tử, và cả hai là xích dài nhất.
:::

::: solution exr:dlw-not-a-grid
1. Cho $C_1, \dots, C_b$ là một phân hoạch thành xích. Mỗi $C_i$ có nhiều nhất $a$ phần tử, và $\lvert C_1 \rvert + \dots + \lvert C_b \rvert = ab$. Vậy mỗi $C_i$ có đúng $a$ phần tử. Phép đếm giống như vậy, với cận $b$ cho số phần tử của một phản xích, giải quyết các phân hoạch thành phản xích với $a$ thành viên.
2. Theo @thm:dlw-mirsky và phần 1, mỗi tầng $L_1$ và $L_2$ có hai phần tử. Cho $L_1 = \{p, q\}$, gồm các phần tử tối tiểu, và $L_2 = \{r, s\}$. Mỗi phần tử $r$ và $s$ nằm trên một phần tử tối tiểu nào đó. Mỗi phần tử $p$ và $q$ nằm dưới một phần tử nào đó của $L_2$: nếu không, chẳng hạn $\{p, r, s\}$ là một phản xích có ba phần tử. Vậy các quan hệ lập thành một đồ thị hai phía giữa $\{p, q\}$ và $\{r, s\}$ không có đỉnh cô lập.

    Một đồ thị như vậy có hai, ba hoặc bốn cạnh. Với hai cạnh, nó là một cặp ghép hoàn hảo, và $P$ là hợp rời của hai xích có hai phần tử. Với ba cạnh, nó là một đường đi, và $P$ là tập sắp thứ tự $N$ với $p < r$, $q < r$, $q < s$. Với bốn cạnh, mỗi phần tử tối tiểu nằm dưới mỗi phần tử tối đại, và $P$ là hình nơ. Mỗi tập trong ba tập sắp thứ tự này có độ rộng $2$ và chiều cao $2$, và sai khác một phép đẳng cấu thì đó là tất cả. Tập sắp thứ tự $N$ và hình nơ không phải là hợp rời của hai xích, vì đồ thị so sánh của chúng liên thông.
:::

::: solution exr:dlw-square-free
1. Cho $n = p_1 \cdots p_k$. Cho mỗi ước $d$ tương ứng với tập $\{i : p_i \mid d\}$. Vì $n$ không có ước chính phương nào lớn hơn $1$, mỗi ước là tích của các số nguyên tố trong tập của nó, nên ánh xạ này là một song ánh lên các tập con của $\{1, \dots, k\}$. Ngoài ra $d \mid e$ đúng khi tập của $d$ nằm trong tập của $e$. Vậy ánh xạ này là một phép đẳng cấu lên $B_k$.
2. Theo phần 1, chỉ cần làm việc trong $B_k$. Phản xích cực đại lớn nhất theo thứ tự $\preceq$ là tầng $\lceil k/2 \rceil$, theo @cor:dlw-sperner. Với phản xích cực đại nhỏ nhất $T'$, ta áp dụng cùng lập luận. Mỗi tự đẳng cấu của $B_k$ biến phần tử nhỏ nhất của $\mathfrak{A}(B_k)$ thành chính nó, nên $T'$ là một tầng $j$ với $j = \lfloor k/2 \rfloor$ hoặc $j = \lceil k/2 \rceil$. Với $k$ lẻ, tầng $\lfloor k/2 \rfloor$ $\preceq$ tầng $\lceil k/2 \rceil$, nên $T'$ là tầng $\lfloor k/2 \rfloor$. Trong tập các ước, hai phản xích này lần lượt gồm các ước có $\lceil k/2 \rceil$ thừa số nguyên tố và các ước có $\lfloor k/2 \rfloor$ thừa số nguyên tố.
3. Với $k$ chẵn, phản xích cực đại nhỏ nhất và phản xích cực đại lớn nhất theo thứ tự $\preceq$ đều là tầng $k/2$. Mỗi phản xích cực đại $A$ thỏa mãn $T' \preceq A \preceq T'$, nên $A = T'$ theo tính phản đối xứng. Với $k$ lẻ, các tầng $(k - 1)/2$ và $(k + 1)/2$ khác nhau và có cùng kích thước $\binom{k}{(k-1)/2}$, nên cả hai đều là phản xích cực đại.
:::

::: solution exr:dlw-gallai-milgram
1. Các đường đi chỉ có một đỉnh lập thành một phủ bằng đường đi. Có hữu hạn phủ bằng đường đi, nên ta có thể chọn một phủ $\mathcal{P}$ với $\lvert T(\mathcal{P}) \rvert$ nhỏ nhất. Khi đó không phủ bằng đường đi $\mathcal{P}'$ nào có $T(\mathcal{P}') \subsetneq T(\mathcal{P})$.
2. Nếu $D$ không có đỉnh nào, tập rỗng dùng được. Nếu tập $T(\mathcal{P})$ độc lập, nó có một đỉnh trên mỗi đường đi. Nếu không, có một cung nối hai đỉnh cuối, và ta đặt tên cho chúng sao cho cung này đi từ $v_2$ đến $v_1$. Giả sử $P_1$ chỉ gồm một đỉnh $v_1$. Nối thêm $v_1$ vào $P_2$ bằng cung $v_2 v_1$, và bỏ $P_1$. Phủ bằng đường đi mới có tập các đỉnh cuối $T(\mathcal{P}) \setminus \{v_2\}$, là một tập con thực sự. Điều này mâu thuẫn với cách chọn $\mathcal{P}$.
3. Đường đi $P_1 - v_1$ kết thúc tại $v$, nên $T(\mathcal{P}_0) = (T(\mathcal{P}) \setminus \{v_1\}) \cup \{v\}$. Đỉnh $v$ không phải là một đỉnh cuối của $\mathcal{P}$, và nó khác $v_2$, vì chúng nằm trên hai đường đi khác nhau. Giả sử một phủ bằng đường đi $\mathcal{P}''$ của $D - v_1$ có $T(\mathcal{P}'') \subsetneq T(\mathcal{P}_0)$. Ta dựng một phủ bằng đường đi $\mathcal{P}'$ của $D$ với $T(\mathcal{P}') \subsetneq T(\mathcal{P})$, và đó là một mâu thuẫn.

    - Nếu $v \in T(\mathcal{P}'')$, nối thêm $v_1$ vào đường đi kết thúc tại $v$, bằng cung $v v_1$. Khi đó $T(\mathcal{P}') = (T(\mathcal{P}'') \setminus \{v\}) \cup \{v_1\}$. Vì $v$ nằm trong cả hai tập, $T(\mathcal{P}'') \setminus \{v\}$ là một tập con thực sự của $T(\mathcal{P}_0) \setminus \{v\} = T(\mathcal{P}) \setminus \{v_1\}$. Vậy $T(\mathcal{P}') \subsetneq T(\mathcal{P})$.
    - Nếu $v \notin T(\mathcal{P}'')$ và $v_2 \in T(\mathcal{P}'')$, nối thêm $v_1$ vào đường đi kết thúc tại $v_2$. Khi đó $T(\mathcal{P}') = (T(\mathcal{P}'') \setminus \{v_2\}) \cup \{v_1\}$, tập này nằm trong $T(\mathcal{P}) \setminus \{v_2\}$.
    - Nếu $v, v_2 \notin T(\mathcal{P}'')$, thêm đường đi $v_1$. Khi đó $T(\mathcal{P}') = T(\mathcal{P}'') \cup \{v_1\}$, tập này nằm trong $T(\mathcal{P}) \setminus \{v_2\}$.

4. Đồ thị $D - v_1$ có ít đỉnh hơn, nên theo giả thiết quy nạp nó có một tập độc lập $I$ với một đỉnh trên mỗi đường đi của $\mathcal{P}_0$. Các đường đi của $\mathcal{P}_0$ là các đường đi của $\mathcal{P}$, trừ việc $P_1 - v_1$ thay cho $P_1$, và $P_1 - v_1$ khác rỗng theo bước 2. Vậy $I$ có một đỉnh trên mỗi đường đi của $\mathcal{P}$. Không cung nào của $D$ nối hai đỉnh của $I$, vì $I$ không chứa $v_1$.
5. Trong đồ thị có hướng của $P$, một đường đi $x_1, x_2, \dots, x_k$ có $x_1 < x_2 < \dots < x_k$, nên nó là một xích. Một tập độc lập là một tập gồm các phần tử đôi một không so sánh được, nên nó là một phản xích. Theo các bước 1 đến 4, $P$ có một phân hoạch thành xích $\mathcal{P}$ và một phản xích có $\lvert \mathcal{P} \rvert$ phần tử. Theo @prop:dlw-easy, $w(P) = \lvert \mathcal{P} \rvert$, và đó là định lý Dilworth.
:::

::: solution exr:dlw-lean-easy
Nếu $\iota$ rỗng, điều kiện phủ buộc $A$ phải rỗng. Nếu không, với mỗi $a \in A$, chọn một chỉ số $f(a)$ với $a \in C_{f(a)}$. Ánh xạ $f$ là đơn ánh trên $A$: nếu $f(a) = f(b)$, thì $a$ và $b$ nằm trong một xích, nên chúng so sánh được, và vì $A$ là một phản xích, $a = b$. Đây là chứng minh của @prop:dlw-easy.

```lean
import Mathlib

example {α ι : Type*} [PartialOrder α] [Fintype ι] (A : Finset α)
    (hA : IsAntichain (· ≤ ·) (A : Set α)) (C : ι → Set α)
    (hC : ∀ i, IsChain (· ≤ ·) (C i)) (hcover : ∀ a ∈ A, ∃ i, a ∈ C i) :
    A.card ≤ Fintype.card ι := by
  rcases isEmpty_or_nonempty ι with hι | hι
  · by_contra hlt
    rw [not_le] at hlt
    obtain ⟨a, ha⟩ := Finset.card_pos.mp (lt_of_le_of_lt (Nat.zero_le _) hlt)
    obtain ⟨i, _⟩ := hcover a ha
    exact hι.elim i
  · choose! f hf using hcover
    rw [← Finset.card_univ]
    apply Finset.card_le_card_of_injOn f (by intro a _; exact Finset.mem_univ _)
    intro a ha b hb hab
    by_contra hne
    have ha' : a ∈ C (f b) := hab ▸ hf a ha
    rcases (hC (f b)).total ha' (hf b hb) with h | h
    · exact hA ha hb hne h
    · exact hA hb ha (Ne.symm hne) h
```
:::
