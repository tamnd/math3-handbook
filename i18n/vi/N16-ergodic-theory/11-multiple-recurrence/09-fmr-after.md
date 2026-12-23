---
title: "Những gì đến sau, và tính toán"
source: content/N16-ergodic-theory/11-multiple-recurrence/09-fmr-after.md
source_hash: "929511ab"
translator: agent
reviewed_by: ""
---

Theo @cor:fmr-finite, các số $r_3(N)/N$ dần tới $0$. Trong mục này ta xét tốc độ. Trước hết ta dựng các tập lớn không chứa cấp số cộng ba số hạng nào.

::: example ex:fmr-base-three (Hai chữ số trong cơ số 3)
Cho $S$ là tập các số nguyên $x \ge 0$ chỉ có các chữ số $0$ và $1$ trong cơ số $3$. Có $2^n$ số như vậy nhỏ hơn $3^n$. Không có ba số nào trong chúng lập thành một cấp số cộng (@exr:fmr-base-three). Với $1 + S$, điều này cho $r_3(3^n) \ge 2^n$, tức là $r_3(N) \ge N^{\log 2 / \log 3} = N^{0.6309\ldots}$ với $N = 3^n$.

Tập $S$ cũng là tập ta thu được bằng cách đi qua $0, 1, 2, \dots$ và lấy mỗi số không tạo thành cấp số cộng nào với các số đã lấy trước đó. Thật vậy, giả sử $x$ có một chữ số $2$. Thay mỗi chữ số $2$ của $x$ bằng $0$ để được $a$, và thay bằng $1$ để được $b$. Khi đó $a, b \in S$, $a < b < x$ và $a + x = 2b$.
:::

## Các tập của Behrend

Số mũ $0.63$ còn xa mới là tốt nhất. Một mặt cầu không chứa ba điểm khác nhau nào nằm trên một đường thẳng. Năm 1946, Behrend dùng điều này để tìm ra các tập lớn hơn nhiều [@behrend1946]. Ta viết $\log$ cho lôgarit tự nhiên.

