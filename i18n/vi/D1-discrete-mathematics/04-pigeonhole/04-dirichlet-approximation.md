---
title: Định lý xấp xỉ Dirichlet
source: content/D1-discrete-mathematics/04-pigeonhole/04-dirichlet-approximation.md
source_hash: "a1afbe44"
translator: agent
reviewed_by: ""
---

Phân số $22/7 = 3.142857\ldots$ gần với $\pi = 3.141592\ldots$; sai số vào khoảng $0.0013$. Với mẫu số $q$, các phân số $p/q$ cách đều nhau một khoảng $1/q$, nên với mọi số thực, có một phân số mẫu số $q$ cách nó không quá $1/(2q)$. Với $q = 7$, điều này bảo đảm sai số không quá $1/14 \approx 0.07$, còn $22/7$ tốt hơn năm mươi lần. Đó có phải là may mắn không? Nguyên lý chuồng bồ câu chỉ ra rằng với mỗi số thực, luôn có những mẫu số cho kết quả tốt hơn $1/(2q)$ rất nhiều.

Với số thực $\alpha$ và số nguyên $k$, ta viết
$$ f_k = k\alpha - \lfloor k\alpha \rfloor $$
cho phần thập phân của $k\alpha$. Nó nằm trong $[0, 1)$, và $k\alpha - f_k = \lfloor k\alpha \rfloor$ là một số nguyên.

