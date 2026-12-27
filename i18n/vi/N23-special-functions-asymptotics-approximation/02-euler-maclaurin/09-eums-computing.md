---
title: "Tính toán với công thức"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/09-eums-computing.md
source_hash: "a89c3c69"
translator: agent
reviewed_by: ""
---

## Một cận cho đối số phức

@thm:eums-zeta có hai số tự do, $N$ và $m$. Với $s > 0$ thực, sai số nằm giữa 0 và số hạng tiếp theo. Với $s$ phức, hàm $x^{-s}$ không nhận giá trị thực, và ta cần một cận thuộc loại khác. Đặt
$$ T_j(s) = \frac{B_{2j}}{(2j)!} (s)_{2j-1} N^{-s-2j+1} , \qquad Z_m(s) = \sum_{n=1}^{N-1} \frac{1}{n^s} + \frac{N^{-s}}{2} + \frac{N^{1-s}}{s - 1} + \sum_{j=1}^{m} T_j(s) . $$ {#eq:eums-zeta-approximation}

::: proposition prop:eums-zeta-error (Một cận sai số cho hàm zeta) {lean="none: Mathlib không có công thức Euler-Maclaurin với số hạng dư cấp m"}
Cho $N \ge 1$ và $m \ge 0$ là các số nguyên, và cho $s = \sigma + it$ với $\sigma > -2m - 1$ và $s \ne 1$. Khi đó
$$ |\zeta(s) - Z_m(s)| \le \frac{|s + 2m + 1|}{\sigma + 2m + 1} \, |T_{m+1}(s)| . $$ {#eq:eums-zeta-error}
:::

::: proof
Đặt $M = m + 1$ và $p = s + 2M$, khi đó $\operatorname{Re} p = \sigma + 2M > 1$. Ta dùng @thm:eums-zeta với $M$ thay cho $m$, và viết số hạng hiệu chỉnh cuối cùng của công thức thành một tích phân. Vì $\int_N^\infty x^{-p} \, dx = \frac{N^{1-p}}{p - 1}$ và $(s)_{2M} = (s)_{2M-1} (p - 1)$, ta có
$$ \zeta(s) - Z_m(s) = \frac{(s)_{2M}}{(2M)!} \int_N^\infty \big( B_{2M} - \tilde B_{2M}(x) \big) x^{-p} \, dx . $$
Biểu thức trong ngoặc không đổi dấu (@lem:eums-sign), nên giá trị tuyệt đối của tích phân không vượt quá
$$ \Big| \int_N^\infty \big( B_{2M} - \tilde B_{2M}(x) \big) x^{-\operatorname{Re} p} \, dx \Big| = \Big| \frac{B_{2M} N^{1 - \operatorname{Re} p}}{\operatorname{Re} p - 1} - \int_N^\infty \tilde B_{2M}(x) \, x^{-\operatorname{Re} p} \, dx \Big| . $$
Hai lần tích phân từng phần, với $\tilde B_{2M+1}(N) = 0$, biến tích phân cuối thành một bội âm của $\int_N^\infty (B_{2M+2} - \tilde B_{2M+2}(x)) x^{-\operatorname{Re} p - 2} \, dx$. Khi đó theo @lem:eums-sign, tích phân cuối có dấu ngược với dấu của $B_{2M+2}$, tức là có dấu của $B_{2M}$. Biểu thức trong ngoặc cũng có dấu của $B_{2M}$. Vậy tích phân làm cho phân số đứng đầu nhỏ đi mà không đổi dấu của nó, và hiệu có giá trị tuyệt đối không vượt quá $\frac{|B_{2M}| N^{1 - \operatorname{Re} p}}{\operatorname{Re} p - 1}$. Ta nhân với $\frac{|(s)_{2M}|}{(2M)!}$ và dùng $(s)_{2M} = (s)_{2M-1} (s + 2m + 1)$.
:::

Với $s$ thực, thừa số bằng 1. Trên đường tới hạn và với $m$ ít nhất cỡ $|t|$, thừa số này không lớn hơn 1 nhiều. Với $m$ nhỏ, thừa số có thể lớn, đến khoảng $|t|/(\sigma + 1)$.

Nên chọn $N$ và $m$ nào? Thương của hai số hạng liên tiếp thỏa mãn
$$ \Big| \frac{T_{j+1}(s)}{T_j(s)} \Big| = \frac{\zeta(2j + 2)}{\zeta(2j)} \cdot \frac{|s + 2j - 1| \, |s + 2j|}{(2\pi N)^2} \le \Big( \frac{|s| + 2j}{2\pi N} \Big)^2 , $$ {#eq:eums-zeta-quotient}
theo @eq:eums-bernoulli-size và vì $\zeta(x)$ giảm với $x > 1$. Vậy môđun của các số hạng giảm chừng nào $|s| + 2j \le 2\pi N$. Nếu $|s| + 2j \le \pi N$ thì mỗi số hạng có môđun không vượt quá một phần tư môđun của số hạng đứng ngay trước nó.

::: algorithm alg:eums-zeta (Hàm zeta với một quy tắc dừng)
Đầu vào: một số $s = \sigma + it$ với $\sigma > 0$ và $s \ne 1$, một dung sai $\varepsilon > 0$, và số lượng tối đa $J$ các số hạng hiệu chỉnh. Đầu ra: một giá trị xấp xỉ của $\zeta(s)$ và một cận cho sai số của nó, chưa kể sai số làm tròn.

1. Gọi $N$ là số nguyên nhỏ nhất thỏa mãn $\pi N \ge |s| + 2J$.
2. Tính $Z_0(s)$, và đặt $m = 0$ và $T = T_1(s) = \frac{s}{12} N^{-s-1}$.
3. Đặt $E = \frac{|s + 2m + 1|}{\sigma + 2m + 1} |T|$. Nếu $E \le \varepsilon$ thì dừng. Kết quả là $Z_m(s)$ với cận $E$.
4. Nếu $m = J$ thì thay $N$ bằng $2N$ và quay lại bước 2.
5. Cộng $T$ vào tổng, tăng $m$ thêm 1, tìm $T_{m+1}(s)$ từ $T_m(s)$ nhờ thương ở trên, và quay lại bước 3.
:::

Thuật toán dừng, vì với $J$ cố định, cận ứng với $m = J$ tiến tới 0 khi $N \to \infty$. Số phép cộng vào khoảng $|t|/\pi$ với $|t|$ lớn. Trong gói chương trình Go `examples/N23/eulermac`, vòng lặp trung tâm có dạng sau.

```go file=examples/N23/eulermac/zeta.go region=loop
for m := 0; m <= J; m++ {
    k := float64(2*m + 1)
    bound := cmplx.Abs(s+complex(k, 0)) / (real(s) + k) * cmplx.Abs(t)
    if bound <= eps {
        return z, bound
    }
    z += t
    t *= ratio(s, N, m) // from T_{m+1} to T_{m+2}
}
```

::: example ex:eums-zeta-half (Hàm zeta tại một phần hai)
Lấy $s = \frac12$ và $N = 10$. Chuỗi $\sum n^{-1/2}$ phân kỳ, nhưng công thức chỉ cần chín số hạng của chuỗi.

| $m$ | $Z_m(\frac12)$ | Sai số | Cận |
| --- | --- | --- | --- |
| 0 | $-1.461671304053$ | $1.3 \cdot 10^{-3}$ | $1.3 \cdot 10^{-3}$ |
| 1 | $-1.460353688361$ | $-8.2 \cdot 10^{-7}$ | $8.2 \cdot 10^{-7}$ |
| 2 | $-1.460354511871$ | $3.1 \cdot 10^{-9}$ | $3.1 \cdot 10^{-9}$ |
| 3 | $-1.460354508782$ | $-2.7 \cdot 10^{-11}$ | $2.8 \cdot 10^{-11}$ |
| 4 | $-1.460354508810$ | $4.3 \cdot 10^{-13}$ | $4.4 \cdot 10^{-13}$ |
| 5 | $-1.460354508810$ | $-1.1 \cdot 10^{-14}$ | $1.1 \cdot 10^{-14}$ |

Vậy $\zeta(\frac12) = -1.4603545088$ đến mười chữ số thập phân.
:::

::: example ex:eums-square-roots (Tổng của một trăm căn bậc hai)
Cho $s = -\frac12$. Với $N = 100$ và $m = 1$, @eq:eums-zeta cho
$$ \sum_{k=1}^{100} \sqrt k = \frac23 \cdot 100^{3/2} + \frac12 \cdot 100^{1/2} + \zeta \Big( -\frac12 \Big) + \frac{1}{24} \cdot 100^{-1/2} + E , \qquad |E| \le \frac{1}{1920} \cdot 100^{-5/2} . $$
Cận này là $|T_2(-\frac12)|$ theo @prop:eums-zeta-error. Với $\zeta(-\frac12) = -0.207886224977$, bốn phần có tổng là $671.4629471084$, và $|E| \le 5.3 \cdot 10^{-9}$. Giá trị đúng là $671.4629471031$. Bốn phép tính này thay cho một trăm căn bậc hai. Với một triệu căn bậc hai vẫn chỉ cần bốn phép tính, và sai số còn nhỏ hơn.
:::

::: pitfall pit:eums-more-terms (Thêm số hạng hiệu chỉnh mà giữ nguyên phần đầu)
Với $N$ cố định, thêm số hạng hiệu chỉnh không phải lúc nào cũng làm cho kết quả tốt hơn. Đối với $\zeta(\frac12)$ và $N = 2$, sai số là $5.4 \cdot 10^{-7}$ sau sáu số hạng hiệu chỉnh. Sau 15 số hạng hiệu chỉnh, sai số là $2.3 \cdot 10^{-3}$, và sau 20 số hạng thì sai số là 50. Đối với $\zeta(\frac12 + 30 i)$ và $N = 4$, lúc đầu các số hạng hầu như không giảm, rồi sau đó chúng tăng, vì $|s| > 2\pi N = 25.1$, và không có $m$ nào cho được một chữ số đúng. Để có thêm chữ số, hãy tăng $N$ cùng với $m$. Một chương trình phải xét độ lớn của các số hạng, chứ không cộng một số lượng cố định các số hạng.
:::

@fig:eums-zeta cho thấy cùng hiệu ứng ấy trên đường tới hạn. Với bốn số hạng hiệu chỉnh, mỗi xấp xỉ trong ba xấp xỉ đi theo $|\zeta(\frac12 + it)|$ đến một độ cao lớn hơn $5N$ một chút, rồi rời khỏi đường cong.

::: figure fig:eums-zeta {fig=n23-eums-zeta width=1}
Hàm $|\zeta(\frac12 + it)|$ với $0 \le t \le 30$ (nét liền), và các xấp xỉ $|Z_4(\frac12 + it)|$ với $N = 2$, $N = 4$ và $N = 6$. Hai xấp xỉ đầu tiên lệch khỏi đường cong hơn $0.1$, lần lượt kể từ $t = 11.1$ và $t = 23.7$. Xấp xỉ thứ ba lệch khỏi đường cong ít hơn $0.03$ cho đến $t = 30$. Các không điểm trong hình ở $t = 14.13$, $21.02$ và $25.01$.
:::

::: check chk:eums-computing
1. Với $s = \frac12 + 100i$ và $J = 10$, @alg:eums-zeta chọn $N$ nào đầu tiên?
2. Vì sao có điều kiện $\sigma > 0$ trong thuật toán, và phải thay đổi gì đối với $\sigma = -3.5$?
3. Bạn sẽ dùng phương pháp nào để tính $\zeta(20)$ đến 12 chữ số thập phân?
:::
