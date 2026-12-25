---
title: "Mọi độ dài với chi phí cỡ N log N"
source: content/C6-signal-processing/03-discrete-fourier-transform/04-fftp-bluestein.md
source_hash: "9f47db59"
translator: agent
reviewed_by: ""
---

Với một độ dài nguyên tố, @thm:fftp-cooley-tukey không có gì để tách. Nhưng đôi khi độ dài là cho trước: 1009 mẫu có thể chứa một số nguyên vòng quay của một cỗ máy, và một bản ghi dài hơn sẽ bị rò rỉ. Năm 1970, Bluestein tìm ra một cách chỉ với một dòng đại số:
$$ 2kn = k^2 + n^2 - (k - n)^2 . $$ {#eq:fftp-square}
Nó biến tích $kn$ trong số mũ thành hiệu $k - n$, mà một tổng theo các hiệu là một tích chập.

::: theorem thm:fftp-bluestein (Bluestein) {lean="none: the chirp identity with a circular convolution of length L needs a reindexing of sums modulo L that has no short proof from Mathlib"}
Cho $N \ge 1$ và $c[n] = e^{-\pi i n^2/N}$ với $n \in \mathbb{Z}$. Cho $L \ge 2N - 1$, và cho $a$ và $b$ là các tín hiệu độ dài $L$ có
$$ a[n] = x[n]\, c[n] \ (0 \le n < N) , \qquad b[n] = \overline{c[n]} \ (0 \le n < N) , \qquad b[L - n] = \overline{c[n]} \ (0 < n < N) $$
và mọi giá trị khác bằng $0$. Khi đó
$$ X[k] = c[k]\, (a \circledast b)[k] , \qquad 0 \le k < N , $$ {#eq:fftp-bluestein}
trong đó $\circledast$ là [[circular-convolution|tích chập vòng]] độ dài $L$. Vậy một biến đổi có độ dài $N$ bất kỳ tốn một số phép toán cỡ $N \log N$.
:::

::: proof
Theo @eq:fftp-square, $e^{-2\pi i kn/N} = c[k]\, c[n]\, \overline{c[k - n]}$. Do đó
$$ X[k] = c[k] \sum_{n=0}^{N-1} a[n]\, \overline{c[k - n]} . $$
Ở đây $k - n$ nằm giữa $-(N-1)$ và $N - 1$. Hai phần của $b$ không chồng lên nhau, vì $L - (N - 1) \ge N$. Vì $c[-m] = c[m]$, giá trị của $b$ tại phần dư của $m$ modulo $L$ là $\overline{c[m]}$ với mọi $\lvert m \rvert \le N - 1$. Vậy tổng này là $(a \circledast b)[k]$.

Về chi phí, lấy $L$ là lũy thừa nhỏ nhất của 2 có $L \ge 2N - 1$. Khi đó $L < 4N$. Theo @thm:tgi-convolution, tích chập cần ba biến đổi độ dài $L$ và $L$ phép nhân, còn $a$ và các thừa số $c[k]$ cần thêm $2N$ phép nhân.
:::

Tín hiệu $c$ là một [chirp]{.idx}: tần số của nó tăng theo thời gian. Nó có lặp lại sau $N$ bước không, để một tích chập độ dài $N$ là đủ? Ta có
$$ c[n + N] = e^{-\pi i (n^2 + 2nN + N^2)/N} = (-1)^N c[n] . $$
Với $N$ chẵn, chirp có chu kỳ $N$, và @eq:fftp-bluestein cũng đúng với $L = N$ và $b = \overline{c}$. Với $N$ lẻ, nó chỉ có chu kỳ $2N$. Một tích chập độ dài $N$ không dễ hơn phép biến đổi. Điểm mấu chốt của phương pháp là $L \ge 2N - 1$ cho phép ta chọn một lũy thừa của 2.

::: algorithm alg:fftp-bluestein (Thuật toán Bluestein)
Đầu vào: $x[0], \dots, x[N-1]$ với $N \ge 1$ bất kỳ.

1. $L \leftarrow$ lũy thừa nhỏ nhất của 2 có $L \ge 2N - 1$
2. với $n = 0, \dots, N - 1$: $c[n] \leftarrow e^{-2\pi i s/(2N)}$, trong đó $s$ là phần dư của $n^2$ modulo $2N$
3. điền $a$ và $b$ độ dài $L$ như trong @thm:fftp-bluestein
4. $A, B \leftarrow$ các biến đổi của $a$ và $b$ bằng cơ số 2
5. $y \leftarrow$ biến đổi ngược của $A[k] B[k]$
6. trả về $X[k] = c[k]\, y[k]$ với $k = 0, \dots, N - 1$
:::

```go file=examples/C6/fft/fft.go region=bluestein
N := len(x)
L := PowerOfTwo(2*N - 1)
c := make([]complex128, N)
a, b := make([]complex128, L), make([]complex128, L)
for n := range c {
    c[n] = root(n*n, 2*N)
    a[n] = x[n] * c[n]
    b[n] = cmplx.Conj(c[n])
    b[(L-n)%L] = b[n]
}
X := CircularConvolve(a, b)[:N]
for k := range X {
    X[k] *= c[k]
}
return X
```

Đây là **thuật toán Bluestein**. Với $N = 1009$, nó làm việc với $L = 2048$. Nếu biến đổi $B$ được lưu sẵn thì có hai biến đổi, mỗi biến đổi $\frac L2 \log_2 L = 11264$ phép nhân, rồi $2048$ phép nhân cho $AB$ và $2018$ phép cho chirp. Tổng cộng là $26594$, so với $1018081$ của định nghĩa. Ở đây ta không đếm phép nhân với $\pm 1$ trong một biến đổi độ dài 2. Theo quy tắc của @eq:fftp-cost, tổng cộng là $135138$.

::: figure fig:fftp-costs {fig=c6-fftp-costs width=1}
Số phép nhân phức với các độ dài $N = 2, \dots, 200$, trên một trục đứng lôgarit. Các chấm: biến đổi cơ số hỗn hợp, @eq:fftp-cost. Đường nét đứt: định nghĩa, $N^2$, mà các chấm chạm tới tại các độ dài nguyên tố cũng như tại 6 và 8, và vượt qua tại 4. Đường liền: thuật toán Bluestein với $B$ được lưu sẵn và $\frac L2 \log_2 L$ phép nhân cho mỗi biến đổi. Nó nhảy lên ở chỗ $L$ tăng gấp đôi. Với số nguyên tố 199, nó cần 5518 phép nhân thay cho 39601.
:::

::: example ex:fftp-length-five (Độ dài 5)
Cho $x = (0, 1, 2, 3, 4)$. Các bình phương $0, 1, 4, 9, 16$ có các phần dư $0, 1, 4, 9, 6$ modulo 10, nên chirp là
$$ c = \big( 1,\ e^{-\pi i/5},\ e^{-4\pi i/5},\ e^{-9\pi i/5},\ e^{-6\pi i/5} \big) . $$
Ta lấy $L = 16 \ge 9$. Tín hiệu $b$ có $\overline{c[0]}, \dots, \overline{c[4]}$ ở các chỗ $0, \dots, 4$, rồi bảy số không, và $\overline{c[4]}, \dots, \overline{c[1]}$ ở các chỗ $12, \dots, 15$. Với $k = 1$, tích chập là
$$ (a \circledast b)[1] = a[0]\, \overline{c[1]} + a[1]\, \overline{c[0]} + a[2]\, \overline{c[1]} + a[3]\, \overline{c[2]} + a[4]\, \overline{c[3]} , $$
trong đó số hạng thứ nhất dùng $b[1]$ và số hạng thứ ba dùng $b[15]$. Nhân với $c[1]$, ta được $X[1] = -2.5 + 3.4410\, i$. Định nghĩa cho cùng số đó, $-\frac52 + \frac52 \cot(\frac\pi5)\, i$. Ta không cần đến biến đổi độ dài 5 nào.
:::

::: pitfall pit:fftp-chirp-angle (Góc của chirp)
Với $N = 10^6$, số $\frac{\pi n^2}{N}$ tăng đến khoảng $3 \cdot 10^6$. Khi đó sai số làm tròn của nó có cỡ $3 \cdot 10^6\, u$, và toàn bộ sai số ấy đi vào góc. Vì vậy trước hết hãy rút gọn $n^2$ modulo $2N$ bằng số nguyên, như ở bước 2. Đừng rút gọn modulo $N$: việc này đổi dấu $c[n]$ mỗi khi $\lfloor n^2/N \rfloor$ lẻ.
:::

Có một cách thứ hai cho các độ dài nguyên tố, do Rader tìm ra hai năm trước đó. Cách này xếp các ngăn theo các lũy thừa của một căn nguyên thủy, tức một số mà các lũy thừa của nó cho mọi lớp modulo $N$ trừ lớp $0$. Nó cũng dẫn đến một tích chập (@exr:fftp-rader).

::: check chk:fftp-bluestein
1. Thuật toán lấy $L$ bằng bao nhiêu với $N = 500$, và bằng bao nhiêu với $N = 520$?
2. Viết chirp với $N = 3$. Có đúng là $c[3] = c[0]$ không?
3. Vì sao bạn vẫn đệm một bản ghi đến độ dài $2^t$ khi bạn được tự do làm vậy?
:::
