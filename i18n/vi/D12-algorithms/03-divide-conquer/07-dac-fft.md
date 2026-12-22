---
title: "Biến đổi Fourier nhanh"
source: content/D12-algorithms/03-divide-conquer/07-dac-fft.md
source_hash: "f49ed264"
translator: agent
reviewed_by: ""
---

Mục này tính giá trị của một đa thức bậc nhỏ hơn $n$ tại các căn bậc $n$ của đơn vị trong $O(n \log n)$ phép toán, và nội suy từ các giá trị này với cùng cận đó. Ở đây $n$ là một lũy thừa của 2, và các vectơ được đánh chỉ số từ 0, như các hệ số của một đa thức. Các phép toán là các phép cộng và phép nhân số phức, mỗi phép là một bước.

## Phép biến đổi

Đặt $\omega = e^{2\pi i/n}$. Nó là một căn nguyên thủy bậc $n$ của đơn vị (@def:uni-primitive), và các lũy thừa $\omega^0, \omega^1, \dots, \omega^{n-1}$ của nó là $n$ căn bậc $n$ phân biệt của đơn vị (@thm:uni-roots-of-unity).

::: definition def:dac-transform (Phép biến đổi tại các căn của đơn vị)
Cho $a = (a_0, \dots, a_{n-1})$ là một vectơ số phức và $\omega = e^{2\pi i/n}$. Biến đổi của $a$ là vectơ $y = (y_0, \dots, y_{n-1})$ với
$$
y_k = \sum_{j=0}^{n-1} a_j \omega^{jk} = A(\omega^k) , \qquad 0 \le k < n ,
$$
trong đó $A(x) = \sum_j a_j x^j$. Nó cũng được gọi là biến đổi Fourier rời rạc của $a$.
:::

::: lean def:dac-transform
:::

Theo quy tắc Horner, phép biến đổi cần $\Theta(n^2)$ phép toán. Các căn của đơn vị cho phép cách tách của @sec:dac-point-value ở mỗi mức, nhờ bổ đề tiếp theo. @fig:dac-roots-of-unity minh họa nó với $n = 8$.

::: lemma lem:dac-halving (Bổ đề chia đôi)
Cho $n$ chẵn và $\omega$ là một căn nguyên thủy bậc $n$ của đơn vị. Khi đó $\omega^{n/2} = -1$, và $\omega^2$ là một căn nguyên thủy bậc $(n/2)$ của đơn vị. Vậy bình phương của $n$ lũy thừa $\omega^k$ là $n/2$ lũy thừa của $\omega^2$, và $\omega^k$ và $\omega^{k + n/2} = -\omega^k$ có cùng bình phương.
:::

::: proof
Số $z = \omega^{n/2}$ có $z^2 = \omega^n = 1$, nên $z = \pm 1$, và $z \ne 1$, vì $\omega$ nguyên thủy và $0 < n/2 < n$. Vậy $z = -1$. Tiếp theo, $(\omega^2)^j = 1$ đúng khi $n$ chia hết $2j$, tức là khi $n/2$ chia hết $j$. Vậy $\omega^2$ là một căn nguyên thủy bậc $(n/2)$ của đơn vị.
:::

::: lean lem:dac-halving
:::

::: figure fig:dac-roots-of-unity {fig=d12-dac-roots-of-unity width=0.8}
Trái: các căn bậc tám của đơn vị $\omega^k$ với $\omega = e^{2\pi i/8}$. Các căn đối nhau $\omega^1$ và $\omega^5 = -\omega^1$ được nối bằng một đường nét đứt. Phải: bình phương của chúng là các căn bậc bốn của đơn vị $1, \omega^2, \omega^4, \omega^6$, và mỗi căn bậc bốn là bình phương của hai căn bậc tám đối nhau.
:::

## Thuật toán

Tách $A(x) = A_e(x^2) + x A_o(x^2)$, trong đó $A_e$ có các hệ số $a_0, a_2, \dots, a_{n-2}$ và $A_o$ có $a_1, a_3, \dots, a_{n-1}$. Đặt $e_k = A_e(\omega^{2k})$ và $d_k = A_o(\omega^{2k})$ với $0 \le k < n/2$. Đây là các biến đổi độ dài $n/2$ của hai nửa, với căn $\omega^2$. Theo @lem:dac-halving, với $0 \le k < n/2$,
$$
y_k = e_k + \omega^k d_k , \qquad y_{k + n/2} = e_k - \omega^k d_k .
$$

