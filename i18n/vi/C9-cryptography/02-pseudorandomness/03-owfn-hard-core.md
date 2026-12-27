---
title: "Bit lõi cứng"
source: content/C9-cryptography/02-pseudorandomness/03-owfn-hard-core.md
source_hash: "8ea1d725"
translator: agent
reviewed_by: ""
---

Cho $p$ là một số nguyên tố lẻ có một căn nguyên thủy $g$. Người ta tin rằng hàm $x \mapsto g^x \bmod p$ là một chiều. Dù vậy, bit thấp nhất của $x$ là công khai: $x$ chẵn đúng khi $g^x$ là một bình phương, và tiêu chuẩn Euler quyết định được điều đó. Vậy một số bit của $x$ bị lộ. Phải có một điều gì đó về $x$ vẫn được che giấu, nếu không thì có thể tìm ra $x$. Đó là bit nào?

::: definition def:owfn-hard-core (Bit lõi cứng)
Cho $f$ là một hàm và $b : \{0, 1\}^* \to \{0, 1\}$ là một bit, cả hai được tính bởi các thuật toán tất định chạy trong thời gian đa thức. $\mathcal{C}$ rút $x \leftarrow \{0, 1\}^\lambda$. Kẻ tấn công $\mathcal{A}$ thấy $1^\lambda$ và $f(x)$, và trả về một bit. Nó thắng nếu bit này là $b(x)$. Lợi thế của nó là $\lvert \Pr[\mathcal{A}(1^\lambda, f(x)) = b(x)] - \frac12 \rvert$. Hàm $b$ là một **bit lõi cứng** của $f$, hay một vị từ lõi cứng, nếu lợi thế này không đáng kể với mỗi $\mathcal{A}$ hiệu quả.
:::

