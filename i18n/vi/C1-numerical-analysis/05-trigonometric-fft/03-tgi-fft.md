---
title: Thuật toán cơ số 2
source: content/C1-numerical-analysis/05-trigonometric-fft/03-tgi-fft.md
source_hash: "118f70f0"
translator: agent
reviewed_by: ""
---

Một bức ảnh có hàng triệu điểm ảnh. Với $N = 2^{20}$ mẫu, tổng trực tiếp của @eq:tgi-coefficients tốn $10^{12}$ phép nhân phức, còn biến đổi Fourier nhanh của mục này tốn khoảng $10^{7}$: hàng giờ so với vài giây.

## Tách thành các mẫu chẵn và lẻ

Cho $N$ chẵn, và tách tổng của $F_k$ thành các số hạng có $j = 2l$ chẵn và $j = 2l + 1$ lẻ. Vì $\omega_N^{2} = \omega_{N/2}$,
$$ F_k = \sum_{l = 0}^{N/2 - 1} f_{2l} \, \omega_{N/2}^{-lk} + \omega_N^{-k} \sum_{l = 0}^{N/2 - 1} f_{2l + 1} \, \omega_{N/2}^{-lk} = E_k + \omega_N^{-k} O_k , $$ {#eq:tgi-split}
trong đó $E$ và $O$ là các biến đổi độ dài $N/2$ của các mẫu chẵn và của các mẫu lẻ. Cả hai đều có chu kỳ $N/2$ theo $k$, và $\omega_N^{-(k + N/2)} = -\omega_N^{-k}$. Vậy với $k = 0, \dots, N/2 - 1$,
$$ F_k = E_k + \omega_N^{-k} O_k, \qquad F_{k + N/2} = E_k - \omega_N^{-k} O_k . $$ {#eq:tgi-butterfly}
Một tích $\omega_N^{-k} O_k$ phục vụ cho hai đầu ra.

::: definition def:tgi-butterfly (Phép toán cánh bướm)
Một **phép toán cánh bướm** với hệ số xoay $w$ là ánh xạ $(a, b) \mapsto (a + wb, \; a - wb)$ của $\mathbb{C}^{2}$. Nó tốn một phép nhân phức và hai phép cộng phức.
:::

::: lean def:tgi-butterfly
:::

Tên gọi đến từ hình dạng của sơ đồ của nó, gồm hai đường cắt nhau. Hàm Go `FFTRecursive` làm theo @eq:tgi-butterfly:

```go file=examples/C1/fourier/fourier.go region=fft-recursive
n := len(f)
if n == 1 {
    return []complex128{f[0]}
}
even := make([]complex128, n/2)
odd := make([]complex128, n/2)
for j := 0; j < n/2; j++ {
    even[j], odd[j] = f[2*j], f[2*j+1]
}
E, O := FFTRecursive(even), FFTRecursive(odd)
F := make([]complex128, n)
for k := 0; k < n/2; k++ {
    t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * O[k]
    F[k], F[k+n/2] = E[k]+t, E[k]-t // the butterfly
}
return F
```

::: theorem thm:tgi-fft-count (Chi phí của FFT cơ số 2)
Cho $N = 2^{p}$. Phép đệ quy @eq:tgi-butterfly, áp dụng xuống đến các biến đổi độ dài 1, tính biến đổi $F$ của $f$ bằng $\frac{N}{2} \log_2 N$ phép toán cánh bướm, tức là $\frac{N}{2} \log_2 N$ phép nhân phức và $N \log_2 N$ phép cộng phức.
:::

::: proof
Biến đổi độ dài 1 là $F_0 = f_0$, không cần phép toán nào. Với $N = 2^{p}$ và $p \ge 1$, @eq:tgi-butterfly đúng theo @eq:tgi-split, và nó dùng hai biến đổi độ dài $N/2$ và $N/2$ phép toán cánh bướm. Vậy số $B(N)$ các phép toán cánh bướm thỏa mãn $B(1) = 0$ và $B(N) = 2B(N/2) + N/2$. Khi đó $B(N)/N = B(N/2)/(N/2) + \frac{1}{2}$, nên $B(N)/N = p/2$ và $B(N) = \frac{N}{2} p$.
:::

::: lean thm:tgi-fft-count
:::

Số đếm này gồm cả các phép toán cánh bướm với $w = 1$. Có $N - 1$ phép như vậy, mỗi phép nằm trong một trong $N - 1$ biến đổi có độ dài ít nhất 2 của phép đệ quy, nên số phép nhân không tầm thường là $\frac{N}{2} \log_2 N - N + 1$. Một phép nhân phức tốn 4 phép nhân thực và 2 phép cộng thực, nên FFT tốn khoảng $5 N \log_2 N$ phép toán thực. @fig:tgi-cost so sánh các số đếm.

::: figure fig:tgi-cost {fig=c1-tgi-cost width=0.95}
Số phép nhân phức theo $N = 2, 4, \dots, 2^{21}$, trên các thang lũy thừa của mười: $N^{2}$ với tổng trực tiếp (màu đen) và $\frac{N}{2} \log_2 N$ với FFT cơ số 2 (màu nhấn). Tỉ số $2N/\log_2 N$ của chúng là 205 tại $N = 1024$ và $2 \cdot 10^{5}$ tại $N = 2^{21}$.
:::

Thời gian đo được đi theo các số đếm. Trên một lõi của một máy chủ, các hàm Go `DFT` và `FFT` mất $27.5$ ms và $0.31$ ms với $N = 1024$, và $6.94$ s và $14.7$ ms với $N = 16384$, các tỉ số là 89 và 472.

## Dạng lặp

Phép đệ quy cấp phát các mảng mới ở mỗi tầng, còn các chương trình dùng trong thực tế thì làm việc tại chỗ. Hãy khai triển phép đệ quy với $N = 8$. Lần tách đầu tiên sắp xếp các mẫu theo bit cuối của chỉ số: $(f_0, f_2, f_4, f_6)$ và $(f_1, f_3, f_5, f_7)$. Lần tách thứ hai sắp xếp mỗi nửa theo bit tiếp theo, và cứ thế. Ở tầng dưới cùng, các mẫu đứng theo thứ tự $f_0, f_4, f_2, f_6, f_1, f_5, f_3, f_7$. Viết ở hệ nhị phân, $4 = 100_2$ đứng ở vị trí $1 = 001_2$, và $6 = 110_2$ ở vị trí $3 = 011_2$: mỗi chỉ số đứng ở vị trí cho bởi các bit của nó đọc ngược lại.

::: definition def:tgi-bit-reversal (Hoán vị đảo bit)
Cho $N = 2^{p}$, và viết $j = b_{p - 1} 2^{p - 1} + \dots + b_1 2 + b_0$ với các bit $b_i \in \{0, 1\}$. Số đảo bit của nó là $r(j) = b_0 2^{p - 1} + b_1 2^{p - 2} + \dots + b_{p - 1}$. **Hoán vị đảo bit** của một vectơ độ dài $N$ chuyển phần tử có chỉ số $j$ đến chỉ số $r(j)$.
:::

::: lean def:tgi-bit-reversal
:::

Vì $r(r(j)) = j$, hoán vị này là nghịch đảo của chính nó. Nó được thực hiện tại chỗ bằng cách đổi chỗ $f_j$ và $f_{r(j)}$ với mỗi $j < r(j)$. @fig:tgi-bit-reversal cho thấy nó với $N = 16$.

::: figure fig:tgi-bit-reversal {fig=c1-tgi-bit-reversal width=0.95}
Hoán vị đảo bit với $N = 16$. Mỗi chỉ số $j$ ở hàng trên, cùng bốn bit của nó, được nối với $r(j)$ ở hàng dưới. Các cặp $1 \leftrightarrow 8$, $3 \leftrightarrow 12$, v.v. được đổi chỗ; các chỉ số $0$, $6$, $9$ và $15$, có các bit đọc xuôi hay ngược đều như nhau, giữ nguyên chỗ (màu nhấn).
:::

Sau hoán vị, thuật toán chạy các tầng của phép đệ quy từ dưới lên. Ở giai đoạn $s = 1, \dots, p$, nó ghép các khối kề nhau độ dài $m/2$, với $m = 2^{s}$, thành các biến đổi độ dài $m$ bằng các phép toán cánh bướm với các hệ số $\omega_m^{-k}$, $k = 0, \dots, m/2 - 1$. @fig:tgi-butterfly vẽ toàn bộ phép tính với $N = 8$.

::: figure fig:tgi-butterfly {fig=c1-tgi-butterfly width=0.95}
Sơ đồ cánh bướm của FFT độ dài 8. Các mẫu đi vào ở bên trái theo thứ tự đảo bit, và biến đổi $F_0, \dots, F_7$ đi ra ở bên phải theo thứ tự tự nhiên. Giai đoạn 1 ghép các hàng kề nhau, giai đoạn 2 ghép các hàng cách nhau hai với các hệ số $1$ và $w_4^{1} = \omega_4^{-1}$, và giai đoạn 3 ghép các hàng cách nhau bốn. Phép toán cánh bướm của giai đoạn 3 nối hàng 1 và hàng 5 với hệ số $w_8^{1} = \omega_8^{-1}$ có màu nhấn.
:::

Các hàm Go thực hiện hoán vị bằng phép đảo bit của một từ máy rồi đến các giai đoạn:

```go file=examples/C1/fourier/fourier.go region=bit-reverse
n := len(f)
shift := 64 - bits.Len(uint(n-1))
for j := 0; j < n; j++ {
    r := int(bits.Reverse64(uint64(j)) >> shift)
    if j < r {
        f[j], f[r] = f[r], f[j]
    }
}
```

```go file=examples/C1/fourier/fourier.go region=fft-iterative
n := len(f)
if n <= 1 {
    return
}
BitReverse(f)
for m := 2; m <= n; m *= 2 { // the length of the transforms built in this stage
    for k := 0; k < m/2; k++ {
        w := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(m))
        for s := 0; s < n; s += m {
            t := w * f[s+k+m/2]
            f[s+k], f[s+k+m/2] = f[s+k]+t, f[s+k]-t
        }
    }
}
```

Biến đổi ngược là hàm `IFFT`. Theo @prop:tgi-inverse, nó lấy liên hợp đầu vào, gọi `FFT`, lấy liên hợp lần nữa rồi chia cho $N$, nên nó tốn thêm một FFT và $O(N)$ phép toán. Các phép thử của gói so sánh `FFT` với `DFT` và kiểm tra rằng `IFFT` hoàn tác `FFT`.

## Các độ dài khác

Phép tách @eq:tgi-split dùng được với mọi ước số của $N$. Nếu $N = N_1 N_2$ thì tổng tách thành $N_1$ biến đổi độ dài $N_2$, rồi chúng được ghép lại bằng các biến đổi nhỏ độ dài $N_1$ với các hệ số xoay. Đây là thuật toán tổng quát của Cooley và Tukey [@cooley1965], và @exr:tgi-radix-3 xét chi tiết trường hợp $N_1 = 3$. Với $N$ nguyên tố, các phương pháp khác biến phép biến đổi thành một tích chập, nên các thư viện biến đổi mọi độ dài với $O(N \log N)$ phép toán, nhanh nhất khi $N$ chỉ có các thừa số nguyên tố nhỏ.

Một phản ví dụ: một thuật toán tách $N$ thành hai nửa và tính mỗi nửa của các đầu ra bằng tổng trực tiếp riêng của nó vẫn tốn $2 \cdot N \cdot \frac{N}{2} = N^{2}$ phép nhân. Phần tiết kiệm của FFT đến từ @eq:tgi-butterfly, nơi mỗi tích $\omega_N^{-k} O_k$ được dùng hai lần, và từ việc lặp lại điều này ở mỗi tầng.

::: pitfall pit:tgi-pad-length
Đừng đệm thêm số không vào các mẫu để đạt một lũy thừa của 2 khi bạn muốn có đa thức nội suy hay các hệ số Fourier. Vectơ đã đệm có một biến đổi khác, với các tần số khác và một bước nhảy ở cuối dữ liệu. Phép đệm đúng với các phép tích chập, như @sec:tgi-convolution cho thấy.
:::

::: check chk:tgi-fft
1. Viết số đảo bit của mọi chỉ số với $N = 8$, và liệt kê các điểm bất động.
2. FFT cơ số 2 độ dài 16 dùng bao nhiêu phép toán cánh bướm, và bao nhiêu trong số đó có $w = 1$?
3. Áp dụng @eq:tgi-butterfly một lần để tính biến đổi của $(1, 2, 3, 4)$ từ các biến đổi của $(1, 3)$ và $(2, 4)$.
:::
