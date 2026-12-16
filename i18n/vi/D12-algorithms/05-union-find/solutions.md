---
title: "Lời giải"
source: content/D12-algorithms/05-union-find/solutions.md
source_hash: "749046e0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsu-problem
1. $\{1, 2, 3, 4\}$ và $\{5, 6\}$.
2. Năm: mỗi lần một cho $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$ và $\mathrm{Union}(5, 6)$, và hai cho $\mathrm{Union}(2, 4)$, lần hợp nối hai danh sách độ dài 2.
3. Phép thử hai đầu của một cạnh có nằm trong hai thành phần khác nhau không là hai lần tìm. Việc lấy cạnh là một lần hợp.
:::

::: answer chk:dsu-rank
1. $\mathrm{Union}(1, 2)$ và $\mathrm{Union}(3, 4)$ cho hai gốc hạng 1, và $\mathrm{Union}(1, 3)$ cho gốc 1 hạng 2. $\mathrm{Union}(5, 1)$ treo 5 dưới 1. Các gốc là 1 với hạng 2, và 6, 7 và 8 với hạng 0.
2. Nó có thể có 9 nút, vì $9 \geq 2^3$. Nó không thể có 7 nút, vì $7 < 2^3$.
3. $\lfloor \log_2 1000 \rfloor = 9$, và nhiều nhất $\lfloor 1000/32 \rfloor = 31$ nút có hạng 5.
:::

::: answer chk:dsu-log-star
1. $\log^{*} 3 = 2$, $\log^{*} 16 = 3$, $\log^{*} 17 = 4$, và $\log^{*} 10^9 = 5$ vì $65536 < 10^9 \le 2^{65536}$.
2. Hạng 1 nằm trong khối 0, hạng 2 trong khối 1, hạng 5 trong khối 3, và hạng 20 trong khối 4.
3. Nút cha của gốc là chính gốc, và hạng của nó không bao giờ tăng. Một lần tính phí cho một nút phải làm tăng hạng của nút cha của nút đó.
:::

::: answer chk:dsu-ackermann
1. $A_1(3) = 7$, $A_2(2) = 2^3 \cdot 3 - 1 = 23$ và $A_2(3) = 2^4 \cdot 4 - 1 = 63$.
2. $\alpha(5) = 2$, $\alpha(100) = 3$ và $\alpha(10^6) = 4$, vì $2047 < 10^6$.
3. Không: $A_3(0) = A_2(0) = 1$.
:::

::: answer chk:dsu-alpha
1. $A_0(3) = 4$ và $A_1(3) = 7$ không vượt quá 9, còn $A_2(3) = 63$ thì vượt, nên mức là 1. $A_1(7) = 15 > 9$, nên số lần lặp là 1. Thế năng là $(4 - 1) \cdot 3 - 1 = 8$.
2. Nó cho $\alpha - \mathrm{level}(x) \geq 1$, nên $\phi(x) \geq 0$, và nó chặn các ngoại lệ của một lần tìm bằng một nút cho mỗi mức trong $\alpha$ mức.
3. Ít nhất $10 - (3 + 2) = 5$.
:::

::: answer chk:dsu-lower-bounds
1. $p(x_0)$ trở thành $x_2$ và $p(x_2)$ trở thành $x_4$. Nút cha của $x_4$ là gốc, nên nó giữ nguyên.
2. Các danh sách là một cấu trúc trên máy RAM theo từ, và mô hình dò ô nhớ đếm các lần truy cập bộ nhớ của mọi cấu trúc như vậy. Các lần hợp của chúng trả giá cho các lần tìm rẻ.
3. Không. Nó đếm các lần đọc các ô nhớ chứa các hạng, nhưng chính phép so sánh thì miễn phí.
:::

::: answer chk:dsu-applications
1. Các lần hợp và lần tìm tốn $O(m \, \alpha(n))$, và không cần sắp xếp.
2. Lần thăm 3 kết thúc trước, khi 1 chưa xong. Lần thăm 1 kết thúc sau cùng, khi 3 đã xong, và câu trả lời là $\mathrm{anc}(\mathrm{Find}(3)) = 1$.
3. Một lần đi xuyên nối một vị trí nào đó ở hàng trên cùng với một vị trí nào đó ở hàng dưới cùng. Không có các tập thêm, phép thử sẽ phải so sánh các gốc của mọi cặp như vậy sau mỗi bước. Có chúng, đó là một phép so sánh hai gốc.
:::

## Bài tập

