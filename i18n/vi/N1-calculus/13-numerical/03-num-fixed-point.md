---
title: Phép lặp điểm bất động
source: content/N1-calculus/13-numerical/03-num-fixed-point.md
source_hash: "ee900d98"
translator: agent
reviewed_by: ""
---

Phương trình $x^3 + x - 1 = 0$ có một nghiệm thực $p \approx 0.6823$. Viết dưới dạng $x(1 + x^2) = 1$, phương trình nói rằng nghiệm là một điểm bất động của $g(x) = 1/(1 + x^2)$ theo nghĩa của @def:int-fixed-point. Phương pháp đơn giản nhất cho $x = g(x)$ đưa mỗi đầu ra trở lại làm đầu vào: $x_{n+1} = g(x_n)$. Xuất phát từ $x_0 = 0$, ta được bảng dưới đây.

| $n$ | $x_n$ | $x_n - p$ |
| --- | --- | --- |
| 0 | $0$ | $-6.8 \cdot 10^{-1}$ |
| 1 | $1$ | $3.2 \cdot 10^{-1}$ |
| 4 | $0.6097560976$ | $-7.3 \cdot 10^{-2}$ |
| 10 | $0.6775383809$ | $-4.8 \cdot 10^{-3}$ |
| 30 | $0.6823272534$ | $-5.5 \cdot 10^{-7}$ |

Các sai số đổi dấu, và mỗi sai số xấp xỉ $0.64$ lần sai số trước nó. Cùng nghiệm đó là một điểm bất động của $h(x) = 1 - x^3$, nhưng phép lặp của $h$ xuất phát từ $x_0 = 0.5$ cho $0.875$, $0.330$, $0.964$, $0.104$, và sau tám bước nó dao động giữa $0$ và $1$. Sự khác biệt nằm ở hệ số góc gần $p$: $g'(p) \approx -0.635$, và $h'(p) = -3p^2 \approx -1.397$.

Biểu đồ mạng nhện của @fig:num-cobweb cho thấy lý do. Từ điểm $(x_n, x_n)$ trên đường chéo, đi theo phương thẳng đứng tới đồ thị tại $(x_n, g(x_n))$, rồi theo phương nằm ngang trở lại đường chéo tại $(x_{n+1}, x_{n+1})$. Nếu gần điểm bất động đồ thị ít dốc hơn đường chéo, đường đi khép dần vào điểm đó; nếu đồ thị dốc hơn, đường đi rời xa.

::: figure fig:num-cobweb {fig=n1-cobweb width=0.85}
Các biểu đồ mạng nhện. (a) Ánh xạ $g(x) = 1/(1 + x^2)$ xuất phát từ $x_0 = 0$: hệ số góc của $g$ gần điểm bất động $p$ nằm giữa $-1$ và $0$, và đường đi xoắn ốc vào trong. (b) Ánh xạ $g(x) = (x^2 + 2)/3$ có các điểm bất động 1 và 2, với $g'(1) = 2/3$ và $g'(2) = 4/3$. Từ $1.7$, đường đi là một bậc thang đi xuống tới 1; từ $2.1$, nó leo ra xa khỏi 2.
:::

