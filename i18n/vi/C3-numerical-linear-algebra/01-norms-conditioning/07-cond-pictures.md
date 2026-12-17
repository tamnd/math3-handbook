---
title: Các ma trận có điều kiện xấu qua hình ảnh
source: content/C3-numerical-linear-algebra/01-norms-conditioning/07-cond-pictures.md
source_hash: "aab5343e"
translator: agent
reviewed_by: ""
---

Hai họ ma trận xuất hiện lặp đi lặp lại như các ví dụ về điều kiện xấu: các ma trận Hilbert và các ma trận Vandermonde. Cả hai đều đến từ các đơn thức $1, x, x^2, \dots$, những hàm trông ngày càng giống nhau trên một khoảng khi bậc tăng. Mục này tính số điều kiện của chúng và cho thấy chúng tăng nhanh đến mức nào.

## Ma trận Hilbert

[[hilbert-matrix|Ma trận Hilbert]] $H_n$ có các phần tử $1/(i + j + 1)$ với $i, j = 0, \dots, n - 1$ (@def:bap-hilbert). Nó là ma trận Gram của các đơn thức trên $[0, 1]$, và C1 đã gặp nó trong các phương trình chuẩn của bài toán bình phương tối thiểu với đa thức. Nghịch đảo của nó có các phần tử nguyên. Ví dụ
$$ H_2 = \begin{bmatrix} 1 & \frac12 \\ \frac12 & \frac13 \end{bmatrix} , \qquad H_2^{-1} = \begin{bmatrix} 4 & -6 \\ -6 & 12 \end{bmatrix} , $$ {#eq:cond-hilbert-two}
nên $\lVert H_2 \rVert_\infty = \frac32$, $\lVert H_2^{-1} \rVert_\infty = 18$ và $\kappa_\infty(H_2) = 27$. @exr:cond-lean-hilbert kiểm tra các sự kiện này trong Lean.

Để thấy sự tăng trưởng với $n$ lớn hơn mà không có sai số làm tròn, ta nghịch đảo $H_n$ trong số học hữu tỉ. Phép khử Gauss-Jordan trên $[H_n \mid I]$ không cần chọn trụ để có độ chính xác, vì số học là chính xác, và trụ khác không nào cũng được.

::: algorithm alg:cond-hilbert-exact (Nghịch đảo chính xác bằng phép khử Gauss-Jordan)
1. lập ma trận $n \times 2n$ $[A \mid I]$ với các phần tử hữu tỉ
2. với $k = 1, \dots, n$
3. | tìm một hàng $p \ge k$ có một phần tử khác không ở cột $k$, và đổi chỗ các hàng $p$ và $k$
4. | chia hàng $k$ cho phần tử của nó ở cột $k$
5. | với mỗi hàng $i \ne k$, trừ $a_{ik}$ lần hàng $k$ khỏi hàng $i$
6. trả về nửa bên phải, chính là $A^{-1}$
:::

Hàm `InverseRat` của gói `norms` làm việc này với kiểu `big.Rat` của thư viện chuẩn Go, và `HilbertKappaInf` trả về giá trị chính xác $\kappa_\infty(H_n)$.

```go file=examples/C3/norms/norms.go region=hilbert-exact
n := len(A)
a := make([][]*big.Rat, n) // the rows of [A | I]
for i := range a {
    a[i] = make([]*big.Rat, 2*n)
    for j := 0; j < n; j++ {
        a[i][j] = new(big.Rat).Set(A[i][j])
        a[i][n+j] = new(big.Rat)
    }
    a[i][n+i].SetInt64(1)
}
t := new(big.Rat)
for k := 0; k < n; k++ {
    p := k
    for p < n && a[p][k].Sign() == 0 { // any nonzero pivot will do: the arithmetic is exact
        p++
    }
    if p == n {
        return nil
    }
    a[k], a[p] = a[p], a[k]
    inv := new(big.Rat).Inv(a[k][k])
    for j := k; j < 2*n; j++ {
        a[k][j].Mul(a[k][j], inv)
    }
    for i := 0; i < n; i++ {
        if i == k || a[i][k].Sign() == 0 {
            continue
        }
        f := new(big.Rat).Set(a[i][k])
        for j := k; j < 2*n; j++ {
            a[i][j].Sub(a[i][j], t.Mul(f, a[k][j]))
        }
    }
}
X := make([][]*big.Rat, n)
for i := range X {
    X[i] = a[i][n:]
}
```

Phép thử `TestHilbertExact` kiểm tra rằng $H_n X = I$ chính xác và rằng $X$ có các phần tử nguyên với $n \le 12$. Nó cũng kiểm tra các giá trị chính xác
$$ \kappa_\infty(H_n) = 27,\ 748,\ 28375,\ 943656,\ 29070279 \quad (n = 2, \dots, 6) , $$
và $\kappa_\infty(H_{12}) = 288081178160274733/7 \approx 4.12 \cdot 10^{16}$. @fig:cond-hilbert vẽ các giá trị chính xác và các giá trị tính ở độ chính xác kép từ một nghịch đảo bằng LU với chọn trụ một phần. Hai loại giá trị khớp nhau tới khoảng $16 - \log_{10} \kappa$ chữ số, như quy tắc @eq:cond-rule-of-thumb dự đoán: sai số tương đối của giá trị tính được là $9.2 \cdot 10^{-14}$ với $n = 4$, $1.0 \cdot 10^{-4}$ với $n = 10$ và $6.9 \cdot 10^{-2}$ với $n = 12$.

::: figure fig:cond-hilbert {fig=c3-cond-hilbert width=0.8}
Số điều kiện $\kappa_\infty(H_n)$ của ma trận Hilbert với $n = 1, \dots, 13$, trên thang lũy thừa của mười. Các giá trị chính xác (chấm) được tính trong số học hữu tỉ bằng @alg:cond-hilbert-exact. Các giá trị tính ở độ chính xác kép (vòng tròn) khớp với chúng khi $\kappa_\infty(H_n) u$ còn nhỏ, và rơi xuống dưới chúng từ $n = 12$, nơi $\kappa_\infty(H_n)$ vượt quá $1/u$ (đường nét đứt).
:::

Các điểm nằm gần một đường thẳng, nên sự tăng trưởng là hàm mũ. Từ $n = 6$ trở đi, tỉ số $\kappa_\infty(H_n) / \kappa_\infty(H_{n-1})$ nằm giữa 30 và 35, gần $(1 + \sqrt2)^4 \approx 33.97$; với $n = 12$ nó là $33.4$. Cùng tốc độ này đúng với $\kappa_2$: số điều kiện $\kappa_2(H_n)$ tăng như $(1 + \sqrt2)^{4n}$, sai khác một hệ số thay đổi chậm theo $n$ [@higham2002, Section 28.1]. Vậy mỗi bước tăng $n$ tốn khoảng một chữ số thập phân rưỡi. Tại $n = 12$, cận $\kappa_\infty(H_n) u$ lớn hơn 1, và một nghiệm của $H_{12} x = b$ ở độ chính xác kép có thể không có chữ số đúng nào.

## Các ma trận Vandermonde

[[vandermonde-matrix|Ma trận Vandermonde]] của các nút $x_0, \dots, x_{n-1}$ có các phần tử $x_i^j$ (@def:itp-vandermonde). Giải một hệ với nó cho các hệ số của đa thức nội suy trong cơ sở đơn thức. Tính điều kiện của nó phụ thuộc vào các nút. @fig:cond-vandermonde so sánh ba cách chọn $n$ nút: các điểm cách đều trong $[0, 1]$, các điểm cách đều trong $[-1, 1]$, và các nghiệm $\cos((2i + 1)\pi/(2n))$ của đa thức Chebyshev $T_n$. Các nghiệm này là họ hàng gần của các [[chebyshev-points|điểm Chebyshev]] của C1 (@def:itp-chebyshev-points).

::: figure fig:cond-vandermonde {fig=c3-cond-vandermonde width=0.8}
Số điều kiện $\kappa_\infty(V)$ của ma trận Vandermonde của $n$ nút với $n = 2, \dots, 20$, trên thang lũy thừa của mười: các nút trong $[0, 1]$ (trên), các nút trong $[-1, 1]$ (giữa) và các nghiệm Chebyshev (dưới). Các nút cách đều được tính trong số học hữu tỉ. Các giá trị với $[0, 1]$ vượt quá $1/u$ (đường nét đứt) tại $n = 20$.
:::

Cả ba đường cong đều tăng theo hàm mũ. Giữa $n = 10$ và $n = 20$, trung bình chúng tăng theo các hệ số $8.0$, $3.1$ và $2.5$ ở mỗi bước. Tại $n = 10$, các giá trị là $4.8 \cdot 10^7$, $2.1 \cdot 10^4$ và $6.7 \cdot 10^3$. Các nút trong $[-1, 1]$ tốt hơn các nút trong $[0, 1]$, vì các đơn thức ít giống nhau hơn trên một khoảng đối xứng. Các nút Chebyshev là tốt nhất trong ba cách, nhưng ngay cả với chúng sự tăng trưởng vẫn là hàm mũ. Gautschi đã chặn chuẩn của $V^{-1}$ theo các nút [@gautschi1974], và Beckermann đã chứng minh rằng sự tăng trưởng ít nhất là hàm mũ theo $n$ với mọi cách chọn các nút thực [@beckermann2000].

Vậy vấn đề nằm ở cơ sở đơn thức, không nằm ở các nút. Bản thân đa thức nội suy có điều kiện tốt tại các điểm Chebyshev, như C1 đã chỉ ra bằng hằng số Lebesgue. Chỉ các hệ số của nó trong cơ sở $1, x, x^2, \dots$ là khó tính. Cách khắc phục là một cơ sở tốt hơn: dạng Lagrange với công thức trọng tâm, hoặc các đa thức Chebyshev. Trong cả hai cách, ma trận mà ta phải nghịch đảo hoặc có điều kiện tốt, hoặc không cần đến.

## Bất đẳng thức Hölder cho tích phân {#sec:cond-link-n6 link=N6}

Mục này nối chương với các tích phân của N6. Chứng minh của @thm:cond-holder chỉ dùng bất đẳng thức Young @eq:cond-young và một tổng. Thay tổng bằng một tích phân thì cùng chứng minh đó cho bất đẳng thức Hölder cho các hàm: với các hàm đo được $f$ và $g$ trên một không gian độ đo và các số mũ liên hợp $1 < p, q < \infty$,
$$ \int |f g| \le \Big( \int |f|^p \Big)^{1/p} \Big( \int |g|^q \Big)^{1/q} . $$ {#eq:cond-holder-integral}
Khi hai tích phân ở vế phải hữu hạn và dương, chuẩn hóa $f$ và $g$ để chúng bằng 1, áp dụng @eq:cond-young tại mỗi điểm cho $a = |f|$ và $b = |g|$, rồi lấy tích phân. Như với vectơ, bất đẳng thức này cho bất đẳng thức Minkowski, và do đó cho các chuẩn $\lVert f \rVert_p = (\int |f|^p)^{1/p}$ của các không gian $L^p$. Chuẩn đối ngẫu của @def:cond-dual-norm cũng chuyển sang được: với $1 < p < \infty$, mọi phiếm hàm tuyến tính liên tục trên $L^p$ có dạng $f \mapsto \int f g$ với một hàm $g$ trong $L^q$, và chuẩn của nó là $\lVert g \rVert_q$. Các vectơ của ta là trường hợp một không gian độ đo với $n$ điểm, mỗi điểm có khối lượng 1. Theo cách này, các chuẩn $p$ của chương này là một mô hình hữu hạn của các không gian hàm mà N6 xây dựng.

::: check chk:cond-pictures
1. Dùng @eq:cond-hilbert-two để giải $H_2 x = (1, 0)$ và $H_2 x = (1, 1)$.
2. Bạn có thể mong đợi khoảng bao nhiêu chữ số đúng khi giải $H_8 x = b$ ở độ chính xác kép, nếu $\kappa_\infty(H_8) \approx 3.4 \cdot 10^{10}$?
3. Tìm ma trận Vandermonde của các nút $0$ và $1$, và $\kappa_\infty$ của nó.
:::
