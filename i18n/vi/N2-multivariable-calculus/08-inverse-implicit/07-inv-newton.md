---
title: Phương pháp Newton trong $\mathbb{R}^n$
source: content/N2-multivariable-calculus/08-inverse-implicit/07-inv-newton.md
source_hash: "99d9d44f"
translator: agent
reviewed_by: ""
---

Chứng minh của định lý hàm ngược giải $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ bằng phép lặp với một ma trận cố định $D\mathbf{f}(\mathbf{a})^{-1}$. Mỗi bước làm sai số giảm ít nhất một nửa. Phương pháp Newton thay vào đó dùng ma trận Jacobi tại điểm hiện tại, và gần một nghiệm nó nhân đôi số chữ số đúng sau mỗi bước. Trong N1 bạn đã gặp phương pháp này cho một phương trình (@alg:newton). Ở đây nó giải một hệ $n$ phương trình với $n$ ẩn.

## Bước lặp

Cho $U \subseteq \mathbb{R}^n$ mở, và cho $\mathbf{F} \colon U \to \mathbb{R}^n$ khả vi. Ta muốn tìm một điểm $\mathbf{p}$ với $\mathbf{F}(\mathbf{p}) = \mathbf{0}$. Gần một điểm đoán $\mathbf{x}_k$, ánh xạ gần với xấp xỉ afin của nó, $\mathbf{F}(\mathbf{x}) \approx \mathbf{F}(\mathbf{x}_k) + D\mathbf{F}(\mathbf{x}_k)(\mathbf{x} - \mathbf{x}_k)$. Phương pháp Newton lấy không điểm của xấp xỉ afin làm điểm đoán tiếp theo. Nếu $D\mathbf{F}(\mathbf{x}_k)$ khả nghịch, điểm đó là
$$ \mathbf{x}_{k+1} = \mathbf{x}_k - D\mathbf{F}(\mathbf{x}_k)^{-1}\mathbf{F}(\mathbf{x}_k) . $$ {#eq:inv-newton-step}
Với $n = 1$, đây là bước $x - f(x)/f'(x)$ của N1 (@def:newton-iteration). Trong thực hành, ta không tính ma trận nghịch đảo. Ta giải hệ tuyến tính $D\mathbf{F}(\mathbf{x}_k)\mathbf{s} = -\mathbf{F}(\mathbf{x}_k)$ để tìm bước $\mathbf{s}$ bằng phép khử, và đặt $\mathbf{x}_{k+1} = \mathbf{x}_k + \mathbf{s}$. Phép khử với một phân tích LU (@alg:lu) tốn khoảng $\tfrac23 n^3$ phép tính, bằng một phần ba chi phí tính ma trận nghịch đảo.

::: algorithm alg:newton-rn (Phương pháp Newton cho một hệ)
1. cho $\mathbf{F}$, ma trận Jacobi $D\mathbf{F}$ của nó, một điểm xuất phát $\mathbf{x}_0$, một dung sai $\varepsilon > 0$ và một số bước lớn nhất $N$
2. đặt $\mathbf{x} = \mathbf{x}_0$
3. với $k = 1, \dots, N$
4. | giải $D\mathbf{F}(\mathbf{x})\mathbf{s} = -\mathbf{F}(\mathbf{x})$ bằng một phân tích LU có chọn trụ; nếu $D\mathbf{F}(\mathbf{x})$ suy biến thì dừng và báo thất bại
5. | đặt $\mathbf{x} = \mathbf{x} + \mathbf{s}$
6. | nếu $\lVert \mathbf{s} \rVert \le \varepsilon$ thì trả về $\mathbf{x}$
7. dừng và báo thất bại: không hội tụ sau $N$ bước
:::

Hàm Go `Solve` làm theo thuật toán. Nó dùng phân tích LU của gói `lu` của A1, và trả về mọi điểm lặp, để bạn có thể theo dõi sự hội tụ:

```go file=examples/N2/newtonrn/newtonrn.go region=newton
x := append([]float64(nil), x0...)
path := [][]float64{x}
for k := 0; k < maxIter; k++ {
    fx := f(x)
    for i := range fx {
        fx[i] = -fx[i]
    }
    perm, l, u, err := lu.FactorPivot(jac(x))
    if err != nil {
        return path, err // the Jacobian matrix is singular
    }
    s, err := lu.SolvePivot(perm, l, u, fx) // solve DF(x) s = -F(x)
    if err != nil {
        return path, err
    }
    next := make([]float64, len(x))
    for i := range x {
        next[i] = x[i] + s[i]
    }
    x = next
    path = append(path, x)
    if norm(s) <= tol {
        return path, nil
    }
}
return path, ErrNoConvergence
```

Phép kiểm tra ở bước 6 xét độ lớn của bước, không xét $\mathbf{F}(\mathbf{x})$. Gần một nghiệm, bước $\mathbf{s}$ là một ước lượng tốt cho sai số của $\mathbf{x}$ trước bước đó, nên điểm được trả về còn gần $\mathbf{p}$ hơn $\varepsilon$.

## Một ví dụ

::: example ex:inv-newton-circle (Một đường tròn và một hypebol)
Đường tròn $x^2 + y^2 = 4$ và hypebol $xy = 1$ cắt nhau tại bốn điểm. Với $\mathbf{F}(x, y) = (x^2 + y^2 - 4, \ xy - 1)$,
$$ D\mathbf{F}(x, y) = \begin{bmatrix} 2x & 2y \\ y & x \end{bmatrix} . $$
Xuất phát tại $\mathbf{x}_0 = (2, 1)$. Khi đó $\mathbf{F}(\mathbf{x}_0) = (1, 1)$, và bước thứ nhất giải
$$ \begin{bmatrix} 4 & 2 \\ 1 & 2 \end{bmatrix} \mathbf{s} = \begin{bmatrix} -1 \\ -1 \end{bmatrix}, \qquad \mathbf{s} = (0, -0.5), \qquad \mathbf{x}_1 = (2, 0.5) . $$
Tiếp theo $\mathbf{F}(\mathbf{x}_1) = (0.25, 0)$, và bước thứ hai giải
$$ \begin{bmatrix} 4 & 1 \\ 0.5 & 2 \end{bmatrix} \mathbf{s} = \begin{bmatrix} -0.25 \\ 0 \end{bmatrix}, \qquad \mathbf{s} = \big(-\tfrac{1}{15}, \tfrac{1}{60}\big), \qquad \mathbf{x}_2 = \big(\tfrac{29}{15}, \tfrac{31}{60}\big) \approx (1.93333, 0.51667) . $$
Nghiệm gần điểm xuất phát là $\mathbf{p} = (2\cos 15^\circ, 2\sin 15^\circ) = \big(\tfrac{\sqrt6 + \sqrt2}{2}, \tfrac{\sqrt6 - \sqrt2}{2}\big) \approx (1.9318517, 0.5176381)$. Thật vậy $x^2 + y^2 = 4$, và $xy = 4\cos 15^\circ \sin 15^\circ = 2\sin 30^\circ = 1$. Các sai số $e_k = \lVert \mathbf{x}_k - \mathbf{p} \rVert$ là

| $k$ | $e_k$ | $e_k / e_{k-1}^2$ |
|---|---|---|
| 0 | $4.872 \cdot 10^{-1}$ | |
| 1 | $7.039 \cdot 10^{-2}$ | 0.30 |
| 2 | $1.772 \cdot 10^{-3}$ | 0.36 |
| 3 | $1.502 \cdot 10^{-6}$ | 0.48 |
| 4 | $1.128 \cdot 10^{-12}$ | 0.50 |

Số chữ số đúng tăng gần gấp đôi sau mỗi bước, và tỉ số $e_k/e_{k-1}^2$ ổn định gần $0.5$. Bài kiểm thử Go kiểm tra các sai số này. @fig:inv-newton-rn-steps cho thấy các điểm lặp từ hai điểm xuất phát khác. Ba nghiệm còn lại là $-\mathbf{p}$ và $\pm(2\sin 15^\circ, 2\cos 15^\circ)$, và phương pháp Newton tìm được mỗi nghiệm từ một điểm xuất phát gần nó.
:::

::: figure fig:inv-newton-rn-steps {fig=n2-newton-rn-steps width=0.95}
Phương pháp Newton cho $x^2 + y^2 = 4$, $xy = 1$. (a) Đường tròn, hypebol (nét đứt), và các điểm lặp từ $(1, 0)$ và từ $(0.2, 1.2)$, chúng đi tới hai nghiệm khác nhau. (b) Sai số $e_k$ từ điểm xuất phát $(2, 1)$ trên thang lôgarit. Đường cong cong xuống ngày càng dốc: đó là hội tụ bậc hai.
:::

## Hội tụ bậc hai

Bảng trên gợi ý rằng $e_{k+1} \le K e_k^2$ với một hằng số $K$. Định lý tiếp theo chứng minh điều này, với một điều kiện Lipschitz cho ma trận Jacobi. Đó là một định lý về các điểm xuất phát gần một nghiệm: nó giả thiết rằng có một nghiệm $\mathbf{p}$, và rằng bạn xuất phát gần nghiệm đó.

::: theorem thm:newton-rn (Hội tụ bậc hai của phương pháp Newton)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{F} \colon U \to \mathbb{R}^n$ khả vi, và cho $\mathbf{p} \in U$ với $\mathbf{F}(\mathbf{p}) = \mathbf{0}$. Giả sử có các số $r > 0$, $\beta$ và $\gamma$ sao cho quả cầu đóng $\bar B = \bar B(\mathbf{p}, r)$ nằm trong $U$ và, với mọi $\mathbf{x}, \mathbf{y}$ thuộc $\bar B$,
$$ D\mathbf{F}(\mathbf{x}) \text{ khả nghịch với } \lVert D\mathbf{F}(\mathbf{x})^{-1} \rVert \le \beta, \qquad \lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{y}) \rVert \le \gamma \lVert \mathbf{x} - \mathbf{y} \rVert . $$
Đặt $K = \beta\gamma$. Nếu $\lVert \mathbf{x}_0 - \mathbf{p} \rVert \le \rho$ với $\rho = \min(r, 1/(2K))$, thì các điểm lặp Newton @eq:inv-newton-step nằm trong $\bar B(\mathbf{p}, \rho)$, chúng hội tụ tới $\mathbf{p}$, và
$$ \lVert \mathbf{x}_{k+1} - \mathbf{p} \rVert \le K \lVert \mathbf{x}_k - \mathbf{p} \rVert^2 \quad \text{với mọi } k \ge 0 . $$ {#eq:inv-newton-quadratic}
:::

::: proof
Cho $\mathbf{x}_k$ nằm trong $\bar B(\mathbf{p}, \rho)$, và đặt $M = D\mathbf{F}(\mathbf{x}_k)$ và $e_k = \lVert \mathbf{x}_k - \mathbf{p} \rVert$. Vì $\mathbf{F}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{x}_{k+1} - \mathbf{p} = \mathbf{x}_k - \mathbf{p} - M^{-1}\big(\mathbf{F}(\mathbf{x}_k) - \mathbf{F}(\mathbf{p})\big) = M^{-1}\Big( M(\mathbf{x}_k - \mathbf{p}) - \big(\mathbf{F}(\mathbf{x}_k) - \mathbf{F}(\mathbf{p})\big) \Big) . $$
Để chặn dấu ngoặc lớn, đặt $\mathbf{G}(\mathbf{x}) = \mathbf{F}(\mathbf{x}) - M\mathbf{x}$. Dấu ngoặc bằng $-\big(\mathbf{G}(\mathbf{x}_k) - \mathbf{G}(\mathbf{p})\big)$. Ma trận Jacobi của $\mathbf{G}$ là $D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x}_k)$. Trên đoạn $[\mathbf{p}, \mathbf{x}_k]$, đoạn này nằm trong quả cầu, chuẩn của nó không quá $\gamma \lVert \mathbf{x} - \mathbf{x}_k \rVert \le \gamma e_k$. Bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) cho $\lVert \mathbf{G}(\mathbf{x}_k) - \mathbf{G}(\mathbf{p}) \rVert \le \gamma e_k \cdot e_k$. Vậy
$$ e_{k+1} \le \lVert M^{-1} \rVert \, \gamma e_k^2 \le \beta\gamma e_k^2 = K e_k^2 . $$
Vì $e_k \le \rho \le 1/(2K)$, điều này cho $e_{k+1} \le (K e_k) e_k \le \tfrac12 e_k$, nên $\mathbf{x}_{k+1}$ cũng nằm trong $\bar B(\mathbf{p}, \rho)$. Theo quy nạp, mọi điểm lặp đều nằm trong quả cầu này, @eq:inv-newton-quadratic đúng với mọi $k$, và $e_k \le 2^{-k} e_0 \to 0$.
:::

