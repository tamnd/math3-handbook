---
title: "Phương trình Laplace rời rạc"
source: content/N9-partial-differential-equations/03-laplace-equation/09-plp-discrete.md
source_hash: "e429cebd"
translator: agent
reviewed_by: ""
---

## Giá trị trung bình trên một lưới

Cho $Q = (0, 1)^2$ và $h = \frac1N$ với $N \ge 2$. Các điểm lưới là $(ih, jh)$ với $0 \le i, j \le N$. Một điểm lưới là điểm trong nếu nó nằm trong $Q$, và là điểm biên nếu nó nằm trên $\partial Q$ và không phải là một góc. Mỗi điểm trong $P$ có bốn điểm láng giềng $P_{\mathrm e}, P_{\mathrm w}, P_{\mathrm n}, P_{\mathrm s}$ cách nó một khoảng $h$ về phía đông, tây, bắc và nam. Với một hàm $U$ trên lưới, đặt
$$ \Delta_h U(P) = \frac{U(P_{\mathrm e}) + U(P_{\mathrm w}) + U(P_{\mathrm n}) + U(P_{\mathrm s}) - 4U(P)}{h^2} . $$ {#eq:plp-discrete-laplacian}
Phương trình $\Delta_h U(P) = 0$ nói rằng $U(P)$ là trung bình các giá trị tại bốn điểm láng giềng. Vậy ở đây tính chất giá trị trung bình chính là định nghĩa, và nguyên lý cực đại suy ra như trước.

::: lemma lem:plp-discrete-maximum (Nguyên lý cực đại rời rạc)
Giả sử $\Delta_h W \ge 0$ tại mọi điểm trong. Khi đó giá trị lớn nhất của $W$ trên các điểm trong và các điểm biên đạt được tại một điểm biên.
:::

::: proof
Gọi $M$ là giá trị lớn nhất, và giả sử nó đạt được tại một điểm trong $P$. Khi đó $M = W(P)$ không vượt quá trung bình các giá trị tại bốn điểm láng giềng, và không giá trị nào trong số đó vượt quá $M$. Vậy cả bốn giá trị đều bằng $M$. Đi từ $P$ về phía tây và lặp lại lập luận. Sau không quá $N - 1$ bước, ta tới một điểm biên có giá trị $M$.
:::

::: lean lem:plp-discrete-maximum
:::

Các phương trình năm điểm cho $-\Delta u = f$ trên $Q$, $u = g$ trên $\partial Q$, là
$$ -\Delta_h U = f \ \text{ tại các điểm trong} , \qquad U = g \ \text{ tại các điểm biên} . $$ {#eq:plp-five-point}
Đây là $(N - 1)^2$ phương trình tuyến tính với $(N - 1)^2$ ẩn. Nếu $f = 0$ và $g = 0$ thì bổ đề áp dụng cho $U$ và $-U$ cho $U = 0$. Một hệ tuyến tính vuông mà hệ thuần nhất tương ứng chỉ có nghiệm $0$ thì có đúng một nghiệm với mọi dữ kiện. Trên lưới, tính duy nhất cho ngay sự tồn tại.

::: proposition prop:plp-five-point (Sai số của các phương trình năm điểm) {lean="none: needs the discrete maximum principle with a comparison function and Taylor bounds for the five-point stencil, a long computation not done here"}
Cho $u$ lớp $C^4$ trên một tập mở chứa $\bar Q$, cho $-\Delta u = f$ trên $Q$, và cho $U$ là nghiệm của @eq:plp-five-point với $g = u$. Giả sử $|u_{xxxx}| \le M$ và $|u_{yyyy}| \le M$ trên $\bar Q$. Khi đó tại mọi điểm trong và điểm biên
$$ |U - u| \le \frac{M h^2}{48} . $$ {#eq:plp-five-point-error}
:::

::: proof
Theo @prop:hder-five-point, tại các điểm trong ta có $|\Delta_h u - \Delta u| \le \tau$ với $\tau = \frac{M h^2}{6}$. Vì ở đó $\Delta_h U = -f = \Delta u$, sai số $E = U - u$ thỏa mãn $|\Delta_h E| \le \tau$, và $E = 0$ tại các điểm biên.

Đặt $q(x) = \frac14 |x - c|^2$, với $c$ là tâm của hình vuông. Với các đa thức bậc $2$, toán tử $\Delta_h$ là chính xác, nên $\Delta_h q = 1$. Khi đó $W = \pm E + \tau q$ có $\Delta_h W \ge 0$. Theo @lem:plp-discrete-maximum, $W$ không vượt quá giá trị lớn nhất của nó trên các điểm biên, nơi $E = 0$ và $q \le \frac14 \cdot \frac12 = \frac18$. Vì $q \ge 0$ nên $\pm E \le W \le \frac{\tau}{8} = \frac{M h^2}{48}$.
:::

Đây là dạng rời rạc của @prop:plp-bound, với cùng hàm bậc hai. Với $u = \sin(\pi x) \sinh(\pi y) / \sinh \pi$ ta có $M = \pi^4$. Chương trình tìm được các sai số sau:

| $N$ | Sai số lớn nhất | Cận $\pi^4 h^2/48$ | Thừa số |
| --- | --- | --- | --- |
| $8$ | $4.32 \cdot 10^{-3}$ | $3.17 \cdot 10^{-2}$ | |
| $16$ | $1.11 \cdot 10^{-3}$ | $7.93 \cdot 10^{-3}$ | $3.90$ |
| $32$ | $2.78 \cdot 10^{-4}$ | $1.98 \cdot 10^{-3}$ | $3.99$ |
| $64$ | $6.96 \cdot 10^{-5}$ | $4.95 \cdot 10^{-4}$ | $3.99$ |

Khi $h$ giảm một nửa, sai số giảm theo một thừa số gần bằng $4$.

::: example ex:plp-grid-center (Một phần tư trên lưới)
Lấy hình vuông có cạnh trên ở nhiệt độ $1$ và các cạnh kia ở nhiệt độ $0$, và cho $N$ chẵn, để tâm là một điểm lưới. Tổng của bốn nghiệm lưới đã quay có các giá trị biên bằng $1$, nên nó bằng $1$ tại mọi điểm trong. Do đó $U(c) = \frac14$ chính xác, với mỗi $N$ chẵn. Với $N = 2$ chỉ có một ẩn, và nó là trung bình của $1, 0, 0, 0$.

Hàm $u$ này không thuộc lớp $C^4$ đến tận các góc, nên @prop:plp-five-point không áp dụng được cho nó. Gần hai góc nóng, sai số lớn hơn.
:::

## Phương pháp giảm dư

Ta có thể giải các phương trình bằng cách lấy trung bình lặp đi lặp lại. Đi qua các điểm trong và thay $U(P)$ bằng giá trị làm cho phương trình tại $P$ đúng. Tốt hơn là cố ý đi quá đà, với một thừa số $\omega$ lớn hơn $1$.

::: algorithm alg:plp-relax (Phương pháp giảm dư với một thừa số)
Đầu vào: $N$, các hàm $f$ và $g$, một thừa số $\omega$ và một ngưỡng sai số. Đầu ra: một nghiệm xấp xỉ $U$ của @eq:plp-five-point.

1. Đặt $U = g$ tại các điểm biên và $U = 0$ tại các điểm trong.
2. Với mỗi điểm trong $P$, theo từng hàng, tính $d$ bằng trung bình của bốn điểm láng giềng cộng $\frac{h^2}{4} f(P)$ trừ $U(P)$. Thay ngay $U(P)$ bằng $U(P) + \omega d$.
3. Lặp lại bước 2 cho đến khi mọi $|d|$ trong một lượt quét đều không vượt quá ngưỡng sai số.
:::

```go file=examples/N9/laplace/laplace.go region=sweep
// Sweep does one step of relaxation with the factor omega for
// -Laplace(u) = f, and returns the largest residual that it met.
func Sweep(u Grid, f func(x, y float64) float64, omega float64) float64 {
    n := len(u) - 1
    h := 1 / float64(n)
    worst := 0.0
    for i := 1; i < n; i++ {
        for j := 1; j < n; j++ {
            mean := (u[i+1][j] + u[i-1][j] + u[i][j+1] + u[i][j-1]) / 4
            d := mean + h*h/4*f(float64(i)*h, float64(j)*h) - u[i][j]
            u[i][j] += omega * d
            worst = math.Max(worst, math.Abs(d))
        }
    }
    return worst
}
```

::: proposition prop:plp-relax (Phương pháp giảm dư hội tụ) {lean="none: Mathlib has no convergence of the Jacobi or Gauss-Seidel relaxation for the discrete Laplacian"}
Với mỗi $\omega$ thỏa mãn $0 < \omega < 2$ và mỗi giá trị xuất phát, các giá trị của @alg:plp-relax, khi bỏ quy tắc dừng, hội tụ tới nghiệm của @eq:plp-five-point.
:::

::: proof
Cố định các giá trị biên, và đặt
$$ J(U) = \frac12 \sum (U(P) - U(P'))^2 - h^2 \sum_P f(P) U(P) . $$ {#eq:plp-energy}
Tổng thứ nhất lấy trên các cặp láng giềng có ít nhất một điểm trong, và tổng thứ hai lấy trên các điểm trong. Như một hàm của $U(P)$ khi các giá trị khác cố định, $J$ bằng $2U(P)^2$ cộng các số hạng bậc thấp hơn, và đạo hàm của nó là $4U(P) - \sum U(P') - h^2 f(P) = -4d$. Vậy việc thay đổi $U(P)$ một lượng $\omega d$ làm $J$ thay đổi một lượng
$$ -4d \cdot \omega d + 2 (\omega d)^2 = -2\omega(2 - \omega) d^2 \le 0 . $$ {#eq:plp-energy-step}
Phần bậc hai của $J$ dương khi $U \ne 0$. Thật vậy, nếu nó bằng $0$ với một hàm lưới có các giá trị biên bằng $0$ thì mọi cặp láng giềng có giá trị bằng nhau, và $U = 0$. Vậy $J$ bị chặn dưới, và tổng mọi $d^2$ qua mọi bước là hữu hạn. Do đó $d \to 0$.

Trong một lượt quét, mỗi giá trị thay đổi không quá $\omega \max |d|$. Vậy sau lượt quét, phần dư của mọi phương trình cũng nhỏ, và chúng dần tới $0$ qua các lượt quét. Ma trận của hệ khả nghịch, nên các giá trị hội tụ tới nghiệm.
:::

Trạng thái dừng có năng lượng $J$ nhỏ nhất. Chương 8 chứng minh điều này cho chính phương trình Laplace. Tốc độ phụ thuộc mạnh vào $\omega$. Với $N = 32$ và hình vuông có một cạnh nóng, chương trình cần $1820$ lượt quét cho đến khi $|d| \le 10^{-10}$ với $\omega = 1$, nhưng chỉ cần $626$ lượt với $\omega = 1.5$ và $137$ lượt với $\omega = 1.82$. Với $\omega = 1.9$ nó cần $226$ lượt. @fig:plp-relax cho thấy sai số giảm như thế nào.

::: figure fig:plp-relax {fig=n9-plp-relax width=0.8}
Hình vuông có một cạnh nóng, $N = 32$, với ba thừa số $\omega$: hiệu lớn nhất so với nghiệm của các phương trình năm điểm, theo số lượt quét. Trục đứng có thang lôgarit.
:::

::: pitfall pit:plp-small-change (Thay đổi nhỏ không có nghĩa là sai số nhỏ)
Với $\omega = 1$, các thay đổi $d$ trở nên nhỏ từ rất lâu trước khi sai số nhỏ. Với $N = 32$, sau nhiều lượt quét, sai số vào khoảng $100$ lần $|d|$. Một phép thử an toàn dùng giá trị lớn nhất $\tau$ của $|\Delta_h U + f|$ sau lượt quét. Theo chứng minh của @prop:plp-five-point, sai số không vượt quá $\frac{\tau}{8}$.
:::

::: check chk:plp-discrete
1. Giải @eq:plp-five-point bằng tay với $N = 3$, $f = 0$, giá trị $1$ tại các điểm biên phía trên và $0$ tại các điểm còn lại.
2. Với $N$ nào thì @eq:plp-five-point-error bảo đảm một sai số không quá $10^{-6}$ nếu $M = \pi^4$?
3. Phương pháp giảm dư với $\omega = 2$ làm gì với $J$? Nó có thể hội tụ từ một giá trị xuất phát không phải là nghiệm không?
:::
