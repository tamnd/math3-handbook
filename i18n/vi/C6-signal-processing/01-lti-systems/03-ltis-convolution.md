---
title: "Tích chập của dãy"
source: content/C6-signal-processing/01-lti-systems/03-ltis-convolution.md
source_hash: "e4ea2c4d"
translator: agent
reviewed_by: ""
---

## Trượt, nhân, cộng

::: definition def:ltis-convolution (Tích chập của dãy)
Cho $x$ và $h$ là các tín hiệu sao cho $\sum_k \lvert x[k]\, h[n-k] \rvert < \infty$ với mọi $n \in \mathbb{Z}$. **Tích chập của dãy** $x$ và dãy $h$ là tín hiệu
$$ (x * h)[n] = \sum_{k \in \mathbb{Z}} x[k]\, h[n-k] . $$ {#eq:ltis-convolution}
Nếu điều kiện không đúng với một $n$ nào đó, ta nói $x * h$ không tồn tại.
:::

::: lean def:ltis-convolution
:::

Một hệ có dạng $x \mapsto x * h$ gọi là một [bộ lọc]{.idx}, và $h$ là đáp ứng xung của nó. Một bộ lọc là LTI trên mọi không gian tín hiệu mà trên đó các tổng hội tụ.

Trong @fig:ltis-impulse, đầu ra là tổng của các bản sao đã dời của $h$. Ta cũng có thể tính từng giá trị đầu ra một. Viết $h$ theo thứ tự ngược, đặt gốc của nó tại thời điểm $n$, nhân nó với đầu vào theo từng mẫu, rồi cộng lại. Để có giá trị đầu ra tiếp theo, dời đáp ứng đảo ngược sang phải một bước (@fig:ltis-convolution).

::: figure fig:ltis-convolution {fig=c6-ltis-convolution width=1}
Một giá trị đầu ra viết thành một tổng các tích. Trên: đầu vào $x$. Giữa: đáp ứng đảo ngược $h[n-k]$ xem như hàm của $k$, với $n = 2$ ở bên trái và $n = 5$ ở bên phải. Dưới: đầu ra, với giá trị tại thời điểm $n$ được đánh dấu.
:::

## Các quy tắc

::: proposition prop:ltis-convolution-rules (Các quy tắc của tích chập) {lean="none: thư viện này chỉ có tính giao hoán của tích chập và việc xung đơn vị không đổi tín hiệu, chưa có bất đẳng thức Young và các quy tắc khác"}
Cho $1 \le p \le \infty$, $g, h \in \ell^1$ và $x \in \ell^p$.

(a) $h * x$ tồn tại, nằm trong $\ell^p$, và $\lVert h * x \rVert_p \le \lVert h \rVert_1\, \lVert x \rVert_p$ (bất đẳng thức Young).

(b) $h * x = x * h$, $\delta * x = x$, và $h * x$ tuyến tính theo $h$ và theo $x$.

(c) $S(h * x) = (Sh) * x = h * (Sx)$, và $S^k x = (S^k\delta) * x$.

(d) $(g * h) * x = g * (h * x)$, và $g * h \in \ell^1$.
:::

::: proof
(a) Mẫu $\lvert x[n-k] \rvert$ không quá $\lVert x \rVert_\infty \le \lVert x \rVert_p$, nên $\sum_k \lvert h[k]\, x[n-k] \rvert \le \lVert h \rVert_1 \lVert x \rVert_p$ với mọi $n$, và $h * x$ tồn tại. Để chặn chuẩn, xét các tổng riêng $\sum_{\lvert k \rvert \le K} \lvert h[k] \rvert\, \lvert S^k x \rvert$, trong đó $\lvert S^k x \rvert$ là tín hiệu gồm các giá trị tuyệt đối. Mỗi $S^k$ giữ nguyên chuẩn. Theo bất đẳng thức Minkowski, các tổng riêng có chuẩn không quá $\lVert h \rVert_1 \lVert x \rVert_p$. Tại mỗi $n$ chúng tăng theo $K$, nên giới hạn có cùng cận đó, theo định lý hội tụ đơn điệu khi $p < \infty$ và một cách trực tiếp khi $p = \infty$. Tại mỗi $n$, giới hạn không nhỏ hơn $\lvert h * x \rvert$.

(b) Đặt $j = n - k$ trong tổng. Các khẳng định còn lại suy ra từ định nghĩa.

(c) Cả ba tín hiệu có giá trị $\sum_k h[k]\, x[n-1-k]$ tại thời điểm $n$. Công thức cuối suy ra khi lấy $h = \delta$ và áp dụng $\lvert k \rvert$ lần.

(d) Theo (a) với $p = 1$, $g * h \in \ell^1$. Với mỗi $n$, cả hai vế là tổng kép $\sum_{j, k} g[j]\, h[k]\, x[n-j-k]$, cộng theo hai thứ tự khác nhau. Tổng các giá trị tuyệt đối không quá $\lVert g \rVert_1 \lVert h \rVert_1 \lVert x \rVert_\infty$. Vậy @thm:fub-fubini cho độ đo đếm cho phép dùng cả hai thứ tự.
:::

Phần (a) là @prop:lsp-young-convolution viết cho tổng. Theo (d), hai bộ lọc nối tiếp nhau là một bộ lọc với đáp ứng xung $g * h$, và theo (b) thứ tự của chúng không quan trọng.

::: pitfall pit:ltis-associativity (Ba tín hiệu không có tính kết hợp)
Cho $\mathbf 1$ là tín hiệu hằng $1$, cho $d = \delta - S\delta$ là đáp ứng của hiệu $x[n] - x[n-1]$, và cho $u$ là [bước nhảy đơn vị]{.idx}, với $u[n] = 1$ khi $n \ge 0$ và $u[n] = 0$ khi $n < 0$. Khi đó $\mathbf 1 * d = \mathbf 1 - S \mathbf 1 = 0$, nên $(\mathbf 1 * d) * u = 0$. Nhưng $d * u = u - Su = \delta$, nên $\mathbf 1 * (d * u) = \mathbf 1$. Cả bốn tích chập đều tồn tại, vì mỗi tổng có nhiều nhất hai số hạng khác $0$. Quy tắc sai vì tổng kép không hội tụ tuyệt đối. Còn tích chập $\mathbf 1 * u$ thì hoàn toàn không tồn tại.
:::

## Nhân quả, hữu hạn, vô hạn

Trung bình cộng của ba số kề nhau cần mẫu $x[n+1]$ tại thời điểm $n$. Khi bản ghi còn đang đến, máy chưa có mẫu ấy.

::: definition def:ltis-causal (Hệ nhân quả, đáp ứng hữu hạn và vô hạn)
Một **hệ nhân quả** là một hệ $T$ sao cho với mỗi $n$, $(Tx)[n] = (Tz)[n]$ mỗi khi $x[k] = z[k]$ với mọi $k \le n$. Một bộ lọc có **đáp ứng xung hữu hạn** (FIR) nếu $h$ của nó là một tín hiệu hữu hạn, và có **đáp ứng xung vô hạn** (IIR) trong trường hợp còn lại. Các số $h[k]$ của một bộ lọc FIR là các [hệ số]{.idx} của nó.
:::

::: lean def:ltis-causal
:::

Một bộ lọc là nhân quả khi và chỉ khi $h[n] = 0$ với mọi $n < 0$. Khi đó chỉ các $k \le n$ góp phần vào @eq:ltis-convolution. Ngược lại, với $n < 0$ các tín hiệu $\delta$ và $0$ trùng nhau tại mọi thời điểm $k \le n$, nên một hệ nhân quả có $h[n] = 0$. Một bộ lọc FIR nhân quả [bậc]{.idx} $M$ có $M + 1$ hệ số $h[0], \dots, h[M]$. Mọi bộ lọc FIR trở thành nhân quả khi ta làm trễ nó đủ nhiều: $\frac13(x[n] + x[n-1] + x[n-2])$ là trung bình cộng của ba số, muộn hơn một bước.

::: example ex:ltis-polynomial (Bộ lọc hữu hạn như một tích các đa thức)
Gán cho tín hiệu hữu hạn $(h[0], \dots, h[M])$ đa thức $H(t) = h[0] + h[1] t + \dots + h[M] t^M$. Hệ số của $t^n$ trong $X(t) H(t)$ là $\sum_k x[k] h[n-k]$. Vậy lấy tích chập các tín hiệu hữu hạn chính là nhân các đa thức của chúng. Chẳng hạn $(1 + 2t + 3t^2)(1 + t) = 1 + 3t + 5t^2 + 3t^3$ cho $(1, 2, 3) * (1, 1) = (1, 3, 5, 3)$.

Các trọng số $\frac14, \frac12, \frac14$ ở dạng nhân quả cho $\frac14 + \frac12 t + \frac14 t^2 = \big(\frac{1 + t}{2}\big)^2$. Vậy bộ làm trơn này là trung bình cộng của hai số kề nhau, áp dụng hai lần. Theo định lý cơ bản của đại số, mỗi bộ lọc FIR bậc $M \ge 1$ là một chuỗi nối tiếp $M$ bộ lọc có hai hệ số.
:::

## Chạy một bộ lọc

Bộ lọc đệ quy của ta có đáp ứng vô hạn, vậy mà mỗi bước chỉ tốn hai phép nhân. Dạng tổng quát dùng các hệ số $b_0, \dots, b_M$ cho đầu vào và các hệ số $a_1, \dots, a_N$ cho các đầu ra trước đó.

::: algorithm alg:ltis-filter (Chạy một bộ lọc hữu hạn hoặc đệ quy)
Đầu vào: một tín hiệu $x[0], \dots, x[K-1]$, các hệ số $b_0, \dots, b_M$ và các hệ số $a_1, \dots, a_N$ (với $N = 0$ cho bộ lọc FIR).
1. với $n = 0, 1, \dots, K - 1$:
2. | đặt $y[n] = \sum_{k} b_k\, x[n-k]$ lấy theo các $k$ với $0 \le k \le \min(M, n)$
3. | cộng $\sum_j a_j\, y[n-j]$, lấy theo các $j$ với $1 \le j \le \min(N, n)$, vào $y[n]$
4. trả về $y[0], \dots, y[K-1]$
:::

Hàm `Filter` trong `examples/C6/lti/` làm theo thuật toán này. Phần tử `a[j-1]` chứa $a_j$.

```go file=examples/C6/lti/lti.go region=filter
y := make([]float64, len(x))
for n := range x {
    for k := 0; k < len(b) && k <= n; k++ {
        y[n] += b[k] * x[n-k]
    }
    for j := 1; j <= len(a) && j <= n; j++ {
        y[n] += a[j-1] * y[n-j]
    }
}
return y
```

::: remark rem:ltis-many-solutions (Một phương trình, nhiều đầu ra)
Nếu $y$ thỏa mãn $y[n] = 0.9\,y[n-1] + 0.1\,x[n]$ với mọi $n \in \mathbb{Z}$, thì $y[n] + c \cdot 0.9^n$ cũng vậy với mọi hằng số $c$. Các số hạng thêm này không bị chặn khi $n \to -\infty$. Vậy với $x$ bị chặn, có đúng một nghiệm bị chặn, đó là $h * x$. Khi nói đầu ra của bộ lọc đệ quy, ta hiểu là nghiệm này. Với một đầu vào bắt đầu tại một thời điểm nào đó, nó chính là nghiệm xuất phát từ trạng thái nghỉ.
:::

::: check chk:ltis-convolution
1. Tính $(1, 0, 2) * (1, 1, 1)$, cả hai bắt đầu từ thời điểm $0$, bằng đáp ứng đảo ngược và bằng đa thức.
2. Bộ làm trơn nào trong ba bộ của @eq:ltis-three là nhân quả? Bộ nào là FIR?
:::
