---
title: Cônic bằng máy tính
source: content/G2-classical-geometry/06-conics-quadrics/07-cnq-compute.md
source_hash: "527dbe57"
translator: agent
reviewed_by: ""
---

Gói examples/G2/conic tính toán với các cônic có hệ số là phân số, bằng số học chính xác của `math/big` trong Go. Một cônic được lưu bởi các hệ số của $x^2$, $xy$, $y^2$, $x$, $y$ và $1$, nên chương trình chia đôi các hệ số của $xy$, $x$ và $y$ để được ma trận $\hat A$ của @def:cnq-conic-matrix. Phân số chính xác là quan trọng ở đây: loại thay đổi khi một định thức đi qua $0$, và một sai số làm tròn có thể đẩy một cônic suy biến sang bên này hoặc bên kia.

## Loại của một cônic

Theo @thm:cnq-affine-classification, loại của một cônic được cho bởi hai ký số. Chương trình tìm một ký số bằng phép khử đối xứng: nó đưa ma trận về dạng đường chéo bằng các phép biến đổi hàng, mỗi phép được theo sau bởi cùng phép biến đổi đó trên các cột, nên mỗi ma trận mới tương đẳng với ma trận trước. Giả sử có một phần tử đường chéo $a_{pp}$ của các hàng chưa dùng khác $0$. Khi đó nó khử hàng $p$ và cột $p$ bằng cách trừ các bội của chúng khỏi các hàng và cột khác, và đếm dấu của $a_{pp}$. Nếu mọi phần tử đường chéo đó bằng $0$ nhưng có $a_{ij} \ne 0$, trước hết nó cộng hàng $j$ và cột $j$ vào hàng $i$ và cột $i$. Phần tử đường chéo mới là $a_{ii} + 2 a_{ij} + a_{jj} = 2 a_{ij} \ne 0$. Khi mọi phần tử còn lại bằng $0$, phép đếm kết thúc.

::: algorithm alg:cnq-classify (Loại afin của một cônic)
1. lập $A$ và $\hat A$; nếu $A = 0$, dừng: $q$ không là một cônic
2. tính các ký số $(n_+, n_-)$ của $A$ và $(\hat n_+, \hat n_-)$ của $\hat A$
3. nếu $n_- > n_+$, hoặc $n_- = n_+$ và $\hat n_- > \hat n_+$, hoán đổi $n_+$ với $n_-$ và $\hat n_+$ với $\hat n_-$; việc này thay $q$ bởi $-q$
4. trả về loại có cặp ký số này trong bảng của @thm:cnq-affine-classification
:::

Hàm `Classify` của gói thực hiện các bước này, với bảng của định lý là một ánh xạ từ các cặp ký số đến các loại. Các phép thử kiểm tra chín dạng chuẩn, cùng các dạng đó sau khi bị dời bởi hai ánh xạ afin, và cônic $xy - 1$, mà ma trận của nó chỉ có các số không trên đường chéo.

## Cônic đi qua năm điểm

Theo chứng minh của @thm:cnq-five-points, cônic đi qua $P_1, \dots, P_5$ là một nghiệm khác không của năm phương trình tuyến tính với sáu ẩn. Chương trình đưa ma trận $5 \times 6$ với các hàng $(x_i^2, x_i y_i, y_i^2, x_i, y_i, 1)$ về dạng bậc thang rút gọn. Nếu nó có năm phần tử trụ, có đúng một cột $f$ không có phần tử trụ. Đặt ẩn của cột $f$ bằng $1$ sẽ xác định các ẩn còn lại.

::: algorithm alg:cnq-five-points (Cônic đi qua năm điểm)
1. lập ma trận $5 \times 6$ với các hàng $(x_i^2, \ x_i y_i, \ y_i^2, \ x_i, \ y_i, \ 1)$
2. đưa nó về dạng bậc thang rút gọn; nếu nó có ít hơn năm phần tử trụ, dừng: các điểm nằm trên nhiều hơn một cônic
3. cho $f$ là cột không có phần tử trụ; đặt $c_f \gets 1$, và $c_k \gets -m_{r f}$ cho cột trụ $k$ của mỗi hàng $r$
4. trả về $c_1 x^2 + c_2 xy + c_3 y^2 + c_4 x + c_5 y + c_6$
:::