::: theorem thm:dirichlet-approximation (Định lý xấp xỉ Dirichlet)
Cho $\alpha$ là một số thực và $n \ge 1$ là một số nguyên. Khi đó có các số nguyên $p$ và $q$ với $1 \le q \le n$ và
$$ \lvert q\alpha - p \rvert \le \frac{1}{n + 1} . $$ {#eq:pig-dirichlet}
:::

::: lean thm:dirichlet-approximation
:::

Đây là **định lý xấp xỉ Dirichlet**. Chứng minh xếp $n + 2$ số vào $n + 1$ hộp.

::: proof
Xét $n + 2$ số
$$ 0 = f_0, \ f_1, \ f_2, \ \dots, \ f_n, \ 1 . $$
Mỗi số có dạng $k\alpha - p_k$ với một số nguyên $k$ thỏa mãn $0 \le k \le n$ và một số nguyên $p_k$: số $f_k$ bằng $k\alpha - \lfloor k\alpha \rfloor$, và $1 = 0 \cdot \alpha - (-1)$. Tất cả các số đó nằm trong $[0, 1]$. Chia $[0, 1]$ thành $n + 1$ hộp
$$ \Bigl[0, \frac{1}{n+1}\Bigr), \ \Bigl[\frac{1}{n+1}, \frac{2}{n+1}\Bigr), \ \dots, \ \Bigl[\frac{n}{n+1}, 1\Bigr] , $$
mỗi hộp có độ dài $1/(n + 1)$. Theo @thm:pigeonhole, có hai trong $n + 2$ số nằm trong cùng một hộp, nên khoảng cách giữa chúng không quá $1/(n + 1)$.

Hai số đó không phải là 0 và 1, vì 0 nằm trong hộp đầu tiên còn 1 nằm trong hộp cuối cùng, và hai hộp này khác nhau vì $n \ge 1$. Vậy hai số đó là $k\alpha - p_k$ và $l\alpha - p_l$ với $k \ne l$. Giả sử $k > l$, và đặt $q = k - l$, $p = p_k - p_l$. Khi đó $1 \le q \le n$ và
$$ \lvert q\alpha - p \rvert = \bigl\lvert (k\alpha - p_k) - (l\alpha - p_l) \bigr\rvert \le \frac{1}{n + 1} . $$
:::

Chia @eq:pig-dirichlet cho $q$: phân số $p/q$ thỏa mãn $\lvert \alpha - p/q \rvert \le 1/(q(n + 1))$. Vì $q \le n < n + 1$, số này nhỏ hơn $1/q^2$. Vậy sai số không vượt quá cỡ bình phương của khoảng cách $1/q$, chứ không chỉ cỡ chính khoảng cách đó.

Với $\alpha = \pi$ và $n = 7$, tám số $f_0, \dots, f_7$ xấp xỉ bằng $0, 0.14, 0.28, 0.42, 0.57, 0.71, 0.85, 0.99$. Cùng với số 1, ta có chín số trong tám hộp độ dài $1/8$, và hai số cùng một hộp là $f_7 \approx 0.991$ và $1$. Ở đây $f_7 = 7\pi - 21$, nên chứng minh cho $q = 7$, $p = 22$ và $\lvert 7\pi - 22 \rvert \approx 0.0088 \le 1/8$.

@fig:dirichlet-circle cho một cách nhìn thứ hai về chứng minh. Uốn $[0, 1]$ thành một vòng tròn có độ dài 1, sao cho 0 và 1 trở thành một điểm. Các $n + 1$ điểm $f_0, \dots, f_n$ chia vòng tròn thành $n + 1$ cung có tổng độ dài bằng 1, nên theo @prop:pig-average có một cung có độ dài không quá $1/(n + 1)$. Hai đầu mút của cung đó cho cùng $p$ và $q$ như trước.

::: figure fig:dirichlet-circle {fig=d1-dirichlet-circle width=0.5}
Phần thập phân $f_k$ của $k\pi$ với $k = 0, \dots, 7$, trên một vòng tròn có độ dài 1, theo chiều kim đồng hồ từ điểm trên cùng. Các vạch chia vòng tròn thành tám cung độ dài $1/8$. Các điểm ứng với $k = 0$ và $k = 7$ là cặp gần nhau nhất, cách nhau $\lvert 7\pi - 22 \rvert \approx 0.0088$.
:::

Chứng minh này cũng cho một thuật toán: tính các số, đặt mỗi số vào hộp của nó, và dừng lại ở hộp đầu tiên nhận số thứ hai. Chương trình trong `examples/D1/lis` làm đúng như vậy; kiểm thử của nó kiểm tra chặn cho một vài số $\alpha$ và mọi $n \le 300$, và tìm ra $22/7$ với $\pi$ và $n = 10$.

```go file=examples/D1/lis/lis.go region=dirichlet
type point struct{ q, p int } // the number q*alpha - p in [0, 1]
box := make([]*point, n+1)
put := func(x float64, pt point) (int, int, bool) {
    b := min(int(x*float64(n+1)), n) // the box [b/(n+1), (b+1)/(n+1)), and 1 goes in the last box
    if old := box[b]; old != nil {
        dq, dp := pt.q-old.q, pt.p-old.p
        if dq < 0 {
            dq, dp = -dq, -dp
        }
        return dp, dq, true
    }
    box[b] = &pt
    return 0, 0, false
}
if p, q, ok := put(1, point{0, -1}); ok {
    return p, q
}
for k := 0; k <= n; k++ {
    fl := math.Floor(float64(k) * alpha)
    if p, q, ok := put(float64(k)*alpha-fl, point{k, int(fl)}); ok {
        return p, q
    }
}
panic("unreachable: n + 2 numbers in n + 1 boxes")
```

## Vô số phân số tốt

::: corollary cor:pig-dirichlet-infinite (Vô số phân số tốt)
Cho $\alpha$ là một số vô tỉ. Khi đó có vô số phân số $p/q$, với các số nguyên $p$ và $q \ge 1$, sao cho
$$ \Bigl\lvert \alpha - \frac{p}{q} \Bigr\rvert < \frac{1}{q^2} . $$
:::

::: proof
Giả sử chỉ có hữu hạn số hữu tỉ $r_1, \dots, r_s$ có tính chất này. Vì $\alpha$ là số vô tỉ, $\alpha \ne r_i$ với mọi $i$, nên khoảng cách nhỏ nhất $\delta = \min_i \lvert \alpha - r_i \rvert$ là số dương. (Nếu không có $r_i$ nào, đặt $\delta = 1$.) Chọn $n$ sao cho $1/(n + 1) < \delta$. Theo @thm:dirichlet-approximation, có $p$ và $1 \le q \le n$ với $\lvert \alpha - p/q \rvert \le 1/(q(n+1)) < 1/q^2$, nên $p/q$ có tính chất này. Nhưng $\lvert \alpha - p/q \rvert \le 1/(n + 1) < \delta$, nên $p/q$ không trùng với $r_i$ nào. Đó là một mâu thuẫn.
:::

::: lean cor:pig-dirichlet-infinite
:::

Với một số hữu tỉ $\alpha = a/b$, hệ quả không còn đúng: chỉ có hữu hạn phân số thỏa mãn bất đẳng thức, như @exr:pig-rational-dirichlet chỉ ra. Vậy hệ quả cho một phép thử tính vô tỉ, và lý thuyết số dùng nó theo cách này. Mathlib phát biểu @thm:dirichlet-approximation là `Real.exists_int_int_abs_mul_sub_le`.

::: check chk:pig-dirichlet
1. Lấy $\alpha = \sqrt{2}$ và $n = 5$. Tính $f_1, \dots, f_5$ với hai chữ số thập phân, và tìm $p$, $q$ như trong chứng minh.
2. Kiểm tra rằng $\lvert \sqrt{2} - 7/5 \rvert < 1/25$ và $\lvert \sqrt{2} - 17/12 \rvert < 1/144$.
3. Vì sao chứng minh cần số 1 trong danh sách, chứ không chỉ $f_0, \dots, f_n$?
:::