::: solution exr:dsu-hand
Bốn lần hợp đầu tiên cho bốn cây hạng 1 với các gốc 1, 3, 5 và 7. $\mathrm{Union}(2, 4)$ treo 3 dưới 1, và hạng của 1 trở thành 2. $\mathrm{Union}(6, 8)$ treo 7 dưới 5, và hạng của 5 trở thành 2. $\mathrm{Union}(4, 8)$ trước hết tìm gốc của 4, lần tìm nén $p(4) = 1$, và gốc của 8, lần tìm nén $p(8) = 5$. Sau đó 5 đi xuống dưới 1, và hạng của 1 trở thành 3. Rừng có gốc 1 hạng 3 với các con 2, 3, 4 và 5 có hạng 0, 1, 0 và 2. Nút 5 có các con 6, 7 và 8 có hạng 0, 1 và 0. $\mathrm{Find}(6)$ leo $6, 5, 1$ và làm 6 thành con của 1.
:::

::: solution exr:dsu-log-star-values
Các giá trị là 1, 2, 3, 3, 4, 4, 5, 5 và 5. Ví dụ, $65537 > t(4)$ cho $\log^{*} 65537 = 5$, và $10^{100}$ và $2^{65536}$ nằm giữa $t(4)$ và $t(5) = 2^{65536}$.
:::

::: solution exr:dsu-forest-ranks
Một gốc hạng 3 đến từ một phép nối hai gốc hạng 2, nên cây nhỏ nhất là hai cây nhỏ nhất hạng 2 được nối với nhau. Theo quy nạp, cây nhỏ nhất hạng $r$ có $2^r$ nút. Với $r = 3$, nó có 8 nút: một nút hạng 3, một nút hạng 2, hai nút hạng 1 và bốn nút hạng 0. Các cận $8/2^r$ là 8, 4, 2 và 1, nên các hạng 1, 2 và 3 đạt đúng các cận đó.
:::

::: solution exr:dsu-union-by-size
1. Hợp $\{1, 2\}$, $\{3, 4\}$ rồi hợp hai cặp đó, được một gốc hạng 2 với 4 nút. Hợp 5 với từng phần tử 6, 7, 8 và 9, được một gốc hạng 1 với 5 nút. Một lần hợp hai tập này giữ gốc hạng 2 theo hợp theo hạng, và giữ gốc của 5 nút theo hợp theo kích thước.
2. Một nút chỉ thay đổi cây con của nó trong rừng $F'$ không nén khi nó là gốc, nên $h(x)$ giữ cố định khi $x$ không phải là gốc. Một lần tìm có nén làm $x$ thành con của một tổ tiên trong $F'$, và chiều cao tăng thực sự dọc theo các đường đi của $F'$, nên $h(x) < h(p(x))$, và $h(p(x))$ không bao giờ giảm. Khi $x$ thôi là gốc, cây con của nó trong $F'$ là một cây chiều cao $h(x)$ được dựng bằng hợp theo kích thước, nên nó có ít nhất $2^{h(x)}$ nút theo @prop:tree-union-size. Hai nút có chiều cao bằng nhau không là tổ tiên của nhau trong $F'$, nên các cây con của chúng rời nhau, và nhiều nhất $n/2^r$ nút có chiều cao $r$. Chứng minh của @thm:dsu-log-star chỉ dùng các sự kiện này, nên nó đúng với $h$ thay cho hạng.
:::

::: solution exr:dsu-log-path
Đánh số các phần tử $0, \dots, n - 1$. Trong vòng $j = 0, 1, \dots, k - 1$, thực hiện $\mathrm{Union}(i, i + 2^j)$ với mỗi $i$ là bội của $2^{j+1}$. Theo quy nạp theo $j$, vòng $j$ nối hai cây hạng $j$ có các gốc $i$ và $i + 2^j$, và $i + 2^j$ đi xuống dưới $i$. Phần tử $i + 2^{j+1} - 1$, nút sâu nhất của cây thứ hai, nhận độ sâu $j + 1$. Sau $k$ vòng, nút $n - 1$ có độ sâu $k$, nên một lần tìm từ nó đi qua $k + 1$ nút. Không có nén, điều này không thay đổi, và $m$ lần tìm như vậy tốn $m(k + 1) = \Theta(m \log n)$.
:::