::: algorithm alg:dac-fft (Biến đổi Fourier nhanh)
1. cho $a_0, \dots, a_{n-1}$, với $n$ là một lũy thừa của 2, và một căn nguyên thủy bậc $n$ của đơn vị $\omega$
2. nếu $n = 1$, trả về $(a_0)$
3. đặt $e$ là biến đổi của $(a_0, a_2, \dots, a_{n-2})$ với căn $\omega^2$, bằng một lời gọi
4. đặt $d$ là biến đổi của $(a_1, a_3, \dots, a_{n-1})$ với căn $\omega^2$, bằng một lời gọi
5. với $k = 0$ tới $n/2 - 1$
6. | đặt $t = \omega^k d_k$, $y_k = e_k + t$ và $y_{k+n/2} = e_k - t$
7. trả về $(y_0, \dots, y_{n-1})$
:::

Hàm Go `FFT` nhận một dấu $s$ và dùng căn $e^{2\pi i s/n}$, để $s = 1$ cho phép biến đổi và $s = -1$ cho phép biến đổi với $\omega^{-1}$:

```go file=examples/D12/divide/fft.go region=fft
func FFT(a []complex128, s float64) []complex128 {
    n := len(a)
    if n == 1 {
        return []complex128{a[0]}
    }
    h := n / 2
    even, odd := make([]complex128, h), make([]complex128, h)
    for j := range h {
        even[j], odd[j] = a[2*j], a[2*j+1]
    }
    ye, yo := FFT(even, s), FFT(odd, s)
    y := make([]complex128, n)
    for k := range h {
        t := cmplx.Rect(1, s*2*math.Pi*float64(k)/float64(n)) * yo[k]
        y[k], y[k+h] = ye[k]+t, ye[k]-t
    }
    return y
}
```

**Biến đổi Fourier nhanh** là @alg:dac-fft, hoặc một thuật toán tính cùng các giá trị bằng cùng các cách tách.

::: theorem thm:dac-fft (FFT)
Với $n = 2^k$, @alg:dac-fft tính biến đổi của $a$ với $\frac{n}{2} \log_2 n$ phép nhân với các lũy thừa của $\omega$ và $n \log_2 n$ phép cộng và phép trừ. Vậy nó cần $O(n \log n)$ phép toán.
:::

::: proof
Tính đúng suy ra bằng quy nạp theo $k$ từ hai công thức ở trên. Các nửa là các biến đổi với căn $\omega^2$, là một căn nguyên thủy bậc $(n/2)$ của đơn vị theo @lem:dac-halving. Gọi $M(n)$ và $S(n)$ là số phép nhân và số phép cộng. Khi đó $M(1) = S(1) = 0$, và $M(n) = 2M(n/2) + n/2$ và $S(n) = 2S(n/2) + n$. Mỗi mức của cây đệ quy thực hiện $n/2$ phép nhân và $n$ phép cộng, và có $k = \log_2 n$ mức. Vậy $M(n) = \frac{n}{2} \log_2 n$ và $S(n) = n \log_2 n$.
:::

::: lean thm:dac-fft
:::

## Không dùng đệ quy

Các lá của cây đệ quy chứa các đầu vào theo một thứ tự mới. Với $n = 8$, phép tách đầu tiên đặt $a_0, a_2, a_4, a_6$ sang trái, và phép tách thứ hai đặt $a_0, a_4$ trước $a_2, a_6$. Các lá chứa $a_0, a_4, a_2, a_6, a_1, a_5, a_3, a_7$. Phần tử $a_j$ đi tới vị trí có 3 chữ số nhị phân là các chữ số của $j$ theo thứ tự ngược lại: $a_1 = a_{001}$ đi tới vị trí $100 = 4$. Một chương trình có thể hoán vị mảng theo thứ tự đảo bit này, rồi kết hợp tại chỗ các khối có độ dài $2, 4, \dots, n$, từ các lá đi lên. Bước của dòng 6 trên hai phần tử được gọi là một phép bướm, theo hình dạng của nó khi vẽ trong @fig:dac-butterfly. Hàm `FFTIter` của gói Go làm điều này, và @alg:dac-ntt dưới đây có cùng các vòng lặp.

