---
title: Phân hoạch phẳng và cách lát hình thoi
source: content/D2-combinatorics/02-lgv/04-lgv-plane-partitions.md
source_hash: "4fc1c4a8"
translator: agent
reviewed_by: ""
---

Một phân hoạch của D1 là một dãy số giảm không ngặt. Một phân hoạch phẳng là một bảng số giảm không ngặt. Mục này đếm các phân hoạch phẳng nằm vừa trong một hộp. Chúng có ba bộ mặt: các chồng khối lập phương, các cách lát một lục giác bằng hình thoi, và các họ đường đi trên lưới không gặp nhau. Các đường đi biến phép đếm thành một định thức.

## Phân hoạch phẳng trong một hộp

::: definition def:lgv-plane-partition (Phân hoạch phẳng)
Cho $a, b, c \ge 1$. Một **phân hoạch phẳng** trong hộp $a \times b \times c$ là một bảng $a \times b$ $\pi = (\pi_{ij})$ gồm các số nguyên với $0 \le \pi_{ij} \le c$, giảm không ngặt dọc theo mỗi hàng và xuống theo mỗi cột: $\pi_{ij} \ge \pi_{i,j+1}$ và $\pi_{ij} \ge \pi_{i+1,j}$. Ta viết $\operatorname{PP}(a, b, c)$ cho số các phân hoạch như vậy.
:::

::: lean def:lgv-plane-partition
:::

Mỗi hàng của $\pi$ là một phân hoạch có nhiều nhất $b$ phần, mỗi phần nhiều nhất là $c$, như trong @def:integer-partition, nếu ta bỏ đi các số không. Vậy với $a = 1$, số đếm là số các phân hoạch như vậy, $\operatorname{PP}(1, b, c) = \binom{b + c}{b}$ (@exr:lgv-one-row). Bảng
$$ \pi = \begin{pmatrix} 2 & 2 & 1 \\ 2 & 1 & 0 \end{pmatrix} $$
là một phân hoạch phẳng trong hộp $2 \times 3 \times 2$. Đặt $\pi_{ij}$ khối lập phương đơn vị lên ô vuông $(i, j)$ của đáy hộp, như trong @fig:lgv-cubes. Các điều kiện nói rằng các khối lập phương được đẩy vào góc phía sau: cùng với mỗi khối, chồng khối chứa các khối nằm phía sau nó, bên trái nó và bên dưới nó.

::: figure fig:lgv-cubes {fig=d2-lgv-cubes width=0.8}
Phân hoạch phẳng $\pi$ dưới dạng một chồng tám khối lập phương trong góc của hộp $2 \times 3 \times 2$. Các hàng của $\pi$ chạy dọc theo một trục của đáy hộp và các cột dọc theo trục kia, và $\pi_{ij}$ là chiều cao của chồng khối trên ô vuông $(i, j)$. Các mặt theo ba hướng được tô màu khác nhau.
:::

Hình này cho thấy một tính đối xứng mà bảng số che giấu. Một tập khối lập phương trong hộp là một chồng khối loại này đúng khi, cùng với mỗi khối, nó chứa mọi khối có các tọa độ nhỏ hơn hoặc bằng. Điều kiện đó đối xử với ba trục như nhau, nên $\operatorname{PP}(a, b, c)$ không đổi khi ta hoán vị $a$, $b$ và $c$.

## Cách lát hình thoi

Vẽ chồng khối lên mặt phẳng như mắt nhìn thấy nó từ rất xa theo hướng $(1, 1, 1)$. Cho $e_1$, $e_2$ và $e_3$ là ba vectơ đơn vị trên mặt phẳng, đôi một tạo góc $120°$, với $e_3$ hướng lên trên. Gửi điểm $(x, y, z)$ của không gian tới $x e_1 + y e_2 + z e_3$. Hộp đi tới một lục giác $H(a, b, c)$ có các góc $120°$ và các cạnh $a$, $b$, $c$, $a$, $b$, $c$. Mỗi ô vuông đơn vị trong không gian song song với hai trong ba trục đi tới một hình thoi có các cạnh bằng 1 và các góc $60°$ và $120°$. Một hình thoi như vậy gọi là một [hình thoi đơn vị]{.idx}.