::: solution exr:dsu-a2-closed
1. $A_2(0) = A_1(0) = 1$. $A_2(1) = A_1(A_1(1)) = A_1(3) = 7$. $A_2(2)$ áp dụng $A_1$ ba lần vào 2: 5, 11, 23. $A_2(3)$ áp dụng nó bốn lần vào 3: 7, 15, 31, 63. Dạng đóng cho $1$, $7$, $23$ và $63$.
2. $A_2(x) = 2^{x+1}(x + 1) - 1 \geq 2^{x+1} - 1 \geq 2^x$. Cho $g(x) = 2^x$. Vì $A_2 \geq g$ và cả hai đều tăng, $A_3(j) = A_2^{(j+1)}(j) \geq g^{(j+1)}(j) \geq g^{(j+1)}(1) = t(j + 1)$ với $j \geq 1$.
:::

::: solution exr:dsu-alpha-small
1. Theo @prop:dsu-ackermann-values, $A_4(1) > 2^{2048} > 2^{266} > 10^{80}$, nên $k = 4$ nằm trong tập của @def:dsu-inverse-ackermann.
2. $A_2(1) = 7 \geq t(1)$. Với $k \geq 2$, $A_{k+1}(1) = A_k(A_k(1)) \geq A_2(A_k(1)) \geq 2^{A_k(1)} \geq 2^{t(k-1)} = t(k)$, theo @exr:dsu-a2-closed và tính chất 2 của @prop:dsu-ackermann-values. Cho $n \geq 2$ và $\ell = \log^{*} n \geq 1$. Khi đó $A_{\ell+1}(1) \geq t(\ell) \geq n$, nên $\alpha(n) \le \ell + 1$.
:::

::: solution exr:dsu-rank-count-proof
Khi $x$ nhận hạng $r$, nó là một gốc hạng $r$, nên tập của nó có ít nhất $2^r$ nút theo @prop:dsu-rank-properties. Cho $x \neq y$ có hạng $r$, và cho $x$ nhận hạng đó trước. Giả sử $z$ nằm trong $T_x$ và trong $T_y$. Các tập chỉ lớn lên qua các lần hợp, nên khi $y$ nhận hạng $r$, tập của $y$ chứa toàn bộ tập của $x$, và nói riêng chứa $x$. Khi đó $x$ là một nút của cây của $y$ khác gốc của cây, nên $\mathrm{rank}(x) < \mathrm{rank}(y) = r$ theo tính chất 1. Nhưng hạng không bao giờ giảm, nên $\mathrm{rank}(x) \geq r$. Đây là một mâu thuẫn. Vậy các tập $T_x$ rời nhau, và có nhiều nhất $n/2^r$ tập như vậy.
:::

::: solution exr:dsu-compression-only
1. Dọc theo một đường đi tìm, mỗi bước nhẹ làm kích thước tăng ít nhất gấp đôi, và các kích thước nằm giữa 1 và $n$. Vậy có nhiều nhất $\log_2 n$ bước nhẹ.
2. Các phép nối gắn một gốc vào dưới một gốc, và phép nén dời các nút xuống dưới gốc của đường đi. Vậy một nút $y$ không phải gốc không bao giờ có thêm con cháu. Trong một bước nặng từ $x$ tới $y$, với $y$ không phải gốc, phép nén dời $x$ và cây con của nó xuống dưới gốc. Vậy $y$ mất hơn $\mathrm{size}(y)/2$ nút, và kích thước của nó giảm ít nhất một nửa.
3. Tính phí cho mỗi lần tìm gốc của nó, con của gốc, và các bước nhẹ của nó, nhiều nhất $\log_2 n + 2$ nút. Tính phí mỗi nút $x$ khác của đường đi cho nút cha $y$ của nó. Mỗi lần tính phí như vậy làm $\mathrm{size}(y)$ giảm ít nhất một nửa, mà kích thước này lúc đầu nhiều nhất là $n$, nên $y$ nhận nhiều nhất $\log_2 n$ lần tính phí. Tổng cộng nhiều nhất là $2m(\log_2 n + 2) + n \log_2 n = O(m \log n)$, với $n \le m$.
:::

::: solution exr:dsu-halving-log-star
Chia đôi đường đi đổi nút cha của $x$ thành nút ông của nó, một tổ tiên của nút cha. Vậy các chứng minh của @prop:dsu-rank-properties và @lem:dsu-rank-count đúng mà không cần thay đổi. Một lần tìm đi qua các nút $v_0, v_1, \dots, v_t$, trong đó $v_t$ là gốc và $v_{i+1}$ là nút cha mới của $v_i$. Tính phí cho lần tìm gốc, nút cuối $v_{t-1}$, và mỗi $v_i$ có khối khác với khối của $v_{i+1}$. Hạng tăng dọc theo các nút được đi qua, nên lần tìm có nhiều nhất $\log^{*} n + 1$ lần tính phí. Mỗi $v_i$ khác có nút cha không phải là gốc. Nút cha mới của nó, nút ông cũ, có hạng lớn hơn nút cha cũ, và nó nằm trong khối của $v_i$. Vậy mỗi lần tính phí cho $v_i$ làm tăng hạng của nút cha của nó trong khối của nó. Như trong chứng minh của @thm:dsu-log-star, tổng cộng các nút nhận nhiều nhất $n \log^{*} n$ lần tính phí, và $m$ thao tác tốn $O(m \log^{*} n)$.
:::