::: figure fig:dac-butterfly {fig=d12-dac-butterfly width=0.95}
Mạng bướm của FFT với $n = 8$. Các đầu vào vào theo thứ tự đảo bit, và ba tầng kết hợp các khối có độ dài 2, 4 và 8. Mỗi phép bướm nhân đầu vào dưới của nó với lũy thừa $\omega_m^k$ của $\omega_m = e^{2\pi i/m}$ được ghi trên nó, và cho ra tổng và hiệu. Các đầu ra $y_0, \dots, y_7$ ra theo thứ tự tự nhiên của chúng.
:::

## Phép biến đổi ngược

::: proposition prop:dac-inverse-transform (Phép biến đổi ngược)
Cho $y$ là biến đổi của $a$ với căn $\omega$. Khi đó
$$
a_j = \frac{1}{n} \sum_{k=0}^{n-1} y_k \omega^{-jk} , \qquad 0 \le j < n .
$$
Vậy $a$ bằng $\frac{1}{n}$ lần biến đổi của $y$ với căn $\omega^{-1}$, cũng là một căn nguyên thủy bậc $n$ của đơn vị.
:::

::: proof
Thay định nghĩa của $y_k$ vào tổng:
$$
\sum_{k=0}^{n-1} y_k \omega^{-jk} = \sum_{l=0}^{n-1} a_l \sum_{k=0}^{n-1} \omega^{(l-j)k} .
$$
Tổng bên trong bằng $n$ nếu $n$ chia hết $l - j$, và bằng 0 trong trường hợp còn lại (@prop:uni-power-sums). Với $0 \le j, l < n$, $n$ chia hết $l - j$ chỉ khi $l = j$. Vậy tổng bằng $n a_j$.
:::

::: lean prop:dac-inverse-transform
:::

Phép biến đổi ngược cũng là một phép biến đổi, nên FFT tính nó trong $O(n \log n)$ phép toán.

::: theorem thm:dac-convolution (Tích bằng FFT)
Cho $A$ và $B$ là các đa thức bậc nhỏ hơn $n$, và gọi $N$ là lũy thừa nhỏ nhất của 2 với $N \ge 2n - 1$. Thêm các số không vào $a$ và $b$ cho đủ độ dài $N$, và gọi $\hat a$ và $\hat b$ là các biến đổi độ dài $N$ của chúng. Khi đó các hệ số của $C = AB$ bằng $\frac{1}{N}$ lần biến đổi của vectơ $(\hat a_k \hat b_k)_{k<N}$ với căn $\omega^{-1}$. Việc tính chúng cần $O(n \log n)$ phép toán.
:::

::: proof
Vectơ $\hat a$ chứa các giá trị $A(\omega^k)$, $\hat b$ chứa $B(\omega^k)$, và tích của chúng chứa $C(\omega^k)$ với $0 \le k < N$. Bậc của $C$ nhiều nhất là $2n - 2 < N$, nên các giá trị này là biến đổi của các hệ số của $C$, được thêm số không cho đủ độ dài $N$. @prop:dac-inverse-transform cho lại các hệ số. Ba phép biến đổi cần $O(N \log N)$ phép toán và các tích cần $N$, và $N < 4n$.
:::

::: lean thm:dac-convolution
:::

Hàm `PolyMulFFT` của gói Go làm theo định lý với `FFTIter`. Hai vectơ mỗi vectơ có $10^6$ phần tử cần khoảng $10^{12}$ tích theo công thức tích chập. Với $N = 2^{21}$, ba phép biến đổi cần khoảng $2 \cdot 10^8$ phép toán.

## Tích chính xác theo môđun một số nguyên tố

Các giá trị của `cmplx.Rect` và các tích có sai số làm tròn. Phép kiểm thử của gói Go tìm thấy các sai số dưới $10^{-9}$ với $n \le 1024$, so với phép biến đổi theo định nghĩa. Tích của các số nguyên cần các hệ số chính xác, nên sai số làm tròn phải nhỏ hơn $\frac12$, và điều này không còn đúng với các đầu vào dài. Cách khắc phục là tính theo môđun một số nguyên tố $P$, trong các số nguyên theo môđun $P$ của F1 ([[congruence|đồng dư]]).