::: lean thm:newton-rn
:::

Nếu $\mathbf{F}$ thuộc lớp $C^2$ và $D\mathbf{F}(\mathbf{p})$ khả nghịch, thì có các số $r$, $\beta$ và $\gamma$ như trong định lý. Các đạo hàm cấp hai bị chặn trên một quả cầu đóng nhỏ, điều này cho $\gamma$ theo bất đẳng thức giá trị trung bình áp dụng cho các phần tử của $D\mathbf{F}$. Cận $\beta$ đến từ lập luận của Bước 4 trong chứng minh của @thm:inverse-function: ở nơi $\lVert D\mathbf{F}(\mathbf{p})^{-1} \rVert \, \lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{p}) \rVert \le \tfrac12$, ma trận $D\mathbf{F}(\mathbf{x})$ khả nghịch, và $\lVert D\mathbf{F}(\mathbf{x})^{-1} \rVert \le 2 \lVert D\mathbf{F}(\mathbf{p})^{-1} \rVert$ (@exr:inv-perturbation). Vậy phương pháp Newton hội tụ bậc hai từ mọi điểm xuất phát đủ gần một nghiệm mà tại đó ma trận Jacobi khả nghịch. Trong N1, @thm:newton-quadratic nói điều tương tự cho một phương trình.