Bit đầu tiên của $x$ không nhất thiết là lõi cứng (@exr:owfn-first-bit). Goldreich và Levin tìm ra một bit dùng được cho mọi hàm một chiều, với cái giá là một xâu công khai ngẫu nhiên $r$. Với $x, r \in \{0, 1\}^n$, đặt
$$ \langle x, r \rangle = x_1 r_1 + x_2 r_2 + \cdots + x_n r_n \bmod 2 , $$ {#eq:owfn-inner}
tức là phép xor của các bit của $x$ tại những vị trí mà $r$ có bit 1.

Giả sử một kẻ tấn công tính được $\langle x, r \rangle$ từ $f(x)$ và $r$. Cố định $x$ và gọi kẻ tấn công là một máy tiên tri cho $x$: một câu hỏi $r$ nhận một câu trả lời đáng lẽ phải là $\langle x, r \rangle$. Gọi $e_i$ là xâu có một bit 1 duy nhất tại vị trí $i$.

- Nếu máy tiên tri luôn đúng, các câu hỏi $e_1, \ldots, e_n$ cho các bit $x_1, \ldots, x_n$.
- Nếu nó đúng với 90 phần trăm các xâu $r$, câu hỏi $e_i$ có thể rơi vào một xâu xấu. Hãy hỏi $r$ và $r \oplus e_i$ với một $r$ ngẫu nhiên. Cả hai xâu đều phân phối đều, và $\langle x, r \rangle \oplus \langle x, r \oplus e_i \rangle = x_i$. Phép xor của hai câu trả lời đúng với xác suất ít nhất là $0.8$, và một lần bỏ phiếu theo đa số tìm ra $x_i$ (@exr:owfn-inner-loop).
- Nếu nó đúng với $\frac12 + \varepsilon$ các xâu, hai câu trả lời là quá nhiều: một trong hai có thể sai với xác suất $1 - 2\varepsilon$, và lá phiếu không nói lên điều gì khi $\varepsilon \le 1/4$.

Lối ra là chỉ hỏi $r \oplus e_i$, và *đoán* $\langle x, r \rangle$. Một lần đoán cho mỗi xâu trong rất nhiều xâu $r$ sẽ đúng với một xác suất cực nhỏ. Vì vậy ta làm ra nhiều xâu từ một ít xâu. Rút $\ell$ xâu $r_1, \ldots, r_\ell$ và đoán $\ell$ tích của chúng. Với một tập khác rỗng $J \subseteq \{1, \ldots, \ell\}$, gọi $r_J$ là phép xor của các $r_j$ với $j \in J$. Khi đó
$$ \langle x, r_J \rangle = \bigoplus_{j \in J} \langle x, r_j \rangle , $$ {#eq:owfn-linear}
nên $\ell$ lần đoán đúng cho $2^\ell - 1$ tích đúng. Các xâu $r_J$ không độc lập, nhưng chúng độc lập từng đôi, và bất đẳng thức Chebyshev không cần gì hơn. Chỉ có $2^\ell$ cách đoán, một số lượng đa thức, nên ta thử hết.

::: algorithm alg:owfn-goldreich-levin (Bộ giải mã của Goldreich và Levin)
Đầu vào: $y = f(x)$ với một $x \in \{0, 1\}^n$ ẩn, một số $\ell \ge 1$, và một máy tiên tri $\mathcal{O}$ đoán $\langle x, r \rangle$ từ $r$.

1. rút $r_1, \ldots, r_\ell \leftarrow \{0, 1\}^n$ một cách độc lập
2. với mỗi $J \subseteq \{1, \ldots, \ell\}$ khác rỗng và mỗi $i$: $a_{J,i} \gets \mathcal{O}(r_J \oplus e_i)$
3. với mỗi $\sigma \in \{0, 1\}^\ell$:
4. $\quad$ với mỗi $J$: $\sigma_J \gets \bigoplus_{j \in J} \sigma_j$
5. $\quad$ với $i = 1, \ldots, n$: $z_i \gets$ bit chiếm đa số trong các bit $\sigma_J \oplus a_{J,i}$ trên mọi $J$
6. $\quad$ nếu $f(z) = y$, trả về $z$
7. trả về thất bại
:::

Số phiếu cho một bit là $2^\ell - 1$, một số lẻ, nên không bao giờ hòa.

::: theorem thm:owfn-goldreich-levin (Goldreich và Levin)
Cho $f$ được tính bởi một thuật toán tất định chạy trong thời gian đa thức.

1. Cho $n \ge 1$ và $0 < \varepsilon \le \frac12$, và cho $\mathcal{A}$ là một thuật toán thỏa mãn
$$ \Pr[\mathcal{A}(f(x), r) = \langle x, r \rangle] \ge \tfrac12 + \varepsilon $$ {#eq:owfn-gl-oracle}
với $x, r \leftarrow \{0, 1\}^n$ độc lập. Đặt $\ell = \lceil \log_2(2n/\varepsilon^2 + 1) \rceil$. Khi đó @alg:owfn-goldreich-levin với máy tiên tri $r \mapsto \mathcal{A}(y, r)$, trên đầu vào $y = f(x)$ với $x \leftarrow \{0, 1\}^n$, trả về một nghịch ảnh của $y$ với xác suất ít nhất là $\varepsilon/2$. Nó hỏi máy tiên tri $n(2^\ell - 1)$ câu hỏi và kiểm tra nhiều nhất là $2^\ell$ xâu, trong đó $2^\ell < 4n/\varepsilon^2 + 2$.
2. Nếu $f$ là một hàm một chiều, thì $g(x, r) = (f(x), r)$ với $\lvert x \rvert = \lvert r \rvert$ là một hàm một chiều, và $\langle x, r \rangle$ là một bit lõi cứng của $g$. Nếu $f$ là một hoán vị một chiều thì $g$ cũng vậy.
:::

::: proof
Kế hoạch cho phần 1:

1. tìm nhiều $x$ mà máy tiên tri tốt với chúng;
2. với một $x$ như vậy và cách đoán đúng $\sigma$, chặn xác suất để lá phiếu cho một bit bị sai;
3. cộng các xác suất này trên mọi bit.

*Bước 1.* Theo @pit:secd-average, áp dụng cho các đầu vào $x$, một tỉ lệ ít nhất là $\varepsilon$ các xâu $x$ thỏa mãn $\Pr[\mathcal{A}(f(x), r) = \langle x, r \rangle] \ge \frac12 + \frac{\varepsilon}{2}$, trong đó xác suất lấy trên $r$ và các lựa chọn ngẫu nhiên của $\mathcal{A}$. Cố định một $x$ như vậy.

*Bước 2.* Đặt $m = 2^\ell - 1$, nên $m \ge 2n/\varepsilon^2$. Một trong các xâu $\sigma$ trong vòng lặp có $\sigma_j = \langle x, r_j \rangle$ với mọi $j$. Xét $\sigma$ này. Theo @eq:owfn-linear, $\sigma_J = \langle x, r_J \rangle$ với mọi $J$. Cố định $i$. Lá phiếu của $J$ đúng đúng khi $\mathcal{O}(r_J \oplus e_i) = \langle x, r_J \oplus e_i \rangle$, vì $\langle x, r_J \rangle \oplus \langle x, r_J \oplus e_i \rangle = x_i$. Đặt $V_J = 1$ nếu lá phiếu của $J$ sai, và $V_J = 0$ trong trường hợp ngược lại.

Mỗi $r_J$ phân phối đều, nên $\mathbb{E}[V_J] \le \frac12 - \frac{\varepsilon}{2}$. Bây giờ cho $J \ne J'$. Sau khi đổi chỗ hai tập nếu cần, có một $j$ thuộc $J'$ mà không thuộc $J$. Cố định mọi mẫu trừ $r_j$. Khi đó $r_J$ cố định và $r_{J'}$ vẫn phân phối đều. Vậy $r_J$ và $r_{J'}$ độc lập. Máy tiên tri dùng các lựa chọn ngẫu nhiên mới cho mỗi câu hỏi, nên $V_J$ và $V_{J'}$ cũng độc lập.

Đặt $V = \sum_J V_J$. Phương sai của một tổng các biến độc lập từng đôi bằng tổng các phương sai của chúng, và một biến nhận giá trị 0 và 1 có phương sai không quá $\frac14$. Vậy $\operatorname{Var}(V) \le m/4$. Đa số chỉ sai nếu $V \ge m/2$, tức là nếu $V$ vượt kỳ vọng của nó ít nhất là $m\varepsilon/2$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), việc này có xác suất không quá
$$ \frac{m/4}{(m\varepsilon/2)^2} = \frac{1}{m\varepsilon^2} \le \frac{1}{2n} . $$ {#eq:owfn-gl-bit}

*Bước 3.* Theo cận hợp (@thm:union-bound), cả $n$ bit đều đúng với xác suất ít nhất là $\frac12$. Khi đó $z = x$ với $\sigma$ này. Thuật toán trả về $x$, hoặc nó dừng sớm hơn với một nghịch ảnh khác của $y$. Cùng với bước 1, nó thành công với xác suất ít nhất là $\varepsilon \cdot \frac12$. Cận cho $2^\ell$ suy ra từ $\ell < \log_2(2n/\varepsilon^2 + 1) + 1$.

*Phần 2.* Một bộ nghịch đảo cho $g$ nghịch đảo $f$ với cùng xác suất: nó nhận $y$, rút $r$ và đòi một nghịch ảnh của $(y, r)$. Bây giờ giả sử một $\mathcal{A}$ hiệu quả đoán $\langle x, r \rangle$ với một lợi thế không phải là không đáng kể. Khi đó với một $c$ nào đó, lợi thế ít nhất là $\lambda^{-c}$ với vô số $\lambda$. Với vô số trong các $\lambda$ đó, dấu là như nhau, nên $\mathcal{A}$ hoặc phủ định của nó thỏa mãn @eq:owfn-gl-oracle với $\varepsilon = \lambda^{-c}$ và $n = \lambda$. Phần 1 với các giá trị này là một thuật toán hiệu quả, và với vô số $\lambda$ nó nghịch đảo $f$ với xác suất ít nhất là $\lambda^{-c}/2$. Điều này mâu thuẫn với việc $f$ là một chiều. Khẳng định cuối đúng vì $g$ là một song ánh khi $f$ là song ánh.
:::

Chứng minh trả giá cho việc đoán bằng thời gian chứ không bằng xác suất: một $\sigma$ sai cho một $z$ sai, và phép kiểm tra $f(z) = y$ loại nó đi. Lợi thế chỉ mất thừa số 2, và chi phí là cỡ $n^2/\varepsilon^2$ lần chạy $\mathcal{A}$, cùng với nhiều nhất là $2^\ell$ lần chạy $f$ và việc đếm phiếu.

::: example ex:owfn-goldreich-levin (Tám bit và một máy tiên tri đúng 80 phần trăm)
Cho $x = 10110010$ là xâu ẩn, và cho máy tiên tri sai trên 51 trong 256 xâu $r$, được rải ra bởi một hàm băm. Nó đúng với tỉ lệ $205/256 = 0.801$, tức là $\frac12 + 0.301$. Với $\ell = 6$ mẫu, mỗi bit có 63 phiếu. Như trong @eq:owfn-gl-bit, với $0.301$ thay cho $\varepsilon/2$, một bit bị bầu sai với xác suất không quá $1/(4 \cdot 63 \cdot 0.301^2) = 0.044$, và một trong tám bit bị sai với xác suất không quá $0.351$. Trong lần chạy của `examples/C9/prng`, cách đoán đúng nhận từ 48 đến 54 phiếu đúng cho mỗi bit trong tám bit, và xâu được tìm ra. @fig:owfn-goldreich-levin cho thấy các phiếu cho một trong các bit đó.
:::

::: figure fig:owfn-goldreich-levin {fig=c9-owfn-goldreich-levin width=0.92}
63 phiếu cho bit thứ tư từ trái sang của $x = 10110010$, một phiếu cho mỗi tập khác rỗng $J$ của sáu mẫu, với cách đoán đúng $\sigma$. Bit này là 1.
:::

Trong chương trình, một xâu là một số nguyên, một tập $J$ là số nguyên có các bit $j \in J$, và `Dot` là @eq:owfn-inner. Các phép thử khôi phục 100 xâu ẩn gồm 16 bit từ một máy tiên tri nói sai 20 phần trăm câu trả lời, với 7 mẫu.

```go file=examples/C9/prng/prng.go region=decode
// Decode looks for a word x of n bits that passes check. The oracle guesses
// Dot(x, r) for a word r, and it is right for more than half of the words r.
// sample holds l random words. It returns false when no candidate passes.
func Decode(n int, sample []uint32, oracle func(r uint32) int, check func(x uint32) bool) (uint32, bool) {
    l := len(sample)
    point := make([]uint32, 1<<l) // point[J] is the sum of the samples in J
    for J := 1; J < 1<<l; J++ {
        low := bits.TrailingZeros(uint(J))
        point[J] = point[J&(J-1)] ^ sample[low]
    }
    answer := make([]uint32, 1<<l) // bit i of answer[J]: the oracle at point[J] + e_i
    for J := 1; J < 1<<l; J++ {
        for i := 0; i < n; i++ {
            answer[J] |= uint32(oracle(point[J]^1<<i)) << i
        }
    }
    for s := uint32(0); s < 1<<l; s++ { // bit j of s: the guess for Dot(x, sample[j])
        x := uint32(0)
        for i := 0; i < n; i++ {
            ones := 0
            for J := 1; J < 1<<l; J++ {
                ones += Dot(s, uint32(J)) ^ int(answer[J]>>i&1)
            }
            if 2*ones > 1<<l-1 {
                x |= 1 << i
            }
        }
        if check(x) {
            return x, true
        }
    }
    return 0, false
}
```

::: pitfall pit:owfn-fixed-bit (Xâu công khai là một phần của phát biểu)
Định lý không nói rằng có một bit cố định nào đó của $x$ được che giấu. Nếu có hàm một chiều, thì có một hàm một chiều mà giá trị của nó để lộ mỗi bit $x_i$ của một phần $x \in \{0, 1\}^n$ của đầu vào với lợi thế $1/(2n)$ (@exr:owfn-first-bit). Định lý nói rằng phép xor của một nửa ngẫu nhiên các bit được che giấu, ngay cả khi kẻ tấn công biết những bit nào đi vào.
:::

::: check chk:owfn-hard-core
1. Cho $f(x) = x_1 x_2 \cdots x_{\lambda - 1}$ bỏ đi bit cuối của $x$. Hãy chỉ ra rằng $b(x) = x_\lambda$ là một bit lõi cứng. Hàm $f$ có phải là một chiều không?
2. @thm:owfn-goldreich-levin dùng bao nhiêu mẫu $\ell$ và bao nhiêu phiếu cho một bit khi $n = 256$ và $\varepsilon = 0.01$?
3. Các xâu $r_1$, $r_2$ và $r_1 \oplus r_2$ có độc lập không? Chúng có độc lập từng đôi không?
:::
