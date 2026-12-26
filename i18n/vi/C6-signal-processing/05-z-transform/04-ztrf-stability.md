---
title: "Xét tính ổn định mà không cần nghiệm"
source: content/C6-signal-processing/05-z-transform/04-ztrf-stability.md
source_hash: "6e6e0806"
translator: agent
reviewed_by: ""
---

Bộ lọc đệ quy $y[n] = 1.2\, y[n-1] - 0.8\, y[n-2] + 0.3\, y[n-3] + x[n]$ có ổn định không? Ta có thể tính các nghiệm của một đa thức bậc ba. Mục này đưa ra câu trả lời chỉ bằng ba phép chia.

## Cực điểm bên trong đường tròn đơn vị

::: theorem thm:ztrf-stability (Tính ổn định của một bộ lọc đệ quy) {lean="none: the stability criterion needs the impulse responses of thm:ztrf-rational and the absolute summability of polynomials times powers, which the Lean files do not state"}
Cho bộ lọc đệ quy @eq:ztrf-recursion với quá khứ bằng không có hàm truyền $H = B/A$ ở dạng tối giản. Nó ổn định khi và chỉ khi mọi cực điểm $p \ne 0$ của $H$ có $|p| < 1$.
:::

::: proof
Giả sử mọi $|p_i| < 1$. Theo @thm:ztrf-rational[(a)], $h[n]$ là một tổng hữu hạn các số hạng $n^l p_i^n$, trừ hữu hạn mẫu. Mỗi tổng $\sum_n n^l |p_i|^n$ hữu hạn, nên $h \in \ell^1$, và hệ ổn định theo @thm:ltis-stability.

Bây giờ giả sử $h \in \ell^1$, và đặt $w = \frac1z$. Khi đó $\sum_{n \ge 0} h[n] w^n$ hội tụ tuyệt đối khi $|w| \le 1$, và ở đó môđun của nó không quá $\lVert h \rVert_1$. Với $|w| < 1$ và $A \ne 0$ nó bằng $B/A$. Nếu $p$ là một cực điểm với $|p| \ge 1$ thì tại $w_0 = \frac1p$ trong hình tròn đơn vị đóng ta có $A = 0$ và $B \ne 0$. Vậy $B/A$ không bị chặn khi $w \to w_0$ từ bên trong hình tròn, mâu thuẫn.
:::

Quá khứ phải bằng không: công thức $\frac{1}{1 - 2/z}$ cũng thuộc về một tín hiệu ổn định, đó là $-2^n$ với $n < 0$, nhưng không bộ lọc đệ quy nào với quá khứ bằng không tính ra nó. Các cực điểm được xét trong mặt phẳng của $z$, nên ổn định nghĩa là ở bên trong đường tròn. Một cực điểm tại $0$ không gây hại gì.

::: pitfall pit:ztrf-cancelled (Một cực điểm bị giản ước)
Bộ lọc đệ quy $y[n] = 2y[n-1] + x[n] - 2x[n-1]$ có $H(z) = \frac{1 - 2/z}{1 - 2/z} = 1$. Xét như một hệ, nó trả lại đầu vào và ổn định. Nhưng giả sử phép làm tròn gây ra một sai số $10^{-10}$ trong $y[0]$. Sai số này tuân theo $e[n] = 2e[n-1]$, và sau 40 bước nó là $2^{40} \cdot 10^{-10} = 110$. Vậy hãy thử mẫu $A$ của chương trình đúng như nó đang được viết, trước khi giản ước.
:::

## Phép thử của Schur và Cohn

Từ đây trở đi, cho $P(z) = z^N + c_1 z^{N-1} + \dots + c_N$ là một đa thức với hệ số thực hoặc phức. Với bộ lọc đệ quy ta lấy $c_j = -a_j$. Khi đó $P(z) = z^N A(z)$, và chương trình an toàn khi mọi nghiệm của $P$ nằm trong hình tròn đơn vị mở.