::: definition def:lgv-lozenge-tiling (Cách lát hình thoi)
Các đường thẳng trên mặt phẳng song song với $e_1$, $e_2$ và $e_3$ đi qua các điểm $u e_1 + v e_2$ với $u, v \in \mathbb{Z}$ cắt mặt phẳng thành các tam giác đơn vị. Một hình thoi đơn vị là hợp của hai tam giác đơn vị có một cạnh chung. Một cách **lát hình thoi** một miền là một tập các hình thoi đơn vị phủ kín miền đó và không có điểm trong chung.
:::

::: lean def:lgv-lozenge-tiling
:::

Một hình thoi đơn vị có các cạnh song song với hai trong ba vectơ, nên có ba loại hình thoi. Để ý rằng $e_1 + e_2 + e_3 = 0$. Vậy đường chéo ngắn của một hình thoi song song với vectơ thứ ba, và mỗi tam giác đơn vị có một cạnh theo mỗi hướng trong ba hướng. Từ hướng $(1, 1, 1)$, mắt nhìn thấy đỉnh của mỗi chồng khối và các mặt hướng theo $+x$ và theo $+y$. Ở chỗ không có khối nào, nó nhìn thấy đáy hộp và hai thành phía sau. Các mặt này tạo thành một cách lát hình thoi của $H(a, b, c)$, như trong @fig:lgv-lozenges. Có $ab$ mặt đỉnh, $bc$ mặt hướng theo $+x$ và $ca$ mặt hướng theo $+y$.

::: figure fig:lgv-lozenges {fig=d2-lgv-lozenges width=0.62}
Phân hoạch phẳng $\pi$ dưới dạng một cách lát hình thoi của lục giác $H(2, 3, 2)$, với các hình thoi mỗi loại được tô màu khác nhau. Các mặt đỉnh của các chồng khối và đáy hộp cho các hình thoi cùng một màu.
:::

## Họ đường đi

Các đường đi đến từ một bổ đề về hai đường đi trên lưới nằm cạnh nhau. Với một đường đi trên lưới, độ cao của các bước E của nó là tọa độ $y$ của các bước này, theo thứ tự.

::: lemma lem:lgv-side-by-side (Các đường đi nằm cạnh nhau) {lean="none: needs planar lattice-path geometry"}
Cho $L$ là một đường đi trên lưới từ $(x_0, y_0)$ có các bước E nằm ở các độ cao $h_1 \le \dots \le h_r$. Cho $L'$ là một đường đi trên lưới từ $(x_0 + 1, y'_0)$ với $y'_0 \le y_0$, có các bước E nằm ở các độ cao $h'_1 \le \dots \le h'_{r'}$ với $r' \ge r$. Khi đó $L$ và $L'$ không gặp nhau khi và chỉ khi $h'_t < h_t$ với $t = 1, \dots, r$. Trong trường hợp này, tại mỗi độ cao mà cả hai đường đi đạt tới, mọi điểm của $L'$ nằm bên phải mọi điểm của $L$.
:::

::: proof
Tại một độ cao $h$ mà nó đạt tới, $L$ có các điểm $(x, h)$ với $x_0 + \lvert \{ t : h_t < h \} \rvert \le x \le x_0 + \lvert \{ t : h_t \le h \} \rvert$, và $L'$ cũng vậy với $x_0 + 1$ và các $h'_t$.

Giả sử $h'_t < h_t$ với mọi $t \le r$. Mỗi $t$ với $h_t \le h$ có $h'_t < h$. Vậy giá trị $x$ nhỏ nhất của $L'$ tại độ cao $h$ ít nhất là $x_0 + 1 + \lvert \{ t : h_t \le h \} \rvert$, lớn hơn giá trị $x$ lớn nhất của $L$ đúng một đơn vị. Vậy các điểm của $L'$ nằm bên phải, và các đường đi không gặp nhau.