```go file=examples/G2/conic/conic.go region=fivepoints
// FivePoints returns the conic through five points. It fails when the
// conditions do not fix the conic up to a factor, that is when four of the
// points lie on a line.
func FivePoints(p [5]Point) (Conic, error) {
    m := make([][]*big.Rat, 5)
    for i, v := range p {
        m[i] = []*big.Rat{mul(v.X, v.X), mul(v.X, v.Y), mul(v.Y, v.Y), v.X, v.Y, R(1, 1)}
    }
    pivots := reduce(m)
    if len(pivots) < 5 {
        return Conic{}, errors.New("the five points lie on more than one conic")
    }
    free := 5
    for k, col := range pivots {
        if col != k {
            free = k
            break
        }
    }
    // The null vector has the entry 1 at the free column and -m[r][free]
    // at the pivot column of row r.
    c := make([]*big.Rat, 6)
    for k := range c {
        c[k] = R(0, 1)
    }
    c[free] = R(1, 1)
    for r, col := range pivots {
        c[col] = new(big.Rat).Neg(m[r][free])
    }
    return Conic{c[0], c[1], c[2], c[3], c[4], c[5]}, nil
}
```

Theo @thm:cnq-five-points và nhận xét sau nó, với năm điểm phân biệt, không gian null có số chiều $1$ khi và chỉ khi không có bốn điểm nào trong chúng nằm trên một đường thẳng. Hàm `reduce` là phép khử Gauss-Jordan với các phần tử trụ chính xác. Trên các điểm của @ex:cnq-five-points nó trả về cônic $11 x^2 + 10 xy + 11 y^2 - 35 x - 35 y$ nhân với $1/11$, và `Classify` gọi nó là một elip.

## Một đường thẳng và một cônic

Trên đường thẳng $P + t v$, cônic là $q(P + t v) = \alpha t^2 + 2 \beta t + \gamma$, với $\alpha = \hat v^{\mathsf T} \hat A \hat v$, $\beta = \hat P^{\mathsf T} \hat A \hat v$ và $\gamma = q(P)$, trong đó $\hat v = (v_1, v_2, 0)$. Đây là @eq:cnq-restrict cho một điểm $P$ không nhất thiết nằm trên cônic. Nếu $\alpha \ne 0$, đường thẳng cắt cônic tại hai điểm, một điểm hoặc không điểm nào, tùy theo $\beta^2 - \alpha \gamma$ dương, bằng không hay âm. Nếu $\alpha = 0$, phương $v$ là một phương tiệm cận của cônic, và đường thẳng cắt nó một lần nếu $\beta \ne 0$. Nó không cắt cônic nếu $\beta = 0 \ne \gamma$, và nằm trong cônic nếu $\alpha = \beta = \gamma = 0$.

Hàm `Meets` trả về số điểm này, hoặc $-1$ cho một đường thẳng nằm trong cônic. Một đường thẳng song song với trục của một parabol, hoặc với một đường tiệm cận của một hypebol, có $\alpha = 0$. Một đường thẳng với $\beta^2 = \alpha \gamma$ là một tiếp tuyến, theo @def:cnq-tangent. @exr:cnq-compute-five chạy các chương trình trên các điểm ngẫu nhiên.

::: check chk:cnq-compute
1. Thực hiện bằng tay phép đếm ký số trên $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, ma trận $A$ của $xy - 1$.
2. @alg:cnq-classify trả về loại nào cho $q = -x^2 - y^2 + 1$?
3. Tìm $\alpha$, $\beta$, $\gamma$ cho parabol $x^2 - y$ và đường thẳng đi qua $(0, 1)$ với phương $(1, 0)$. Chúng có bao nhiêu điểm chung?
:::
