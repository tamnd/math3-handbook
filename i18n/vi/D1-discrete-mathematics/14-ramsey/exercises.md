---
title: Bài tập
source: content/D1-discrete-mathematics/14-ramsey/exercises.md
source_hash: "096ca407"
translator: agent
reviewed_by: ""
---

::: exercise exr:ram-small-values {level=1}
1. Hãy chỉ ra rằng $R(s, t) \le R(s', t')$ khi $s \le s'$ và $t \le t'$.
2. Tổng quát hóa @ex:ram-blocks: dùng $t - 1$ khối, mỗi khối $s - 1$ đỉnh, để chỉ ra $R(s, t) > (s - 1)(t - 1)$.
3. Chặn $R(3, 5)$ từ trên bằng @eq:ram-recursion và từ dưới bằng phần 2. So sánh cả hai cận với @fig:ramsey-table.
:::

::: exercise exr:ram-petersen {level=1}
Đồ thị Petersen có các đỉnh ngoài $0, \dots, 4$ với các cạnh $\{i, i + 1 \bmod 5\}$, các đỉnh trong $5, \dots, 9$ với các cạnh $\{5 + i, 5 + (i + 2 \bmod 5)\}$, và các nan hoa $\{i, 5 + i\}$.

1. Hãy chỉ ra rằng đồ thị Petersen không có tam giác nào.
2. Tìm một tập độc lập cỡ 4 trong nó.
3. Hãy chỉ ra rằng nó không có tập độc lập nào cỡ 5. (Một tập độc lập có nhiều nhất 2 đỉnh ngoài và nhiều nhất 2 đỉnh trong.)
4. Tô các cạnh của đồ thị Petersen màu đỏ và các cạnh khác của $K_{10}$ màu xanh. Cách tô màu này chứng minh được gì về $R(3, 5)$?
:::

::: exercise exr:ram-schur-small {level=1}
1. Chia $\{1, \dots, 8\}$ thành ba tập không chứa tổng.
2. Tập các lũy thừa của 2, $\{1, 2, 4, 8, \dots\}$, có phải là tập không chứa tổng không? Còn tập các lũy thừa của 3 thì sao?
3. Hãy chỉ ra rằng $\{n + 1, \dots, 2n + 1\}$ là một tập con không chứa tổng của $\{1, \dots, 2n + 1\}$ có $n + 1$ phần tử.
:::

::: exercise exr:ram-infinite-examples {level=1}
Tô màu cặp $\{i, j\}$ các số nguyên dương phân biệt như sau. Trong mỗi trường hợp, tìm một tập vô hạn đơn sắc, và xác định xem có tập vô hạn nào theo màu kia không.

1. Đỏ nếu $3$ chia hết $j - i$, xanh nếu không.
2. Đỏ nếu $i + j$ là một số nguyên tố, xanh nếu không.
3. Đỏ nếu $i$ và $j$ có cùng số chữ số thập phân, xanh nếu không.
:::

::: exercise exr:ram-binomial-bound {level=2}
1. Hãy chỉ ra bằng @eq:ram-binomial rằng $R(3, t) \le t(t + 1)/2$ với $t \ge 1$.
2. Tính cận này với $t = 4, 5, 6$ và so sánh nó với các giá trị $R(3, 4) = 9$, $R(3, 5) = 14$ và $R(3, 6) = 18$.
3. Hãy chỉ ra rằng $\binom{2m}{m} \ge 4^m / (2m + 1)$. Suy ra rằng @eq:ram-binomial với $s = t = k$ không thể cho một cận dạng $c^k$ với $c < 4$.
:::

::: exercise exr:ram-multicolor-bound {level=2}
1. Chứng minh bằng quy nạp theo $r$ rằng @eq:ram-triangle-colors cho $R_r(3) \le 3 \cdot r!$ với mọi $r \ge 1$.
2. Tính các cận mà @eq:ram-triangle-colors cho đối với $R_4(3)$ và $R_5(3)$, và so sánh chúng với $3 \cdot 4!$ và $3 \cdot 5!$.
3. Suy ra từ @thm:schur rằng mọi cách tô màu $\{1, \dots, 3 \cdot r! - 1\}$ bằng $r$ màu đều có $x$, $y$ và $x + y$ cùng một màu.
:::