Giả sử ngược lại rằng $h'_t \ge h_t$ với một $t \le r$ nào đó, và lấy $t$ nhỏ nhất như vậy. Đặt $h = h_t$. Cả hai đường đi đều đạt tới độ cao $h$, vì $y'_0 \le y_0 \le h \le h'_t$. Với $s < t$ ta có $h'_s < h_s \le h$, và $h'_s \ge h'_t \ge h$ với $s \ge t$. Vậy giá trị $x$ nhỏ nhất của $L'$ tại độ cao $h$ là $x_0 + 1 + (t - 1) = x_0 + t$. Các bước E của $L$ tại các độ cao $h_1, \dots, h_t$ đều nhiều nhất là $h$, nên giá trị $x$ lớn nhất của $L$ ở đó ít nhất là $x_0 + t$, và giá trị $x$ nhỏ nhất của nó nhiều nhất là $x_0 + t - 1$. Vậy điểm $(x_0 + t, h)$ nằm trên cả hai đường đi.
:::

::: proposition prop:lgv-plane-partition-tiling (Ba bức tranh của một phân hoạch phẳng) {lean="none: three bijections, long"}
Với $i = 1, \dots, a$, đặt $A_i = (i, -i)$ và $B_i = (i + b, c - i)$. Có các song ánh giữa các phân hoạch phẳng trong hộp $a \times b \times c$, các cách lát hình thoi của $H(a, b, c)$, và các danh sách đường đi trên lưới $L_i$ từ $A_i$ tới $B_i$, $i = 1, \dots, a$, không gặp nhau.
:::

::: proof
*Phân hoạch phẳng và đường đi.* Gửi hàng $i$ của $\pi$ tới đường đi $L_i$ từ $A_i$ có các bước E nằm ở các độ cao $\pi_{ib} - i \le \pi_{i,b-1} - i \le \dots \le \pi_{i1} - i$. Các độ cao này nằm giữa $-i$ và $c - i$, nên $L_i$ có $b$ bước E và $c$ bước N, và nó kết thúc tại $B_i$. Mỗi danh sách các hàng giảm không ngặt với các phần tử trong $\{0, \dots, c\}$ cho một danh sách đường đi từ các $A_i$ tới các $B_i$, và ngược lại. Áp dụng @lem:lgv-side-by-side cho $L = L_i$ và $L' = L_{i+1}$, đường đi bắt đầu tại $A_i + (1, -1)$. Điều kiện $h'_t < h_t$ trở thành $\pi_{i+1,j} - i - 1 < \pi_{ij} - i$, tức là $\pi_{i+1,j} \le \pi_{ij}$. Vậy $L_i$ và $L_{i+1}$ không gặp nhau đúng khi các hàng $i$ và $i + 1$ thỏa mãn điều kiện trên các cột. Đường đi $L_i$ đạt tới các độ cao từ $-i$ tới $c - i$, nên một độ cao mà $L_i$ và $L_j$ đạt tới, $i < j$, cũng được mọi đường đi nằm giữa chúng đạt tới. Nếu mọi cặp kề nhau $L_i$, $L_{i+1}$ tránh nhau, thì tại mỗi độ cao như vậy các đường đi nằm từ trái sang phải theo thứ tự $L_i, L_{i+1}, \dots, L_j$, nên không có hai đường đi nào gặp nhau.