::: proposition prop:fmr-behrend (Behrend)
Với mọi $N \ge 1$ ta có
$$ r_3(N) \ge N e^{-4 \sqrt{\log N}} . $$ {#eq:fmr-behrend}
:::

::: proof
*Một tập từ một mặt cầu.* Cho $d, n \ge 1$ và $b = 2d - 1$. Với $v \in \{0, \dots, d-1\}^n$ đặt $\varphi(v) = v_1 + v_2 b + \dots + v_n b^{n-1}$. Các $v_i$ là các chữ số của $\varphi(v)$ trong cơ số $b$ (với $d = 1$ chỉ có $v = 0$). Vậy $\varphi$ là đơn ánh có giá trị trong $[0, b^n)$. Giả sử $\varphi(u) + \varphi(w) = 2\varphi(v)$. Các tổng $u_i + w_i$ và $2v_i$ không quá $2d - 2 < b$, nên phép cộng không có nhớ, và $u + w = 2v$.

Giả sử thêm rằng $u$, $v$ và $w$ nằm trên cùng một mặt cầu quanh $0$, với $R$ là bình phương của bán kính. Khi đó
$$ \lvert u - w \rvert^2 = 2\lvert u \rvert^2 + 2\lvert w \rvert^2 - \lvert u + w \rvert^2 = 4R - 4R = 0 , $$ {#eq:fmr-parallelogram}
nên $u = w = v$. Do đó các số nguyên $\varphi(v)$ ứng với các điểm $v$ của một mặt cầu không chứa cấp số cộng ba số hạng nào.

*Mặt cầu tốt nhất.* Số $\lvert v \rvert^2$ là một số nguyên từ $0$ tới $n(d-1)^2$. Có không quá $n d^2$ giá trị như vậy, và có $d^n$ điểm $v$. Vậy có một mặt cầu chứa ít nhất $\frac{d^{n-2}}{n}$ điểm. Ta cộng $1$ vào các số nguyên $\varphi(v)$ và được
$$ r_3(N) \ge \frac{d^{n-2}}{n} \qquad \text{nếu } (2d-1)^n \le N . $$ {#eq:fmr-sphere-bound}

*Lựa chọn.* Với $N \le 2$ ta có $r_3(N) = N$. Cho $N \ge 3$ và $s = \sqrt{\log N}$, nên $s > 1$. Đặt $n = \lceil s \rceil \ge 2$, $x = N^{1/n}$ và $d = \lfloor \frac{x+1}{2} \rfloor$. Khi đó $2d - 1 \le x$, nên $(2d-1)^n \le N$. Ta có $d \ge \frac x3$: với $x < 3$ điều này đúng vì $d \ge 1$, và với $x \ge 3$ vì $d > \frac{x-1}{2} \ge \frac x3$. Vậy
$$ \frac{d^{n-2}}{n} \ge \frac{x^{n-2}}{3^{n-2} \, n} = \frac{N \cdot N^{-2/n}}{3^{n-2} \, n} . $$
Ở đây $N^{2/n} = e^{2s^2/n} \le e^{2s}$, vì $n \ge s$. Vì $n < s + 1$ và $3 < e^{1.1}$, ta có $3^{n-2} \le 3^{s-1} \le \frac13 e^{1.1 s}$. Ta cũng có $n \le s + 1 \le 3(1 + 0.9s) \le 3 e^{0.9s}$. Vậy $3^{n-2} \, n \le e^{2s}$. Kết hợp lại, ta được $r_3(N) \ge N e^{-4s}$.
:::

Với mỗi $\varepsilon > 0$, vế phải của @eq:fmr-behrend lớn hơn $N^{1-\varepsilon}$ với mọi $N$ lớn. Vậy không thể có cận nào dạng $r_3(N) \le N^{1 - \varepsilon}$. @fig:fmr-behrend cho thấy một trường hợp nhỏ.

::: figure fig:fmr-behrend {fig=n16-fmr-behrend width=0.95 panels=2}
Tập của Behrend với $d = 6$ và $n = 2$, trong cơ số $11$. Trái: các cặp chữ số với đường tròn tốt nhất, $\lvert v \rvert^2 = 25$. Phải: bốn số nguyên $1 + v_1 + 11 v_2$, trong các hàng gồm mười một số từ $1$ tới $121$. Đó là các số $6$, $38$, $48$ và $56$.
:::

::: algorithm alg:fmr-behrend (Tập của Behrend)
*Đầu vào:* $d, n \ge 1$. *Đầu ra:* một tập trong $\{1, \dots, (2d-1)^n\}$ không chứa cấp số cộng ba số hạng nào.

1. Với $j = 1, \dots, n$, đếm các điểm của $\{0, \dots, d-1\}^j$ ứng với mỗi giá trị của $\lvert v \rvert^2$, từ các số đếm cho $j - 1$.
2. Chọn giá trị $R$ có số đếm lớn nhất với $j = n$.
3. Liệt kê mọi $v$ với $\lvert v \rvert^2 = R$, từng chữ số một. Bỏ một phần đầu ngay khi tổng các bình phương của nó lớn hơn $R$. Trả về các số $1 + v_1 + v_2(2d-1) + \dots + v_n(2d-1)^{n-1}$.
:::

Một chương trình cho việc này nằm trong thư mục `examples/N16/progressions`.

Ta lấy mặt cầu tốt nhất trên mọi $d \ge 2$ và $n$ với $(2d-1)^n \le N$, và so sánh nó với tập $1 + S$ của @ex:fmr-base-three.

| $N$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| Mặt cầu tốt nhất | $6$ | $20$ | $70$ | $252$ | $924$ |
| Hai chữ số trong cơ số 3 | $24$ | $105$ | $512$ | $2048$ | $8192$ |

Trong cả năm trường hợp, mặt cầu tốt nhất có $d = 2$. Với $2n$ chữ số, số điểm là $\binom{2n}{n}$. Vậy ở đây các mặt cầu thua. Mệnh đề nói về các $N$ lớn. Với $N = 10^{17}$, mặt cầu tốt nhất với $d = 18$ và $n = 11$ chứa $86\,795\,786\,209$ điểm, còn $1 + S$ chỉ có $2^{36} = 68\,719\,476\,736$ phần tử không vượt quá $N$.

## Các giá trị chính xác

Với $N$ nhỏ, ta tìm $r_3(N)$ bằng tìm kiếm. Nếu bỏ $N$ khỏi một tập trong $\{1, \dots, N\}$, ta được một tập trong $\{1, \dots, N-1\}$. Vậy $r_3(N)$ là $r_3(N-1)$ hoặc $r_3(N-1) + 1$, và trong trường hợp thứ hai mỗi tập lớn nhất đều chứa $N$.

::: algorithm alg:fmr-r3 (Các tập lớn nhất không chứa cấp số cộng)
*Đầu vào:* $M$. *Đầu ra:* $r_3(N)$ và một tập lớn nhất với mỗi $N \le M$.

1. Đặt $r_3(0) = 0$. Làm Bước 2 với $N = 1, \dots, M$.
2. Tìm một tập trong $\{1, \dots, N\}$ có $r_3(N-1) + 1$ phần tử và chứa $N$, bằng Bước 3. Nếu có, thì $r_3(N) = r_3(N-1) + 1$. Nếu không, thì $r_3(N) = r_3(N-1)$, và tập ứng với $N - 1$ là một tập lớn nhất.
3. Thêm các phần tử từ cao xuống thấp. Khi thêm $x$, cấm $2x - y$ với mỗi phần tử $y > x$. Nếu còn thiếu $q$ phần tử và chỉ còn lại các số không quá $m$, thì dừng nhánh này nếu $r_3(m) < q$.
:::

```go file=examples/N16/progressions/progressions.go region=r3
// R3 returns, for each N from 0 to max, the largest size r[N] of a subset
// of {1, ..., N} with no progression of three terms, and one such set as a
// mask with the bit x for the number x. It needs max <= 62.
func R3(max int) (r []int, set []uint64) {
    r, set = make([]int, max+1), make([]uint64, max+1)
    for n := 1; n <= max; n++ {
        r[n], set[n] = r[n-1], set[n-1]
        if s, ok := extend(r, 1<<n, 0, n, n-1, r[n-1]); ok {
            r[n], set[n] = r[n-1]+1, s
        }
    }
    return r, set
}

// extend looks for need more numbers from {1, ..., m} for the set s. The
// numbers of the mask bad would complete a progression, and low is the
// least number of s, for which bad is not yet updated.
func extend(r []int, s, bad uint64, low, m, need int) (uint64, bool) {
    for t := s; t != 0; t &= t - 1 {
        if x := 2*low - bits.TrailingZeros64(t); x > 0 {
            bad |= 1 << x
        }
    }
    if need == 0 {
        return s, true
    }
    for ; m > 0 && r[m] >= need; m-- {
        if bad>>m&1 == 1 {
            continue
        }
        if t, ok := extend(r, s|1<<m, bad, m, m-1, need-1); ok {
            return t, true
        }
    }
    return 0, false
}
```

Cận trong Bước 3 là đúng, vì các phần tử còn thiếu tạo thành một tập trong $\{1, \dots, m\}$ không chứa cấp số cộng nào. Vậy việc tìm kiếm chứng minh rằng giá trị này là lớn nhất. Nó cho các giá trị của @fig:fmr-opening. Chẳng hạn $r_3(9) = 5$, $r_3(14) = 8$, $r_3(20) = 9$ và $r_3(27) = 11$.

## Bốn định lý về sau

Ta phát biểu các định lý này mà không chứng minh. Không chứng minh nào trong tập này dùng chúng.

Chứng minh của chính Szemerédi dùng tổ hợp. Gowers tìm ra một chứng minh bằng giải tích Fourier, với một cận tường minh.

::: theorem thm:fmr-gowers (Gowers, phát biểu không chứng minh)
Cho $0 < \delta \le \frac12$ và $k \ge 1$, đặt $c = 2^{2^{k+9}}$, và giả sử $\log_2 \log_2 N \ge \delta^{-c}$. Khi đó mỗi tập con của $\{1, \dots, N\}$ có ít nhất $\delta N$ phần tử đều chứa một cấp số cộng $k$ số hạng [@gowers2001, Theorem 18.2].
:::

Với ba số hạng, cận của Kelley và Meka có cùng dạng với cận của Behrend.

::: theorem thm:fmr-kelley-meka (Kelley và Meka, phát biểu không chứng minh)
Có các số $\beta > 0$ và $c > 0$ với $r_3(N) \le N \cdot 2^{-c (\log N)^{\beta}}$ với mọi $N$ lớn [@kelleymeka2023, Theorem 1.1].
:::

Theo @prop:fmr-behrend, không thể có $\beta > \frac12$. Với mỗi độ dài, Host và Kra tìm ra nhân tử thích hợp để thay cho nhân tử Kronecker. Nó được dựng từ các phép quay trên các không gian $G/\Gamma$ với một nhóm lũy linh $G$. Họ chứng minh rằng các trung bình có giới hạn, trong khi định lý Furstenberg chỉ nói về một giới hạn dưới.

::: theorem thm:fmr-host-kra (Host và Kra, phát biểu không chứng minh)
Cho $T$ là một ánh xạ khả nghịch bảo toàn độ đo xác suất $\mu$, và cho $f_1, \dots, f_k$ là các hàm đo được bị chặn. Khi đó các trung bình $\frac1N \sum_{n<N} \prod_{j \le k} f_j \circ T^{jn}$ hội tụ trong $L^2(\mu)$ [@hostkra2005].
:::

Các số nguyên tố có mật độ $0$, nên @thm:fmr-szemeredi không nói gì về chúng. Green và Tao chỉ ra rằng với một số tập thưa, chỉ cần một mật độ tương đối dương là đủ. Sau đó họ tìm ra một tập như vậy chứa các số nguyên tố với mật độ tương đối dương.

::: theorem thm:fmr-green-tao (Green và Tao, phát biểu không chứng minh)
Tập các số nguyên tố chứa các cấp số cộng với mọi độ dài [@greentao2008].
:::

::: check chk:fmr-after
1. Liệt kê các phần tử của $1 + S$ không vượt quá $30$. So sánh số các phần tử không vượt quá $27$ với $r_3(27) = 11$.
2. Tìm bằng tay tập của Behrend với $d = 3$ và $n = 2$. Những mặt cầu nào là tốt nhất?
3. Giả sử $r_3(N) \le N (\log N)^{-c}$ với một $c > 1$ nào đó và mọi $N$ lớn. Với $N$ lớn, có ít nhất $\frac{N}{2 \log N}$ số nguyên tố không vượt quá $N$. Tìm một cấp số cộng gồm ba số nguyên tố.
:::