Các chứng minh ở trên chỉ dùng ba sự kiện về $\omega$: $\omega^n = 1$, $\omega^{n/2} = -1$, và $\sum_k \omega^{jk} = 0$ với $\omega^j \ne 1$. Đặt $P = 998244353 = 119 \cdot 2^{23} + 1$, một số nguyên tố, như phép chia cho mọi số tới $\sqrt{P}$ xác nhận. Nhóm các phần tử khả nghịch của nó có cấp $P - 1 = 2^{23} \cdot 7 \cdot 17$. Một phép tính cho thấy $3^{(P-1)/q} \not\equiv 1 \pmod P$ với $q = 2, 7, 17$. Vậy 3 có cấp $P - 1$ theo môđun $P$, và theo ngôn ngữ của lý thuyết số, 3 là một căn nguyên thủy theo môđun $P$. Khi đó với mỗi lũy thừa $m = 2^r$ với $r \le 23$, số $\omega_m = 3^{(P-1)/m} \bmod P$ có cấp đúng bằng $m$. Theo môđun một số nguyên tố, $z^2 \equiv 1$ cho $z \equiv \pm 1$, nên $\omega_m^{m/2} \equiv -1$. Nếu $\omega^j \ne 1$, thì $(\omega^j - 1) \sum_k \omega^{jk} = \omega^{jn} - 1 \equiv 0$, và $\omega^j - 1$ có [[modular-inverse|nghịch đảo môđun]], nên tổng bằng 0. Phép chia cho $n$ là phép nhân với $n^{P-2}$, theo định lý Fermat nhỏ (@thm:fermat-little).

::: algorithm alg:dac-ntt (Phép biến đổi theo môđun $P$)
1. cho $a_0, \dots, a_{n-1}$ theo môđun $P$, với $n = 2^r$ và $r \le 23$
2. hoán vị $a$ theo thứ tự đảo bit
3. với $m = 2, 4, \dots, n$
4. | đặt $w = 3^{(P-1)/m} \bmod P$
5. | với mỗi khối $a_b, \dots, a_{b+m-1}$ với $b = 0, m, 2m, \dots$
6. | | với $k = 0$ tới $m/2 - 1$
7. | | | đặt $u = a_{b+k}$ và $t = w^k a_{b+k+m/2} \bmod P$
8. | | | đặt $a_{b+k} = (u + t) \bmod P$ và $a_{b+k+m/2} = (u - t) \bmod P$
:::

Với phép biến đổi ngược, chương trình dùng $w^{-1} \equiv w^{P-2}$ ở dòng 4 rồi nhân mỗi phần tử với $n^{P-2}$:

```go file=examples/D12/divide/fft.go region=ntt
func NTT(a []uint64, invert bool) {
    n := len(a)
    BitReverse(a)
    for m := 2; m <= n; m *= 2 {
        w := PowMod(G, (P-1)/uint64(m))
        if invert {
            w = PowMod(w, P-2)
        }
        for b := 0; b < n; b += m {
            x := uint64(1)
            for k := range m / 2 {
                u, t := a[b+k], x*a[b+k+m/2]%P
                a[b+k], a[b+k+m/2] = (u+t)%P, (u+P-t)%P
                x = x * w % P
            }
        }
    }
    if invert {
        inv := PowMod(uint64(n), P-2)
        for i := range a {
            a[i] = a[i] * inv % P
        }
    }
}
```

Hàm `MulNTT` nhân hai số nguyên có $n$ chữ số thập phân. Mỗi hệ số của tích nhiều nhất là $81n$, nhỏ hơn $P$ với $n < 1.2 \cdot 10^7$. Vậy các hệ số theo môđun $P$ là các hệ số thực, và một lượt nhớ cho các chữ số. Độ dài $N$ phải chia hết $2^{23}$, nên cách này dùng được cho các số có tới khoảng 4 triệu chữ số, với $O(n \log n)$ phép toán trên các từ. Phép kiểm thử của gói so sánh `MulNTT` với `math/big`.

::: check chk:dac-fft
1. Tính biến đổi của $(1, 2, 3, 4)$ với $\omega = i$.
2. Viết thứ tự đảo bit của $a_0, \dots, a_{15}$.
3. FFT thực hiện bao nhiêu phép nhân số phức với $n = 1024$, và phép biến đổi theo định nghĩa thực hiện bao nhiêu?
:::