::: definition def:contraction (Ánh xạ co)
Cho $I$ là một khoảng. Một hàm $g : I \to I$ là một **ánh xạ co** nếu có một hằng số $L$ với $0 \le L < 1$ và
$$ \lvert g(x) - g(y) \rvert \le L \lvert x - y \rvert \qquad \text{với mọi } x, y \in I . $$ {#eq:num-contraction}
Số $L$ là một hằng số co của $g$.
:::

::: lean def:contraction
:::

Cả hai điều kiện đều quan trọng. Ánh xạ $x + 1/x$ trên $[1, \infty)$ làm co mọi khoảng cách, nhưng theo các hệ số dần tới 1, và nó không có điểm bất động.

::: example ex:num-contraction (Một ánh xạ co)
Lấy $g(x) = 1/(1 + x^2)$ trên $I = [\tfrac12, 1]$. Hàm này giảm từ $g(\tfrac12) = 0.8$ xuống $g(1) = 0.5$, nên $g(I) \subseteq I$. Giá trị lớn nhất của $\lvert g'(x) \rvert = 2x/(1 + x^2)^2$ trên $I$ là $3\sqrt 3/8 \approx 0.6495$, đạt tại $x = 1/\sqrt 3$. Theo @prop:num-derivative-contraction dưới đây, $g$ là một ánh xạ co trên $I$ với $L = 0.65$.
:::

::: theorem thm:contraction-fixed-point (Định lý ánh xạ co trên một khoảng)
Cho $I$ là một khoảng đóng và $g : I \to I$ là một ánh xạ co với hằng số $L$. Khi đó:

1. $g$ có đúng một điểm bất động $p$ trong $I$;
2. với mỗi $x_0 \in I$, dãy $x_{n+1} = g(x_n)$ hội tụ về $p$;
3. cận tiên nghiệm $\lvert x_n - p \rvert \le \dfrac{L^n}{1 - L} \lvert x_1 - x_0 \rvert$ đúng với mọi $n$;
4. cận hậu nghiệm $\lvert x_n - p \rvert \le \dfrac{L}{1 - L} \lvert x_n - x_{n-1} \rvert$ đúng với mọi $n \ge 1$.
:::

::: proof
Với $n \ge 1$, @eq:num-contraction cho $\lvert x_{n+1} - x_n \rvert = \lvert g(x_n) - g(x_{n-1}) \rvert \le L \lvert x_n - x_{n-1} \rvert$, và bằng quy nạp, $\lvert x_{n+1} - x_n \rvert \le L^n \lvert x_1 - x_0 \rvert$. Theo @prop:cpl-geometric-steps với $C = \lvert x_1 - x_0 \rvert$ và $r = L$, dãy có một giới hạn $p$, và $\lvert x_n - p \rvert \le L^n \lvert x_1 - x_0 \rvert / (1 - L)$. Đó là phần 3.

Khoảng $I$ đóng, nên các đầu mút của nó chặn mọi $x_n$, và @prop:limit-preserves-le cho $p \in I$. Một ánh xạ co thì liên tục: cho $\varepsilon > 0$, lấy $\delta = \varepsilon$. Vậy @cor:cont-sequential cho $g(x_n) \to g(p)$. Nhưng $g(x_n) = x_{n+1} \to p$, và giới hạn là duy nhất, nên $g(p) = p$. Điều này cho phần 2 và sự tồn tại trong phần 1. Nếu $q \in I$ là một điểm bất động thứ hai thì $\lvert p - q \rvert = \lvert g(p) - g(q) \rvert \le L \lvert p - q \rvert$, và $L < 1$ buộc $p = q$.

Với phần 4, $\lvert x_n - p \rvert = \lvert g(x_{n-1}) - g(p) \rvert \le L \lvert x_{n-1} - p \rvert \le L \lvert x_{n-1} - x_n \rvert + L \lvert x_n - p \rvert$. Chuyển số hạng cuối sang vế trái và chia cho $1 - L$.
:::

::: lean thm:contraction-fixed-point
:::

Cận tiên nghiệm cho ta biết trước khi tính cần bao nhiêu bước là đủ. Cận hậu nghiệm dùng bước cuối, nên nó là một quy tắc dừng. Với $g(x) = 1/(1 + x^2)$ trên $[\tfrac12, 1]$ xuất phát từ $x_0 = \tfrac12$, ta có $\lvert x_1 - x_0 \rvert = 0.3$, và cận tiên nghiệm với $L = 0.65$ nhỏ hơn $10^{-6}$ khi $n \ge 32$. Cận hậu nghiệm xuống dưới $10^{-6}$ tại $n = 31$, và sai số thực nhỏ hơn $10^{-6}$ từ $n = 27$ trở đi.

Hằng số $L$ có thể lấy từ định lý giá trị trung bình.

::: proposition prop:num-derivative-contraction (Một cận của đạo hàm cho một ánh xạ co)
Cho $g$ liên tục trên một khoảng $I$ và khả vi tại các điểm trong của $I$, với $\lvert g'(x) \rvert \le L$ tại đó. Khi đó $\lvert g(x) - g(y) \rvert \le L \lvert x - y \rvert$ với mọi $x, y \in I$. Nếu thêm vào đó $L < 1$ và $g(I) \subseteq I$, thì $g$ là một ánh xạ co trên $I$.
:::

::: proof
Với $x < y$ trong $I$, @thm:mean-value cho một điểm $\xi \in (x, y)$ với $g(y) - g(x) = g'(\xi)(y - x)$, nên $\lvert g(y) - g(x) \rvert \le L (y - x)$.
:::

::: lean prop:num-derivative-contraction
:::

Gần một điểm bất động, hệ số góc tại điểm bất động là đủ.

::: corollary cor:num-local-fixed-point (Điểm bất động hút)
Cho $g$ khả vi trên một khoảng mở chứa một điểm bất động $p$, với $g'$ liên tục tại $p$ và $\lvert g'(p) \rvert < 1$. Khi đó có một số $r > 0$ sao cho với mọi $x_0 \in [p - r, p + r]$, phép lặp $x_{n+1} = g(x_n)$ ở lại trong khoảng này và hội tụ về $p$. Nếu $g'(p) \ne 0$, sự hội tụ là tuyến tính và $(x_{n+1} - p)/(x_n - p) \to g'(p)$ mỗi khi $x_n \ne p$ với mọi $n$.
:::

::: proof
Đặt $L = (1 + \lvert g'(p) \rvert)/2 < 1$. Do $g'$ liên tục tại $p$, có một số $r > 0$ với $\lvert g'(x) \rvert \le L$ khi $\lvert x - p \rvert \le r$. Trên $I = [p - r, p + r]$, @prop:num-derivative-contraction cho $\lvert g(x) - p \rvert = \lvert g(x) - g(p) \rvert \le L \lvert x - p \rvert \le r$, nên $g(I) \subseteq I$, và $g$ là một ánh xạ co trên $I$. @thm:contraction-fixed-point cho sự hội tụ. Với tỉ số, định lý giá trị trung bình cho $x_{n+1} - p = g(x_n) - g(p) = g'(\xi_n)(x_n - p)$ với $\xi_n$ nằm giữa $x_n$ và $p$. Vì $\xi_n \to p$, tính liên tục của $g'$ cho $g'(\xi_n) \to g'(p)$.
:::

::: lean cor:num-local-fixed-point
:::

Trong bảng, tỉ số các sai số dần tới $g'(p) \approx -0.635$. Nếu $\lvert g'(p) \rvert > 1$, định lý giá trị trung bình cho $\lvert x_{n+1} - p \rvert > \lvert x_n - p \rvert$ với $x_n \ne p$ gần $p$, và $p$ đẩy các bước lặp ra xa. Đó là trường hợp của $h(x) = 1 - x^3$, và của điểm bất động 2 trong @fig:num-cobweb.

::: algorithm alg:fixed-point (Phép lặp điểm bất động)
1. cho $g$, một hằng số co $L$ của $g$ trên một khoảng đóng $I$, một điểm xuất phát $x \in I$, một dung sai $\tau > 0$ và một giới hạn số bước $N$
2. với $n = 1, 2, \ldots, N$
3. | đặt $y = g(x)$ và $B = L \lvert y - x \rvert / (1 - L)$
4. | đặt $x = y$
5. | nếu $B \le \tau$ thì trả về $x$ và $B$
6. báo rằng đã đạt tới giới hạn $N$
:::

::: lean alg:fixed-point
:::

Theo phần 4 của @thm:contraction-fixed-point, giá trị $x$ được trả về cách điểm bất động không quá $B \le \tau$, nếu bỏ qua sai số làm tròn. Trong phiên bản Go, nơi gọi hàm cam kết các giả thiết về $g$ và $L$.

```go file=examples/N1/fixedpoint/fixedpoint.go region=iterate
x = x0
for n = 1; n <= maxSteps; n++ {
    next := g(x)
    bound = L / (1 - L) * math.Abs(next-x) // |next - p| <= bound
    x = next
    if bound <= tol {
        return x, bound, n, nil
    }
}
```

Với $g(x) = 1/(1 + x^2)$, $L = 0.65$, $x_0 = 1$ và dung sai $10^{-6}$, phép thử ví dụ in ra kết quả này và số bước tiên nghiệm.

```text
x = 0.6823279450 after 32 steps, |x - p| <= 6.7e-07
a priori steps: 33
```

Sai số thực là $1.4 \cdot 10^{-7}$.

::: pitfall pit:num-fixed-point-form (Dạng của phương trình là quan trọng)
Một phương trình có nhiều dạng điểm bất động: với $x^3 + x - 1 = 0$, dạng $x = 1/(1 + x^2)$ dùng được còn dạng $x = 1 - x^3$ thất bại. Trước khi lặp, hãy tìm một khoảng mà $g$ biến vào chính nó và chặn $\lvert g' \rvert$ trên khoảng đó. Khi $L$ gần 1, các bước nhỏ không có nghĩa là sai số nhỏ: thừa số $L/(1 - L)$ trong cận hậu nghiệm lớn.
:::

::: check chk:num-fixed-point
1. Chứng minh rằng $g(x) = \cos x$ biến $[0, 1]$ vào chính nó và là một ánh xạ co trên đó. Đưa ra một hằng số $L$.
2. Với một ánh xạ co có $L = 0.9$ và $\lvert x_1 - x_0 \rvert = 1$, cận tiên nghiệm đòi hỏi bao nhiêu bước để đạt $10^{-6}$?
3. Tìm các điểm bất động của $g(x) = x^2$. Điểm nào hút phép lặp, và điểm nào đẩy nó ra xa?
:::
