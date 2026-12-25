---
title: Các họ ánh xạ và cầu thang quỷ
source: content/N10-dynamical-systems/06-circle-homeomorphisms/06-rotn-staircase.md
source_hash: "7a7d080e"
translator: agent
reviewed_by: ""
---

Trong họ Arnold, số quay là một hàm của hai tham số. Với mỗi $K > 0$ nó hằng trên một khoảng quanh mỗi giá trị hữu tỉ, và nó đi qua mỗi giá trị vô tỉ tại đúng một điểm. Đồ thị của nó là một cầu thang có một bậc tại mỗi độ cao hữu tỉ, và khi $K = 1$ các bậc không còn chừa chỗ cho gì khác.

## Khóa pha

Cố định $0 \le K \le 1$, và viết $\rho(\omega) = \rho(F_{\omega, K})$ cho số tịnh tiến của phép nâng @eq:rotn-arnold. Với $K = 0$, $\rho(\omega) = \omega$. Tổng quát, $F_{\omega + 1, K} = F_{\omega, K} + 1$, nên $\rho(\omega + 1) = \rho(\omega) + 1$, và $\rho$ liên tục và không giảm theo @prop:rotn-continuity.

::: theorem thm:rotn-staircase (Cầu thang quỷ của họ Arnold)
Cho $0 < K \le 1$.

