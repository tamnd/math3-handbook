---
title: "Bài tập"
source: content/D12-algorithms/04-data-structures/exercises.md
source_hash: "ecb1659d"
translator: agent
reviewed_by: ""
---

::: exercise exr:dst-bst-hand {level=1}
Chèn $41, 20, 65, 11, 29, 50, 91, 32, 72, 99$ theo thứ tự này vào một cây tìm kiếm nhị phân rỗng. Vẽ cây và cho chiều cao của nó. Sau đó xóa 20 rồi xóa 41 bằng @alg:dst-bst-delete, và vẽ cây sau mỗi lần xóa.
:::

::: exercise exr:dst-rotations {level=1}
Chèn $1, 2, 3, 4, 5$ theo thứ tự này vào một cây tìm kiếm thông thường. Biến nó thành một cây có chiều cao 2 với ít phép quay nhất có thể. Chứng minh rằng một phép quay hạ chiều cao của một cây nhiều nhất 1, nên số phép quay của bạn là nhỏ nhất.
:::

::: exercise exr:dst-hash-hand {level=1}
Chèn $12, 44, 13, 88, 23, 94, 11, 39, 20$ theo thứ tự này vào một bảng gồm $m = 11$ ô với $h(k) = k \bmod 11$, một lần với nối chuỗi và một lần với dò tuyến tính. Vẽ cả hai bảng, và đếm số lần dò của mỗi lần chèn với dò tuyến tính.
:::

::: exercise exr:dst-successor {level=2}
Giả sử mỗi nút của một cây tìm kiếm lưu một liên kết tới nút cha của nó. Viết Successor($x$) và chứng minh rằng nó trả về nút có khóa lớn hơn liền sau trong $O(h)$ bước. Sau đó chứng minh rằng một lần đi từ giá trị nhỏ nhất với $n - 1$ lần gọi Successor chỉ tốn tổng cộng $O(n)$ bước.
:::

::: exercise exr:dst-catalan {level=2}
Chứng minh rằng các cây tìm kiếm nhị phân trên các khóa $1, \dots, n$ tương ứng một đối một với các cây nhị phân có $n$ nút. Suy ra từ @prop:tree-binary-count rằng có $C_n = \frac{1}{n+1}\binom{2n}{n}$ cây như vậy. Với $n = 3$, liệt kê năm cây và đếm số thứ tự chèn cho mỗi cây.
:::

::: exercise exr:dst-d-ary {level=2}
Trong một đống min $d$-phân, các con của vị trí $i$ là $di + 1, \dots, di + d$.

1. Cho nút cha của $i$, và chứng minh rằng chiều cao nhỏ hơn $\log_d((d - 1)n + 1)$.
2. Chứng minh rằng DecreaseKey làm $O(\log_d n)$ phép so sánh và ExtractMin làm $O(d \log_d n)$.
3. Chứng minh rằng thuật toán Dijkstra với $d = \max(2, \lceil m/n \rceil)$ chạy trong $O(m \log_d n)$ bước, tức là $O(m)$ khi $m \ge n^{1 + \varepsilon}$ với một $\varepsilon > 0$ cố định.
:::

::: exercise exr:dst-avl-sorted {level=2}
Chèn $1, 2, \dots, 7$ theo thứ tự này vào một cây AVL rỗng bằng @alg:dst-avl-insert. Vẽ cây sau mỗi phép quay. Ở cuối bạn được cây nào, và đã làm bao nhiêu phép quay?
:::

::: exercise exr:dst-empty-slots {level=2}
Chèn $n$ khóa vào một bảng gồm $m$ ô, mỗi khóa vào một ô ngẫu nhiên đều, một cách độc lập. Chứng minh rằng số ô rỗng kỳ vọng là $m(1 - 1/m)^n$, gần với $m e^{-\alpha}$. Tìm số ô kỳ vọng có đúng một khóa. Trong @fig:dst-chaining, điều này dự đoán bao nhiêu ô rỗng?
:::

::: exercise exr:dst-avl-height {level=3}
Chứng minh @thm:dst-avl-height mà không dùng công thức Binet, như trong @sec:dst-lean. Chứng minh $\phi^k \le F_{k+2}$ với $k \ge 0$ bằng quy nạp, dùng $\phi^2 = \phi + 1$, và suy ra rằng một cây AVL có $n$ nút có chiều cao $h \le \log_\phi(n + 1) - 1$. So sánh cận này với cận của định lý khi $n = 10^6$.
:::

::: exercise exr:dst-red-black-height {level=3}
Chứng minh rằng cây con dưới mỗi nút $x$ của một cây đỏ đen có ít nhất $2^{\mathrm{bh}(x)} - 1$ nút trong, bằng quy nạp theo chiều cao của $x$. Điều này hoàn tất chứng minh của @thm:dst-red-black-height. Sau đó chứng minh rằng một cây đỏ đen có chiều cao đen $b$ tại gốc có nhiều nhất $4^b - 1$ nút trong.
:::

::: exercise exr:dst-ax-mod-p {level=3}
Bỏ $b$ khỏi họ của @thm:dst-universal: đặt $h_a(x) = (ax \bmod p) \bmod m$ với $a \in \{1, \dots, p - 1\}$. Chứng minh rằng họ này không phải lúc nào cũng phổ quát: tìm một số nguyên tố $p$, một kích thước $m$ và các khóa $x \ne y$ với $\Pr[h_a(x) = h_a(y)] > 1/m$. Sau đó chứng minh rằng xác suất này nhiều nhất là $2/m$ với mọi $x \ne y$.
:::