::: solution exr:dsu-lca-distance
Cho $d(u)$ là độ dài của đường đi từ gốc tới $u$. Lần thăm tính $d(v) = d(u) + w(uv)$ cho mỗi con $v$ của $u$, trước Visit($v$). Khoảng cách giữa $u$ và $v$ là $d(u) + d(v) - 2 d(w)$ với tổ tiên chung thấp nhất $w$, vì đường đi từ $u$ tới $v$ đi lên tới $w$ rồi đi xuống lại. Vậy dòng 8 của @alg:dsu-offline-lca trả lời $d(u) + d(v) - 2 d(\mathrm{anc}(\mathrm{Find}(v)))$, đúng theo @thm:dsu-lca. Lần thăm tốn $O(n + q)$ bên ngoài rừng, và rừng tốn $O((n + q) \, \alpha(n))$. Lưu danh sách các cặp tại mỗi nút cùng với chỉ số của mỗi cặp, và ghi câu trả lời của cặp có chỉ số $i$ vào một ô $i$. Một cặp $\{u, u\}$ được liệt kê hai lần tại $u$, và cả hai lần $u$ đều đã xong, nên ô nhận cùng một giá trị hai lần. Một cặp $\{u, v\}$ với $u \neq v$ nhận giá trị của nó ở cuối lần thăm nút thứ hai của nó, và không nhận ở nút thứ nhất, nơi nút kia chưa xong. Một cặp có mặt hai lần trong danh sách có hai chỉ số và hai ô.
:::

::: solution exr:dsu-tarjan-ackermann
$A(1, 1) = 2$ và $A(1, x) = A(0, A(1, x - 1)) = 2 A(1, x - 1)$, nên $A(1, x) = 2^x$. $A(2, 1) = 2 = t(1)$ và $A(2, x) = A(1, A(2, x - 1)) = 2^{A(2, x - 1)}$, nên $A(2, x) = t(x)$. Khi đó $A(3, 2) = A(2, A(3, 1)) = A(2, 2) = 4$, $A(3, 3) = A(2, 4) = 65536$ và $A(3, 4) = A(2, 65536) = t(65536)$. Ngoài ra $A(4, 2) = A(3, A(4, 1)) = A(3, 2) = 4$ và $A(4, 3) = A(3, 4) = t(65536)$.
:::

::: solution exr:dsu-splitting
Tách đường đi chạy như sau: chừng nào $p(x) \neq x$, đặt $y = p(x)$, rồi $p(x) = p(p(x))$, rồi $x = y$. Mọi nút của đường đi đều được đi qua. Với một nút có nút cha không phải là gốc, $p(p(x)) \neq p(x)$, nên nút cha của nó thay đổi. Con của gốc giữ gốc, và gốc giữ chính nó. Một nút cha mới là tổ tiên của nút cha cũ, nên các tính chất của hạng vẫn đúng. Tính phí cho lần tìm gốc, con của gốc, và mỗi nút có nút cha nằm trong một khối khác: nhiều nhất $\log^{*} n + 1$ lần tính phí. Mỗi nút $x$ khác nhận nút ông làm nút cha mới, có hạng lớn hơn nút cha cũ, trong khối của $x$. Như trong chứng minh của @thm:dsu-log-star, điều này cho nhiều nhất $n \log^{*} n$ lần tính phí cho các nút, và tổng cộng $O(m \log^{*} n)$.
:::

