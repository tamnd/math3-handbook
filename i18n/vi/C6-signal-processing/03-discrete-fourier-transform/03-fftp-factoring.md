---
title: "Phân tích độ dài thành thừa số"
source: content/C6-signal-processing/03-discrete-fourier-transform/03-fftp-factoring.md
source_hash: "b2108cf9"
translator: agent
reviewed_by: ""
---

@eq:fftp-dft cần $N^2$ phép nhân. Biến đổi nhanh của @thm:fagr-fft tách bản ghi thành các mẫu chẵn và các mẫu lẻ, và việc này cần một độ dài chẵn. Cùng ý tưởng đó dùng được với mọi ước của $N$.

Cho $N = N_1 N_2$. Hãy viết thời gian và ngăn bằng hai chữ số, nhưng theo hai thứ tự ngược nhau:
$$ n = n_1 + N_1 n_2 , \qquad k = k_2 + N_2 k_1 , \qquad 0 \le n_1, k_1 < N_1 , \quad 0 \le n_2, k_2 < N_2 . $$ {#eq:fftp-digits}
Phép chia có dư cho thấy mỗi $n$ và mỗi $k$ từ $0$ đến $N - 1$ có đúng một dạng như vậy.

::: theorem thm:fftp-cooley-tukey (Cooley và Tukey)
Cho $N = N_1 N_2$ với các số nguyên $N_1, N_2 \ge 1$ bất kỳ, và dùng các chữ số @eq:fftp-digits. Khi đó
$$ X[k_2 + N_2 k_1] = \sum_{n_1 = 0}^{N_1 - 1} e^{-2\pi i n_1 k_1/N_1} \bigg( e^{-2\pi i n_1 k_2/N} \sum_{n_2 = 0}^{N_2 - 1} x[n_1 + N_1 n_2]\, e^{-2\pi i n_2 k_2/N_2} \bigg) . $$ {#eq:fftp-split}
Vậy một biến đổi độ dài $N$ gồm $N_1$ biến đổi độ dài $N_2$, rồi $N$ phép nhân với các số $e^{-2\pi i n_1 k_2/N}$, rồi $N_2$ biến đổi độ dài $N_1$.
:::

::: proof
Tích của hai chỉ số là
$$ nk = (n_1 + N_1 n_2)(k_2 + N_2 k_1) = n_1 k_2 + N_2 n_1 k_1 + N_1 n_2 k_2 + N n_2 k_1 . $$
Chia cho $N$. Số hạng cuối trở thành một số nguyên và đóng góp thừa số 1. Ba số hạng kia cho $\frac{n_1 k_2}{N}$, $\frac{n_1 k_1}{N_1}$ và $\frac{n_2 k_2}{N_2}$. Thế vào @eq:fftp-dft và lấy tổng theo $n_2$ trước. Với mỗi $n_1$, tổng bên trong là một biến đổi độ dài $N_2$ theo $k_2$. Với mỗi $k_2$, tổng bên ngoài là một biến đổi độ dài $N_1$ theo $k_1$.
:::

::: lean thm:fftp-cooley-tukey
:::

Các thừa số $e^{-2\pi i n_1 k_2/N}$ là các [hệ số xoay]{.idx}. Định lý không đòi hỏi $N_1$ và $N_2$ không có ước chung, nên nó tách được $1024$ và $9$ cũng như $12$. Nếu bạn quên các hệ số xoay, bạn được hai nhóm biến đổi không liên quan gì với nhau: kết quả sai với mọi $N_1, N_2 \ge 2$. @thm:fagr-fft là trường hợp $N_1 = 2$. @fig:fftp-factoring cho thấy hai thứ tự với $N = 12$.

::: figure fig:fftp-factoring {fig=c6-fftp-factoring width=0.95}
Các chỉ số với $N = 12 = 3 \cdot 4$. Bên trái: thời gian $n = n_1 + 3n_2$. Mỗi hàng được biến đổi, với độ dài 4. Ở giữa: các số mũ $n_1 k_2$ của các hệ số xoay $e^{-2\pi i n_1 k_2/12}$. Bên phải: các ngăn $k = k_2 + 4k_1$ sau các biến đổi của các cột, với độ dài 3. Phần tô bóng: một hàng, và một cột của kết quả.
:::

Trong hình, thời gian chạy dọc theo các cột, còn các ngăn chạy dọc theo các hàng.

::: example ex:fftp-length-six (Độ dài 6 từ các độ dài 2 và 3)
Cho $x = (0, 1, 2, 3, 4, 5)$, $N_1 = 2$ và $N_2 = 3$. Các mẫu chẵn $(0, 2, 4)$ có biến đổi $E = (6, -3 + \sqrt3\, i, -3 - \sqrt3\, i)$. Các mẫu lẻ lớn hơn 1 đơn vị, nên chỉ phần tử tại ngăn 0 thay đổi: $O = (9, -3 + \sqrt3\, i, -3 - \sqrt3\, i)$.

Các hệ số xoay với $n_1 = 1$ là $1$, $e^{-\pi i/3} = \frac{1 - \sqrt3\, i}{2}$ và $e^{-2\pi i/3} = \frac{-1 - \sqrt3\, i}{2}$. Tích của chúng với $O$ là $9$ và
$$ (-3 + \sqrt3\, i)\, \tfrac{1 - \sqrt3\, i}{2} = 2\sqrt3\, i , \qquad (-3 - \sqrt3\, i)\, \tfrac{-1 - \sqrt3\, i}{2} = 2\sqrt3\, i . $$
Một biến đổi độ dài 2 là một tổng và một hiệu. Vậy $X[k_2]$ và $X[k_2 + 3]$ là $6 \pm 9$, $-3 + \sqrt3\, i \pm 2\sqrt3\, i$ và $-3 - \sqrt3\, i \pm 2\sqrt3\, i$. Xếp theo thứ tự,
$$ X = (15,\ -3 + 3\sqrt3\, i,\ -3 + \sqrt3\, i,\ -3,\ -3 - \sqrt3\, i,\ -3 - 3\sqrt3\, i) . $$
Các phần tử $k$ và $6 - k$ liên hợp với nhau, đúng như @prop:fftp-bins (c) đòi hỏi.
:::

## Mọi thừa số nguyên tố

Các biến đổi độ dài $N_2$ lại có thể được tách tiếp, và cứ thế cho đến các số nguyên tố. Đây là **biến đổi Fourier nhanh cơ số hỗn hợp**: các thừa số, tức các cơ số, có thể khác nhau.

::: algorithm alg:fftp-mixed (Biến đổi cơ số hỗn hợp)
Đầu vào: $x[0], \dots, x[N-1]$ với $N \ge 1$.

1. nếu $N$ bằng $1$ hoặc là số nguyên tố, trả về các tổng @eq:fftp-dft; gọi $p$ là ước nguyên tố nhỏ nhất của $N$
2. $m \leftarrow N/p$
3. với $a = 0, \dots, p - 1$: biến đổi $x[a], x[a + p], \dots, x[a + p(m-1)]$ bằng chính thuật toán này, được kết quả $Y_a$
4. với $k = 0, \dots, m - 1$
5. | $c_a \leftarrow e^{-2\pi i ak/N}\, Y_a[k]$ với $a = 0, \dots, p - 1$
6. | $X[k], X[k + m], \dots, X[k + (p-1)m] \leftarrow$ biến đổi của $c_0, \dots, c_{p-1}$ theo @eq:fftp-dft
7. trả về $X$
:::

```go file=examples/C6/fft/fft.go region=mixed
N, p := len(x), factor(len(x))
if p == N {
    return DFT(x)
}
m := N / p
parts := make([][]complex128, p)
for a := range parts {
    s := make([]complex128, m)
    for b := range s {
        s[b] = x[a+p*b]
    }
    parts[a] = Mixed(s)
}
X, c := make([]complex128, N), make([]complex128, p)
for k := range m {
    for a := range c {
        c[a] = root(a*k, N) * parts[a][k]
    }
    for j, v := range DFT(c) {
        X[k+m*j] = v
    }
}
return X
```

Chi phí là bao nhiêu? Gọi $C(N)$ là số phép nhân phức, kể cả các phép nhân với thừa số 1. Một độ dài nguyên tố có $C(p) = p^2$. Phép tách cho $C(N) = p\, C(m) + N + m p^2$, nên $\frac{C(N)}{N} = \frac{C(m)}{m} + 1 + p$. Với $N = p_1 p_2 \cdots p_r$, trong đó các $p_i$ nguyên tố, ta được
$$ C(N) = N (p_1 + p_2 + \dots + p_r + r - 1) . $$ {#eq:fftp-cost}
Cũng theo phép đệ quy đó, số phép cộng là $N \sum_i (p_i - 1)$. Vậy chi phí có cỡ $N(p_1 + \dots + p_r)$. Với $N = 1000 = 2^3 \cdot 5^3$, đó là $26000$ phép nhân thay cho một triệu. Với số nguyên tố $1009$, đó là $1009^2 = 1018081$, và ta không được lợi gì. @fig:fftp-costs cho thấy chi phí nhảy lên nhảy xuống từ độ dài này sang độ dài kế tiếp.

## Tín hiệu thực và cơ số tách

Một bản ghi thực chứa số số thực bằng nửa một bản ghi phức, và lượng tính toán cũng có thể giảm một nửa.

::: proposition prop:fftp-real (Tín hiệu thực) {lean="none: the two half-length transforms for a real signal need the discrete Fourier transform on Fin N with a split into even and odd indices, which Mathlib does not have in this form"}
Cho $N$ chẵn và $x$ thực. Đặt $z[n] = x[2n] + i\, x[2n+1]$ với $0 \le n < \frac N2$, có biến đổi $Z$ độ dài $\frac N2$, và $Z[\frac N2] = Z[0]$. Với $0 \le k < \frac N2$, cho
$$ E[k] = \tfrac12 \big( Z[k] + \overline{Z[\tfrac N2 - k]} \big) , \qquad O[k] = \tfrac{1}{2i} \big( Z[k] - \overline{Z[\tfrac N2 - k]} \big) . $$
Khi đó $X[k] = E[k] + e^{-2\pi i k/N}\, O[k]$ và $X[k + \frac N2] = E[k] - e^{-2\pi i k/N}\, O[k]$.
:::

Bạn chứng minh điều này trong @exr:fftp-real. Chỉ cần một biến đổi phức có độ dài bằng một nửa và thêm một số phép toán cỡ $N$.

Với các lũy thừa của 2, số phép toán còn có thể giảm thêm. Hãy đếm các phép toán thực, sáu phép cho một phép nhân phức và hai phép cho một phép cộng phức. Biến đổi cơ số 2 với $\frac N2 \log_2 N$ phép nhân và $N \log_2 N$ phép cộng có $5N \log_2 N$ phép toán thực, tức là $51200$ với $N = 1024$. Một số phép nhân là với $1$ hoặc $-i$ và không tốn gì, còn những phép nhân với $\frac{\pm 1 \pm i}{\sqrt2}$ cần bốn phép toán. Với các khoản tiết kiệm này, cơ số 2 cần $5N \log_2 N - 10N + 16$ phép toán khi $N \ge 4$, ở đây là $40976$.

Biến đổi [cơ số tách]{.idx} tách các mẫu chẵn ra thành một phần và các mẫu lẻ thành hai phần có độ dài $\frac N4$. Nó cần $4N \log_2 N - 6N + 8$ phép toán với $N = 2^t \ge 2$ [@duhamelhollmann1984]. Với $N = 1024$, đó là $34824$, ít hơn 15 phần trăm so với cơ số 2 đã có cùng các khoản tiết kiệm. Cách suy ra công thức là @exr:fftp-split-radix.

::: check chk:fftp-factoring
1. @eq:fftp-cost cho bao nhiêu phép nhân phức với $N = 12$? So sánh với $N^2$.
2. Trong @eq:fftp-split, cho $N_1 = 4$ và $N_2 = 2$. Những hệ số xoay nào khác $1$?
3. Một bản ghi có $N = 1009$ mẫu. Biến đổi cho thấy gì nếu bạn bỏ mẫu cuối và dùng $N = 1008 = 2^4 \cdot 3^2 \cdot 7$? Nó cần bao nhiêu phép nhân?
:::
