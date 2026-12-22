---
title: "Trở lại biến đổi rời rạc"
source: content/N8-fourier-analysis/09-finite-abelian-groups/01-fagr-examples.md
source_hash: "386b8975"
translator: agent
reviewed_by: ""
---

A2 đã định nghĩa biến đổi Fourier rời rạc của một vectơ $x$ trong $\mathbb{C}^N$ (@def:cip-dft) bởi
$$ X_k = \frac{1}{\sqrt N} \sum_{j=0}^{N-1} e^{-2\pi i jk/N} x_j , \qquad k = 0, \dots, N - 1 . $$ {#eq:fagr-unitary}
Với thừa số $\frac{1}{\sqrt N}$, nó là một ánh xạ unita (@prop:cip-dft-unitary). Với $x = (1, 2, 3, 4)$ nó cho $X = (5, -1 + i, -1, -1 - i)$, và cả hai vectơ có bình phương độ dài bằng $30$ (@ex:cip-dft-four).

Tốt nhất nên xem các chỉ số $j$ là các lớp đồng dư modulo $N$, vì $e^{-2\pi i jk/N}$ không đổi khi $j$ hoặc $k$ tăng thêm $N$. Vậy một vectơ trong $\mathbb{C}^N$ là một hàm trên $\mathbb{Z}/N\mathbb{Z}$, và @eq:fagr-unitary so sánh nó với các sóng $e^{2\pi i jk/N}$. Các sóng như vậy đã xuất hiện ba lần trong sách này:

- trên đường tròn, $e^{in\theta}$ với mỗi số nguyên $n$;
- trên đường thẳng, $e^{2\pi i x\xi}$ với mỗi số thực $\xi$;
- trên $\mathbb{Z}/N\mathbb{Z}$, $e^{2\pi i jk/N}$ với mỗi lớp $k$.

Trong mỗi trường hợp, sóng có môđun $1$ và biến một tổng thành một tích, như trong $e^{in(\theta + \eta)} = e^{in\theta} e^{in\eta}$. Câu hỏi thứ nhất của chương này là tính chất đó đi được bao xa. Mục 9.2 lấy nó làm định nghĩa của một sóng trên một nhóm abel hữu hạn bất kỳ, và Mục 9.3 chứng minh rằng luôn có đủ sóng. Mục 9.5 giải thích các côsin của định dạng JPEG, mà A1 đã nhắc tới trong Mục 13.7.

Câu hỏi thứ hai là tính toán như thế nào. Định nghĩa @eq:fagr-unitary đòi hỏi $N$ tích cho mỗi giá trị trong $N$ giá trị của $k$.

::: algorithm alg:fagr-dft (Biến đổi trực tiếp)
1. đầu vào: các số phức $a_0, \dots, a_{N-1}$.
2. lưu các lũy thừa $w_r = e^{-2\pi i r/N}$ với $r = 0, \dots, N - 1$.
3. với mỗi $k = 0, \dots, N - 1$, cộng các tích $a_j w_r$ với $r = jk \bmod N$ khi $j = 0, \dots, N - 1$, và gọi tổng đó là $A_k$.
4. đầu ra: $A_0, \dots, A_{N-1}$, sau $N^2$ phép nhân phức.
:::

```go file=examples/N8/fft/fft.go region=dft
A := make([]complex128, N)
for k := range N {
    for j := range N {
        A[k] += a[j] * w[j*k%N]
        count++
    }
}
return A, count
```

Với một giây âm thanh có $44100$ mẫu, đây là khoảng $1.9 \cdot 10^9$ phép nhân. Mục 9.6 tìm ra một phương pháp nhanh hơn.

Có ba thừa số đứng trước tổng đang được dùng, nên bây giờ ta cố định thừa số của mình. Các thuật toán, cũng như Mathlib, tính tổng không có thừa số $A_k$. A2 lấy $X_k = \frac{1}{\sqrt N} A_k$. Từ Mục 9.3 trở đi, biến đổi của một hàm là một trung bình, $\frac1N A_k$, như với các hệ số Fourier trên đường tròn.

::: check chk:fagr-examples
1. Với $x = (1, 2, 3, 4)$, các tổng không có thừa số $A_k$ và các trung bình $\frac14 A_k$ bằng bao nhiêu?
2. Các sóng trên đường tròn, trên đường thẳng và trên $\mathbb{Z}/N\mathbb{Z}$ có chung hai tính chất nào?
3. @alg:fagr-dft cần bao nhiêu phép nhân khi $N = 1024$?
:::