::: solution exr:dsu-blocks
1. Như trong chứng minh của @thm:dsu-log-star, tính phí cho mỗi lần tìm gốc của nó, con của gốc, và mỗi nút có nút cha nằm trong một khối khác. Các hạng trên một đường đi nhiều nhất là $\log_2 n$ và tăng dần, nên mỗi lần tìm có nhiều nhất $J + 1$ lần tính phí, và nhiều nhất $2m$ lần tìm có nhiều nhất $2m(J + 1)$. Một nút trong khối 0 nhận nhiều nhất $b_0$ lần tính phí. Một nút trong khối $j \geq 1$ nhận ít hơn $b_j$ lần tính phí, và khối đó chứa ít hơn $\sum_{r > b_{j-1}} n/2^r = n / 2^{b_{j-1}}$ nút. Cộng lại trên các khối.
2. Với $b_0 = 1$ và $b_j = 2^{b_{j-1}} = t(j)$, mỗi số hạng $b_j / 2^{b_{j-1}}$ bằng 1, và $J \le \log^{*} n$. Cận là $O(m \log^{*} n)$. Với $b_j = 2^{2^j}$, các số hạng là $1$, $1$ và sau đó $2^{2^j - 2^{2^{j-1}}} \le 2^{-j}$ với $j \geq 3$, nên tổng nhiều nhất là 5. Số khối tới $\log_2 n$ nhiều nhất là $\log_2 \log_2 \log_2 n + 2$. Cận là $O(m \log \log \log n)$.
3. Khi đó số hạng $b_j / 2^{b_{j-1}}$ là $2^{2^{b_{j-1}} - b_{j-1}}$, nên số lần tính phí cho các nút của một khối lớn hơn $n$ rất nhiều. Tháp là tốc độ tăng nhanh nhất mà với nó các nút của mỗi khối nhận $O(n)$ lần tính phí, và tốc độ tăng chậm hơn cho nhiều khối hơn.
:::

::: solution exr:dsu-ackermann-phi
$\varphi(a, b, 1) = \varphi(a, \varphi(a, b - 1, 1), 0) = a + \varphi(a, b - 1, 1)$ với $\varphi(a, 0, 1) = 0$, nên $\varphi(a, b, 1) = ab$. Khi đó $\varphi(a, b, 2) = a \, \varphi(a, b - 1, 2)$ với $\varphi(a, 0, 2) = 1$, nên nó bằng $a^b$. Và $\varphi(a, b, 3) = a^{\varphi(a, b - 1, 3)}$ với $\varphi(a, 0, 3) = a$, một tháp gồm $b + 1$ bản sao của $a$. Với $a = 2$, $\varphi(2, b, 3) = t(b + 1)$. Vậy $\varphi(2, 1, 4) = \varphi(2, \varphi(2, 0, 4), 3) = \varphi(2, 2, 3) = t(3) = 16$, và $\varphi(2, 2, 4) = \varphi(2, 16, 3) = t(17)$.
:::

::: solution exr:dsu-top-down
1. Cho $x$ có hạng nhỏ hơn $s$ và không bị tính phí cho lần tìm. Khi đó nút cha của nó không phải là gốc và có hạng nhỏ hơn $s$. Phép nén làm tăng hạng của nút cha của $x$, hạng này vẫn nhỏ hơn $s$ chừng nào $x$ còn bị tính phí. Vậy $x$ nhận nhiều nhất $s$ lần tính phí.
2. Theo @lem:dsu-rank-count, số nút có hạng ít nhất $s$ nhiều nhất là $\sum_{r \geq s} n/2^r < n/2^{s-1}$. Mỗi lần tính phí cho một nút như vậy làm tăng hạng của nút cha của nó, hạng này nhiều nhất là $R$, nên mỗi nút nhận nhiều nhất $R$ lần tính phí.
3. Các lần tìm nhận nhiều nhất $3 \cdot 2m$ lần tính phí, các nút thấp nhiều nhất $ns$, và các nút cao nhiều nhất $nR/2^{s-1} \le 2n$, vì $2^{s-1} \geq R/2$. Tổng cộng là $6m + n \lceil \log_2 R \rceil + 2n = O(m \log \log n)$.
:::

::: solution exr:dsu-percolation-compute
Một lần chạy với 1,000 lần thử cho mỗi $L$ cho các giá trị sau:

| $L$ | trung bình | độ lệch chuẩn |
|---:|---:|---:|
| 16 | 0.5885 | 0.0571 |
| 32 | 0.5942 | 0.0350 |
| 64 | 0.5923 | 0.0211 |
| 128 | 0.5930 | 0.0138 |

Các trung bình nằm trong khoảng 0.005 quanh $p_c \approx 0.5927$. Sai số chuẩn của trung bình của 1,000 lần thử là độ lệch chia cho $\sqrt{1000} \approx 31.6$, nên các chênh lệch với $L \geq 32$ nằm trong hai sai số chuẩn. Độ lệch giảm theo một thừa số gần 0.6 khi $L$ tăng gấp đôi, nên một lưới lớn hơn cho một ngưỡng sắc nét hơn.
:::
