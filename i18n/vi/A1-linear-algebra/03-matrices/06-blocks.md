---
title: Ma trận khối
source: content/A1-linear-algebra/03-matrices/06-blocks.md
source_hash: "7b6f7438"
translator: agent
reviewed_by: ""
---

Kẻ những đường ngang và đường dọc qua một ma trận, bạn cắt nó thành những ma trận nhỏ hơn, gọi là các khối của nó. Nhiều ma trận trong thực tế có một cấu trúc chỉ lộ ra khi nhìn theo cách này: một khối không lớn, một khối đơn vị, hay cùng một khối lặp lại. Quy tắc của mục này là: các khối nhân với nhau như thể chúng là những con số, miễn là các nhát cắt khớp với nhau.

## Nhân theo khối

Chia các hàng của $A$ thành các nhóm có cỡ $m_1, \dots, m_r$ và các cột của nó thành các nhóm có cỡ $n_1, \dots, n_s$. Ta được một [ma trận khối]{.idx}
$$ A = \begin{bmatrix} A_{11} & \cdots & A_{1s} \\ \vdots & & \vdots \\ A_{r1} & \cdots & A_{rs} \end{bmatrix}, $$
trong đó $A_{IK}$ là khối cỡ $m_I \times n_K$ nằm ở nhóm hàng $I$ và nhóm cột $K$. Cách cắt các cột của $A$ phải khớp với cách cắt các hàng của $B$.

::: proposition prop:block-product (Nhân theo khối)
Cho $A$ được cắt thành các khối $A_{IK}$ và $B$ thành các khối $B_{KJ}$, sao cho các nhóm cột của $A$ có cùng cỡ với các nhóm hàng của $B$. Khi đó $AB$ là ma trận khối với các khối
$$ (AB)_{IJ} = \sum_{K} A_{IK} B_{KJ} . $$
Nói riêng, với hai nhát cắt mỗi loại,
$$ \begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix} \begin{bmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{bmatrix} = \begin{bmatrix} A_{11}B_{11} + A_{12}B_{21} & A_{11}B_{12} + A_{12}B_{22} \\ A_{21}B_{11} + A_{22}B_{21} & A_{21}B_{12} + A_{22}B_{22} \end{bmatrix}. $$
:::

::: proof
Lấy một phần tử $(i, j)$ của $AB$, với hàng $i$ thuộc nhóm $I$ và cột $j$ thuộc nhóm $J$. Theo @eq:product-entry, phần tử đó là $\sum_k a_{ik}b_{kj}$. Tách tổng theo $k$ thành các nhóm $K$ của các cột của $A$. Phần ứng với một nhóm $K$ là tổng theo các cột của $A_{IK}$, đó là phần tử của $A_{IK}B_{KJ}$ tại vị trí ứng với $(i, j)$. Cộng theo $K$ ta được phần tử của $\sum_K A_{IK}B_{KJ}$.
:::

::: lean prop:block-product
:::

Bốn cách trong @sec:product là các trường hợp riêng. Cắt $B$ thành các cột của nó và không cắt $A$: ta được $AB = [\,A\mathbf{b}_1 \cdots A\mathbf{b}_p\,]$. Cắt $A$ thành các cột của nó và $B$ thành các hàng của nó: ta được tổng các tích ngoài. @fig:block-structure cho thấy các nhát cắt phải khớp với nhau như thế nào.

::: figure fig:block-structure {fig=a1-block-structure width=0.95}
Tích của hai ma trận khối cỡ $2 \times 2$, với các cỡ $5 = 2 + 3$ và $4 = 3 + 1$. Các khối $A_{11}$, $B_{11}$ và khối của tích mà chúng góp phần tạo nên được tô màu. (a) Cách cắt các cột của $A$ khớp với cách cắt các hàng của $B$. (b) Khối $(AB)_{11}$ là $A_{11}B_{11} + A_{12}B_{21}$, một ma trận cỡ $2 \times 3$.
:::

## Hệ tam giác theo khối

Một ma trận khối có dạng $\begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ với $A$ và $D$ vuông là [tam giác trên theo khối]{.idx}. Một hệ với ma trận này tách làm hai, giống như một hệ tam giác trên:
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} \begin{bmatrix} \mathbf{x} \\ \mathbf{y} \end{bmatrix} = \begin{bmatrix} \mathbf{f} \\ \mathbf{g} \end{bmatrix} \iff D\mathbf{y} = \mathbf{g} \text{ và } A\mathbf{x} = \mathbf{f} - B\mathbf{y} . $$
Giải hàng khối thứ hai trước, tìm $\mathbf{y}$, rồi giải hàng khối thứ nhất, tìm $\mathbf{x}$. Đây là phép thế ngược theo khối.

