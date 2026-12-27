---
title: SOR đối xứng và các phương pháp khối
source: content/C3-numerical-linear-algebra/09-classical-iteration/06-cit-ssor.md
source_hash: "83747bd6"
translator: agent
reviewed_by: ""
---

Ma trận SOR $G_\omega$ không đối xứng, và với $\omega > \omega_{\mathrm{opt}}$, phần lớn các trị riêng của nó là số phức (@fig:cit-young-map). Vậy tăng tốc Chebyshev không áp dụng được cho SOR. Một lượt xuôi rồi một lượt ngược cho một phép tách đối xứng.

## SOR đối xứng

::: definition def:cit-ssor (SSOR)
Một bước **giảm dư liên tiếp đối xứng** (SSOR) là một lượt SOR theo thứ tự $1, \dots, n$ rồi một lượt SOR theo thứ tự $n, \dots, 1$, với cùng $\omega$.
:::

::: lean def:cit-ssor
:::

::: algorithm alg:cit-ssor (Một bước SSOR)
1. lượt SOR (@alg:cit-sor) với $\omega$ theo thứ tự $1, 2, \dots, n$
2. lượt SOR với $\omega$ theo thứ tự $n, n - 1, \dots, 1$
:::

```go file=examples/C3/classical/classical.go region=ssor
n := A.N
fwd, bwd := make([]int, n), make([]int, n)
for i := 0; i < n; i++ {
    fwd[i], bwd[i] = i, n-1-i
}
SOR(A, b, x, omega, fwd)
SOR(A, b, x, omega, bwd)
```

::: proposition prop:cit-ssor-split (Phép tách SSOR)
Cho $A = D - L - L^{\mathsf T}$ đối xứng xác định dương và $0 < \omega < 2$. SSOR là phép tách $A = M - N$ với
$$ M = \frac{1}{\omega(2 - \omega)} (D - \omega L) D^{-1} (D - \omega L^{\mathsf T}) , \qquad N = \frac{1}{\omega(2 - \omega)} \bigl( (1 - \omega) D + \omega L \bigr) D^{-1} \bigl( (1 - \omega) D + \omega L^{\mathsf T} \bigr) . $$
Ma trận $M$ đối xứng xác định dương, $N$ đối xứng nửa xác định dương, và các trị riêng của $M^{-1} A$ nằm trong $(0, 1]$.
:::

::: proof
Lượt xuôi là phép tách $M_1 = \omega^{-1} (D - \omega L)$, và lượt ngược là $M_1^{\mathsf T}$. Hai bước $x \mapsto x + M_1^{-1} r$ rồi $x \mapsto x + M_1^{-\mathsf T} r$ cho một bước với $M^{-1} = M_1^{-1} + M_1^{-\mathsf T} - M_1^{-\mathsf T} A M_1^{-1}$, tức là $M^{-1} = M_1^{-\mathsf T} (M_1 + M_1^{\mathsf T} - A) M_1^{-1}$. Ở đây $M_1 + M_1^{\mathsf T} - A = \omega^{-1} (2 - \omega) D$, và điều này cho $M$. Khai triển cả hai tích để được $\omega(2 - \omega)(M - N) = \omega(2 - \omega)(D - L - L^{\mathsf T})$. Cả $M$ và $N$ đều có dạng $X D^{-1} X^{\mathsf T}$ với $D > 0$, và $D - \omega L$ khả nghịch. Cuối cùng, $M^{-1} A$ đồng dạng với $M^{-1/2} A M^{-1/2}$, có các trị riêng dương, và $x^{\mathsf T} A x \le x^{\mathsf T} M x$ cho thấy chúng không vượt quá 1.
:::

::: lean prop:cit-ssor-split
:::

Vậy ma trận lặp SSOR $I - M^{-1} A$ có các trị riêng trong $[0, 1)$, và tăng tốc Chebyshev (@alg:cit-chebyshev) áp dụng được với $\lambda_{\mathrm{hi}} = 1$ và $\lambda_{\mathrm{lo}} = 1 - \rho$. Trên lưới $31 \times 31$ với $\omega = 1.84$, SSOR không tăng tốc có $\rho = 0.878$ và cần 107 bước để có sáu chữ số, nhiều hơn SOR một chút. Tăng tốc Chebyshev với bộ tiền điều kiện $M$ và $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}] = [0.1223, 1]$ cần 21 bước. Mỗi bước tốn khoảng gấp đôi một lượt SOR. Chương 13 dùng cùng $M$ làm bộ tiền điều kiện cho gradient liên hợp.

## Jacobi theo dòng và Gauss-Seidel theo dòng

