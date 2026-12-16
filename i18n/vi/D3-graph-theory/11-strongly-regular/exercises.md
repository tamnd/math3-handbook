---
title: "Bài tập"
source: content/D3-graph-theory/11-strongly-regular/exercises.md
source_hash: "04777751"
translator: agent
reviewed_by: ""
---

::: exercise exr:srg-check-parameters {level=1 compute=true}
Xác định đồ thị nào trong các đồ thị sau là chính quy mạnh, và cho các tham số của những đồ thị đó: chu trình $C_6$, khối lập phương $Q_3$, đồ thị hai phía đầy đủ $K_{4,4}$ và đồ thị đường của $K_{3,3}$. Kiểm tra các câu trả lời bằng `Parameters` trong `examples/D3/srg`.
:::

::: exercise exr:srg-degree-two {level=1}
Tìm mọi đồ thị chính quy mạnh liên thông có bậc 2.
:::

::: exercise exr:srg-squares-29 {level=1 compute=true}
Liệt kê các số chính phương modulo 29, và cho các tham số và các trị riêng của $P(29)$. Kiểm tra các tham số bằng một chương trình.
:::

::: exercise exr:srg-rook-line-graph {level=2}
Chứng tỏ rằng đồ thị quân xe của bàn cờ $m \times m$ là đồ thị đường của $K_{m,m}$. Đồ thị nào có đồ thị đường là $T(m)$?
:::

::: exercise exr:srg-clebsch {level=2 compute=true}
Đồ thị Clebsch có 16 từ nhị phân độ dài 4 làm các đỉnh, và hai từ kề nhau khi chúng khác nhau ở đúng một vị trí hoặc ở cả bốn vị trí.

1. Chứng tỏ rằng nó là chính quy mạnh với các tham số $(16, 5, 0, 2)$.
2. Chứng tỏ rằng các đỉnh kề của một đỉnh cảm sinh một đồ thị không có cạnh, và 10 đỉnh ở khoảng cách 2 cảm sinh đồ thị Petersen.
3. Kiểm tra cả hai điều này bằng một chương trình.
:::

::: exercise exr:srg-families-spectra {level=2}
1. Chứng tỏ rằng đồ thị quân xe của bàn cờ $m \times m$ có các trị riêng $2(m - 1)$, $m - 2$ và $-2$, với các bội $1$, $2(m - 1)$ và $(m - 1)^2$.
2. Chứng tỏ rằng $T(m)$ có các trị riêng $2(m - 2)$, $m - 4$ và $-2$, với các bội $1$, $m - 1$ và $m(m - 3)/2$.
:::

::: exercise exr:srg-disconnected {level=2}
Cho $G$ là chính quy mạnh với các tham số $(n, k, a, c)$.

1. Chứng tỏ rằng $G$ liên thông khi và chỉ khi $c > 0$, và khi đó đường kính của nó bằng 2.
2. Chứng tỏ rằng nếu $c = 0$, thì $G$ là hợp rời của các bản sao của $K_{k + 1}$.
3. Chứng tỏ rằng phần bù của $G$ liên thông khi và chỉ khi $c < k$. Mô tả $G$ khi $c = k$.
:::

::: exercise exr:srg-minus-one {level=2}
Cho $p$ là một số nguyên tố với $p \equiv 3 \pmod 4$. Chứng tỏ rằng $-1$ không phải là số chính phương modulo $p$. Dùng định lý nhỏ Fermat (@thm:fermat-little).
:::

::: exercise exr:srg-converse {level=3}
Cho $G$ là một đồ thị $k$-chính quy liên thông có đúng ba trị riêng phân biệt. Chứng tỏ rằng $G$ là chính quy mạnh. Bắt đầu từ phần thứ hai của @exr:gmx-three-eigenvalues.
:::

::: exercise exr:srg-paley-tournament {level=3}
Cho $p$ là một số nguyên tố với $p \equiv 3 \pmod 4$. Vẽ một cung từ $x$ tới $y$ khi $y - x$ là một số chính phương khác 0 modulo $p$.

