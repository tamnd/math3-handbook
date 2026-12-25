---
title: "Biến đổi Fourier nhanh"
source: content/N8-fourier-analysis/09-finite-abelian-groups/06-fagr-fft.md
source_hash: "1bfa937a"
translator: agent
reviewed_by: ""
---

Viết $\omega_N = e^{2\pi i/N}$. Mục này tính các tổng không có thừa số
$$ A_k = \sum_{j=0}^{N-1} a_j \, \omega_N^{-jk} , \qquad k = 0, \dots, N - 1 , $$ {#eq:fagr-plain}
nên $\hat a(k) = \frac1N A_k$ theo ký hiệu của Mục 9.3. Ý tưởng là một nửa các số mũ lặp lại. Nếu $N = 2m$, thì $\omega_N^2 = \omega_m$ và $\omega_N^m = -1$. Vậy các chỉ số chẵn $j$ chỉ thấy các sóng của $\mathbb{Z}/m\mathbb{Z}$, và các chỉ số lẻ cũng vậy sau khi đưa một thừa số $\omega_N^{-k}$ ra ngoài. A2 đã đặt bước này thành một bài tập, @exr:cip-fft, với chuẩn hóa unita.

::: theorem thm:fagr-fft (Biến đổi cơ số 2) {lean="none: Mathlib has no fast Fourier transform"}
Cho $N = 2m$, và cho $E_k$ và $O_k$ là các tổng không có thừa số độ dài $m$ của $(a_0, a_2, \dots, a_{N-2})$ và của $(a_1, a_3, \dots, a_{N-1})$. Khi đó với $0 \le k < m$
$$ A_k = E_k + \omega_N^{-k} O_k , \qquad A_{k + m} = E_k - \omega_N^{-k} O_k . $$ {#eq:fagr-step}
Với $N = 2^n$, việc dùng lặp lại bước này tính mọi $A_k$ bằng $\frac N2 \log_2 N$ phép nhân phức và $N \log_2 N$ phép cộng và phép trừ phức.
:::

::: proof
Tách @eq:fagr-plain thành các số hạng với $j = 2r$ và $j = 2r + 1$ khi $0 \le r < m$. Vì $\omega_N^{-2rk} = \omega_m^{-rk}$,
$$ A_k = \sum_{r=0}^{m-1} a_{2r} \, \omega_m^{-rk} + \omega_N^{-k} \sum_{r=0}^{m-1} a_{2r+1} \, \omega_m^{-rk} . $$
Với $0 \le k < m$, đây là công thức thứ nhất. Tại $k + m$ hai tổng có cùng các giá trị, vì $\omega_m^{-rm} = 1$, và thừa số là $\omega_N^{-k-m} = -\omega_N^{-k}$. Đây là công thức thứ hai.

Cho $M(N)$ là số phép nhân với $N = 2^n$. Với $N = 1$ ta có $A_0 = a_0$ và $M(1) = 0$. Một bước dùng hai biến đổi độ dài $m$ và $m$ tích $\omega_N^{-k} O_k$, nên $M(2m) = 2M(m) + m$. Nếu $M(m) = \frac m2 \log_2 m$, thì $M(2m) = m \log_2 m + m = m \log_2(2m)$, và công thức suy ra bằng quy nạp theo $n$. Bước này cũng dùng $2m$ phép cộng và phép trừ, và cùng phép quy nạp đó cho $N \log_2 N$ phép như vậy.
:::

Phương pháp này là **thuật toán Cooley-Tukey** cho các lũy thừa của $2$. Ta đếm một phép nhân cho mỗi cặp trong @eq:fagr-step, kể cả khi thừa số là $1$ hoặc $-i$ và không cần phép nhân nào. Theo quy tắc này, $N = 8$ cần $12$ phép nhân và $N = 1024$ cần $5120$, còn tổng trực tiếp cần $1024^2 = 1048576$, nhiều gấp khoảng $205$ lần. Với $N = 2^{20}$, thương này là khoảng $10^5$ (@fig:fagr-count).

::: figure fig:fagr-count {fig=n8-fagr-count width=0.85}
Số phép nhân phức cho $N = 2^n$ điểm trên thang lôgarit. Các chấm đặc: tổng trực tiếp. Các chấm rỗng: biến đổi cơ số 2. Đoạn nét đứt ở $N = 1024$.
:::

::: algorithm alg:fagr-fft (Biến đổi cơ số 2)
Bằng đệ quy:

1. đầu vào: $a_0, \dots, a_{N-1}$ với $N = 2^n$. Nếu $N = 1$, trả về $a_0$.
2. tính các biến đổi $E$ và $O$ của các số có chỉ số chẵn và có chỉ số lẻ bằng chính cách này.
3. với $0 \le k < \frac N2$ tính $t = \omega_N^{-k} O_k$, và đặt $A_k = E_k + t$ và $A_{k + N/2} = E_k - t$.
4. đầu ra: $A_0, \dots, A_{N-1}$.

Tại chỗ:

1. đầu vào: một mảng $a$ có độ dài $N = 2^n$. Đổi chỗ $a_j$ và $a_{r(j)}$ với mọi $j$ có $j < r(j)$, trong đó $r(j)$ có $n$ chữ số nhị phân của $j$ theo thứ tự ngược lại.
2. với $m = 1, 2, 4, \dots, \frac N2$ cắt $a$ thành các khối có độ dài $2m$. Trong mỗi khối, với $0 \le k < m$, cho $u$ và $v$ là các phần tử ở các vị trí $k$ và $k + m$, cho $t = \omega_{2m}^{-k} v$, và thay $u, v$ bằng $u + t, u - t$.
3. đầu ra: mảng $a$, bây giờ chứa $A_0, \dots, A_{N-1}$.
:::

```go file=examples/N8/fft/fft.go region=recursion
if N == 1 {
    return []complex128{a[0]}, 0
}
m := N / 2
even, odd := make([]complex128, m), make([]complex128, m)
for j := range m {
    even[j], odd[j] = a[2*j], a[2*j+1]
}
E, c1 := FFT(even)
O, c2 := FFT(odd)
A := make([]complex128, N)
for k := range m {
    t := root(k, N) * O[k]
    A[k], A[k+m] = E[k]+t, E[k]-t
}
return A, c1 + c2 + m
```

Phép đệ quy trước hết tách các chỉ số theo chữ số nhị phân cuối cùng của chúng, rồi tách mỗi nửa theo chữ số đứng trước nó, và cứ thế tiếp tục. Ở tầng cuối cùng, chỉ số với các chữ số $j_{n-1} \dots j_1 j_0$ đứng ở vị trí $j_0 j_1 \dots j_{n-1}$. Đây là phép đổi chỗ của bước 1. Sau đó, các cặp đứng cạnh nhau là các biến đổi độ dài $1$ cần ghép trước tiên, như trong @fig:fagr-butterfly.

```go file=examples/N8/fft/fft.go region=inplace
for j := range N {
    r := int(bits.Reverse64(uint64(j)) >> (64 - n))
    if j < r {
        a[j], a[r] = a[r], a[j]
    }
}
for m := 1; m < N; m *= 2 {
    for s := 0; s < N; s += 2 * m {
        for k := range m {
            t := w[k*(N/(2*m))] * a[s+m+k]
            a[s+k], a[s+m+k] = a[s+k]+t, a[s+k]-t
            count++
        }
    }
}
return count
```

::: figure fig:fagr-butterfly {fig=n8-fagr-butterfly width=0.95}
Biến đổi tại chỗ trên $8$ điểm, từ trái sang phải trong ba lượt với $m = 1, 2, 4$. Mỗi chỗ giao nhau ghép hai dây bằng $(u, v) \mapsto (u + t, u - t)$, trong đó $t$ là $v$ nhân với thừa số ở dây dưới. Có $12$ chỗ giao nhau. Chỗ vẽ đậm tính $A_1$ và $A_5$.
:::

::: example ex:fagr-fft-four (Tính tay với bốn điểm)
Với $a = (1, 2, 3, 4)$, phần chẵn $(1, 3)$ có $E = (4, -2)$, và phần lẻ $(2, 4)$ có $O = (6, -2)$. Với $\omega_4^{-1} = -i$, bước này cho $A_0 = 4 + 6 = 10$, $A_2 = 4 - 6 = -2$, $A_1 = -2 + (-i)(-2) = -2 + 2i$ và $A_3 = -2 - 2i$. Chia cho $\sqrt 4$, đây là vectơ $X$ của Mục 9.1.
:::

Biến đổi ngược không cần chương trình mới. Theo @eq:fagr-inversion, $a_j = \frac1N \sum_k A_k \omega_N^{jk}$. Liên hợp của tổng này là biến đổi không có thừa số của các số $\overline{A_k}$. Vậy hãy lấy liên hợp các $A_k$, biến đổi, lại lấy liên hợp và chia cho $N$.

## Các độ dài khác

Cách tách này cũng dùng được khi $N = pm$ với mọi $p \ge 2$. Viết $j = pr + s$ với $0 \le s < p$. Khi đó
$$ A_k = \sum_{s=0}^{p-1} \omega_N^{-sk} \sum_{r=0}^{m-1} a_{pr+s} \, \omega_m^{-rk} , $$ {#eq:fagr-general-step}
và các tổng bên trong là $p$ biến đổi độ dài $m$. Các thừa số $\omega_N^{-sk}$ đứng giữa hai lớp tổng. Khi độ dài là tích của hai số không có ước chung, ta có thể tránh chúng.

Cho $N = pq$ với $\gcd(p, q) = 1$. Với $u$ modulo $p$ và $v$ modulo $q$, cho $j = qu + pv$ modulo $N$. Các cặp khác nhau cho các $j$ khác nhau: modulo $p$ lớp của $j$ là $qu$, và $q$ có một nghịch đảo modulo $p$, nên $j$ xác định $u$, và tương tự xác định $v$. Vậy mọi lớp trong $N$ lớp xuất hiện một lần. Vì $\frac{jk}{N} = \frac{uk}{p} + \frac{vk}{q}$,
$$ A_k = \sum_{u=0}^{p-1} \omega_p^{-uk} \sum_{v=0}^{q-1} a_{qu+pv} \, \omega_q^{-vk} . $$ {#eq:fagr-coprime-step}
Tổng bên trong chỉ phụ thuộc vào $u$ và vào $k$ modulo $q$, còn tổng bên ngoài dùng $k$ modulo $p$. Vậy $p$ biến đổi độ dài $q$ rồi $q$ biến đổi độ dài $p$ cho một mảng được đánh chỉ số bằng các cặp $(k \bmod p, k \bmod q)$. Theo định lý phần dư Trung Hoa (@thm:chinese-remainder), mỗi cặp thuộc về đúng một $k$ modulo $N$. Theo ngôn ngữ của Mục 9.2, $\mathbb{Z}/pq\mathbb{Z}$ đẳng cấu với $\mathbb{Z}/p\mathbb{Z} \times \mathbb{Z}/q\mathbb{Z}$, và @eq:fagr-coprime-step là biến đổi trên tích đó. Với các tổng trực tiếp ở bên trong, nó cần $pq^2 + qp^2 = N(p + q)$ phép nhân, với $N = 15$ là $120$ thay cho $225$.

Tập D12 về thuật toán nghiên cứu biến đổi cơ số 2 như một ví dụ của phương pháp chia để trị.

::: check chk:fagr-fft
1. Biến đổi cơ số 2 cần bao nhiêu phép nhân với $N = 16$?
2. $a_3$ đứng ở đâu sau bước 1 của phiên bản tại chỗ, với $N = 8$?
3. Vì sao @eq:fagr-coprime-step cần $\gcd(p, q) = 1$?
:::
