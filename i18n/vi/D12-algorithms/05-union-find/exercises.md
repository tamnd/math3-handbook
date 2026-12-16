---
title: "Bài tập"
source: content/D12-algorithms/05-union-find/exercises.md
source_hash: "59555f91"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsu-hand {level=1}
Bắt đầu từ các tập $\{1\}, \dots, \{8\}$. Thực hiện $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$, $\mathrm{Union}(5, 6)$, $\mathrm{Union}(7, 8)$, $\mathrm{Union}(2, 4)$, $\mathrm{Union}(6, 8)$ và $\mathrm{Union}(4, 8)$ theo @alg:dsu-union, với các lần tìm của @alg:dsu-find. Vẽ rừng cùng các hạng của nó sau lần hợp cuối cùng. Sau đó thực hiện $\mathrm{Find}(6)$, và vẽ lại rừng.
:::

::: exercise exr:dsu-log-star-values {level=1}
Tính $\log^{*} x$ với $x = 2, 4, 5, 16, 17, 65536, 65537, 10^{100}$ và $2^{65536}$.
:::

::: exercise exr:dsu-forest-ranks {level=1}
Hợp theo hạng không có nén đường đi dựng một cây có gốc hạng 3. Vẽ một cây như vậy với ít nút nhất, và viết hạng vào mỗi nút. Nó có bao nhiêu nút mỗi hạng? So sánh các số đếm với @lem:dsu-rank-count với $n = 8$.
:::

::: exercise exr:dsu-union-by-size {level=2}
Hợp theo kích thước làm gốc của tập nhỏ hơn thành con của gốc kia, như trong @alg:union-find.

1. Cho một dãy các lần hợp mà sau đó hợp theo kích thước và hợp theo hạng chọn các gốc khác nhau.
2. Với hợp theo kích thước cùng nén đường đi, cho $h(x)$ là chiều cao của $x$ trong rừng mà cùng các phép nối đó dựng nên khi không nén. Chứng minh rằng $h$ có các tính chất 1 và 2 của @prop:dsu-rank-properties và thỏa @lem:dsu-rank-count. Kết luận rằng @thm:dsu-log-star đúng với hợp theo kích thước.
:::

::: exercise exr:dsu-log-path {level=2}
Cho $n = 2^k$. Cho một dãy $n - 1$ lần hợp theo hạng không có nén đường đi mà sau đó một lần tìm đi qua $k + 1$ nút. Kết luận rằng $n - 1$ lần hợp và $m$ lần tìm có thể tốn $\Theta(m \log n)$ bước khi không có nén đường đi.
:::

::: exercise exr:dsu-a2-closed {level=2}
1. Tính $A_2(j)$ với $j = 0, 1, 2, 3$ bằng cách áp dụng $A_1$ vào $j$ đúng $j + 1$ lần, và kiểm tra các giá trị với dạng đóng của @prop:dsu-ackermann-values.
2. Chứng minh rằng $A_2(x) \geq 2^x$ với mọi $x$, và rằng $A_3(j) \geq t(j + 1)$ với $j \geq 1$.
:::

::: exercise exr:dsu-alpha-small {level=2}
1. Chứng minh rằng $\alpha(n) \le 4$ với $n \le 10^{80}$ mà không dùng cận $10^{616}$, từ $10^{80} < 2^{266}$.
2. Chứng minh rằng $A_k(1) \geq t(k - 1)$ với $k \geq 2$, và kết luận rằng $\alpha(n) \le \log^{*} n + 1$ với $n \geq 2$.
:::

::: exercise exr:dsu-rank-count-proof {level=3}
Chứng minh lại @lem:dsu-rank-count, không dùng rừng $F'$. Với một nút $x$ hạng $r$, cho $T_x$ là tập của $x$ tại thời điểm $x$ nhận hạng $r$. Chứng minh rằng $|T_x| \geq 2^r$, và rằng $T_x$ và $T_y$ rời nhau với hai nút khác nhau $x$ và $y$ hạng $r$.
:::

::: exercise exr:dsu-compression-only {level=3}
Dùng nén đường đi, và nối các gốc theo cách bất kỳ, không có hạng. Cho $\mathrm{size}(x)$ là số nút trong cây con của $x$. Gọi một bước từ $x$ tới nút cha $y$ của nó trên một đường đi tìm là nhẹ nếu $\mathrm{size}(y) \geq 2 \, \mathrm{size}(x)$, và là nặng trong trường hợp ngược lại.

1. Chứng minh rằng một đường đi tìm có nhiều nhất $\log_2 n$ bước nhẹ.
2. Chứng minh rằng $\mathrm{size}(y)$ không bao giờ tăng khi $y$ không phải là gốc, và rằng một bước nặng từ $x$ tới $y$, với $y$ không phải là gốc, làm $\mathrm{size}(y)$ giảm ít nhất một nửa.
3. Kết luận rằng $m$ thao tác tốn $O(m \log n)$.
:::

::: exercise exr:dsu-halving-log-star {level=3}
Dùng hợp theo hạng và chia đôi đường đi (@alg:dsu-halving). Chứng minh rằng @prop:dsu-rank-properties và @lem:dsu-rank-count vẫn đúng, và rằng $m$ thao tác tốn $O(m \log^{*} n)$. Tính phí mỗi nút được đi qua cho lần tìm hoặc cho chính nút đó, như trong chứng minh của @thm:dsu-log-star.
:::