1. Chứng tỏ rằng điều này cho một giải đấu trong đó mọi đỉnh có bậc ra $(p - 1)/2$.
2. Chứng tỏ rằng với mỗi hai đỉnh $x$ và $y$, có đúng $(p - 3)/4$ đỉnh $z$ có cung đi tới từ cả $x$ và $y$.
:::

::: exercise exr:srg-infinite-friendship {level=3}
Đặt $G_0 = C_5$. Với $i \ge 0$, dựng $G_{i + 1}$ từ $G_i$ như sau: với mỗi cặp đỉnh của $G_i$ không có đỉnh kề chung trong $G_i$, thêm một đỉnh mới kề với cả hai. Cho $G$ là hợp của mọi $G_i$. Chứng tỏ rằng $G$ là một đồ thị tình bạn vô hạn không phải là cối xay gió.
:::

::: exercise exr:srg-hs-girth {level=3 compute=true}
Dựng đồ thị Hoffman-Singleton từ các ngũ giác và các ngôi sao năm cánh của @sec:srg-moore. Kiểm tra bằng một chương trình rằng nó có các tham số $(50, 7, 0, 1)$ và chu vi vòng 5. Sau đó dùng cận tỉ số @eq:gmx-ratio-bound để chứng tỏ rằng nó không có tập độc lập nào có nhiều hơn 15 đỉnh.
:::

::: exercise exr:srg-hs-paper {level=4}
A. J. Hoffman và R. R. Singleton cũng nghiên cứu các đồ thị Moore có đường kính 3 [@hoffmansingleton1960]. Một đồ thị như vậy là $k$-chính quy, có đường kính 3 và chu vi vòng 7, và có $1 + k + k(k - 1) + k(k - 1)^2$ đỉnh. Đọc chứng minh của họ rằng đồ thị duy nhất là $C_7$, và so sánh cách nó dùng các trị riêng với @thm:srg-hoffman-singleton.
:::

::: exercise exr:srg-bose-paper {level=4}
R. C. Bose đưa ra thuật ngữ đồ thị chính quy mạnh [@bose1963]. Tìm định nghĩa của ông và dạng hệ thức giữa các tham số @eq:srg-relation của ông, và giải thích một hình học bộ phận cho một đồ thị chính quy mạnh như thế nào.
:::

::: exercise exr:srg-huneke-paper {level=4}
C. Huneke đưa ra một chứng minh của định lý tình bạn không dùng trị riêng [@huneke2002]. Cho $G$ là một đồ thị tình bạn $k$-chính quy với $k \ge 3$, sao cho $A^2 = (k - 1)I + J$ và $n = k^2 - k + 1$.

1. Cho $p$ là một số nguyên tố chia hết $k - 1$. Chứng tỏ rằng $A^p \equiv J \pmod p$, theo từng phần tử, và suy ra $\operatorname{tr} A^p \equiv 1 \pmod p$.
2. Chứng tỏ rằng số hành trình đóng độ dài $p$ là một bội của $p$, bằng cách xoay vòng mỗi hành trình.
3. Kết luận rằng $k - 1$ không có ước nguyên tố nào, và hoàn thành chứng minh.
:::

::: exercise exr:srg-ers-paper {level=4}
P. Erdős, A. Rényi và V. T. Sós phát biểu định lý tình bạn ở một dạng khác [@erdos1966]. Nếu hai đỉnh bất kỳ của một đồ thị hữu hạn được nối bởi một đường đi độ dài 2 và đồ thị không có chu trình độ dài 4, thì đồ thị gồm các tam giác có một đỉnh chung. Chứng tỏ rằng dạng này tương đương với @thm:srg-friendship. Sau đó tìm định lý trong bài báo của họ, và so sánh chứng minh của họ với chứng minh của chúng ta.
:::
