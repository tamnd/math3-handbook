---
title: Trung bình theo thời gian
source: content/N10-dynamical-systems/11-ergodic-basics/01-erg-averages.md
source_hash: "30c290d0"
translator: agent
reviewed_by: ""
---

Trong @fig:erg-opening mỗi đường cong là một trung bình chạy của một hàm dọc theo một quỹ đạo. Trong suốt chương này, $X$ là một không gian mêtric compact, $f \colon X \to X$ liên tục, và $C(X)$ là không gian các hàm thực liên tục trên $X$ với chuẩn $\|\varphi\| = \max_X |\varphi|$.

::: definition def:erg-birkhoff-average (Trung bình Birkhoff)
Cho $\varphi \in C(X)$, $x \in X$ và $n \ge 1$. **Trung bình Birkhoff** của $\varphi$ dọc theo quỹ đạo của $x$ là
$$ A_n \varphi(x) = \frac1n \sum_{k=0}^{n-1} \varphi\bigl(f^k(x)\bigr) . $$ {#eq:erg-average}
Khi giới hạn $\varphi^*(x) = \lim_{n \to \infty} A_n \varphi(x)$ tồn tại, nó là [trung bình theo thời gian]{.idx} của $\varphi$ tại $x$.
:::

Mỗi $A_n$ tuyến tính theo $\varphi$, $|A_n \varphi(x)| \le \|\varphi\|$, và $A_n 1 = 1$. Hai sự kiện suy ra ngay từ tổng:
$$ A_n(\varphi \circ f)(x) - A_n \varphi(x) = \frac{\varphi(f^n x) - \varphi(x)}{n} , \qquad \bigl| A_n(\varphi \circ f) - A_n \varphi \bigr| \le \frac{2 \|\varphi\|}{n} . $$ {#eq:erg-shift}
Vậy một trung bình theo thời gian không thay đổi dọc theo một quỹ đạo: $\varphi^*(f x) = \varphi^*(x)$ mỗi khi một vế tồn tại.

Trên đường tròn $\mathbb{S} = \mathbb{R}/\mathbb{Z}$, các hàm $e_k(x) = e^{2\pi i k x}$, $k \in \mathbb{Z}$, cho các trung bình của phép quay $R_\alpha(x) = x + \alpha$ một dạng tường minh. Ở đây ta cho phép $\varphi$ phức, với cùng định nghĩa. Với $k \ne 0$ và $\alpha$ vô tỉ, $e_k(x + j\alpha) = e_k(x) \, \omega^j$ với $\omega = e^{2\pi i k \alpha} \ne 1$, và tổng cấp số nhân cho
$$ A_n e_k(x) = \frac{e_k(x)}{n} \, \frac{\omega^n - 1}{\omega - 1} , \qquad \bigl| A_n e_k(x) \bigr| \le \frac{2}{n \, |\omega - 1|} = \frac{1}{n \, |\sin \pi k \alpha|} . $$ {#eq:erg-rotation-sum}
Với $\varphi(x) = \cos 2\pi x$, phần thực của $e_1$, và số vàng $\alpha = \frac{\sqrt5 - 1}{2}$, chặn này là $1.0729/n$. Các trung bình tính được từ $x = 0$ là $0.0112$ tại $n = 10$, $-2.98 \times 10^{-5}$ tại $n = 10^3$ và $1.50 \times 10^{-8}$ tại $n = 10^6$. Mọi điểm đầu đều cho giới hạn $0 = \int_0^1 \cos 2\pi x \, dx$, trung bình theo không gian.

Ánh xạ nhân đôi $D(x) = 2x \bmod 1$ có dáng điệu khác. Tại điểm bất động $0$, mọi trung bình của $\cos 2\pi x$ đều bằng $1$. Trên chu trình chu kỳ $2$ $\{\frac13, \frac23\}$ nó bằng $-\frac12$ với mọi $n$. Một điểm có các chữ số nhị phân là những khối số không dài, xen kẽ với những khối $01$ dài hơn, có các trung bình dao động mãi giữa các giá trị gần $1$ và gần $-\frac12$ (@exr:erg-doubling-many). Quỹ đạo của $\sqrt2 - 1$, tính chính xác, cho $0.0103$ tại $n = 10^4$, và trung bình của nó dường như trôi dần về $0$.

Một ánh xạ có các điểm bất động hút cho bức tranh thứ ba. Cho $S(x) = x^2(3 - 2x)$ trên $[0, 1]$. Các điểm bất động của nó là $0$, $\frac12$ và $1$, với $S'(0) = S'(1) = 0$ và $S'(\frac12) = \frac32$. Các quỹ đạo từ $[0, \frac12)$ dần tới $0$, các quỹ đạo từ $(\frac12, 1]$ dần tới $1$ (@fig:erg-two-integrals). Với $\varphi(x) = x$, trung bình từ $0.45$ là $0.21283$ tại $n = 10$ và $0.021283$ tại $n = 100$. Tổng của quỹ đạo hội tụ, nên trung bình giảm như $2.128/n$. Từ $0.55$ trung bình là $0.97872$ tại $n = 100$ và dần tới $1$. Trung bình theo thời gian tồn tại ở mọi nơi và phụ thuộc vào việc điểm đầu nằm ở phía nào của $\frac12$.

::: figure fig:erg-two-integrals {fig=n10-erg-two-integrals panels=2 width=1.0}
(a)~Ánh xạ $S(x) = x^2(3 - 2x)$ với các đồ thị mạng nhện từ $0.45$ và $0.55$. (b)~Các trung bình của $\varphi(x) = x$ dọc theo hai quỹ đạo với $n \le 100$; chúng bằng $0.021283$ và $0.97872$ tại $n = 100$.
:::

Ánh xạ logistic $L(x) = 4x(1 - x)$ là hỗn loạn, thế nhưng các trung bình của nó vẫn ổn định. Từ $x = 0.3$, các trung bình của $\cos 2\pi x$ là $0.2408$, $0.2868$, $0.3010$ và $0.30413$ tại $n = 10$, $10^3$, $10^4$ và $10^6$, và các trung bình của $x$ đạt $0.50008$ tại $n = 10^6$. @fig:erg-histogram giải thích cả hai số. Tỉ lệ của $10^6$ điểm đầu tiên rơi vào mỗi ô trong $40$ ô đi theo mật độ
$$ \rho(x) = \frac{1}{\pi \sqrt{x(1 - x)}} , \qquad 0 < x < 1 , $$ {#eq:erg-logistic-density}
sai khác không quá $1.4$ phần trăm trên mọi ô. Vậy trung bình của $\varphi$ phải là $\int_0^1 \varphi \rho \, dx$. Với $\varphi(x) = x$, số này bằng $\frac12$ do tính đối xứng. Với $\cos 2\pi x$, phép thế $x = \sin^2(\pi y/2)$ cho $\int_0^1 \cos(\pi(1 - \cos \pi y)) \, dy = -J_0(\pi) = 0.30424$, với $J_0$ là hàm Bessel. @sec:erg-invariant-integrals chứng minh vai trò của $\rho$.

::: figure fig:erg-histogram {fig=n10-erg-histogram panels=1 width=1.0}
Biểu đồ tần suất của $10^6$ điểm đầu tiên của quỹ đạo của $0.3$ dưới $L$, trong $40$ ô và chuẩn hóa để có diện tích $1$, dưới mật độ $1/(\pi \sqrt{x(1-x)})$. Mỗi cột sai khác không quá $1.4$ phần trăm so với giá trị trung bình của mật độ trên ô của nó.
:::

::: pitfall pit:erg-float-orbit
Một quỹ đạo dấu phẩy động của $L$ không phải là quỹ đạo của $0.3$. Sai số nhân đôi sau mỗi bước, nên sau khoảng $50$ bước các điểm tính được không còn liên quan gì tới các điểm thật. Biểu đồ tần suất mô tả giả quỹ đạo tính được. Nó khớp với $\rho$, và các quỹ đạo thật của hầu hết mọi điểm đầu cũng vậy, như mục cuối giải thích. Số học chính xác, như với ánh xạ nhân đôi trong @fig:erg-opening, tốn một bit cho mỗi bước.
:::

Các tổng dài cần được xử lý cẩn thận trong số dấu phẩy động. Cộng một số hạng nhỏ vào một tổng lớn làm mất các bit thấp của số hạng, và qua $10^6$ bước các mất mát này cộng dồn lại. Phép cộng có bù giữ chúng trong một biến thứ hai.

::: algorithm alg:erg-average (Các trung bình Birkhoff bằng phép cộng có bù)
1. đầu vào: một ánh xạ $f$, một hàm $\varphi$, một điểm đầu $x$ và các mốc kiểm tra tăng dần $n_1 < n_2 < \cdots$
2. $s \leftarrow 0$, $c \leftarrow 0$, $k \leftarrow 0$
3. với mỗi mốc kiểm tra $n_j$, khi $k < n_j$: cho $v \leftarrow \varphi(x)$ và $t \leftarrow s + v$; cộng vào $c$ các bit bị mất trong $t$, tức là $(s - t) + v$ nếu $|s| \ge |v|$ và $(v - t) + s$ trong trường hợp ngược lại
4. sau đó $s \leftarrow t$, $x \leftarrow f(x)$, $k \leftarrow k + 1$, và tại $k = n_j$ xuất ra $(s + c)/n_j$
:::

Hàm `Average` của gói `ergodic` làm theo thuật toán.

```go file=examples/N10/ergodic/ergodic.go region=average
out := make([]float64, 0, len(checkpoints))
sum, comp := 0.0, 0.0
k := 0
for _, n := range checkpoints {
    for ; k < n; k++ {
        v := g(x)
        t := sum + v
        if math.Abs(sum) >= math.Abs(v) {
            comp += (sum - t) + v // the bits of v lost in t
        } else {
            comp += (v - t) + sum // the bits of sum lost in t
        }
        sum = t
        x = f(x)
    }
    out = append(out, (sum+comp)/float64(n))
}
return out
```

Phép thử dùng hằng số $0.1$, số không có dạng nhị phân chính xác. Một tổng thông thường của $10^7$ bản sao lệch khỏi $10^6$ một lượng $1.61 \times 10^{-4}$, trong khi tổng có bù cho $10^6$ đúng tới bit cuối cùng.

::: check chk:erg-averages
1. Tìm $A_n \varphi(0)$ với phép quay $R_{1/4}$ và $\varphi(x) = \cos 2\pi x$, với mọi $n$.
2. Vì sao $A_n \varphi(x)$ dọc theo quỹ đạo của $0.45$ dưới $S$ giảm như $c/n$ thay vì dần tới một số dương?
3. Suy ra chặn của @eq:erg-rotation-sum từ $|\omega - 1| = 2 |\sin \pi k \alpha|$.
:::
