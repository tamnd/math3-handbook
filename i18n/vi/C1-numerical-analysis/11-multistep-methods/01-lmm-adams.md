---
title: Các phương pháp Adams
source: content/C1-numerical-analysis/11-multistep-methods/01-lmm-adams.md
source_hash: "e63cfb5c"
translator: agent
reviewed_by: ""
---

Cho $y$ là nghiệm của bài toán giá trị ban đầu @eq:osm-ivp trong $\mathbb{R}^{d}$, với bước $h$, các điểm $t_n = t_0 + nh$ và các giá trị xấp xỉ $y_n$ của $y(t_n)$. Ta viết $f_n = f(t_n, y_n)$. Một phương pháp một bước quên $f_{n - 1}, f_{n - 2}, \dots$ sau khi đã dùng chúng. Các phương pháp Adams giữ chúng lại. Các phương pháp này xuất phát từ dạng tích phân của phương trình,
$$ y(t_{n + k}) = y(t_{n + k - 1}) + \int_{t_{n + k - 1}}^{t_{n + k}} f(t, y(t)) \, dt , $$ {#eq:lmm-integral}
và thay hàm dưới dấu tích phân bằng một đa thức đi qua các giá trị đã biết của $f$.

## Các phương pháp Adams-Bashforth

Giả sử $y_n, \dots, y_{n + k - 1}$ đã biết, và do đó $f_n, \dots, f_{n + k - 1}$ cũng đã biết. Gọi $p$ là đa thức bậc không quá $k - 1$ với $p(t_{n + j}) = f_{n + j}$ cho $j = 0, \dots, k - 1$ (@eq:itp-problem). Đặt $p$ vào @eq:lmm-integral thay cho hàm dưới dấu tích phân. Theo biến $s = (t - t_n)/h$, các nút là $0, 1, \dots, k - 1$, và với cơ sở Lagrange $\ell_0, \dots, \ell_{k - 1}$ của các nút này (@eq:itp-lagrange), đa thức nội suy là $p(t_n + sh) = \sum_j f_{n + j} \ell_j(s)$. Vậy
$$ y_{n + k} = y_{n + k - 1} + h \sum_{j = 0}^{k - 1} \beta_j f_{n + j} , \qquad \beta_j = \int_{k - 1}^{k} \ell_j(s) \, ds . $$ {#eq:lmm-ab}
Đây là **phương pháp Adams-Bashforth** $k$ bước. Nó là phương pháp hiện: $y_{n + k}$ được cho bởi các giá trị đã biết. @fig:lmm-adams-interpolant minh họa ý tưởng với $k = 3$. Đa thức nội suy qua ba giá trị trước đó của $f$ được kéo dài sang bước tiếp theo, và diện tích dưới nó là số gia.

::: figure fig:lmm-adams-interpolant {fig=c1-lmm-adams-interpolant width=0.75}
Phương pháp Adams-Bashforth với $k = 3$ và $h = 1$. Đa thức bậc hai $p$ (màu nhấn) nội suy $g(t) = f(t, y(t))$ (màu xám) tại $t_n$, $t_{n + 1}$ và $t_{n + 2}$. Diện tích tô dưới $p$ trên $[t_{n + 2}, t_{n + 3}]$ là $h (5 f_n - 16 f_{n + 1} + 23 f_{n + 2})/12$, tức số gia $y_{n + 3} - y_{n + 2}$.
:::

Với $k = 3$, cơ sở là $\ell_0(s) = \frac{1}{2} (s - 1)(s - 2)$, $\ell_1(s) = -s (s - 2)$ và $\ell_2(s) = \frac{1}{2} s (s - 1)$. Với $u = s - 2$,
$$ \beta_0 = \int_0^1 \tfrac{1}{2} u (u + 1) \, du = \tfrac{5}{12} , \quad \beta_1 = -\int_0^1 u (u + 2) \, du = -\tfrac{16}{12} , \quad \beta_2 = \int_0^1 \tfrac{1}{2} (u + 1)(u + 2) \, du = \tfrac{23}{12} . $$
Cùng phép tính đó với $k = 1, 2, 4$ cho các hàng đầu của bảng dưới đây. Với $k = 1$, đa thức nội suy là hằng số $f_n$, và phương pháp là phương pháp Euler. Tổng các trọng số bằng 1, vì hằng số $f = 1$ được nội suy đúng và tích phân của nó trên một bước bằng $h$.

| Phương pháp | Công thức |
| --- | --- |
| AB1 | $y_{n + 1} = y_n + h f_n$ |
| AB2 | $y_{n + 2} = y_{n + 1} + \frac{h}{2} (3 f_{n + 1} - f_n)$ |
| AB3 | $y_{n + 3} = y_{n + 2} + \frac{h}{12} (23 f_{n + 2} - 16 f_{n + 1} + 5 f_n)$ |
| AB4 | $y_{n + 4} = y_{n + 3} + \frac{h}{24} (55 f_{n + 3} - 59 f_{n + 2} + 37 f_{n + 1} - 9 f_n)$ |
| AM1 | $y_{n + 1} = y_n + h f_{n + 1}$ |
| AM2 | $y_{n + 1} = y_n + \frac{h}{2} (f_{n + 1} + f_n)$ |
| AM3 | $y_{n + 2} = y_{n + 1} + \frac{h}{12} (5 f_{n + 2} + 8 f_{n + 1} - f_n)$ |
| AM4 | $y_{n + 3} = y_{n + 2} + \frac{h}{24} (9 f_{n + 3} + 19 f_{n + 2} - 5 f_{n + 1} + f_n)$ |

Chương trình tính các trọng số bằng phân số chính xác. Nó dựng cơ sở Lagrange bằng `math/big`, lấy tích phân, và nhận được bảng cho mọi $k$. Ta đặt tên các phương pháp theo bậc của chúng, như trong bảng: ABp có $p$ bước.

```go file=examples/C1/multistep/multistep.go region=adams-bashforth
nodes := make([]int, p) // f is interpolated at t_n, ..., t_{n+p-1}
for j := range nodes {
    nodes[j] = j
}
return adams("AB"+itoa(p), p, nodes) // and the interpolant is integrated over [t_{n+p-1}, t_{n+p}]
```

## Các phương pháp Adams-Moulton

Đa thức nội suy của phương pháp Adams-Bashforth được dùng bên ngoài các nút của nó, nơi phép nội suy kém chính xác nhất (@thm:itp-error). **Phương pháp Adams-Moulton** $k$ bước thêm điểm mới vào làm một nút. Đa thức nội suy $p$ của nó có bậc không quá $k$ và có các nút $t_n, \dots, t_{n + k}$, và
$$ y_{n + k} = y_{n + k - 1} + h \sum_{j = 0}^{k} \beta_j f_{n + j} , \qquad \beta_j = \int_{k - 1}^{k} \ell_j(s) \, ds , $$ {#eq:lmm-am}
giờ đây với cơ sở của $k + 1$ nút $0, \dots, k$. Giá trị $f_{n + k} = f(t_{n + k}, y_{n + k})$ phụ thuộc vào ẩn $y_{n + k}$, nên phương pháp là ẩn. Với $k = 1$, nó là [[trapezoidal-method|phương pháp hình thang]], và [[implicit-euler-method|phương pháp Euler ẩn]] là trường hợp với một nút duy nhất $t_{n + 1}$. Bảng liệt kê AMp, phương pháp bậc $p$ với $p - 1$ bước (một bước khi $p = 1$).

```go file=examples/C1/multistep/multistep.go region=adams-moulton
k := max(p-1, 1)
nodes := make([]int, p) // f is interpolated at the p points t_{n+k-p+1}, ..., t_{n+k}, the new one included
for j := range nodes {
    nodes[j] = k - p + 1 + j
}
return adams("AM"+itoa(p), k, nodes)
```

Phương trình cho $y_{n + k}$ có dạng $z = g + h \beta_k f(t_{n + k}, z)$ với $g$ đã biết. Như trong @prop:osm-implicit-solvable, nó có đúng một nghiệm khi $h \lvert \beta_k \rvert L < 1$, và phép lặp điểm bất động hội tụ đến nghiệm đó. Phương pháp Newton cũng dùng được với $h$ lớn hơn.

## Sai số địa phương

Sai số của một bước đến từ sai số của đa thức nội suy. Giả sử các giá trị $y_n, \dots, y_{n + k - 1}$ là đúng, $y_{n + j} = y(t_{n + j})$. Khi đó các giá trị của $f$ là các giá trị của $y'$, và sai số của giá trị mới là tích phân của sai số nội suy của $y'$.

::: proposition prop:lmm-adams-coefficients (Sai số của các phương pháp Adams) {lean="none: chứng minh cần sai số của phép nội suy đa thức, mà thư viện này chưa phát biểu"}
Cho $y$ là một nghiệm vô hướng, và cho các giá trị $y_n, \dots, y_{n + k - 1}$ là đúng. Nếu $y \in C^{k + 1}$, phương pháp Adams-Bashforth @eq:lmm-ab cho
$$ y(t_{n + k}) - y_{n + k} = \gamma_k h^{k + 1} y^{(k + 1)}(\xi) , \qquad \gamma_k = \frac{1}{k!} \int_{k - 1}^{k} s (s - 1) \cdots (s - k + 1) \, ds , $$
với một $\xi \in (t_n, t_{n + k})$ nào đó. Nếu $y \in C^{k + 2}$ và $y_{n + k}$ là nghiệm của @eq:lmm-am, thì $y(t_{n + k}) - y_{n + k} - h \beta_k (f(t_{n + k}, y(t_{n + k})) - f_{n + k}) = \gamma_{k + 1}^{*} h^{k + 2} y^{(k + 2)}(\xi)$ với $\gamma_{k + 1}^{*} = \frac{1}{(k + 1)!} \int_{k - 1}^{k} s (s - 1) \cdots (s - k) \, ds$. Đặc biệt, phương pháp Adams-Bashforth là đúng khi $y$ là một đa thức bậc không quá $k$, và phương pháp Adams-Moulton là đúng khi $y$ có bậc không quá $k + 1$.
:::

::: proof
Xét trường hợp Adams-Bashforth. Vì các giá trị là đúng nên $f_{n + j} = y'(t_{n + j})$, và $p$ nội suy $g = y'$. Trừ @eq:lmm-ab khỏi @eq:lmm-integral: $y(t_{n + k}) - y_{n + k} = \int (g - p) \, dt$ trên $[t_{n + k - 1}, t_{n + k}]$. Theo @thm:itp-error, $g(t) - p(t) = g^{(k)}(\xi_t) \, \ell(t) / k!$ với đa thức nút $\ell(t) = \prod_{j < k} (t - t_{n + j})$. Bên trong bước cuối, $\ell$ không có không điểm, nên nó giữ một dấu. Thương $(g - p)/\ell$ liên tục ở đó và nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của $g^{(k)}/k!$ trên $[t_n, t_{n + k}]$. Theo định lý giá trị trung bình cho tích phân, $\int (g - p) = c \int \ell$ với một $c$ nằm giữa hai giá trị này, và theo định lý giá trị trung gian, $c = g^{(k)}(\xi)/k!$ với một $\xi$ nào đó. Cuối cùng $g^{(k)} = y^{(k + 1)}$, và $\int \ell \, dt = h^{k + 1} \int_{k - 1}^{k} s (s - 1) \cdots (s - k + 1) \, ds$. Trường hợp Adams-Moulton giống như vậy với nút thêm $t_{n + k}$; số hạng thêm ở vế trái xuất hiện vì $f_{n + k}$ được tính từ $y_{n + k}$ chứ không từ $y(t_{n + k})$.
:::

Vậy phương pháp với $k$ giá trị trước đó của $f$ có sai số địa phương $O(h^{k + 1})$, và phương pháp ẩn với cùng $k$ có sai số $O(h^{k + 2})$. Các hằng số là $\gamma_1, \dots, \gamma_4 = \frac{1}{2}, \frac{5}{12}, \frac{3}{8}, \frac{251}{720}$ cho AB1 đến AB4, và $\gamma^{*} = -\frac{1}{2}, -\frac{1}{12}, -\frac{1}{24}, -\frac{19}{720}$ cho AM1 đến AM4. Với cùng một bậc, phương pháp ẩn có hằng số nhỏ hơn: nhỏ hơn 5 lần với bậc 2, 9 lần với bậc 3 và khoảng 13 lần với bậc 4. @fig:lmm-adams-errors đo điều này trên $y' = y \cos t$, $y(0) = 1$, với nghiệm $e^{\sin t}$. Các đường có hệ số góc từ $-1$ đến $-4$, nên ABp và AMp hội tụ với bậc $p$. Sai số toàn cục kém sai số địa phương một lũy thừa của $h$, như với các phương pháp một bước; @sec:lmm-equivalence chứng minh điều này.

::: figure fig:lmm-adams-errors {fig=c1-lmm-adams-errors width=0.8}
Sai số tại $t = 1$ của $y' = y \cos t$, $y(0) = 1$ với AB1 đến AB4 (nét liền) và AM1 đến AM4 (nét đứt) theo số bước $n$, với các giá trị khởi đầu từ phương pháp Runge-Kutta cổ điển. Các đường cùng màu có cùng bậc $p = 1, 2, 3, 4$ và hệ số góc $-p$. Với $n = 320$, sai số của AB4 và AM4 là $7.2 \cdot 10^{-11}$ và $5.5 \cdot 10^{-12}$.
:::

## Dự báo và hiệu chỉnh

Một phương pháp ẩn cần một bộ giải ở mỗi bước. Một giá trị khởi đầu tốt làm cho bộ giải chạy ngắn, và phương pháp hiện cùng bậc cho một giá trị như vậy. Đây là ý tưởng của một **phương pháp dự báo và hiệu chỉnh**. Một bước của cặp ABp và AMp có bốn phần, được đặt tên theo các chữ cái của chúng:

1. P (dự báo): $y^{P}$ bằng ABp từ các giá trị trước đó.
2. E (tính giá trị): $f^{P} = f(t_{n + k}, y^{P})$.
3. C (hiệu chỉnh): $y^{C}$ bằng AMp, với $f^{P}$ thay cho ẩn $f_{n + k}$.
4. E (tính giá trị): $f_{n + k} = f(t_{n + k}, y^{C})$, giá trị cho các bước sau.

Sơ đồ PECE này là một bước lặp điểm bất động cho phương trình hiệu chỉnh, xuất phát từ giá trị dự báo. Nó là phương pháp hiện và tốn hai lần tính $f$ cho mỗi bước. Nếu các giá trị là đúng, giá trị dự báo có sai số $O(h^{p + 1})$. Khi đó $f^{P}$ khác giá trị đúng một lượng $O(h^{p + 1})$, và bước hiệu chỉnh dùng nó với thừa số $h \beta_k$. Vậy $y^{C}$ khác nghiệm của phương trình hiệu chỉnh một lượng $O(h^{p + 2})$, và cặp này có bậc $p$ và có sai số gần bằng sai số của bước hiệu chỉnh.

```go file=examples/C1/multistep/multistep.go region=pece
yp := append([]float64(nil), ys[m-1]...) // P: y^P = y_{m-1} + h sum beta*_j f_{m-p+j}
for j := 0; j < p; j++ {
    for i := range yp {
        yp[i] += h * bp[j] * fs[m-p+j][i]
    }
}
fp := f(t, yp)                           // E
yc := append([]float64(nil), ys[m-1]...) // C: y^C = y_{m-1} + h (sum beta_j f_{m-kc+j} + beta_kc f^P)
for j := 0; j < kc; j++ {
    for i := range yc {
        yc[i] += h * bc[j] * fs[m-kc+j][i]
    }
}
for i := range yc {
    yc[i] += h * bc[kc] * fp[i]
}
ys = append(ys, yc)
fs = append(fs, f(t, yc)) // E
```

Cặp này cũng tự ước lượng sai số của nó, mà không tốn thêm chi phí. Gọi $C^{*} = \gamma_p$ và $C = \gamma_p^{*}$ là các hằng số của ABp và AMp. Với các giá trị trước đó đúng,
$$ y(t_{n + k}) - y^{P} \approx C^{*} h^{p + 1} y^{(p + 1)} , \qquad y(t_{n + k}) - y^{C} \approx C h^{p + 1} y^{(p + 1)} . $$
Trừ hai đẳng thức: $y^{C} - y^{P} \approx (C^{*} - C) h^{p + 1} y^{(p + 1)}$. Vậy
$$ y(t_{n + k}) - y^{C} \approx \frac{C}{C^{*} - C} \, (y^{C} - y^{P}) . $$ {#eq:lmm-milne}
Đây là mẹo Milne. Thừa số là $-\frac{1}{6}$ với $p = 2$ và $-\frac{19}{270}$ với $p = 4$. Hiệu của hai kết quả cùng bậc ước lượng sai số, như với cách chia đôi bước của Chương 10. Trên một bài toán thử, các phép thử Go kiểm tra rằng ước lượng nằm giữa 0.7 và 1.4 lần sai số địa phương thật. Một chương trình so sánh nó với dung sai, rồi chấp nhận hoặc loại bỏ bước.

## Chi phí so với các phương pháp Runge-Kutta

Phương pháp Runge-Kutta cổ điển bậc 4 cần bốn lần tính $f$ cho mỗi bước. AB4 cần một lần, và cặp PECE bậc 4 cần hai lần. Khi các lần tính chiếm phần lớn chi phí, như với quỹ đạo của các hành tinh trong hệ nhiều vật hoặc với $f$ cho bởi một mô phỏng lớn, đây là một thừa số từ 2 đến 4. Cái giá phải trả là phương pháp cần $k$ giá trị khởi đầu, và việc đổi bước không miễn phí: các giá trị trước đó nằm trên lưới cũ. @sec:lmm-practice trở lại cả hai điểm này. Trước hết ta cần lý thuyết của phương pháp tổng quát, lý thuyết này sẽ chỉ ra rằng không phải mọi cách chọn hệ số đều dùng được.

::: pitfall pit:lmm-start-order
Các giá trị khởi đầu $y_1, \dots, y_{k - 1}$ phải chính xác như phương pháp. Nếu AB4 khởi đầu bằng các bước Euler, sai số $O(h^{2})$ của các giá trị khởi đầu làm hỏng bậc 4 của mọi giá trị sau đó. Một phương pháp Runge-Kutta bậc $p$, hoặc bậc $p - 1$ cho vài bước khởi đầu, giữ được bậc.
:::

::: check chk:lmm-adams
1. Chứng minh rằng tổng các trọng số $\beta_j$ của @eq:lmm-ab bằng 1 với mọi $k$.
2. Thực hiện một bước AB2 cho $y' = -y$ với $h = 0.1$, $y_0 = 1$ và $y_1 = e^{-0.1}$. So sánh $y_2$ với $e^{-0.2}$.
3. Trong một bước PECE bậc 2, $y^{P} = 1.2340$ và $y^{C} = 1.2316$. Hãy ước lượng sai số của $y^{C}$.
:::
