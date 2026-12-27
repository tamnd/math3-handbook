---
title: "Hệ mã hóa Regev"
source: content/C9-cryptography/10-learning-with-errors/06-latw-regev.md
source_hash: "2b43d5de"
translator: agent
reviewed_by: ""
---

Một khóa công khai trông như ngẫu nhiên, và một bản mã cũng trông như ngẫu nhiên: bài toán quyết định LWE cho điều thứ nhất, và một bổ đề đếm cho điều thứ hai. Regev ghép hai điều này lại với nhau vào năm 2005 [@regev2009]. Kết quả là một lược đồ mã hóa từng bit một, và độ an toàn của nó chỉ dựa vào LWE. Mục này định nghĩa lược đồ, chứng minh rằng lược đồ giải mã đúng, và chứng minh rằng lược đồ che giấu được bit.

## Lược đồ

Các tham số là một số chiều $n$, một môđun lẻ $q$, số mẫu $m$ trong khóa công khai, và phân phối lỗi $\chi$. Bit $1$ được mã thành $\frac{q-1}{2}$, số nguyên gần $\frac q2$ nhất ở phía dưới.

::: definition def:latw-regev (Hệ mã hóa Regev)
**Hệ mã hóa Regev** gồm ba thuật toán.

1. Sinh khóa: rút $s \in \mathbb{Z}_q^n$ và $A \in \mathbb{Z}_q^{n \times m}$ theo phân phối đều và $e \in \mathbb{Z}^m$ theo $\chi^m$, và đặt $b = sA + e \bmod q$. Khóa công khai là $(A, b)$ và khóa bí mật là $s$.
2. Mã hóa một bit $\mu \in \{0, 1\}$: rút $x \in \{0, 1\}^m$ theo phân phối đều và trả về bản mã $(u, v)$ với $u = A x^{T} \bmod q$, một cột gồm $n$ phần tử, và $v = \langle b, x \rangle + \mu \frac{q-1}{2} \bmod q$.
3. Giải mã $(u, v)$: tính $c = v - \langle s, u \rangle \bmod q$, lấy trong khoảng $-\frac{q-1}{2} \le c \le \frac{q-1}{2}$. Trả về $0$ nếu $\lvert c \rvert < \frac q4$, và $1$ trong trường hợp còn lại.
:::