Sai khác dấu, $c_N$ là tích các nghiệm. Nếu $|c_N| \ge 1$ thì có một nghiệm có môđun ít nhất là $1$. Nếu $|c_N| < 1$ thì ta chưa biết gì, nhưng ta có thể hạ bậc xuống một. Công cụ là đa thức đảo ngược $P^*(z) = z^N\, \overline{P(1/\bar z)} = 1 + \bar c_1 z + \dots + \bar c_N z^N$. Với $|z| = 1$ ta có $1/\bar z = z$, nên $|P^*(z)| = |P(z)|$. Đặt $\gamma = c_N = P(0)$. Khi đó $P - \gamma P^*$ có hệ số tự do $0$, nên ta chia được nó cho $z$.

::: theorem thm:ztrf-schur-cohn (Phép thử của Schur và Cohn) {lean="none: thư viện này chỉ có phần (a), chưa có bước giảm bậc và chính phép kiểm tra"}
Cho $P$ là một đa thức monic bậc $N \ge 1$ với hệ số phức, và cho $\gamma = P(0)$.

(a) Nếu $|\gamma| \ge 1$ thì $P$ có một nghiệm với $|z| \ge 1$.

(b) Nếu $|\gamma| < 1$ thì
$$ Q(z) = \frac{P(z) - \gamma P^*(z)}{(1 - |\gamma|^2)\, z} $$ {#eq:ztrf-schur-step}
là một đa thức monic bậc $N - 1$. Mọi nghiệm của $P$ nằm trong hình tròn đơn vị mở khi và chỉ khi mọi nghiệm của $Q$ cũng vậy.

(c) Bắt đầu với $P_N = P$. Chừng nào $\gamma_n = P_n(0)$ còn có $|\gamma_n| < 1$, cho $P_{n-1}$ là đa thức $Q$ của $P_n$. Mọi nghiệm của $P$ nằm trong hình tròn đơn vị mở khi và chỉ khi quá trình này đi tới $P_0 = 1$, tức là khi $|\gamma_n| < 1$ với $n = N, N-1, \dots, 1$.
:::

::: proof
(a) Tích của $N$ nghiệm là $(-1)^N \gamma$. Nếu mọi nghiệm đều có môđun nhỏ hơn $1$ thì tích cũng vậy.

(b) Hệ số của $z^N$ trong $P - \gamma P^*$ là $1 - \gamma \bar \gamma$, và hệ số tự do là $0$. Vậy $Q$ là đa thức monic bậc $N - 1$. Đặt $G = P - \gamma P^* = (1 - |\gamma|^2)\, z\, Q$.

Giả sử mọi nghiệm của $P$ nằm trong hình tròn mở. Trên đường tròn đơn vị $P \ne 0$, và
$$ |P(z) - G(z)| = |\gamma|\, |P^*(z)| = |\gamma|\, |P(z)| < |P(z)| . $$ {#eq:ztrf-rouche}
Theo định lý Rouché (@thm:argp-rouche), trong hình tròn mở $G$ có số không điểm bằng số không điểm của $P$, tức là $N$. Một trong số đó là không điểm tại $0$ của thừa số $z$. Còn lại $N - 1$ không điểm, và đó là toàn bộ các nghiệm của $Q$.

Bây giờ giả sử mọi nghiệm của $Q$ nằm trong hình tròn mở. Khi đó $G$ có $N$ không điểm ở đó và không có không điểm nào trên đường tròn. Nếu $P(z_0) = 0$ tại một điểm của đường tròn thì $|P^*(z_0)| = |P(z_0)| = 0$ và $G(z_0) = 0$, mâu thuẫn. Vậy $P \ne 0$ trên đường tròn, @eq:ztrf-rouche đúng ở đó, và $P$ có $N$ không điểm trong hình tròn mở theo cùng định lý ấy.

(c) Nếu quá trình đi tới $P_0 = 1$, đa thức không có nghiệm nào, thì theo (b) mọi nghiệm của $P_1, P_2, \dots, P_N$ nằm trong hình tròn mở. Nếu quá trình dừng tại $P_n$ với $|\gamma_n| \ge 1$ thì $P_n$ có một nghiệm ở ngoài hình tròn mở theo (a). Theo (b), $P_{n+1}, \dots, P_N$ cũng vậy.
:::

Các số $\gamma_N, \dots, \gamma_1$ là các số thử của **phép thử Schur-Cohn**. Với hệ số thực thì chúng là số thực. Việc dừng lại cho biết có một nghiệm nằm trên hoặc ngoài đường tròn đơn vị, và không cho biết gì hơn. Chẳng hạn $z - 1$ và $z - 2$ đều dừng ngay, và $z^2 + \frac52 z + 1$ dừng với $\gamma_2 = 1$, dù các nghiệm của nó là $-\frac12$ và $-2$.

::: example ex:ztrf-schur-cohn (Ba hệ số)
Với bộ lọc đệ quy ở đầu mục, $c = (-1.2,\ 0.8,\ -0.3)$. Số thử đầu tiên là $\gamma_3 = -0.3$, và $1 - \gamma_3^2 = 0.91$. Bước @eq:ztrf-schur-step thay $c_1$ bằng $\frac{-1.2 + 0.3 \cdot 0.8}{0.91} = -1.05495$ và $c_2$ bằng $\frac{0.8 - 0.3 \cdot 1.2}{0.91} = 0.48352$. Vậy $\gamma_2 = 0.48352$, và $\gamma_1 = \frac{-1.05495\, (1 - \gamma_2)}{1 - \gamma_2^2} = \frac{-1.05495}{1.48352} = -0.71111$. Cả ba đều có môđun nhỏ hơn $1$, nên bộ lọc đệ quy ổn định. Nghiệm lớn nhất có môđun $0.67354$. Bây giờ đổi $0.3$ thành $0.7$. Các số thử là $-0.7$, $-0.07843$ và $-1.36170$, và bộ lọc đệ quy không ổn định.
:::

::: algorithm alg:ztrf-schur-cohn (Tính ổn định từ các hệ số)
1. đầu vào: các hệ số $c_0 = 1, c_1, \dots, c_N$ của $P$.
2. với $n = N, N-1, \dots, 1$:
3. | đặt $\gamma = c_n$; nếu $\lvert \gamma \rvert \ge 1$, trả về "không ổn định"
4. | thay $c_j$ bằng $(c_j - \gamma\, \bar c_{n-j}) / (1 - \lvert \gamma \rvert^2)$ với $0 \le j \le n - 1$, tất cả cùng một lúc
5. trả về "ổn định"
:::

```go file=examples/C6/ztransform/schurcohn.go region=schur-cohn
c = append([]complex128(nil), c...)
for n := len(c) - 1; n > 0; n-- {
    k := c[n]
    test = append(test, k)
    m := real(k)*real(k) + imag(k)*imag(k)
    if m >= 1 {
        return test, false
    }
    q := make([]complex128, n)
    for j := range q {
        q[j] = (c[j] - k*cmplx.Conj(c[n-j])) / complex(1-m, 0)
    }
    c = q
}
return test, true
```

Phép thử cần khoảng $\frac{N^2}{2}$ phép nhân và chừng ấy phép chia. Trên 10 000 đa thức ngẫu nhiên có bậc đến 8, chương trình cho cùng câu trả lời như khi tính các nghiệm.

Với $N = 2$ và hệ số thực, các bộ lọc đệ quy ổn định tạo thành tam giác $|a_2| < 1$, $|a_1| < 1 - a_2$ của @fig:ztrf-triangle (@exr:ztrf-triangle).

::: figure fig:ztrf-triangle {fig=c6-ztrf-triangle width=0.7}
Các bộ lọc đệ quy ổn định $y[n] = a_1 y[n-1] + a_2 y[n-2] + x[n]$ (tam giác màu xám, không kể các cạnh). Phía dưới parabol nét đứt $a_1^2 + 4 a_2 = 0$ các cực điểm là một cặp $re^{\pm i\theta}$ với $r^2 = -a_2$, và phía trên nó các cực điểm là số thực. Dấu chấm: các điểm mẫu có bộ lọc đệ quy ổn định. Dấu chéo: các điểm mẫu có bộ lọc đệ quy không ổn định.
:::

::: check chk:ztrf-stability
1. Bộ lọc $y[n] = -0.5\, y[n-2] + x[n]$ có ổn định không? Tìm các cực điểm, rồi chạy phép thử.
2. Chạy phép thử cho $P(z) = z^3 - 0.9 z^2 + 0.5 z + 0.2$.
3. Giả sử mọi $a_j \ge 0$ và $\sum_j a_j \ge 1$. Chứng tỏ rằng chương trình không ổn định. Hãy xét $P(1)$.
:::
