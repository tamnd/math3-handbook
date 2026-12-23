---
title: "Năng lượng"
source: content/N8-fourier-analysis/03-l2-theory/01-ltwo-examples.md
source_hash: "46907c57"
translator: agent
reviewed_by: ""
---

Năng lượng của một sóng $f$ trên đường tròn là $\lVert f \rVert_2^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |f(\theta)|^2 \, d\theta$, tức trung bình của $|f|^2$. Với tích trong $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f(\theta)} \, g(\theta) \, d\theta$ của N7, hệ số của @def:fser-fourier-coefficient là $\hat f(n) = \langle e_n, f \rangle$. Với một đa thức lượng giác $P = \sum_{|n| \le N} c_n e_n$, các hệ thức trực giao @eq:fser-orthogonality cho
$$ \lVert P \rVert_2^2 = \sum_{|n| \le N} |c_n|^2 . $$
Năng lượng của tổng bằng tổng các năng lượng $|c_n|^2$ của các họa âm, như với các vectơ trực giao trong mặt phẳng. N7 đã chứng minh rằng điều này cũng đúng với mọi $f \in L^2(\mathbb{T})$:
$$ \lVert f \rVert_2^2 = \sum_{n \in \mathbb{Z}} |\hat f(n)|^2 . $$ {#eq:ltwo-parseval}
Đây là đẳng thức Parseval (@thm:hilb-parseval) cho hệ lượng giác, một hệ đầy đủ theo @thm:hilb-trig-complete. Chứng minh tính đầy đủ đó đã dùng định lý Stone-Weierstrass, qua @cor:sw-trigonometric.

::: example ex:ltwo-triangle (Năng lượng của sóng tam giác)
Sóng tam giác $f(\theta) = |\theta|$ có $\lVert f \rVert_2^2 = \frac{\pi^2}{3} \approx 3.2899$ (@chk:fser-circle). Các hệ số của nó là $\hat f(0) = \frac{\pi}{2}$, $\hat f(n) = -\frac{2}{\pi n^2}$ với $n$ lẻ và $0$ với các $n$ còn lại (@ex:fser-three-waves). Trung bình mang $\frac{\pi^2}{4} \approx 2.4674$ của năng lượng, và cặp $n = \pm 1$ mang $\frac{8}{\pi^2} \approx 0.8106$. Mọi họa âm còn lại cộng lại mang $0.0119$. Áp dụng cho các phần này, @eq:ltwo-parseval cho $\sum_{k \text{ lẻ}} k^{-4} = \frac{\pi^4}{96}$, như phần 3 của @exr:fser-odd-fourth yêu cầu.
:::

Hệ số góc của sóng tam giác lại cho tổng của $1/k^2$. Sóng tam giác liên tục và thuộc lớp $C^1$ từng khúc, và đạo hàm của nó là sóng vuông, có năng lượng $1$. Theo @prop:fser-derivative, các hệ số của $f'$ là $i n \hat f(n)$, nên @eq:ltwo-parseval cho $f'$ trở thành
$$ 1 = \sum_{n \in \mathbb{Z}} n^2 |\hat f(n)|^2 = \frac{8}{\pi^2} \sum_{k \text{ lẻ}, \, k > 0} \frac{1}{k^2} . $$ {#eq:ltwo-slope}
Vậy tổng các nghịch đảo bình phương của các số lẻ bằng $\frac{\pi^2}{8} \approx 1.2337$. @cor:fser-odd-squares đã tìm ra giá trị này từ sự hội tụ của chuỗi tại $0$. Các số hạng chẵn $\frac{1}{(2m)^2}$ chiếm một phần tư của $\zeta(2) = \sum_{n \ge 1} \frac{1}{n^2}$. Vậy $\frac34 \zeta(2) = \frac{\pi^2}{8}$, và $\zeta(2) = \frac{\pi^2}{6}$, giá trị mà N7 đã tìm từ sóng răng cưa (@prop:hilb-basel).

## Năng lượng từ các mẫu

Với $M$ mẫu $f(\theta_j)$, $\theta_j = 2\pi j / M$, năng lượng gần với trung bình của $|f(\theta_j)|^2$, theo công thức hình thang. Các hệ số $c_n$ của @eq:fser-trapezoid là biến đổi Fourier rời rạc của các mẫu chia cho $M$. Phép biến đổi bằng $\sqrt{M}$ nhân với một ánh xạ unita (@prop:cip-dft-unitary), nên trung bình của các $|f(\theta_j)|^2$ bằng đúng $\sum_{n=0}^{M-1} |c_n|^2$. Đây là đẳng thức Parseval cho $M$ điểm.

::: algorithm alg:ltwo-energy (Năng lượng từ các mẫu)
1. đầu vào: một hàm $f$ trên $\mathbb{T}$, số mẫu $M$
2. $e \leftarrow \frac{1}{M} \sum_{j=0}^{M-1} |f(\theta_j)|^2$, trong đó $\theta_j = 2\pi j / M$
3. $c_0, \dots, c_{M-1} \leftarrow$ các hệ số @eq:fser-trapezoid của các mẫu
4. trả về $e$ và $\sum_{n=0}^{M-1} |c_n|^2$, hai số này bằng nhau
:::

```go file=examples/N8/parseval/parseval.go region=energy
e := 0.0
for j := 0; j < M; j++ {
    v := f(2 * math.Pi * float64(j) / float64(M))
    e += v * v
}
return e / float64(M)
```

Với sóng tam giác và $M = 1025$, hai số trùng nhau tới $10^{-9}$, và cả hai đều sai khác không quá $10^{-4}$ so với $\frac{\pi^2}{3}$.

Chương này tiếp tục như sau. Mục 3.2 chứng minh lại tính đầy đủ, từ định lý Fejér. Mục 3.3 chứng tỏ rằng mọi dãy bình phương khả tổng đều là một dãy hệ số. Mục 3.4 và 3.5 đọc độ trơn và sự hội tụ tuyệt đối từ các hệ số. Mục 3.6 định nghĩa các hệ số của một độ đo, và Mục 3.7 tính $\zeta(2k)$.

::: check chk:ltwo-examples
1. Năng lượng của $e_3 + 2 e_{-1}$ là bao nhiêu?
2. Trong @ex:ltwo-triangle, vì sao cặp $n = \pm 1$ mang $\frac{8}{\pi^2}$ chứ không phải $\frac{4}{\pi^2}$?
3. Sóng vuông có các hệ số $\frac{2}{\pi i n}$ với $n$ lẻ. Vì sao không thể áp dụng @eq:ltwo-slope cho nó, với đạo hàm của nó thay cho $f'$?
:::