*Cách lát và đường đi.* Gọi một hình thoi có một cạnh song song với $e_1$ là một hình thoi loại thứ nhất hay loại thứ hai: các cạnh của nó song song với $e_1, e_2$ hay với $e_1, e_3$. Nó có hai cạnh song song với $e_1$, một cạnh trên và một cạnh dưới. Lấy một cạnh song song với $e_1$ nằm trong $H(a, b, c)$. Tam giác đơn vị nằm dưới nó không có cạnh nào khác song song với $e_1$. Vậy trong một cách lát, tam giác đó nằm trong một hình thoi loại thứ ba vắt qua cạnh này, hoặc trong một hình thoi loại thứ nhất hay thứ hai nhận cạnh này làm cạnh trên. Điều tương tự đúng với tam giác nằm trên cạnh. Do đó hoặc cạnh này là đường chéo ngắn của một hình thoi loại thứ ba, hoặc nó là cạnh dưới của một hình thoi thuộc hai loại đầu và là cạnh trên của một hình thoi khác. Một cạnh nằm trên hai cạnh độ dài $a$ của lục giác chỉ có một tam giác ở bên trong, nên nó luôn thuộc dạng thứ hai.

Vậy một chuỗi hình thoi thuộc hai loại đầu đi xuống từ mỗi cạnh trên cạnh phía trên có độ dài $a$. Mỗi hình thoi của chuỗi dẫn từ cạnh trên tới cạnh dưới của nó, và chuỗi kết thúc trên cạnh phía dưới có độ dài $a$. Đi qua một hình thoi loại thứ nhất dịch cạnh đi $e_2$, và qua một hình thoi loại thứ hai dịch cạnh đi $-e_3$. Viết đầu mút trái của một cạnh dưới dạng $p_0 + u e_2 - v e_3$ với các số nguyên $u$ và $v$, với một điểm cố định $p_0$. Khi đó chuỗi là một đường đi trên lưới theo các tọa độ $(u, v)$, với E cho loại thứ nhất và N cho loại thứ hai. Với $p_0$ thích hợp, các cạnh của cạnh phía trên, đếm từ đầu thấp của nó, nằm tại $A_1, \dots, A_a$, và các cạnh của cạnh phía dưới nằm tại $B_1, \dots, B_a$. Hai chuỗi không có cạnh chung, nên các đường đi không gặp nhau.

Ngược lại, lấy các đường đi $L_1, \dots, L_a$ không gặp nhau, và đặt các hình thoi thuộc hai loại đầu dọc theo chúng. Hai hình thoi như vậy không thể chồng lên nhau, vì một tam giác chung sẽ đặt cạnh song song với $e_1$ của nó lên cả hai chuỗi. Mọi tam giác đơn vị khác của $H(a, b, c)$ có cạnh song song với $e_1$ nằm ngoài các đường đi, nên cạnh này không nằm trên biên. Vậy tam giác ghép với tam giác kề nó qua cạnh này thành một hình thoi loại thứ ba, và đây là cách duy nhất để hoàn thành cách lát. Vậy các cách lát và các họ đường đi xác định lẫn nhau.
:::

@fig:lgv-lozenge-paths cho thấy hai chuỗi của cách lát trong @fig:lgv-lozenges. Chuỗi $k$ chạy trong lớp $k - 1 \le x \le k$ của hộp. Nó đi theo dáng của hàng $k$ của $\pi$, với một mặt đỉnh cho mỗi phần tử của hàng và một mặt bên cho mỗi bước đi xuống.

::: figure fig:lgv-lozenge-paths {fig=d2-lgv-lozenge-paths width=0.62}
Cách lát của @fig:lgv-lozenges cùng với hai chuỗi hình thoi của nó, được tô màu. Mỗi chuỗi bắt đầu tại một cạnh của cạnh phía trên bên phải, đi qua ba mặt đỉnh và hai mặt bên, và kết thúc trên cạnh phía dưới bên trái.
:::

## Công thức của MacMahon

