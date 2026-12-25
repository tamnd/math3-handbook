---
title: Quy tắc dây chuyền không còn đúng
source: content/P6-stochastic-calculus/03-ito-formula/01-itof-opening.md
source_hash: "30c8db1b"
translator: agent
reviewed_by: ""
---

Với một quỹ đạo $a$ thuộc $C^1$ và $f$ thuộc $C^1$, quy tắc dây chuyền của phép tính vi tích phân thông thường cho $f(a(t)) = f(a(0)) + \int_0^t f'(a(s)) \, a'(s) \, ds$. Điều này cũng đúng với một quỹ đạo liên tục có biến phân hữu hạn, với tích phân Stieltjes $\int f'(a) \, da$. Thật vậy, với một phân hoạch $0 = t_0 < t_1 < \dots < t_n = t$, định lý giá trị trung bình và tính liên tục của $a$ cho các điểm $s_k$ thuộc $[t_k, t_{k+1}]$ với $f(a(t_{k+1})) - f(a(t_k)) = f'(a(s_k)) \, (a(t_{k+1}) - a(t_k))$. Tổng của các số hạng này là $f(a(t)) - f(a(0))$ với mọi phân hoạch, và khi đường kính dần tới $0$ thì nó dần tới tích phân Stieltjes, vốn tồn tại theo @thm:bv-rs-exists vì $f'(a)$ liên tục. Nếu áp dụng cho một quỹ đạo Brown với $f(x) = x^2$, quy tắc này sẽ cho $B_t^2 = 2 \int_0^t B_s \, dB_s$. Nhưng Mục 2.5 tìm được
$$ B_t^2 = 2 \int_0^t B_s \, dB_s + t , $$
tức là @eq:itoi-bdb. Số hạng thêm $t$ là biến phân bậc hai của $B$.

Công thức Taylor cho thấy một số hạng như vậy từ đâu mà ra, với mọi $f$ thuộc $C^2$. Lấy một phân hoạch $0 = t_0 < \dots < t_n = t$ và viết $\Delta_k B = B_{t_{k+1}} - B_{t_k}$ và $\Delta_k t = t_{k+1} - t_k$. Khi đó
$$ f(B_t) - f(B_0) = \sum_k f'(B_{t_k}) \, \Delta_k B + \frac12 \sum_k f''(\xi_k) \, (\Delta_k B)^2 , $$
với $\xi_k$ nằm giữa $B_{t_k}$ và $B_{t_{k+1}}$. Khi đường kính dần tới $0$, tổng thứ nhất dần tới $\int_0^t f'(B) \, dB$ theo @prop:itoi-riemann. Với một quỹ đạo có biến phân hữu hạn, tổng thứ hai dần tới $0$. Với $B$ thì không: $(\Delta_k B)^2$ có trung bình $\Delta_k t$, các tổng bình phương dần tới $t$, và tổng thứ hai xử sự như $\frac12 \sum_k f''(B_{t_k}) \, \Delta_k t$, vốn dần tới $\frac12 \int_0^t f''(B_s) \, ds$. Vậy ta chờ đợi kết quả là
$$ f(B_t) = f(B_0) + \int_0^t f'(B_s) \, dB_s + \frac12 \int_0^t f''(B_s) \, ds . $$ {#eq:itof-one}
Quy tắc dễ nhớ là $(dB)^2 = dt$: trong khai triển của $df(B)$ đến cấp hai, bình phương của $dB$ có cùng độ lớn với $dt$ nên được giữ lại. Mục 3.3 chứng minh @eq:itof-one dưới dạng tổng quát, và @exr:itof-taylor biến chính lập luận Taylor này thành một chứng minh.

::: example ex:itof-exp (Hàm mũ của một quỹ đạo Brown)
Lấy $f(x) = e^x$, nên $f' = f'' = f$, và quỹ đạo của @ex:itoi-three-sums trên $[0, 1]$ với $2000$ bước, kết thúc tại $B_1 = -0.0520$. Độ thay đổi là $e^{B_1} - 1 = -0.0507$. Tổng trái của $e^{B} \, dB$ là $-0.7394$, nên quy tắc dây chuyền sai lệch khoảng $0.689$ so với độ thay đổi. Một nửa tổng trái của $e^{B} \, dt$ là $0.7033$, và hai tổng của @eq:itof-one cộng lại cho $-0.0361$. Sai số còn lại, khoảng $-0.015$, do lưới gây ra; nếu cứ mười điểm của cùng quỹ đạo chỉ giữ lại một điểm, tức là với $200$ bước, thì sai số này khoảng $-0.077$. @fig:itof-taylor theo dõi ba số hạng theo thời gian.
:::

::: algorithm alg:itof-terms (Các số hạng của công thức dọc theo một quỹ đạo)
Hàm `ExpTerms` đọc một quỹ đạo trên một lưới của $[0, t]$ và trả về độ thay đổi $e^{B_t} - e^{B_0}$ cùng hai tổng của @eq:itof-one với $f(x) = e^x$.

```go file=examples/P6/itoformula/itoformula.go region=terms
for k := 0; k < n; k++ {
    e := math.Exp(b[k])          // f'(B) = f''(B) = e^B at the left end
    first += e * (b[k+1] - b[k]) // the sum of f'(B) dB
    second += 0.5 * e * h        // the sum of f''(B) dt / 2
}
```
:::

::: check chk:itof-opening
1. Quy tắc dây chuyền của phép tính vi tích phân thông thường dự đoán gì cho $B_t^3$, và @eq:itof-one thêm số hạng nào?
2. Vì sao tổng thứ hai của khai triển Taylor dần tới $0$ với một quỹ đạo thuộc $C^1$?
:::