Một phương pháp khối giải cùng lúc cho một nhóm ẩn. Với lưới, lấy các nhóm là các hàng của lưới. Khi đó $M$ là ma trận đường chéo khối với các khối ba đường chéo $T = \operatorname{tridiag}(-1, 4, -1)$, và $N$ chứa các liên kết giữa các hàng kề nhau.

::: algorithm alg:cit-line-jacobi (Một bước Jacobi theo dòng)
1. với mỗi hàng $i$ của lưới
2. | $d \leftarrow$ các giá trị của $b$ trên hàng $i$, cộng các giá trị cũ của $x$ trên các hàng $i - 1$ và $i + 1$
3. | giải $T y = d$ bằng phép khử cho một ma trận ba đường chéo
4. | đặt $y$ vào hàng $i$ của $x$ mới
:::

```go file=examples/C3/classical/classical.go region=line-jacobi
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        v := i*m + j
        d[j] = b[v]
        if i > 0 {
            d[j] += old[v-m]
        }
        if i < m-1 {
            d[j] += old[v+m]
        }
    }
    // Thomas algorithm for tridiag(-1, 4, -1) y = d.
    c[0], d[0] = -0.25, d[0]/4
    for j := 1; j < m; j++ {
        p := 4 + c[j-1]
        c[j], d[j] = -1/p, (d[j]+d[j-1])/p
    }
    x[i*m+m-1] = d[m-1]
    for j := m - 2; j >= 0; j-- {
        x[i*m+j] = d[j] - c[j]*x[i*m+j+1]
    }
}
```

Các khối $T$ là các ma trận M, nên $M^{-1} \ge 0$, và phép tách là chính quy với $N \le N_J$. Theo @prop:cit-comparison, Jacobi theo dòng ít nhất nhanh bằng Jacobi điểm. Các vectơ riêng $v_{kl}$ của bài toán mẫu (@prop:itm-laplacian-eigen) cho giá trị chính xác. Dọc theo một hàng của lưới, tần số là $k$, nên $T$ nhân $v_{kl}$ trên một hàng với $4 - 2\cos k\pi h$, và $N$ góp phần $2\cos l\pi h$. Vậy
$$ \rho(G_{\mathrm{line}}) = \frac{\cos \pi h}{2 - \cos \pi h} , \qquad 1 - \rho(G_{\mathrm{line}}) \approx \pi^{2} h^{2} . $$
Khoảng cách gấp đôi khoảng cách $\frac{1}{2} \pi^{2} h^{2}$ của Jacobi. Với $h = 1/32$, Jacobi theo dòng có $\rho = 0.99042$ và Gauss-Seidel điểm có $0.99039$. Các hàng của lưới, xem như các khối, cũng có tính chất A, nên dạng khối của @thm:cit-young đúng (@exr:cit-block-young). Gauss-Seidel theo dòng có bán kính bằng bình phương bán kính của Jacobi theo dòng: với $m = 15$, chúng là 0.96230 và 0.92601. Bậc $h^{2}$ của khoảng cách không thay đổi.

## Sai số trơn

Các phương pháp cổ điển không giảm mọi phần của sai số với cùng tốc độ. Trị riêng $\mu_{kl}$ của @eq:cit-jacobi-eig gần 1 khi $k$ và $l$ nhỏ, nên các vectơ riêng trơn giảm chậm. Gauss-Seidel dập tắt nhanh các vectơ riêng dao động, với $k$ hoặc $l$ lớn. @fig:cit-smoothing cho thấy hiệu ứng này.

::: figure fig:cit-smoothing {fig=c3-cit-smoothing width=0.85}
Sai số của Gauss-Seidel cho ma trận 5 điểm của lưới $31 \times 31$, mỗi hình được đổi tỉ lệ theo giá trị lớn nhất của nó. (a) Một điểm xuất phát gồ ghề. (b) Sai số sau 10 lượt, vài mảng trơn. 10 lượt đầu chia chuẩn của sai số cho 10.0, và 100 lượt tiếp theo chỉ chia nó cho 15.8.
:::

Sau vài lượt, sai số trơn, và một sai số trơn có thể được biểu diễn trên một lưới thô hơn, ở đó nó kém trơn hơn và các lượt lại có tác dụng. Đây là ý tưởng của phương pháp đa lưới, mà C10 Phương trình đạo hàm riêng số phát triển. Ở đó vài lượt Gauss-Seidel là bộ làm trơn, và số bước không tăng theo $1/h$.

::: check chk:cit-ssor
1. Với $\omega$ nào thì SSOR giống một lượt Gauss-Seidel xuôi và một lượt ngược?
2. Vì sao phép tách SSOR cần $A$ đối xứng để $M$ đối xứng?
3. Gauss-Seidel để lại phần nào của sai số sau nhiều lượt?
:::
