---
title: "Một dấu làm nên khác biệt"
source: content/D14-computational-complexity/07-counting-complexity/01-shrp-opening.md
source_hash: "c1079672"
translator: agent
reviewed_by: ""
---

## Một tổng theo các hoán vị

Định thức của một ma trận $n \times n$ là một tổng gồm $n!$ tích có dấu (@thm:det-formula). Bỏ các dấu đi, ta được một hàm khác.

::: definition def:shrp-permanent (Vĩnh thức) {lean="none: Mathlib có vĩnh thức của ma trận, nhưng chưa có mối liên hệ của vĩnh thức với các cặp ghép hoàn hảo và các phủ chu trình"}
[[matrix-permanent|**Vĩnh thức của ma trận**]] $M = (m_{ij})$ có $n$ hàng và $n$ cột là
$$ \operatorname{perm} M = \sum_{\sigma} m_{1 \sigma(1)} \, m_{2 \sigma(2)} \cdots m_{n \sigma(n)} , $$ {#eq:shrp-permanent}
trong đó $\sigma$ chạy qua mọi hoán vị của $\{1, \dots, n\}$. Với $n = 0$, vĩnh thức là $1$.
:::

::: example ex:shrp-ones (Các số một, có và không có đường chéo)
Nếu mọi phần tử đều là $1$, thì mỗi hoán vị cho $1$. Vậy ma trận $5 \times 5$ gồm toàn số một có vĩnh thức là $5! = 120$. Định thức của ma trận này là $0$, vì có hai hàng bằng nhau.

Bây giờ đặt $0$ vào đường chéo. Khi đó một hoán vị chỉ được tính nếu $\sigma(i) \neq i$ với mọi $i$. Với $n = 5$ có $44$ hoán vị như vậy. Với $n = 8$ có $14\,833$ hoán vị.
:::

Cho $G$ là một đồ thị hai phía với các đỉnh $x_1, \dots, x_n$ ở một phía và $y_1, \dots, y_n$ ở phía kia. Ma trận của $G$ có $m_{ij} = 1$ nếu $x_i y_j$ là một cạnh, và $m_{ij} = 0$ trong trường hợp còn lại. Một cặp ghép hoàn hảo (@def:perfect-matching) chọn một bạn ghép $y_{\sigma(i)}$ cho mỗi $x_i$, và $\sigma$ là một hoán vị. Tích trong @eq:shrp-permanent là $1$ nếu mọi cặp này đều là cạnh, và là $0$ trong trường hợp còn lại. Vậy vĩnh thức của ma trận là số cặp ghép hoàn hảo của $G$. Trong @fig:shrp-matchings, ma trận là
$$ M = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix} , \qquad \operatorname{perm} M = 3 , \qquad \det M = 1 . $$ {#eq:shrp-three}
Các cặp ghép với $\sigma = 2, 3, 1$ và $\sigma = 3, 1, 2$ có dấu $+1$ trong định thức, còn cặp ghép với $\sigma = 1, 3, 2$ có dấu $-1$.

## Phủ chu trình

Một ma trận vuông cũng là một đồ thị có hướng có trọng số: các đỉnh là $1, \dots, n$, và cung từ $i$ tới $j$ có trọng số $m_{ij}$. Khuyên được phép có mặt, và một phần tử $0$ nghĩa là không có cung nào. Nếu có nhiều cung từ $i$ tới $j$, thì $m_{ij}$ là tổng các trọng số của chúng. Một *phủ chu trình* là một tập cung sao cho mỗi đỉnh là điểm đầu của đúng một cung trong tập và là điểm cuối của đúng một cung trong tập. Vậy các cung tạo thành các chu trình, và mỗi đỉnh ở trên đúng một chu trình. Một khuyên là một chu trình có một đỉnh. *Trọng số* của một phủ là tích các trọng số của các cung trong phủ đó.

::: proposition prop:shrp-covers (Vĩnh thức và phủ chu trình) {lean="none: một cách phát biểu lại định nghĩa cho các đồ thị có trọng số"}
Vĩnh thức của một ma trận là tổng các trọng số của tất cả các phủ chu trình của đồ thị có hướng ứng với ma trận đó.
:::

::: proof
Trước hết giả sử có nhiều nhất một cung từ $i$ tới $j$ với mọi $i, j$. Với mỗi $i$, một phủ chu trình chứa một cung từ $i$ tới một đỉnh $\sigma(i)$ nào đó. Mỗi đỉnh là điểm cuối của đúng một cung, nên $\sigma$ là một hoán vị. Ngược lại, một hoán vị cho các cung từ $i$ tới $\sigma(i)$. Các cung này tạo thành một phủ chu trình nếu tất cả đều có mặt trong đồ thị, còn nếu có một cung vắng mặt thì tích trong @eq:shrp-permanent là $0$. Khi có nhiều cung từ $i$ tới $j$, phần tử $m_{ij}$ là một tổng. Khai triển tích, ta thấy mỗi số hạng ứng với một phủ.
:::

@fig:shrp-covers cho thấy đồ thị của ma trận trong @eq:shrp-three. Đồ thị này có một khuyên tại đỉnh $1$ và có các cung theo cả hai chiều giữa mỗi hai đỉnh. Có ba phủ chu trình: khuyên cùng với chu trình qua $2$ và $3$, và hai chu trình đi qua cả ba đỉnh.

::: figure fig:shrp-covers {fig=d14-shrp-covers width=1}
Đồ thị có hướng của ma trận trong @eq:shrp-three, và ba phủ chu trình của đồ thị này.
:::

## Tính vĩnh thức nhanh đến mức nào?

Phép khử tìm được định thức của một ma trận có $100$ hàng với ít hơn một triệu phép nhân. Phép khử dựa vào tính chất sau: cộng một bội của một hàng vào một hàng khác không làm thay đổi định thức. Tính chất này sai đối với vĩnh thức: lấy hàng thứ hai của ma trận gồm toàn số một trừ đi hàng thứ nhất, và vĩnh thức đổi từ $n!$ thành $0$.

Năm 1963, H. J. Ryser tìm ra một công thức tốt hơn @eq:shrp-permanent [@ryser1963]:
$$ \operatorname{perm} M = \sum_{S \subseteq \{1, \dots, n\}} (-1)^{n - |S|} \prod_{i=1}^{n} \sum_{j \in S} m_{ij} \qquad (n \geq 1) . $$ {#eq:shrp-ryser}
Bạn chứng minh công thức này trong @exr:shrp-ryser.

```go file=examples/D14/counting/permanent.go region=ryser
// Permanent uses Ryser's formula: the sum over the sets S of columns of (-1)^(n-|S|) times the
// product of the row sums over S. The arithmetic is modulo 2^64, so the result is right if it is
// less than 2^63 in absolute value. The matrix has at most 62 rows.
func Permanent(m [][]int64) int64 {
    n := len(m)
    row := make([]int64, n) // row[i] is the sum of m[i][j] over the columns j in S
    var total int64
    if n == 0 {
        return 1
    }
    for k := uint64(1); k < 1<<n; k++ {
        j := bits.TrailingZeros64(k) // S changes in column j, in the order of the Gray code
        sign := int64(1)
        if gray := k ^ k>>1; gray>>j&1 == 0 {
            sign = -1
        }
        product := int64(1)
        for i := range m {
            row[i] += sign * m[i][j]
            product *= row[i]
        }
        if (n-bits.OnesCount64(k^k>>1))%2 == 1 {
            product = -product
        }
        total += product
    }
    return total
}
```

Cách tính này cần khoảng $2n \cdot 2^n$ phép cộng và phép nhân. Với $n = 100$ có $2^{100} \approx 1.27 \cdot 10^{30}$ tập $S$, và một máy tính xử lý $10^{12}$ tập mỗi giây cần $4 \cdot 10^{10}$ năm.

## Khi các dấu có ích

Đôi khi có thể dùng một định thức để đếm. Lấy một bàn cờ có $2$ hàng và $n$ cột. Một quân domino phủ hai ô kề nhau. Gọi $x_i$ là ô trắng và $y_i$ là ô đen của cột $i$. Khi đó $x_i$ kề với $y_j$ khi và chỉ khi $|i - j| \leq 1$. Vậy số cách lát domino là vĩnh thức của ma trận có $m_{ij} = 1$ nếu $|i - j| \leq 1$ và có $0$ ở mọi vị trí khác. Bây giờ đổi mỗi phần tử ở phía trên đường chéo từ $1$ thành $-1$. Khai triển theo hàng cuối cùng (@prop:cofactor-expansion) cho định thức $d_n$ của ma trận mới
$$ d_n = d_{n-1} - 1 \cdot (-1) \cdot d_{n-2} = d_{n-1} + d_{n-2} , \qquad d_0 = d_1 = 1 . $$
Số cách lát domino thỏa mãn cùng hệ thức truy hồi, vì cột cuối cùng hoặc có một quân domino dọc hoặc thuộc về hai quân nằm ngang. Vậy định thức đếm số cách lát. Với $n = 10$, cả hai số đều là $89$.

P. W. Kasteleyn chọn các dấu theo cách này cho mỗi bàn cờ $m \times n$, và ông tìm ra một công thức cho số cách lát domino (@thm:gmx-kasteleyn, được phát biểu trong D3). Không phải đồ thị nào cũng có những dấu như vậy.

::: example ex:shrp-no-signs (Không có dấu nào cho ba hàng gồm toàn số một)
Đặt các dấu vào các phần tử của ma trận $3 \times 3$ gồm toàn số một. Ta muốn cả sáu số hạng của định thức đều là $+1$. Ba số hạng của các hoán vị chẵn chứa mỗi phần tử trong chín phần tử một lần, nên tích của ba số hạng này là tích của tất cả các phần tử. Điều tương tự đúng với ba hoán vị lẻ. Nhưng các số hạng của các hoán vị chẵn phải là $1, 1, 1$, còn các tích ứng với các hoán vị lẻ phải là $-1, -1, -1$. Tích của tất cả các phần tử không thể vừa là $1$ vừa là $-1$.
:::

::: check chk:shrp-opening
1. Đổi phần tử $m_{22}$ trong @eq:shrp-three từ $0$ thành $1$. Bây giờ vĩnh thức và định thức là bao nhiêu?
2. Những phép biến đổi nào trên các hàng và các cột không làm thay đổi vĩnh thức?
3. Một đồ thị có $n$ đỉnh có một khuyên tại mỗi đỉnh và một cung từ $i$ tới $i + 1$ với mỗi $i < n$. Đồ thị này có bao nhiêu phủ chu trình? Thêm một cung từ $n$ tới $1$ rồi đếm lại.
:::
