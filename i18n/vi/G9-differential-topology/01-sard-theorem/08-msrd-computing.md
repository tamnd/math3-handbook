---
title: "Tính các giá trị tới hạn"
source: content/G9-differential-topology/01-sard-theorem/08-msrd-computing.md
source_hash: "c32d8bfd"
translator: agent
reviewed_by: ""
---

::: algorithm alg:msrd-cantor-map (Hàm đi lên trên một tập Cantor)
*Đầu vào:* $x \in [0, 1]$ và một độ sâu $D \geq 3$.

*Đầu ra:* $g(x)$ với sai số không vượt quá $3^{-D}$, và $g'(x)$ với sai số không vượt quá $2s_D$.

1. Bắt đầu với $I = [0, 1]$ cho $C$ và $J = [0, 1]$ cho $K$.
2. Với $n = 0, \dots, D - 1$, tìm khoảng hở của $I$. Nếu $x$ nằm trong khoảng hở đó, gọi $t \in (0, 1)$ là vị trí của $x$ trong khoảng hở và $c$ là điểm đầu của $J$. Trả về $c + 3^{-n-1}(1 + h(t))$ và $s_n h'(t)$. Nếu $x$ nằm ở một phía của khoảng hở, thay $I$ và $J$ bằng phần của chúng ở phía này.
3. Trả về điểm đầu của $J$, và $0$ cho đạo hàm.
:::

*Vì sao thuật toán đúng.* Ở mỗi bước $g$ ánh xạ $I$ lên $J$. Sau $D$ bước $J$ có độ dài $3^{-D}$, và $g' \leq 2s_D$ trên $I$ vì các độ dốc không tăng kể từ bước $3$.

Trong chương trình, `a` và `c` là điểm đầu của $I$ và của $J$, còn `k` là độ dài của $J$. Hàm `step` trả về $h(t)$ và $h'(t)$.

```go file=examples/G9/sard/cantor.go region=cantor
// Climb returns g(x) and g'(x) for 0 <= x <= 1. The error of g is at most 3^-depth.
func Climb(x float64, depth int) (g, slope float64) {
    a, c, k := 0.0, 0.0, 1.0 // at step n we have k = 3^-n
    for n := range depth {
        size := math.Ldexp(1, -n) / float64(n+1)
        child := math.Ldexp(1, -n-1) / float64(n+2)
        gap := size - 2*child
        t := (x - a - child) / gap
        switch {
        case t <= 0:
        case t < 1:
            h, dh := step(t)
            return c + k/3*(1+h), k / 3 / gap * dh
        default:
            a, c = a+child+gap, c+2*k/3
        }
        k /= 3
    }
    return c, 0
}
```

Gói `examples/G9/sard` chứa thuật toán này và thuật toán tiếp theo. Tính bằng số hữu tỉ, gói này cho thấy $g$ đưa tất cả $2048$ đầu mút của các khoảng ở bước $10$ của $C$ tới các đầu mút tương ứng của $K$.

Bây giờ cho $f$ là một đa thức lượng giác có chu kỳ $2\pi$ theo $x$ và theo $y$, tức là một hàm trên mặt xuyến.

::: algorithm alg:msrd-critical-values (Các điểm tới hạn từ nhiều điểm xuất phát)
*Đầu vào:* một đa thức lượng giác $f$ và một số $s$.

*Đầu ra:* một danh sách các điểm tới hạn của $f$ cùng với giá trị của chúng.

1. Từ mỗi điểm của một lưới gồm $s \times s$ điểm, chạy phương pháp Newton cho phương trình $df = 0$.
2. Nếu phương pháp đi tới một điểm với $|df| < 10^{-11}$, thêm điểm này vào danh sách, trừ khi nó đã có trong đó.
3. Cộng $1$ cho mỗi điểm tới hạn mà định thức của các đạo hàm cấp hai dương, và $-1$ khi định thức đó âm.
:::

*Kết quả chứng minh được gì.* Danh sách có thể bỏ sót một điểm tới hạn. Trên mặt xuyến, tổng ở bước 3 lấy theo mọi điểm tới hạn bằng $0$ nếu các điểm này không suy biến, theo định lý Poincaré và Hopf (Chương 4). Vì vậy một tổng khác $0$ cho thấy có điểm bị bỏ sót.

Với hàm độ cao $(2 + \cos y)\cos x$ trên mặt xuyến có các bán kính $2$ và $1$, chương trình tìm được bốn điểm với các giá trị $-3, -1, 1, 3$. Đó là các điểm với $x, y \in \{0, \pi\}$.

Một lưới cũng có thể cho một tập chứa mọi giá trị tới hạn. Gọi $B$ là một cận của chuẩn của đạo hàm cấp hai của $f$. Đặt $h = \sqrt{2} \, \pi/s$, để mỗi điểm của mặt xuyến có một điểm lưới cách nó không quá $h$. Nếu $p$ là điểm tới hạn và $z$ là một điểm lưới như vậy ở gần $p$, thì
$$ |df_z| \leq Bh , \qquad |f(z) - f(p)| \leq \tfrac12 Bh^2 . $$ {#eq:msrd-blind}
Đánh dấu các điểm lưới với $|df_z| \leq Bh$. Mọi giá trị tới hạn nằm trong hợp $E_s$ của các khoảng độ dài $Bh^2$ quanh các giá trị $f(z)$ tại các điểm được đánh dấu. Với hàm độ cao, ta lấy $B = 4$:

| $s$ | $25$ | $50$ | $100$ | $200$ |
| --- | --- | --- | --- | --- |
| số điểm được đánh dấu | $79$ | $60$ | $60$ | $60$ |
| độ dài của $E_s$ | $1.678$ | $0.315$ | $0.0789$ | $0.0197$ |

Độ dài này có tiến tới $0$ với mọi $f$ hay không? Gọi $V_\eta$ là tập tất cả các số $f(z) + t$ với $|df_z| \leq \eta$ và $|t| \leq \eta$. Tập này compact, và $E_s \subseteq V_\eta$ khi $s$ lớn. Giao của tất cả các $V_\eta$ là tập các giá trị tới hạn. Vậy độ dài của $V_\eta$ tiến tới độ dài của tập này, và độ dài đó bằng $0$ theo @thm:msrd-morse-sard.

::: check chk:msrd-computing
1. Hãy thực hiện @alg:msrd-cantor-map bằng tay cho $x = \frac12$. Bạn được giá trị nào và đạo hàm nào?
2. Hãy chứng minh hai ước lượng trong @eq:msrd-blind.
3. Giả sử mọi điểm tới hạn của $f$ đều không suy biến. Hãy chứng tỏ độ dài của $E_s$ không vượt quá một hằng số nhân với $1/s^2$.
:::