::: exercise exr:dst-longest-chain {level=3}
Chèn $n$ khóa vào một bảng gồm $n$ ô với nối chuỗi, mỗi khóa vào một ô ngẫu nhiên đều, một cách độc lập. Chứng minh rằng một ô cố định nhận ít nhất $k$ khóa với xác suất nhiều nhất $1/k!$. Suy ra rằng chuỗi dài nhất có độ dài $O(\log n / \log \log n)$ với xác suất ít nhất $1 - 1/n$, và độ dài kỳ vọng của nó là $O(\log n / \log \log n)$.
:::

::: exercise exr:dst-treap {level=3}
Một [treap]{.idx} cho mỗi khóa một độ ưu tiên ngẫu nhiên độc lập, phân phối đều trên $[0, 1]$. Nó là một cây tìm kiếm nhị phân theo các khóa và là một đống theo các độ ưu tiên: mỗi nút có độ ưu tiên nhỏ hơn các con của nó.

1. Chứng minh rằng với các độ ưu tiên phân biệt, có đúng một treap, là cây tìm kiếm được dựng bằng cách chèn các khóa theo thứ tự tăng dần của độ ưu tiên.
2. Suy ra rằng khóa $i$ trong $1, \dots, n$ có độ sâu kỳ vọng $H_i + H_{n-i+1} - 2$.
3. Chỉ ra cách chèn vào một treap bằng các phép quay, và tại sao hình dạng vẫn ngẫu nhiên.
:::

::: exercise exr:dst-avl-paper {level=4 source=adelson1962}
Adelson-Velsky và Landis giới thiệu các cây của họ năm 1962 [@adelson1962]. Đọc bài báo của họ, và so sánh phương pháp chèn của họ với @alg:dst-avl-insert. Sau đó gọi $T_h$ là cây AVL nhỏ nhất có chiều cao $h$ được dựng như trong @fig:dst-avl-fibonacci, với cây con cao hơn ở bên trái. Chứng minh rằng việc xóa khóa lớn nhất của nó làm $\lfloor h/2 \rfloor$ phép quay, nên một lần xóa có thể cần $\Theta(\log n)$ phép quay.
:::

::: exercise exr:dst-carter-wegman {level=4 source=carter1979}
Carter và Wegman [@carter1979] cũng băm các khóa $b$ bit thành $\ell$ bit bằng một ma trận ngẫu nhiên $M$ cỡ $\ell \times b$ trên trường hai phần tử. Họ đặt $h_M(x) = Mx$, trong đó $x$ là vectơ các bit của khóa.

1. Chứng minh rằng họ này là phổ quát với $m = 2^\ell$. (Với $x \ne y$, biến cố $h_M(x) = h_M(y)$ là $M(x - y) = 0$.)
2. Chứng minh rằng $h_M(x)$ là phép hoặc loại trừ của các cột của $M$ tại các bit 1 của $x$, và so sánh chi phí của nó với họ của @thm:dst-universal.
3. Đọc cách bài báo chặn chi phí kỳ vọng của một dãy thao tác với một họ phổ quát bất kỳ.
:::

::: exercise exr:dst-b-tree {level=4 source=bayer1972}
Bayer và McCreight [@bayer1972] đã phân tích cây B cho các chỉ mục trên đĩa.

1. Chèn các khóa $1, 2, \dots, 10$ theo thứ tự này vào một cây B rỗng với $t = 2$, tách các nút đầy trên đường đi xuống, và vẽ cây sau mỗi lần tách.
2. Chứng minh rằng một cây B với $t \ge 2$ và $n$ khóa có ít nhất $\log_{2t}(n + 1) - 1$ mức dưới gốc.
3. Một khối chứa 4096 byte, và một khóa cùng con trỏ của nó chiếm 16 byte. Chọn $t$, và chặn số khối mà một phép tìm kiếm trong $10^{10}$ khóa phải đọc.
:::

::: exercise exr:dst-splay {level=4 source=sleator1985}
Một [cây splay]{.idx} [@sleator1985] đưa mỗi nút mà nó tìm thấy lên gốc bằng các phép quay theo cặp. Gọi $s(x)$ là số nút trong cây con của $x$, đặt $r(x) = \log_2 s(x)$, và lấy thế năng $\Phi = \sum_x r(x)$ của @def:amz-potential.

1. Đọc ba trường hợp của một bước splay: zig, zig-zig và zig-zag. Chứng minh rằng bước zig-zig tại $x$ có nút cha $y$ và nút ông $z$ có chi phí khấu hao nhiều nhất $3(r'(x) - r(x))$, trong đó $r'$ là hạng sau bước đó. (Dùng $\log_2 a + \log_2 b \le 2 \log_2(a + b) - 2$.)
2. Suy ra rằng một lần splay tại $x$ có chi phí khấu hao nhiều nhất $3(r(\text{gốc}) - r(x)) + 1 = O(\log n)$.
3. So sánh với @exr:amz-splay-path, nơi các phép quay đơn thất bại.
:::

::: exercise exr:dst-random-depth-compute {level=2 compute=true}
Chèn các hoán vị ngẫu nhiên của $1, \dots, n$ vào một cây tìm kiếm thông thường với $n = 10, 10^2, \dots, 10^5$, và tính độ sâu trung bình của các nút, lấy trung bình trên nhiều hoán vị. So sánh nó với $2(1 + 1/n)H_n - 4$ của @prop:dst-random-bst-depth và với $2 \ln n$. Chứng minh rằng hiệu với $2 \ln n$ tiến tới $2\gamma - 4$, trong đó $H_n = \ln n + \gamma + o(1)$.
:::