::: exercise exr:ram-erdos-small {level=2}
Chứng minh của @thm:erdos-lower-bound dùng được cho mọi $n$ với $\binom{n}{k} \, 2^{1 - \binom{k}{2}} < 1$.

1. Với $k = 4$, tìm $n$ lớn nhất với $\binom{n}{4} \, 2^{-5} < 1$. Điều này cho cận dưới nào của $R(4, 4)$? So sánh nó với $2^{k/2}$ và với $R(4, 4) = 18$.
2. Làm tương tự với $k = 5$.
3. Dùng $\binom{n}{k} \le n^k / k!$ và $k! \ge (k/e)^k$ để chỉ ra rằng chứng minh bằng phép đếm cho $R(k, k) > k \, 2^{k/2} / (2e)$ với $k \ge 3$. Cận này tốt hơn @thm:erdos-lower-bound bao nhiêu?
:::

::: exercise exr:ram-sum-free-size {level=2}
Cho $A \subseteq \{1, \dots, N\}$ là tập không chứa tổng, và gọi $m$ là phần tử lớn nhất của $A$.

1. Hãy chỉ ra rằng các số $m - a$ với $a \in A$ và $a < m$ không thuộc $A$.
2. Suy ra rằng $2|A| - 1 \le m \le N$, nên $|A| \le (N + 1)/2$.
3. Tìm tất cả các tập con không chứa tổng của $\{1, \dots, 5\}$ có 3 phần tử.
:::

::: exercise exr:ram-search {level=2 compute=true}
Gói Go `examples/D1/ramsey` có hàm `Search` của @alg:ramsey-search và hàm `Paley`.

1. Chạy `Search` với $(s, t) = (3, 4)$ trên $K_8$ và trên $K_9$, và với $(3, 5)$ trên $K_{13}$. Các kết quả chứng minh được điều gì?
2. Các số chính phương modulo 17 là $1, 2, 4, 8, 9, 13, 15, 16$. Đồ thị Paley $P_{17}$ có các đỉnh $0, \dots, 16$, và $i$ và $j$ được nối khi $j - i$ là một số chính phương modulo 17. Giải thích vì sao quy tắc này không phụ thuộc vào thứ tự của $i$ và $j$.
3. Dùng chương trình để kiểm tra rằng $P_{17}$ không có clique cỡ 4 và không có tập độc lập cỡ 4. Kết luận rằng $R(4, 4) = 18$, với cận $R(4, 4) \le 18$ từ @eq:ram-recursion.
:::

::: exercise exr:ram-lean {level=2 lean=true}
Các cách tô màu hữu hạn có thể được kiểm tra bằng máy tính, và `decide` của Lean làm việc này ngay bên trong một chứng minh.

1. Định nghĩa cách tô màu của @ex:ram-k5 thành một hàm `pent : Fin 5 → Fin 5 → Bool`, trong đó `true` nghĩa là đỏ. Chứng minh bằng `decide` rằng không có ba đỉnh phân biệt nào tạo thành một tam giác đơn sắc.
2. Định nghĩa cách tô màu của @fig:schur-coloring thành một hàm trên các số tự nhiên. Chứng minh bằng `decide` rằng không có $x, y \ge 1$ nào với $x + y \le 13$ mà $x$, $y$ và $x + y$ cùng một màu.
3. Vì sao trong thực tế cùng phương pháp đó không thể chứng minh $R(4, 5) \le 25$?
:::

::: lean exr:ram-lean
:::

::: exercise exr:ram-infinite-monotone {level=2}
1. Suy ra @prop:pig-infinite-monotone từ @prop:ramsey-infinite-pairs.
2. Dùng định lý Ramsey vô hạn với ba màu để chỉ ra: mọi dãy số thực đều có một dãy con vô hạn tăng ngặt, giảm ngặt hoặc hằng.
3. Cho một dãy không có dãy con vô hạn nào tăng ngặt và không có dãy con vô hạn nào hằng.
:::

::: exercise exr:ram-r34 {level=3}
Trong bài tập này, bạn chứng minh $R(3, 4) = 9$.