1. Với mọi số vô tỉ $r$ có đúng một $\omega$ với $\rho(\omega) = r$.
2. Với mọi số hữu tỉ $p/q$, tập các $\omega$ với $\rho(\omega) = p/q$ là một khoảng đóng $[\omega^-, \omega^+]$. Nó gồm các $\omega$ thỏa mãn
$$ \min_x \big( F_{\omega, K}^q(x) - x \big) \le p \le \max_x \big( F_{\omega, K}^q(x) - x \big) . $$ {#eq:rotn-locked}
3. Với $K = 1$ mọi khoảng như vậy đều có độ dài dương.
:::

::: proof
Viết $F_\omega = F_{\omega, K}$. Nếu $\delta > 0$, thì $F_{\omega + \delta} = F_\omega + \delta$, và bằng quy nạp $F_{\omega + \delta}^q(x) \ge F_\omega^q(x) + \delta$, vì $F_\omega$ tăng.

1. Vì $\rho$ liên tục và $\rho(\omega + 1) = \rho(\omega) + 1$, mọi giá trị đều được nhận, theo định lý giá trị trung gian. Cho $\rho(\omega) = r$ vô tỉ và $0 < \delta < 1$. Các phần lẻ của $qr$, $q \ge 1$, trù mật trong $[0, 1]$, nên có một $q$ với $p - \delta \le qr < p$ cho số nguyên $p = \lceil qr \rceil$. Gọi $x$ là một điểm tại đó $F_\omega^q(x) - x$ lớn nhất. Theo @eq:rotn-error và chứng minh của nó, giá trị lớn nhất $M_q$ này ít nhất là $qr$. Khi đó
$$ F_{\omega + \delta}^q(x) \ge F_\omega^q(x) + \delta \ge x + qr + \delta \ge x + p , $$
và @lem:rotn-compare cho $\rho(\omega + \delta) \ge p/q > r$. Vậy $\rho$ tăng ngặt tại $\omega$, và nó chỉ nhận giá trị $r$ một lần.
2. Đặt $g_\omega(x) = F_\omega^q(x) - x - p$. Theo @lem:rotn-compare, $\rho(\omega) \ge p/q$ đúng khi $\max g_\omega \ge 0$, và $\rho(\omega) \le p/q$ đúng khi $\min g_\omega \le 0$. Đây là @eq:rotn-locked. Các hàm $\omega \mapsto \max g_\omega$ và $\omega \mapsto \min g_\omega$ liên tục, và chúng tăng ngặt, theo đoạn đầu. Vậy điều kiện thứ nhất đúng trên một khoảng $[\omega^-, \infty)$ và điều kiện thứ hai đúng trên $(-\infty, \omega^+]$. Giao của chúng khác rỗng, vì $\rho$ nhận giá trị $p/q$.
3. Nếu $\omega^- = \omega^+$, thì $\max g_\omega = \min g_\omega = 0$ tại $\omega$ này, nên $F_\omega^q(x) = x + p$ với mọi $x$. Đạo hàm của vế trái tại $x = \frac12$ bằng $0$, theo quy tắc dây chuyền, vì $F_\omega'(\frac12) = 1 - K = 0$. Đạo hàm của vế phải bằng $1$. Đây là một mâu thuẫn.
:::

Các khoảng của phần 2 cũng có độ dài dương với $0 < K < 1$, nhưng chứng minh cần một ý khác: đồng nhất thức $F_\omega^q(x) = x + p$ sẽ mở rộng được cho $x$ phức, nơi $F_\omega$ không một đối một. Ta dùng sự kiện này và bỏ qua chứng minh của nó. Vậy với mọi $K > 0$, số quay của họ *khóa* vào mỗi giá trị hữu tỉ $p/q$ trên cả một khoảng của $\omega$. Đây là hiện tượng **khóa pha**: bộ dao động bị đá của @sec:rotn-homeomorphisms đi được $p$ chu trình trong mỗi $q$ cú đá, với cả một miền tần số riêng của nó, và nó giữ một quỹ đạo tuần hoàn khi $\omega$ thay đổi một chút.

Một hàm liên tục không giảm, không hằng, nhưng hằng trên mỗi khoảng của một họ các khoảng mở có hợp trù mật, là một **cầu thang quỷ**. Hàm Cantor của N3 (@prop:bv-cantor-function) là một ví dụ: nó hằng trên mỗi khoảng bị bỏ đi khỏi tập Cantor. Với $0 < K \le 1$, hàm $\rho$ là một cầu thang quỷ. Giữa hai giá trị của $\omega$ với $\rho(\omega) < \rho(\omega')$ có cả một khoảng trên đó $\rho$ là một số hữu tỉ, nên các bậc mở trù mật. @fig:rotn-opening ở đầu chương cho thấy cầu thang với $K = 1$.

## Lưỡi Arnold

Trong mặt phẳng của hai tham số, các bậc ghép lại thành những miền mọc ra từ các điểm của đường thẳng $K = 0$.

::: definition def:rotn-tongue (Lưỡi Arnold)
Với một số hữu tỉ $p/q$, **lưỡi Arnold** của $p/q$ là tập
$$ T_{p/q} = \{ (\omega, K) : 0 \le K \le 1, \ \rho(F_{\omega, K}) = p/q \} . $$
:::

Theo @thm:rotn-staircase, mỗi đường nằm ngang $K = K_0$ cắt $T_{p/q}$ theo một khoảng đóng, là một điểm khi $K = 0$. Lưỡi của $0$ dễ tìm: $F_{\omega, K}(x) - x = \omega + (K/2\pi) \sin 2\pi x$, và @eq:rotn-locked với $q = 1$ nói rằng $|\omega| \le K/2\pi$. Vậy lưỡi của $0$ có độ rộng $K/\pi$ tại độ cao $K$. Lưỡi của $p/q$ mảnh hơn nhiều khi $K$ nhỏ: độ rộng của nó có bậc $K^q$. @fig:rotn-tongues cho thấy các lưỡi với $q \le 5$, tính bằng thuật toán sau.

::: algorithm alg:rotn-tongue (Các biên của một lưỡi bằng phương pháp chia đôi)
1. đầu vào: một phân số $p/q$, một số $0 \le K \le 1$, một dung sai $\tau > 0$
2. với $\omega$ cho trước, gọi $M(\omega)$ và $m(\omega)$ là giá trị lớn nhất và giá trị nhỏ nhất của $F_{\omega, K}^q(x) - x - p$ trên $x \in [0, 1)$, tìm trên một lưới điểm được làm mịn bằng phép tìm kiếm tỉ số vàng
3. $a \leftarrow p/q - K/2\pi$, $b \leftarrow p/q + K/2\pi$; trong khi $b - a > \tau$: $c \leftarrow (a + b)/2$; nếu $M(c) \ge 0$ thì $b \leftarrow c$, ngược lại $a \leftarrow c$
4. $\omega^- \leftarrow (a + b)/2$
5. lặp lại bước 3 với $m$ thay cho $M$, và gọi $\omega^+$ là kết quả
6. trả về $[\omega^-, \omega^+]$
:::

Các biên nằm trong khoảng xuất phát của bước 3: vì $|F_{\omega, K}(x) - x - \omega| \le K/2\pi$, độ dời của $F^q$ cách $q\omega$ không quá $qK/2\pi$. Hàm `Tongue` của gói `rotation` làm theo thuật toán này.

```go file=examples/N10/rotation/rotation.go region=tongue
c := k / (2 * math.Pi)
r := float64(p) / float64(q)
bisect := func(useMax bool) float64 {
    // |F(x) - x - omega| <= c, so the end lies in [r - c, r + c].
    a, b := r-c-tol, r+c+tol
    for b-a > tol {
        w := (a + b) / 2
        hi, lo := extremes(Arnold(w, k), p, q, 64*q)
        v := lo
        if useMax {
            v = hi
        }
        if v >= 0 {
            b = w
        } else {
            a = w
        }
    }
    return (a + b) / 2
}
return bisect(true), bisect(false), nil
```

Với $K = 1$ thuật toán cho các độ rộng $1/\pi = 0.3183$ của bậc tại $0$, $0.0740$ tại $\frac12$, $0.0306$ tại $\frac13$ và $0.0102$ tại $\frac25$. Với $K = \frac12$ cũng các bậc đó có độ rộng $0.1592$, $0.0195$, $0.0042$ và $0.00035$.

::: figure fig:rotn-tongues {fig=n10-rotn-tongues panels=2 width=1.0}
(a) Các lưỡi Arnold $T_{p/q}$ với $q \le 5$ trong mặt phẳng của $\omega \in [0, 1]$ và $K \in [0, 1]$, tính bằng @alg:rotn-tongue tại $41$ độ cao; lưỡi của $0$ là cặp miền ở hai bên. (b) Số quay $\rho(\omega)$ với $K = \frac12$ (xám) và $K = 1$ (đen) trên $[0.3, 0.45]$: các bậc tại $\frac13$, $\frac25$ và $\frac38$ thấy rõ tại $K = 1$, và ngắn hơn nhiều tại $K = \frac12$.
:::

Tại $K = 1$ các bậc lấp đầy gần như mọi thứ. Świątek chứng minh rằng tập các $\omega \in [0, 1]$ có số quay $\rho(F_{\omega, 1})$ vô tỉ có độ dài $0$ [@swiatek1988]. Vậy các bậc có tổng độ dài $1$, như với hàm Cantor. Với $0 < K < 1$ tập các số quay vô tỉ có độ dài dương, và nó lấp đầy gần như toàn bộ $[0, 1]$ khi $K \to 0$, như Arnold đã chỉ ra [@arnold1961]. Với $K > 1$ các ánh xạ không phải là phép đồng phôi, các lưỡi chồng lên nhau, và một quỹ đạo không còn có một số quay duy nhất.

::: check chk:rotn-staircase
1. Với những $\omega \in [0, 1)$ nào thì $f_{\omega, 1/2}$ có một điểm bất động?
2. Vì sao hàm $\omega \mapsto \rho(\omega)$ với $K = 0$ không phải là một cầu thang quỷ?
3. Bậc của $\frac12$ tại $K = 1$ là khoảng $[0.4630, 0.5370]$. Trên khoảng nào của $\omega$ thì $\rho(F_{\omega, 1}) = \frac32$?
:::