::: theorem thm:lgv-macmahon-box (Công thức hộp của MacMahon) {lean="none: rests on LGV and a determinant evaluation"}
Với $a, b, c \ge 1$,
$$ \operatorname{PP}(a, b, c) = \det \left( \binom{b + c}{b - i + j} \right)_{i,j=1}^{a} = \prod_{i=1}^{a} \prod_{j=1}^{b} \prod_{k=1}^{c} \frac{i + j + k - 1}{i + j + k - 2} . $$ {#eq:lgv-macmahon}
:::

::: proof
Các điểm $A_1, \dots, A_a$ ở thứ tự đông nam, và $B_1, \dots, B_a$ cũng vậy. Một đường đi từ $A_i$ tới $B_j$ có $b - i + j$ bước E và $c + i - j$ bước N, nên theo @eq:lgv-lattice-count ma trận đường đi là ma trận trong @eq:lgv-macmahon. Theo @prop:lgv-plane-partition-tiling, @lem:lgv-crossing và @thm:lgv-noncrossing-count, định thức đếm các phân hoạch phẳng.

Ta chứng minh công thức tích với $a = 1$ và để trường hợp $a = 2$ cho @exr:lgv-macmahon-two. Với $a = 1$, tích theo $k$ rút gọn liên tiếp: $\prod_{k=1}^{c} \frac{j + k}{j + k - 1} = \frac{j + c}{j}$. Khi đó $\prod_{j=1}^{b} \frac{j + c}{j} = \binom{b + c}{b}$, chính là định thức của ma trận $1 \times 1$.

Tích không đổi khi ta hoán vị $a$, $b$ và $c$, và $\operatorname{PP}(a, b, c)$ cũng vậy. Vậy các trường hợp $a = 1$ và $a = 2$ cũng cho các trường hợp $c = 1$ và $c = 2$.
:::

Công thức tích với mọi $a$ cần một phép tính định thức dài hơn, và ta không trình bày nó ở đây; xem [@stanley1999, Chapter 7]. Phép kiểm thử `TestBox` đối chiếu ba số của @eq:lgv-macmahon với nhau với mọi $a, b, c \le 5$. Phép đếm các phân hoạch phẳng ở đó chạy qua các hàng có thể có, và tích được tính chính xác bằng số hữu tỉ:

```go file=examples/D2/lgv/box.go region=macmahon
p := big.NewRat(1, 1)
for i := 1; i <= a; i++ {
    for j := 1; j <= b; j++ {
        for k := 1; k <= c; k++ {
            p.Mul(p, big.NewRat(int64(i+j+k-1), int64(i+j+k-2)))
        }
    }
}
```

::: corollary cor:lgv-tilings-of-hexagon (Các cách lát một lục giác) {lean="none: rests on MacMahon"}
Số cách lát hình thoi của $H(a, b, c)$ là tích trong @eq:lgv-macmahon. Đặc biệt, $H(1, 1, 1)$ có 2 cách lát, $H(2, 2, 2)$ có 20 và $H(3, 3, 3)$ có 980.
:::

::: proof
Khẳng định thứ nhất là @prop:lgv-plane-partition-tiling cùng với @thm:lgv-macmahon-box. Với $a = b = c = n$ tích là $\prod_{i,j,k=1}^{n} \frac{i + j + k - 1}{i + j + k - 2}$, cho 2, 20 và 980 với $n = 1, 2, 3$.
:::

Hai cách lát của $H(1, 1, 1)$ là lục giác nhìn như một khối lập phương và như một góc trống. Định thức cũng cho các số này trong vài dòng: với $a = b = c = 2$ nó là $\binom{4}{2}^2 - \binom{4}{1}\binom{4}{3} = 36 - 16 = 20$.

::: check chk:lgv-plane-partitions
1. Liệt kê sáu phân hoạch phẳng trong hộp $2 \times 2 \times 1$ và kiểm tra $\operatorname{PP}(2, 2, 1) = \det \begin{pmatrix} 3 & 1 \\ 3 & 3 \end{pmatrix}$.
2. Tìm hai đường đi của phân hoạch phẳng $\pi$ trong @fig:lgv-cubes, từ $A_1 = (1, -1)$ và $A_2 = (2, -2)$.
:::