1. Lấy một cách tô màu của $K_9$ không có tam giác đỏ và không có $K_4$ xanh. Hãy chỉ ra rằng mỗi đỉnh có nhiều nhất 3 cạnh đỏ và nhiều nhất 5 cạnh xanh.
2. Suy ra rằng mỗi đỉnh có đúng 3 cạnh đỏ, và dùng bổ đề bắt tay (@thm:handshake) để đi đến mâu thuẫn. Vậy $R(3, 4) \le 9$.
3. Tô màu các cạnh của $K_8$ trên các đỉnh $0, \dots, 7$: cạnh $\{i, j\}$ là đỏ nếu $j - i \equiv \pm 1$ hoặc $4 \pmod 8$. Hãy chỉ ra rằng không có tam giác đỏ và không có $K_4$ xanh. Vậy $R(3, 4) > 8$.
4. Tổng quát hóa phần 2: nếu $R(s - 1, t)$ và $R(s, t - 1)$ đều chẵn, thì $R(s, t) \le R(s - 1, t) + R(s, t - 1) - 1$.
:::

::: exercise exr:ram-goodman {level=3}
Tô màu các cạnh của $K_6$ bằng đỏ và xanh. Gọi một cặp cạnh tại một đỉnh chung là một góc, và gọi nó là góc pha trộn nếu hai cạnh của nó khác màu.

1. Một đỉnh có $r$ cạnh đỏ thì có $r(5 - r)$ góc pha trộn. Hãy chỉ ra rằng số này nhiều nhất là 6.
2. Hãy chỉ ra rằng một tam giác không đơn sắc có đúng hai góc pha trộn, và một tam giác đơn sắc không có góc pha trộn nào.
3. Suy ra rằng nhiều nhất 18 trong 20 tam giác là không đơn sắc, nên mọi cách tô màu đều có ít nhất hai tam giác đơn sắc.
4. Tìm một cách tô màu của $K_6$ có đúng hai tam giác đơn sắc.
:::

::: exercise exr:ram-vdw-9 {level=3}
Chứng minh rằng $W(2, 3) = 9$: mọi cách tô màu $\{1, \dots, 9\}$ bằng đỏ và xanh đều có một cấp số cộng 3 số hạng đơn sắc. Cùng với @ex:ram-vdw, điều này cho giá trị chính xác.
:::

::: exercise exr:ram-r333 {level=4}
Greenwood và Gleason đã tìm ra một cách tô màu của $K_{16}$ bằng ba màu không có tam giác đơn sắc nào. Lấy trường $\mathbb{F}_{16}$ có 16 phần tử làm tập đỉnh. Các lập phương khác không tạo thành một nhóm con $C$ cấp 5 của nhóm nhân, và nhóm nhân là hợp của ba lớp kề $C$, $gC$ và $g^2 C$ với một phần tử sinh $g$.

1. Tô màu cạnh $\{x, y\}$ theo lớp kề chứa $x - y$. Giải thích vì sao màu không phụ thuộc vào thứ tự của $x$ và $y$.
2. Hãy chỉ ra rằng có một tam giác đơn sắc khi và chỉ khi có $a, b \in C$ với $a + b \in C$.
3. Hãy chỉ ra rằng không có $a$ và $b$ nào như vậy. Kết luận rằng $R(3, 3, 3) = 17$.
:::

## Cùng trao đổi

- Chứng minh của @thm:erdos-lower-bound chỉ ra rằng hầu hết mọi cách tô màu đều tốt, nhưng nó không đưa ra một cách tô màu nào. Hãy thảo luận xem một chứng minh như vậy có cho bạn biết điều gì về cách tô màu không, và bạn có thấy nó thuyết phục như một cách xây dựng không.
- Máy tính đã chứng minh $R(4, 5) = 25$ và $S(5) = 160$ bằng các cuộc tìm kiếm quá lớn để một người có thể kiểm tra. Hãy thảo luận điều gì làm cho một kết quả như vậy đáng tin cậy, và một phép kiểm tra trong một trợ lý chứng minh sẽ thêm được gì.
- “Hoàn toàn hỗn loạn là không thể.” Hãy tìm một phát biểu trong đời sống hằng ngày hoặc trong một môn học khác có dạng của định lý Ramsey. Hãy nói cái gì đóng vai trò các màu và cái gì đóng vai trò tập đơn sắc.
