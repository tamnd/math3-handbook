---
title: "Biến đổi của một bản ghi"
source: content/C6-signal-processing/06-time-frequency/03-tfrq-discrete.md
source_hash: "d61fda35"
translator: agent
reviewed_by: ""
---

Một máy tính có một bản ghi $x[n]$ gồm các số, và nó cắt ra các đoạn theo những bước đều nhau. Trong mục này mọi dãy là dãy phức và có chỉ số $n \in \mathbb{Z}$. Một bản ghi gồm $L$ số được nối dài bằng các số không hoặc, khi ta nói rõ, với chu kỳ $L$.

::: definition def:tfrq-discrete-stft (Biến đổi thời gian ngắn của một bản ghi)
Cho $w[0], \dots, w[N-1]$ là một cửa sổ, và cho $1 \le H \le N$. Biến đổi thời gian ngắn của $x$ với bước dịch $H$ là bảng
$$ X_m[k] = \sum_{n = 0}^{N - 1} x[n + mH] \, w[n] \, e^{-2\pi i k n / N} , \qquad m \in \mathbb{Z}, \quad 0 \le k < N . $$ {#eq:tfrq-discrete-stft}
:::

::: lean def:tfrq-discrete-stft
:::

Các số $x[n + mH] \, w[n]$, $0 \le n < N$, là đoạn thứ $m$. Hàng $X_m$ là biến đổi rời rạc của đoạn này. Một biến đổi nhanh cho mỗi đoạn tính được bảng với số phép tính là một bội của $N \log_2 N$ cho mỗi bước dịch.

::: example ex:tfrq-block-frames (Các đoạn của tín hiệu khối)
Lấy $x = (3, 5, 4, 8, 13, 11, 7, 5)$ với chu kỳ $8$, $N = 4$, $H = 2$ và cửa sổ Hann $w = (0, \frac12, 1, \frac12)$. Bốn đoạn và các biến đổi của chúng là

| $m$ | $x[n + 2m] \, w[n]$ | $X_m[0], \ X_m[1], \ X_m[2], \ X_m[3]$ |
| --- | --- | --- |
| $0$ | $0, \ 2.5, \ 4, \ 4$ | $10.5, \ -4 + 1.5i, \ -2.5, \ -4 - 1.5i$ |
| $1$ | $0, \ 4, \ 13, \ 5.5$ | $22.5, \ -13 + 1.5i, \ 3.5, \ -13 - 1.5i$ |
| $2$ | $0, \ 5.5, \ 7, \ 2.5$ | $15, \ -7 - 3i, \ -1, \ -7 + 3i$ |
| $3$ | $0, \ 2.5, \ 3, \ 2.5$ | $8, \ -3, \ -2, \ -3$ |

Biến đổi ngược của mỗi hàng trả lại đoạn tương ứng. Bây giờ cộng các đoạn vào đúng chỗ của chúng. Tại $n = 3$, các đoạn $0$ và $1$ cho $4 + 4 = 8 = x[3]$. Tại $n = 4$, các đoạn $1$ và $2$ cho $13 + 0 = x[4]$. Toàn bộ bản ghi trở lại, vì các cửa sổ đã dời có tổng bằng $1$ tại mỗi vị trí.
:::

## Cộng các đoạn

Ta cho phép dùng một cửa sổ thứ hai $v$ trên đường về, như trong @thm:tfrq-orthogonality.

::: proposition prop:tfrq-overlap-add (Cộng chồng) {lean="none: the overlap-add reconstruction is a bookkeeping of finite sums of windowed records with no short proof from Mathlib"}
Cho $w$ và $v$ là các cửa sổ có độ dài $N$, được nối dài bằng các số không, và cho $x_m[n] = \frac1N \sum_{k=0}^{N-1} X_m[k] \, e^{2\pi i k n/N}$ với $0 \le n < N$, được nối dài bằng các số không. Nếu có một hằng số $C \ne 0$ với
$$ \sum_{m \in \mathbb{Z}} w[n - mH] \, v[n - mH] = C \quad \text{với mọi } n \in \mathbb{Z} , $$ {#eq:tfrq-cola}
thì $x[n] = \frac1C \sum_{m \in \mathbb{Z}} v[n - mH] \, x_m[n - mH]$ với mọi $n$.
:::

@exr:tfrq-overlap-add yêu cầu chứng minh mệnh đề này. Biến đổi rời rạc ngược cho $x_m[j] = x[j + mH] \, w[j]$, và khi đó tổng @eq:tfrq-cola xuất hiện như một thừa số của $x[n]$. Điều kiện @eq:tfrq-cola là điều kiện **cộng chồng hằng số**. Vế trái của nó có chu kỳ $H$, nên ta chỉ cần kiểm tra nó với $H$ giá trị của $n$. Nếu tổng $c[n]$ không phải là hằng số nhưng không bao giờ bằng $0$, ta chia cho $c[n]$ thay vì cho $C$.

::: example ex:tfrq-hann (Cửa sổ Hann)
Cho $4 \mid N$ và $H = \frac N4$. Với $\theta = \frac{2\pi n}{N}$, bốn cửa sổ phủ lên vị trí $n$ có các giá trị $\frac12 - \frac12 \cos(\theta + \frac{j\pi}{2})$, $j = 0, 1, 2, 3$. Bốn côsin triệt tiêu nhau từng cặp, nên tổng là $2$. Với các bình phương,
$$ \Big( \frac12 - \frac12 \cos\alpha \Big)^2 = \frac38 - \frac12 \cos\alpha + \frac18 \cos 2\alpha . $$ {#eq:tfrq-hann-square}
Với $\alpha = \theta + \frac{j\pi}{2}$, cả hai loại côsin triệt tiêu nhau từng cặp, và tổng là $4 \cdot \frac38 = \frac32$. Vậy ta có thể dựng lại bằng $v = 1$ và $C = 2$, hoặc bằng $v = w$ và $C = \frac32$ (@fig:tfrq-overlap).
:::

::: figure fig:tfrq-overlap {fig=c6-tfrq-overlap width=0.95}
Các cửa sổ Hann có độ dài $N = 64$ với bước dịch $16$. Đường đậm là tổng của chúng. Nó bằng $2$ ở mọi nơi có bốn cửa sổ chồng lên nhau. Đường đứt nét là tổng các bình phương, $\frac32$.
:::

Lựa chọn $v = w$ có một ưu điểm khi một chương trình thay đổi bảng trước khi đi đường về. Một bảng đã thay đổi không nhất thiết là bảng của một bản ghi nào.

## Bản ghi gần nhất

Cho bản ghi có chu kỳ $L$, với $H \mid L$ và $N \le L$, nên có $M = \frac LH$ đoạn. Viết $\Phi x$ cho bảng của $x$. Ánh xạ $\Phi \colon \mathbb{C}^L \to \mathbb{C}^{M \times N}$ là tuyến tính, và cả hai không gian có tích trong chuẩn. Với $H < N$ bảng có $MN > L$ phần tử, nên hầu hết các bảng không có dạng $\Phi x$.

Cho $c[n] = \sum_m |w[n - mH]|^2$, trong đó các chỉ số được hiểu modulo $L$, và giả sử $c[n] > 0$ với mọi $n$. Theo đẳng thức Parseval cho mỗi đoạn, $\lVert \Phi x \rVert^2 = N \sum_n c[n] \, |x[n]|^2$. Vậy $\Phi^* \Phi$ là phép nhân với $N c[n]$. Với một bảng $Z$, bản ghi $x$ có $\lVert \Phi x - Z \rVert$ nhỏ nhất là nghiệm của hệ phương trình chuẩn $\Phi^* \Phi x = \Phi^* Z$, nên
$$ x[n] = \frac{1}{N c[n]} \, (\Phi^* Z)[n] = \frac{1}{c[n]} \sum_{m} \overline{w[n - mH]} \, z_m[n - mH] , $$ {#eq:tfrq-nearest}
trong đó $z_m$ là biến đổi rời rạc ngược của hàng $Z_m$. Đây là phép cộng chồng với $v = \overline w$. Ta viết $x = \Phi^+ Z$. Khi đó $\Phi \Phi^+$ là phép chiếu trực giao lên không gian các bảng của các bản ghi.

Bây giờ giả sử ta chỉ biết các môđun $A_m[k] \ge 0$ của một bảng. Khi một chương trình vẽ hoặc thay đổi một phổ đồ, nó không có các pha cho kết quả. Ta tìm một bản ghi $x$ có sai số nhỏ
$$ d(x) = \Big( \sum_{m, k} \big( A_m[k] - |(\Phi x)_m[k]| \big)^2 \Big)^{1/2} . $$ {#eq:tfrq-gl-error}

::: algorithm alg:tfrq-griffin-lim (Griffin và Lim)
1. đầu vào: các môđun $A_m[k]$, một cửa sổ $w$ và một bước dịch $H$ với mọi $c[n] > 0$, một bản ghi đầu tiên $x$ và một số $K$
2. lặp lại $K$ lần:
3. tính bảng $Y = \Phi x$
4. đặt $Z_m[k] = A_m[k] \, \frac{Y_m[k]}{|Y_m[k]|}$, và $Z_m[k] = A_m[k]$ nếu $Y_m[k] = 0$
5. đặt $x = \Phi^+ Z$ theo @eq:tfrq-nearest
6. trả về $x$
:::

Đây là **thuật toán Griffin-Lim**. Nó giữ các môđun đã cho và lấy các pha của bảng cuối cùng. Trong chương trình, `Analyze` tính $\Phi$ và `Synthesize` tính $\Phi^+$. Với một bản ghi đầu tiên thực, một cửa sổ thực và các môđun có $A_m[N - k] = A_m[k]$, chẳng hạn các môđun của một bản ghi thực, mọi bước đều cho số thực. Vì vậy chương trình bỏ các phần ảo nhỏ do việc làm tròn để lại.

```go file=examples/C6/timefreq/timefreq.go region=griffinlim
for i := 0; ; i++ {
    Y, s := Analyze(x, w, H), 0.0
    for m := range Y {
        for k, y := range Y[m] {
            r := cmplx.Abs(y)
            s += (A[m][k] - r) * (A[m][k] - r)
            if r == 0 {
                y, r = 1, 1
            }
            Y[m][k] = y * complex(A[m][k]/r, 0)
        }
    }
    d = append(d, math.Sqrt(s))
    if i == K {
        return x, d
    }
    x = realPart(Synthesize(Y, w, w, H))
}
```

::: proposition prop:tfrq-griffin-lim (Sai số không bao giờ tăng) {lean="none: the monotone error of the Griffin-Lim algorithm needs the projections onto the consistent spectrograms and the set of given magnitudes, which is not a convex set, and has no short proof from Mathlib"}
Cho $x_0, x_1, x_2, \dots$ là các bản ghi của @alg:tfrq-griffin-lim, và cho $Y_i = \Phi x_i$. Khi đó $d(x_{i+1}) \le d(x_i)$ với mọi $i$, và $\sum_{i \ge 0} \lVert Y_{i+1} - Y_i \rVert^2 \le d(x_0)^2$.
:::

::: proof
Cho $Z_i$ là bảng của bước 4 ứng với $Y_i$. Với một số phức $y$ và $A \ge 0$, khoảng cách từ $y$ đến đường tròn bán kính $A$ là $|A - |y||$, và bước 4 lấy một điểm của đường tròn ở đúng khoảng cách này. Vậy $\lVert Z_i - Y_i \rVert = d(x_i)$, và $\lVert Z - Y_i \rVert \ge d(x_i)$ với mỗi bảng $Z$ có các môđun $A$.

Tiếp theo, $Y_{i+1} = \Phi \Phi^+ Z_i$ là hình chiếu trực giao của $Z_i$ lên ảnh của $\Phi$, và $Y_i$ nằm trong ảnh này. Theo định lý Pythagore,
$$ d(x_i)^2 = \lVert Z_i - Y_i \rVert^2 = \lVert Z_i - Y_{i+1} \rVert^2 + \lVert Y_{i+1} - Y_i \rVert^2 \ge d(x_{i+1})^2 + \lVert Y_{i+1} - Y_i \rVert^2 , $$ {#eq:tfrq-gl-step}
vì $Z_i$ có các môđun $A$. Cả hai khẳng định được suy ra từ đây, khẳng định thứ hai bằng cách cộng @eq:tfrq-gl-step theo $i$.
:::

Các bước dần tới $0$, nhưng sai số thì không nhất thiết. @fig:tfrq-griffin-lim cho thấy bốn lần chạy với bản ghi $x[n] = \cos \frac{\pi n^2}{64}$ có chu kỳ $64$, với một cửa sổ Hann có độ dài $16$ và bước dịch $4$. Hai lần chạy tiếp tục giảm và tiến gần $x$ hoặc $-x$. Hai lần kia dừng ở một bản ghi sai, dù có thể đạt sai số bằng không. Các bản ghi $x$ và $-x$ có cùng các môđun, nên không bao giờ tìm được dấu. Tìm một vectơ từ môđun của các phép đo tuyến tính là bài toán khôi phục pha, được C4 nêu tên ở cuối Mục 12.6 của cuốn đó.

::: figure fig:tfrq-griffin-lim {fig=c6-tfrq-griffin-lim width=0.85}
Sai số tương đối $d(x_i)/\lVert A \rVert$ của thuật toán Griffin-Lim qua $100$ bước, trên thang lôgarit, với bốn bản ghi đầu tiên ngẫu nhiên. Không đường cong nào đi lên. Hai đường ở lại gần $0.14$ và $0.25$.
:::

::: check chk:tfrq-discrete
1. Một bản ghi gồm $8$ mẫu có chu kỳ $8$. Bảng của nó có bao nhiêu số với $N = 4$ và $H = 1$?
2. Cửa sổ hộp $w[n] = 1$, $0 \le n < N$, có thỏa mãn @eq:tfrq-cola với $v = w$ và $H = N$ không? Vì sao nó vẫn là một lựa chọn kém khi bảng bị thay đổi?
3. Vì sao $d(x) = 0$ với dấu sai $-x$?
:::