Định lý không nói gần bao nhiêu là đủ gần, vì nó giả thiết rằng bạn biết $\mathbf{p}$. Định lý Kantorovich trong @exr:inv-kantorovich chỉ dùng các đại lượng tại điểm xuất phát $\mathbf{x}_0$, và nó chứng minh rằng có một nghiệm.

::: pitfall pit:inv-newton-singular
Phương pháp Newton thất bại ở nơi ma trận Jacobi suy biến. Với đường tròn và hypebol, $\det D\mathbf{F}(x, y) = 2(x^2 - y^2)$, bằng không trên các đường thẳng $y = \pm x$. Từ điểm xuất phát $(0, 0)$ ma trận $D\mathbf{F}$ bằng không, và hàm Go trả về lỗi của một phần tử trụ bằng không. Gần các đường thẳng này, các bước dài và có thể nhảy ra rất xa. Một điểm xuất phát xa mọi nghiệm cũng có thể dẫn tới một chu trình hoặc tới các điểm nằm ngoài miền xác định.
:::

## Miền hút

Từ những điểm xuất phát nào thì phương pháp Newton đi tới một nghiệm cho trước? Tập các điểm xuất phát này là miền hút của nghiệm đó. Ngay trong mặt phẳng, các miền hút đã có thể có hình dạng phức tạp. Xét hệ
$$ x^3 - 3xy^2 = 1, \qquad 3x^2 y - y^3 = 0 , $$
hệ này nói rằng $z^3 = 1$ với số phức $z = x + iy$, vì $(x + iy)^3 = x^3 - 3xy^2 + i(3x^2y - y^3)$. Các nghiệm của nó là ba căn bậc ba của đơn vị, $(1, 0)$ và $\big(-\tfrac12, \pm\tfrac{\sqrt3}{2}\big)$. Ma trận Jacobi của các vế trái là
$$ \begin{bmatrix} 3x^2 - 3y^2 & -6xy \\ 6xy & 3x^2 - 3y^2 \end{bmatrix} , $$
đây là ma trận của phép nhân với số phức $3z^2 = 3(x^2 - y^2) + 6ixy$. Vậy bước Newton @eq:inv-newton-step là phép chia cho $3z^2$, và theo số phức nó có dạng $z \mapsto z - (z^3 - 1)/(3z^2)$. Hàm Go `Basin` chạy nó từ một điểm xuất phát và cho biết nó đi tới nghiệm nào:

```go file=examples/N2/basins/basins.go region=basin
for k := 0; k <= maxIter; k++ {
    for i, r := range Roots {
        if cmplx.Abs(z-r) < tol {
            return i, k
        }
    }
    if z == 0 {
        return -1, k // DF(0) is the zero matrix
    }
    z = Step(z)
}
return -1, maxIter
```

@fig:inv-newton-basins cho thấy kết quả trên một lưới gồm $200 \times 200$ điểm xuất phát. Gần mỗi nghiệm, miền hút của nó là một miền lớn, như @thm:newton-rn dự đoán. Giữa các miền hút, hình có chi tiết ở mọi tỉ lệ: người ta có thể chứng minh rằng mỗi điểm trên biên của một miền hút đều nằm trên biên của cả ba miền hút. Năm 1879, Cayley đã hỏi một mô tả của các miền hút này, và ghi nhận rằng câu hỏi cho các phương trình bậc ba có vẻ khó [@cayley1879]. Câu trả lời chỉ đến cùng với lý thuyết lặp các hàm hữu tỉ trong thế kỷ hai mươi.

::: figure fig:inv-newton-basins {fig=n2-newton-basins width=0.6}
Các miền hút của phương pháp Newton cho $z^3 = 1$, được viết thành một hệ hai phương trình thực, trên hình vuông $[-2, 2]^2$. Mỗi điểm xuất phát có màu của nghiệm mà phương pháp đi tới từ điểm đó. Ba nghiệm được đánh dấu. Các miền hút đối xứng qua phép quay $120^\circ$ quanh gốc tọa độ và qua phép đối xứng qua trục $x$.
:::

::: check chk:inv-newton
1. Thực hiện một bước Newton cho hệ $x^2 + y^2 = 4$, $xy = 1$ từ $(1, 0)$, và kiểm tra điểm $(2.5, 1)$ trong @fig:inv-newton-rn-steps.
2. Với một hệ tuyến tính $A\mathbf{x} = \mathbf{b}$ với $A$ khả nghịch, cần bao nhiêu bước Newton để đi tới nghiệm từ một điểm xuất phát bất kỳ?
:::