Cùng ý tưởng đó cho ta nghịch đảo. Nếu $A$ và $D$ khả nghịch thì
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1}BD^{-1} \\ 0 & D^{-1} \end{bmatrix}, $$ {#eq:block-triangular-inverse}
bạn sẽ kiểm tra điều này bằng @prop:block-product trong @exr:block-triangular-inverse. Với ma trận chéo khối, tức là khi $B = 0$, nghịch đảo là ma trận chéo khối với các khối $A^{-1}$ và $D^{-1}$.

::: example ex:block-inverse (Nghịch đảo của một ma trận tam giác theo khối)
Cho $M = \begin{bmatrix} I & B \\ 0 & I \end{bmatrix}$ với các khối đơn vị cỡ $k$ và một khối $B$ bất kỳ cỡ $k \times k$. Theo @eq:block-triangular-inverse, $M^{-1} = \begin{bmatrix} I & -B \\ 0 & I \end{bmatrix}$. Đây là dạng khối của $E_{12}(c)^{-1} = E_{12}(-c)$ trong @eq:elementary-inverses.
:::

## Khối và tốc độ

Máy tính không nhìn một ma trận như một bảng. Nó thấy một dãy dài các số trong bộ nhớ, và nó đọc bộ nhớ theo từng đoạn ngắn qua một vùng lưu trữ nhỏ và nhanh, gọi là [bộ nhớ đệm]{.idx}. Một lần đọc từ bộ nhớ đệm tốn khoảng một phần trăm so với một lần đọc từ bộ nhớ chính. Phép nhân trong @alg:matrix-product đọc toàn bộ $B$ cho mỗi hàng của $A$. Khi $B$ lớn hơn bộ nhớ đệm, mỗi hàng của $A$ lại phải lấy $B$ từ bộ nhớ chính.

@prop:block-product cho ta cách khắc phục. Cắt mỗi ma trận thành những ô vuông cỡ $t$, đủ nhỏ để ba ô cùng vừa trong bộ nhớ đệm. Rồi nhân từng ô một: mỗi tích ô $A_{IK}B_{KJ}$ chỉ làm việc với dữ liệu nằm trong bộ nhớ đệm. Các phép tính vẫn là $2n^3$ phép như cũ, chỉ theo một thứ tự khác. Đoạn mã Go là phép nhân theo ô.

```go file=examples/A1/mat/mul.go region=blocked
// MulBlocked returns ab, computed tile by tile. A tile is a t by t
// block; three tiles, one of each matrix, fit in the cache together.
func MulBlocked(a, b Matrix, t int) (Matrix, error) {
    m, n, p := len(a), len(b), cols(b)
    if cols(a) != n || t < 1 {
        return nil, ErrShape
    }
    c := Zero(m, p)
    for i0 := 0; i0 < m; i0 += t {
        for k0 := 0; k0 < n; k0 += t {
            for j0 := 0; j0 < p; j0 += t {
                // C[I, J] += A[I, K] B[K, J] for the tiles I, K, J.
                for i := i0; i < min(i0+t, m); i++ {
                    ci := c[i]
                    for k := k0; k < min(k0+t, n); k++ {
                        aik := a[i][k]
                        bk := b[k]
                        for j := j0; j < min(j0+t, p); j++ {
                            ci[j] += aik * bk[j]
                        }
                    }
                }
            }
        }
    }
    return c, nil
}
```

@fig:blocked-speed so sánh tốc độ đo được của các vòng lặp.

::: figure fig:blocked-speed {fig=a1-blocked-speed width=0.8}
Tốc độ đo được của ba vòng lặp tính tích của hai ma trận cỡ $n \times n$, tính bằng tỉ phép tính mỗi giây, theo $n$. Vòng lặp theo phần tử đọc $B$ theo cột. Nó chậm nhất, và tại $n = 1024$ nó chỉ chạy với khoảng một phần năm tốc độ của các vòng lặp kia. Vòng lặp theo hàng của @alg:matrix-product nhanh hơn, tới bốn lần. Vòng lặp theo ô với $t = 64$ nhanh nhất từ $n = 256$ trở đi. Mỗi điểm là kết quả tốt nhất trong ba lần chạy các bài đo hiệu năng Go của sách trên một máy chủ dùng chung có 8 lõi.
:::

Các thủ tục thư viện cho phép nhân ma trận, như BLAS, còn đi xa hơn. Chúng dùng các ô ở nhiều cỡ, mỗi cỡ cho một tầng của bộ nhớ đệm, và dùng các lệnh tác động lên nhiều số cùng lúc. Golub và Van Loan mô tả các phương pháp này [@golubvanloan2013, secs. 1.3 and 1.5].

::: pitfall pit:block-order
Các khối không giao hoán. Trong $(AB)_{IJ} = \sum_K A_{IK}B_{KJ}$, khối của $A$ luôn đứng bên trái. Công thức $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1}$ của @eq:inverse-two không có dạng khối nào cho phép tùy ý thứ tự các nhân tử.
:::

::: check chk:blocks
1. Cắt $\begin{bmatrix} 1 & 2 & 0 \\ 3 & 4 & 0 \\ 0 & 0 & 5 \end{bmatrix}$ thành một ma trận chéo khối, rồi dùng các khối để tìm nghịch đảo của nó.
2. Nếu $A$ cỡ $5 \times 4$, $B$ cỡ $4 \times 6$, và các cột của $A$ được cắt thành $4 = 1 + 3$, thì các hàng của $B$ phải được cắt thế nào?
3. Tính $\begin{bmatrix} I & B \\ 0 & I \end{bmatrix}^2$ theo khối.
:::