Bản mã là một tổng tập con ngẫu nhiên của các mẫu trong khóa công khai. Vectơ $u$ là tổng của các cột $a_j$ với $x_j = 1$, và $v$ là tổng của các $b_j$ tương ứng, cộng với thông điệp. Phép giải mã đúng vì
$$ c \equiv \langle b, x \rangle + \mu \tfrac{q-1}{2} - \langle s, A x^{T} \rangle = \langle e, x \rangle + \mu \tfrac{q-1}{2} \pmod q . $$ {#eq:latw-regev-dec}
Số hạng $E = \langle e, x \rangle$, một tổng của không quá $m$ lỗi nhỏ, là nhiễu. Nếu nhiễu nhỏ thì $c$ gần $0$ khi $\mu = 0$ và gần $\pm\frac q2$ khi $\mu = 1$.

::: proposition prop:latw-regev-correct (Giải mã đúng)
Nếu $\lvert E \rvert < \frac q4 - \frac12$ thì phép giải mã trả về $\mu$. Nói riêng, nếu mọi lỗi nằm trong $\{-1, 0, 1\}$ và $m < \frac q4 - \frac12$ thì lược đồ luôn giải mã đúng.
:::

Chứng minh là @exr:latw-regev-correct. Cận này gần như sát. Với $q = 521$ và $E = -130$, bản mã của $1$ cho $c = 260 - 130 = 130$, và $4 \cdot 130 = 520 < 521$, nên phép giải mã trả về $0$. Vì $\frac{521}{4} - \frac12 = 129.75$, nhiễu $\lvert E \rvert = 129$ luôn an toàn.

::: example ex:latw-regev-small (Một bit với n = 2)
Lấy $n = 2$, $q = 29$, $m = 4$ và $s = (5, 11)$. Cho các cột của $A$ là $(3, 14)$, $(20, 7)$, $(9, 25)$, $(16, 2)$ và các lỗi $e = (1, -1, 0, 1)$. Khi đó $sA = (24, 3, 1, 15)$ và $b = (25, 2, 1, 16)$.

Để mã hóa $\mu = 1$ với $x = (1, 0, 1, 1)$: $u = (3 + 9 + 16, 14 + 25 + 2) = (28, 12)$ theo môđun $29$, và $v = 25 + 1 + 16 + 14 = 56 \equiv 27$. Để giải mã, $\langle s, u \rangle = 140 + 132 = 272 \equiv 11$, nên $c = 27 - 11 = 16$, tức là $-13$ trong khoảng từ $-14$ đến $14$. Vì $\lvert -13 \rvert \ge \frac{29}{4}$, đầu ra là $1$. Nhiễu là $E = 1 + 0 + 1 = 2$, nhỏ hơn $\frac{29}{4} - \frac12 = 6.75$. Với $\mu = 0$, cùng $x$ đó cho $v = 13$ và $c = 2$.
:::

::: algorithm alg:latw-regev (Mã hóa và giải mã một bit)
1. đầu vào: khóa công khai $(A, b)$, một bit $\mu$, và để giải mã, bí mật $s$
2. rút $x \in \{0, 1\}^m$ theo phân phối đều
3. $u := \sum_{j : x_j = 1} a_j \bmod q$ và $v := \sum_{j : x_j = 1} b_j + \mu \frac{q-1}{2} \bmod q$
4. để giải mã $(u, v)$: $c := v - \langle s, u \rangle \bmod q$, đưa về $[-\frac{q-1}{2}, \frac{q-1}{2}]$
5. trả về $0$ nếu $4 \lvert c \rvert < q$, và $1$ trong trường hợp còn lại
:::

```go file=examples/C9/lattices/regev.go region=regev
// RegevGen draws a secret s, a matrix A and errors e in {-1, 0, 1}, and
// returns the public key (A, b = sA + e) and the secret s.
func RegevGen(rng *rand.Rand, n, m int, q int64) (RegevKey, []int64) {
    s := make([]int64, n)
    for i := range s {
        s[i] = rng.Int64N(q)
    }
    a := make([][]int64, n)
    for i := range a {
        a[i] = make([]int64, m)
        for j := range a[i] {
            a[i][j] = rng.Int64N(q)
        }
    }
    b := make([]int64, m)
    for j := range b {
        sum := rng.Int64N(3) - 1 // the error e_j
        for i := range s {
            sum += s[i] * a[i][j]
        }
        b[j] = mod(sum, q)
    }
    return RegevKey{Q: q, A: a, B: b}, s
}

// RegevEnc encrypts the bit mu. It draws x in {0, 1}^m and returns
// u = Ax and v = <b, x> + mu (q-1)/2, modulo q.
func RegevEnc(rng *rand.Rand, pk RegevKey, mu int64) ([]int64, int64) {
    u := make([]int64, len(pk.A))
    v := mu * (pk.Q - 1) / 2
    for j := range pk.B {
        if rng.IntN(2) == 0 {
            continue
        }
        for i := range u {
            u[i] += pk.A[i][j]
        }
        v += pk.B[j]
    }
    for i := range u {
        u[i] = mod(u[i], pk.Q)
    }
    return u, mod(v, pk.Q)
}

// RegevValue returns c = v - <s, u> modulo q, in the range from -(q-1)/2
// to (q-1)/2.
func RegevValue(s []int64, q int64, u []int64, v int64) int64 {
    c := v
    for i := range s {
        c -= s[i] * u[i]
    }
    c = mod(c, q)
    if c > q/2 {
        c -= q
    }
    return c
}

// RegevDec returns 0 when |c| < q/4 and 1 otherwise.
func RegevDec(s []int64, q int64, u []int64, v int64) int64 {
    c := RegevValue(s, q, u, v)
    if 4*max(c, -c) < q {
        return 0
    }
    return 1
}
```

Phép kiểm thử Go chạy lược đồ với $n = 4$, $m = 80$, $q = 521$ và các lỗi phân phối đều trên $\{-1, 0, 1\}$, với 10000 khóa mới và các bit ngẫu nhiên. Vì $80 < 129.75$, @prop:latw-regev-correct bảo đảm rằng mọi lần giải mã đều đúng, và cả 10000 lần đều đúng. Nhiễu $E$ có trung bình $0$ và phương sai $80 \cdot \frac13$, nên độ lệch chuẩn của nó là $5.16$. Giá trị $\lvert E \rvert$ lớn nhất trong 10000 lần chạy là $25$, một lần rút lớn bất thường, ở mức $4.8$ độ lệch chuẩn; các hạt giống khác cho từ $18$ đến $23$. @fig:latw-regev cho thấy các giá trị của $c$.

::: figure fig:latw-regev {fig=c9-latw-regev width=0.86}
Giá trị $c$ của @eq:latw-regev-dec trong 10000 lần chạy lược đồ với $n = 4$, $m = 80$ và $q = 521$. Các lần chạy với $\mu = 0$ (màu mực) tụ lại gần $0$, và các lần chạy với $\mu = 1$ (màu nhấn) tụ lại gần $\pm 260$. Các đường đứt nét tại $\pm\frac{q}{4} = \pm 130.25$ tách hai câu trả lời, và không lần chạy nào đến gần chúng.
:::

## Bổ đề băm phần dư

Vì sao bản mã che giấu được $\mu$? Tạm giả sử $b$ có phân phối đều, không phải là một vectơ LWE. Khi đó ma trận $A'$ cỡ $(n + 1) \times m$ gồm các hàng của $A$ và hàng $b$ có phân phối đều, và $(u, v - \mu\frac{q-1}{2}) = A' x^{T}$ là một tổng tập con ngẫu nhiên của các cột của nó. Một bổ đề đếm nói rằng một tổng như vậy gần với phân phối đều khi $2^m$ lớn hơn nhiều so với $q^{n+1}$.

Một họ $\mathcal{H}$ các hàm từ một tập hữu hạn $X$ vào một tập hữu hạn $Y$ là phổ dụng nếu $\Pr_h[h(x) = h(x')] \le 1/\lvert Y \rvert$ với mọi $x \ne x'$ trong $X$, trong đó $h$ có phân phối đều trên $\mathcal{H}$.

::: lemma lem:latw-leftover-hash (Bổ đề băm phần dư)
Cho $\mathcal{H}$ là một họ phổ dụng các hàm từ $X$ vào $Y$. Cho $h$ có phân phối đều trên $\mathcal{H}$, $x$ có phân phối đều trên $X$, và $y$ có phân phối đều trên $Y$, tất cả độc lập với nhau. Khi đó
$$ \Delta\bigl( (h, h(x)), (h, y) \bigr) \le \frac12 \sqrt{\frac{\lvert Y \rvert}{\lvert X \rvert}} . $$
:::

::: proof
Gọi $P$ là phân phối của $(h, h(x))$ trên $\mathcal{H} \times Y$, và gọi $U$ là phân phối đều trên tập đó, với $U(h, y) = 1/K$ cho $K = \lvert \mathcal{H} \rvert \lvert Y \rvert$. Xác suất va chạm $\sum P(h, y)^2$ là xác suất để hai bản sao độc lập $(h, h(x))$ và $(h', h'(x'))$ trùng nhau. Chúng trùng nhau khi $h = h'$, biến cố có xác suất $1/\lvert \mathcal{H} \rvert$, và $h(x) = h(x')$. Biến cố thứ hai có xác suất không quá $\Pr[x = x'] + \Pr[h(x) = h(x') \mid x \ne x'] \le \frac{1}{\lvert X \rvert} + \frac{1}{\lvert Y \rvert}$. Vậy
$$ \sum (P - U)^2 = \sum P^2 - \frac2K \sum P + \frac1K = \sum P^2 - \frac1K \le \frac{1}{\lvert \mathcal{H} \rvert} \Bigl( \frac{1}{\lvert X \rvert} + \frac{1}{\lvert Y \rvert} \Bigr) - \frac{1}{\lvert \mathcal{H} \rvert \lvert Y \rvert} = \frac{1}{\lvert \mathcal{H} \rvert \lvert X \rvert} . $$
Tổng $\sum \lvert P - U \rvert$ có $K$ số hạng, nên theo bất đẳng thức Cauchy-Schwarz, tổng này không quá $\sqrt{K} \sqrt{\sum (P - U)^2} \le \sqrt{\lvert Y \rvert / \lvert X \rvert}$. Một nửa của tổng là $\Delta$.
:::

**Bổ đề băm phần dư** áp dụng cho các ánh xạ $h_{A'}(x) = A' x^{T} \bmod q$ từ $X = \{0, 1\}^m$ vào $Y = \mathbb{Z}_q^{n+1}$, với $A'$ phân phối đều. Họ này phổ dụng với mọi $q$. Với $x \ne x'$, hiệu $z = x - x'$ có một phần tử $z_j = \pm 1$, và $A' z^{T}$ là cột $\pm a'_j$ cộng với một tổng không phụ thuộc vào $a'_j$. Vậy $A' z^{T}$ có phân phối đều, và nó bằng $0$ với xác suất $q^{-(n+1)}$. Bổ đề cho
$$ \Delta\bigl( (A', A' x^{T}), (A', y) \bigr) \le \delta, \qquad \delta = \frac12 \sqrt{\frac{q^{n+1}}{2^m}} . $$ {#eq:latw-leftover}
Với $n = 4$, $q = 521$ và $m = 80$, ta được $\delta = \frac12 \sqrt{521^5 / 2^{80}} = 2.82 \cdot 10^{-6}$. Với $n = 4$, $q = 97$ và $m = 20$, lược đồ vẫn giải mã đúng, vì $20 < \frac{97}{4} - \frac12 = 23.75$, nhưng cận là $45.3$ và không nói được gì. Bổ đề đòi $m > (n + 1) \log_2 q$, và lớn hơn nhiều nếu muốn $\delta$ nhỏ.

## Độ an toàn

Kẻ tấn công thấy khóa công khai và một bản mã, và cố phân biệt một bản mã của $0$ với một bản mã của $1$. Lợi thế của nó, theo dạng của @def:secd-distinguisher, là
$$ \operatorname{Adv}(\mathcal{A}) = \bigl\lvert \Pr[\mathcal{A}(A, b, u, v) = 1 \mid \mu = 0] - \Pr[\mathcal{A}(A, b, u, v) = 1 \mid \mu = 1] \bigr\rvert . $$
Mục 5.1 của cuốn sách này gọi một lược đồ là an toàn trước tấn công chọn bản rõ khi mọi kẻ tấn công hiệu quả có lợi thế không đáng kể theo nghĩa này, với các thông điệp mà nó có thể tự chọn. Với một bit, các thông điệp duy nhất là $0$ và $1$, nên định nghĩa ở trên là tất cả những gì cần xét.

::: theorem thm:latw-regev-secure (Lược đồ của Regev che giấu bit)
Với mọi kẻ tấn công $\mathcal{A}$, có các thuật toán $\mathcal{B}_0$ và $\mathcal{B}_1$ cho bài toán quyết định LWE với các tham số $n$, $q$, $\chi$, $m$, mỗi thuật toán chạy $\mathcal{A}$ một lần và làm thêm $O(nm)$ phép toán theo môđun $q$, sao cho
$$ \operatorname{Adv}(\mathcal{A}) \le \operatorname{Adv}(\mathcal{B}_0) + \operatorname{Adv}(\mathcal{B}_1) + 2\delta , $$
với $\delta$ lấy từ @eq:latw-leftover. Vậy nếu bài toán quyết định LWE khó và $m \ge (n+1) \log_2 q + \omega(\log n)$ thì lược đồ che giấu được bit.
:::

::: proof
Cố định $\mu \in \{0, 1\}$ và xét ba thế giới, mỗi thế giới là một phân phối của $(A, b, u, v)$.

- $H_\mu^0$: thế giới thật. Vectơ $b = sA + e$ là một vectơ LWE, và $(u, v)$ là bản mã của $\mu$.
- $H_\mu^1$: như trên, nhưng $b$ có phân phối đều trên $\mathbb{Z}_q^m$.
- $H^2$: $A$, $b$, $u$ và $v$ đều có phân phối đều và độc lập với nhau. Thế giới này không phụ thuộc vào $\mu$.

Gọi $p_\mu^i$ là xác suất để $\mathcal{A}$ trả lời $1$ trong $H_\mu^i$, và $p^2$ là xác suất đó trong $H^2$.

Từ $H_\mu^0$ sang $H_\mu^1$. Thuật toán $\mathcal{B}_\mu$ nhận $(A, b)$, rút $x$, tính $u = Ax^{T}$ và $v = \langle b, x \rangle + \mu \frac{q-1}{2}$, và trả về câu trả lời của $\mathcal{A}$ trên $(A, b, u, v)$. Nếu $(A, b)$ là một đầu vào LWE thì $\mathcal{A}$ thấy $H_\mu^0$. Nếu $b$ có phân phối đều thì nó thấy $H_\mu^1$. Vậy $\lvert p_\mu^0 - p_\mu^1 \rvert = \operatorname{Adv}(\mathcal{B}_\mu)$.

Từ $H_\mu^1$ sang $H^2$. Trong $H_\mu^1$, ma trận $A'$ gồm các hàng của $A$ và hàng $b$ có phân phối đều, và $(A, b, u, v) = f_\mu(A', A' x^{T})$, trong đó $f_\mu$ cộng $\mu \frac{q-1}{2}$ vào phần tử cuối cùng của phần thứ hai. Trong $H^2$, phân phối là phân phối của $f_\mu(A', y)$ với $y$ phân phối đều, vì một $y$ phân phối đều vẫn có phân phối đều sau phép dời. Theo @prop:secd-tv-map và @eq:latw-leftover, hai phân phối cách nhau không quá $\delta$, và theo @prop:secd-tv-optimal, $\lvert p_\mu^1 - p^2 \rvert \le \delta$.

Vậy $\lvert p_\mu^0 - p^2 \rvert \le \operatorname{Adv}(\mathcal{B}_\mu) + \delta$ với mỗi $\mu$, và $\operatorname{Adv}(\mathcal{A}) = \lvert p_0^0 - p_1^0 \rvert \le \lvert p_0^0 - p^2 \rvert + \lvert p^2 - p_1^0 \rvert$ cho ta cận. Nếu $m \ge (n + 1) \log_2 q + \omega(\log n)$ thì $\delta = \frac12 2^{-(m - (n+1)\log_2 q)/2}$ là không đáng kể, theo @def:secd-negligible.
:::

Chứng minh là một bước chuyển trò chơi theo nghĩa của Chương 1: một bước dùng một giả thiết tính toán, bước kia dùng một bổ đề thống kê. Chứng minh không dùng đến hình dạng của $\chi$. Mọi phân phối làm cho bài toán quyết định LWE khó đều dùng được, và độ lớn của $\chi$ chỉ xuất hiện qua @prop:latw-regev-correct.

Lược đồ còn xa mới dùng được trong thực tế. Một khóa công khai chứa $(n + 1) m$ số theo môđun $q$, và mỗi bit của thông điệp tốn một bản mã gồm $n + 1$ số. Với một ma trận các bí mật, một khóa công khai mã hóa được nhiều bit cùng lúc, và @exr:latw-many-bits làm chi tiết điều này. Các lược đồ đang được dùng còn đi xa hơn và thay $\mathbb{Z}_q^n$ bằng một vành đa thức, làm cho các khóa nhỏ đi một thừa số gần bằng $n$.

::: pitfall pit:latw-regev-malleable (Che giấu không giống với toàn vẹn)
Lược đồ dễ uốn. Bất kỳ ai cộng $\frac{q-1}{2}$ vào $v$ đều biến một bản mã của $\mu$ thành một bản mã của $1 - \mu$, với thêm tối đa một đơn vị nhiễu, mà không cần biết $\mu$. @thm:latw-regev-secure không nói gì về những thay đổi như vậy. Một kẻ tấn công có thể đòi giải mã thì phá được lược đồ ngay lập tức, nên các lược đồ đang được dùng thêm một phép biến đổi kiểm tra bản mã.
:::

::: check chk:latw-regev
1. Trong @ex:latw-regev-small, mã hóa $\mu = 1$ với $x = (0, 1, 0, 0)$ và giải mã bản mã đó.
2. Điều gì hỏng trong chứng minh của @thm:latw-regev-secure nếu $m < n \log_2 q$?
3. Vì sao bit $1$ được mã thành $\frac{q-1}{2}$ chứ không thành $1$?
:::