::: exercise exr:dsu-lca-distance {level=3}
Một cây có gốc có một độ dài dương trên mỗi cạnh. Chỉ ra cách tính các khoảng cách trong cây giữa hai nút của mỗi cặp trong $q$ cặp trong $O((n + q) \, \alpha(n))$ bước, với một lần thăm cây. Chứng minh rằng mỗi cặp nhận đúng một câu trả lời, kể cả khi hai nút của nó bằng nhau hoặc khi nó có mặt hai lần trong danh sách.
:::

::: exercise exr:dsu-tarjan-ackermann {level=4 source=tarjan1975}
Bài báo năm 1975 của Tarjan dùng một hàm hai đối số thuộc loại sau [@tarjan1975]: $A(0, x) = 2x$, $A(i, 0) = 0$ và $A(i, 1) = 2$ với $i \geq 1$, và $A(i, x) = A(i - 1, A(i, x - 1))$ với $i \geq 1$ và $x \geq 2$. Chứng minh rằng $A(1, x) = 2^x$ và $A(2, x) = t(x)$ với $x \geq 1$. Tính $A(3, x)$ với $x = 2, 3, 4$, và $A(4, 2)$ và $A(4, 3)$.
:::

::: exercise exr:dsu-splitting {level=4 source=tarjan1984}
Tarjan và van Leeuwen cũng đã phân tích tách đường đi [@tarjan1984]. Viết lần tìm với tách đường đi theo kiểu của @alg:dsu-halving. Chứng minh rằng nó đổi nút cha của mỗi nút của đường đi trừ gốc và con của gốc. Chứng minh rằng hợp theo hạng cùng tách đường đi tốn $O(m \log^{*} n)$ cho $m$ thao tác.
:::

::: exercise exr:dsu-blocks {level=4 source=hopcroft1973b}
Chứng minh của Hopcroft và Ullman [@hopcroft1973b] dùng được với các khối khác. Lấy các số nguyên $1 \le b_0 < b_1 < \dots$, cho khối 0 là các hạng từ 0 tới $b_0$, và khối $j \geq 1$ là các hạng từ $b_{j-1} + 1$ tới $b_j$.

1. Cho $J$ là số khối chứa một hạng nhiều nhất bằng $\log_2 n$. Chứng minh rằng $m$ thao tác đi qua nhiều nhất $2m(J + 1) + n (b_0 + \sum_{j \geq 1} b_j / 2^{b_{j-1}})$ nút trên các đường đi tìm của chúng.
2. Chứng minh rằng tháp $b_j = t(j)$ cho @thm:dsu-log-star, và rằng $b_j = 2^{2^j}$ cho $O(m \log \log \log n)$.
3. Giải thích vì sao các khối tăng nhanh hơn tháp, chẳng hạn $b_j = 2^{2^{b_{j-1}}}$, không cho một cận tốt hơn trong chứng minh này.
:::

::: exercise exr:dsu-ackermann-phi {level=4 source=ackermann1928}
Hàm Ackermann năm 1928 có ba đối số [@ackermann1928]: $\varphi(a, b, 0) = a + b$, $\varphi(a, 0, 1) = 0$, $\varphi(a, 0, 2) = 1$, $\varphi(a, 0, n) = a$ với $n \geq 3$, và $\varphi(a, b, n + 1) = \varphi(a, \varphi(a, b - 1, n + 1), n)$ với $b \geq 1$. Chứng minh rằng $\varphi(a, b, 1) = ab$ và $\varphi(a, b, 2) = a^b$, và rằng $\varphi(a, b, 3)$ là một tháp gồm $b + 1$ bản sao của $a$. Tính $\varphi(2, 1, 4)$, và chứng minh rằng $\varphi(2, 2, 4) = t(17)$.
:::

::: exercise exr:dsu-top-down {level=4 source=seidel2005}
Seidel và Sharir tách các hạng thành một phần thấp và một phần cao [@seidel2005]. Dùng hợp theo hạng và nén đường đi, cho $R = \lfloor \log_2 n \rfloor$ với $n \geq 4$, và tách các hạng tại $s = \lceil \log_2 R \rceil$.

1. Tính phí cho mỗi lần tìm gốc của nó, con của gốc, và nút cuối cùng có hạng nhỏ hơn $s$ của nó. Chứng minh rằng mỗi nút khác có hạng nhỏ hơn $s$ bị tính phí tổng cộng nhiều nhất $s$ lần.
2. Chứng minh rằng số nút có hạng ít nhất $s$ nhiều nhất là $n / 2^{s-1}$, và rằng mỗi nút đó bị tính phí nhiều nhất $R$ lần.
3. Kết luận rằng $m$ thao tác tốn $O(m \log \log n)$. Seidel và Sharir áp dụng lại các phép tách như vậy cho các phần, và nhờ đó đạt $O(m \, \alpha(n))$.
:::

::: exercise exr:dsu-percolation-compute {level=2 compute=true}
Dùng `Threshold` của examples/D12/unionfind để tính trung bình và độ lệch chuẩn của tỉ lệ tại lần đi xuyên đầu tiên qua 1,000 lần chạy, với $L = 16$, $32$, $64$ và $128$. So sánh các trung bình với $p_c \approx 0.59274621$. Độ lệch thay đổi thế nào khi $L$ tăng gấp đôi?
:::
