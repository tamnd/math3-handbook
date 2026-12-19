---
title: Tính đếm được của các số đại số và định lý Liouville
source: content/A5-galois-theory/11-algebraic-closure/03-aclo-countable.md
source_hash: "dcdc597d"
translator: agent
reviewed_by: ""
---

Mọi số phức có phải đều là số đại số không? Năm 1874, Cantor trả lời bằng cách đếm: các số đại số có thể liệt kê được, còn các số thực thì không. Ba mươi năm trước đó, Liouville đã tìm ra những số tường minh không phải là số đại số, bằng cách chỉ ra rằng các phân số tiến tới chúng quá nhanh. Mục này đưa ra cả hai lập luận.

## Đếm các số đại số

::: definition def:aclo-transcendental (Số siêu việt)
Một số phức là một **số siêu việt** khi nó không đại số trên $\mathbb{Q}$, tức là khi nó không là nghiệm của đa thức khác không nào với hệ số hữu tỉ.
:::

Đây là trường hợp $K = \mathbb{Q}$, $L = \mathbb{C}$ của một [[transcendental-element|phần tử siêu việt]] (@def:fext-algebraic). Các số siêu việt phức tạo thành tập $\mathbb{C} \setminus \overline{\mathbb{Q}}$.

::: proposition prop:aclo-countable (Các số đại số đếm được)
Trường $\overline{\mathbb{Q}}$ đếm được. Vậy tập các số siêu việt thực không đếm được, và nói riêng, nó khác rỗng.
:::

::: proof
Bằng cách khử mẫu, mọi số đại số là một nghiệm của một đa thức khác không với hệ số nguyên. Tập $\mathbb{Z}[x]$ đếm được (@ex:card-polynomials). Một đa thức khác không bậc $n$ có không quá $n$ nghiệm trong $\mathbb{C}$. Vậy $\overline{\mathbb{Q}}$ là một hợp của đếm được tập hữu hạn, và nó đếm được theo @prop:card-countable-union.

Tập $\mathbb{R}$ không đếm được (@ex:card-reals-uncountable), và nó là hợp của $\mathbb{R} \cap \overline{\mathbb{Q}}$ và các số siêu việt thực. Nếu cả hai tập đều đếm được thì $\mathbb{R}$ sẽ đếm được. Vậy các số siêu việt thực tạo thành một tập không đếm được.
:::

Chứng minh này là một chứng minh tồn tại. Nó không gọi tên một số siêu việt nào. Có thể biến nó thành một phép dựng. Độ cao của một đa thức nguyên là giá trị tuyệt đối lớn nhất của một hệ số. Liệt kê các số đại số thực theo độ cao của các đa thức của chúng, rồi dựng một số thực khác số thứ $k$ ở chữ số thập phân thứ $k$, như trong lập luận đường chéo của Cantor (@thm:cantor-diagonal). Danh sách này thực hiện được, nhờ thuật toán sau.

::: algorithm alg:aclo-enumerate (Liệt kê các số đại số thực)
1. với $h = 1, 2, 3, \dots$:
2. | với mỗi đa thức $f$ có hệ số nguyên, bậc từ 1 đến $h$, và mọi hệ số trong $\{-h, \dots, h\}$:
3. | | tìm các nghiệm thực của $f$, bằng phép chia đôi giữa các nghiệm của $f'$
4. | xuất các nghiệm thực tìm được ở giai đoạn $h$ mà chưa được xuất trước đó, theo thứ tự tăng dần
:::

Mỗi số đại số thực là một nghiệm của một đa thức nguyên nào đó, đa thức này xuất hiện ở một giai đoạn $h$ không nhỏ hơn bậc của nó và hệ số lớn nhất của nó. Mỗi giai đoạn là hữu hạn. Giai đoạn 1 xuất $-1, 0, 1$. Giai đoạn 2 thêm 28 số, chẳng hạn $\pm 1/2$, $\pm \sqrt 2$ và tỉ lệ vàng $(1 + \sqrt 5)/2$. Gói `transcend` chạy các giai đoạn bằng `AlgebraicPoints`.

```go file=examples/A5/transcend/transcend.go region=enumerate
// Polys returns the integer polynomials of degree 1 to d and height at most
// h whose leading coefficient is positive. A polynomial and its negative
// have the same roots, so this list has all the roots.
func Polys(d, h int) []Poly {
    var out []Poly
    for deg := 1; deg <= d; deg++ {
        f := make(Poly, deg+1)
        var fill func(i int)
        fill = func(i int) {
            if i == deg {
                for a := 1; a <= h; a++ {
                    f[deg] = a
                    out = append(out, append(Poly(nil), f...))
                }
                return
            }
            for a := -h; a <= h; a++ {
                f[i] = a
                fill(i + 1)
            }
        }
        fill(0)
    }
    return out
}

// RealRoots returns the real roots of f, each once and in increasing
// order. The roots of the derivative cut the line into intervals on which
// f is monotone, and each interval where f changes sign holds one root,
// found by bisection.
func RealRoots(f Poly) []float64 {
    c := make([]float64, f.Degree()+1)
    for i := range c {
        c[i] = float64(f[i])
    }
    return realRoots(c)
}

// AlgebraicPoints returns the distinct real roots of the polynomials of
// degree at most d and height at most h, in increasing order. These are the
// real roots of the integer polynomials of degree at most d and height at most h.
func AlgebraicPoints(d, h int) []float64 {
    var all []float64
    for _, f := range Polys(d, h) {
        all = append(all, RealRoots(f)...)
    }
    return dedup(all)
}
```

Số lượng tăng rất nhanh. Các đa thức bậc không quá 2 với hệ số trong $\{-1, 0, 1\}$ có 7 nghiệm thực phân biệt, $0$, $\pm 1$, $\pm\varphi$ và $\pm 1/\varphi$ với $\varphi = (1 + \sqrt 5)/2$. Với bậc không quá 3 và hệ số trong $\{-2, \dots, 2\}$, có 187 nghiệm, là các điểm của @fig:aclo-opening.

@fig:aclo-diagonal chạy phép dựng đường chéo trên tám số đầu tiên của danh sách nằm giữa 0 và 1.

::: figure fig:aclo-diagonal {fig=a5-aclo-diagonal width=0.95}
Tám số đại số đầu tiên giữa 0 và 1 theo thứ tự của @alg:aclo-enumerate, với tám chữ số thập phân đầu tiên của chúng. Các chữ số trên đường chéo được đóng khung. Số bên dưới đường kẻ thay mỗi chữ số đường chéo $a$ bằng $a + 1$ khi $a \leq 7$ và bằng 1 khi $a \geq 8$. Vậy nó khác số thứ $k$ ở chữ số thứ $k$, và nó không có chữ số 0 hay 9. Chạy dọc toàn bộ danh sách, phép dựng cho một số giữa 0 và 1 không có mặt ở vị trí nào của danh sách, nên nó siêu việt.
:::

## Định lý Liouville

Một số vô tỉ $\alpha$ có thể được xấp xỉ bởi các phân số $p/q$ gần bao nhiêu tùy ý. Câu hỏi là một phân số với mẫu $q$ có thể đến gần tới mức nào. Với $\sqrt 2$, câu trả lời là “không gần hơn khoảng $0.34/q^2$, và chứng minh được là không gần hơn $0.26/q^2$”. Lý do là đại số: $p^2 - 2q^2$ là một số nguyên khác không, nên giá trị tuyệt đối của nó ít nhất là 1.

::: example ex:aclo-sqrt2 (Các phân số tiến tới căn bậc hai của 2 tốt đến mức nào)
Cho $p/q$ là một phân số với $|\sqrt 2 - p/q| < 1$. Khi đó
$$ \Big|\sqrt 2 - \frac pq\Big| = \frac{|2q^2 - p^2|}{q^2\,|\sqrt 2 + p/q|} \geq \frac{1}{q^2(2\sqrt 2 + 1)} \approx \frac{0.261}{q^2} . $$
Các phân số tốt nhất là các giản phân $1/1$, $3/2$, $7/5$, $17/12$, $41/29$, $99/70$ của liên phân số của $\sqrt 2$. Các giá trị của $q^2|\sqrt 2 - p/q|$ với chúng là $0.414$, $0.343$, $0.355$, $0.353$, $0.3536$ và $0.3535$. Chúng tiến tới $1/(2\sqrt 2) \approx 0.3536$, và giá trị nhỏ nhất trong số đó, $6 - 4\sqrt 2 \approx 0.343$ tại $q = 2$, nằm trên cận $0.261$.
:::

Liouville thấy rằng cùng lập luận đó đúng với mọi số đại số, với $q^2$ được thay bằng $q^d$ cho một số đại số bậc $d$.

::: theorem thm:aclo-liouville (Định lý Liouville)
Cho $\alpha$ là một số đại số thực có bậc $d \geq 1$. Khi đó có một hằng số $c > 0$ sao cho
$$ \Big|\alpha - \frac pq\Big| \geq \frac{c}{q^d} $$
với mọi số nguyên $p$ và $q \geq 1$ với $p/q \neq \alpha$.
:::

::: proof
Cho $f \in \mathbb{Z}[x]$ là đa thức tối tiểu của $\alpha$ nhân với một mẫu số chung của các hệ số của nó. Nó có bậc $d$ và nó bất khả quy trên $\mathbb{Q}$. Nghiệm hữu tỉ duy nhất của nó là $\alpha$ khi $d = 1$, và nó không có nghiệm hữu tỉ khi $d \geq 2$.

Cho $M$ là giá trị lớn nhất của $|f'|$ trên đoạn $[\alpha - 1, \alpha + 1]$. Nó dương, vì $f'$ là một đa thức khác không. Đặt $c = \min(1, 1/M)$, và cho $p/q \neq \alpha$ với $q \geq 1$.

Nếu $|\alpha - p/q| \geq 1$ thì $|\alpha - p/q| \geq 1 \geq c/q^d$. Nếu không thì $p/q$ nằm trong đoạn đó. Khi đó $f(p/q) \neq 0$, và $q^d f(p/q)$ là một số nguyên, vì mỗi số hạng $a_i p^i q^{d-i}$ là số nguyên. Vậy $|f(p/q)| \geq 1/q^d$. Theo định lý giá trị trung bình, có một $\xi$ nằm giữa $\alpha$ và $p/q$ với
$$ \frac{1}{q^d} \leq |f(p/q)| = |f(p/q) - f(\alpha)| = |f'(\xi)|\,\Big|\frac pq - \alpha\Big| \leq M\,\Big|\alpha - \frac pq\Big| . $$
Vậy $|\alpha - p/q| \geq 1/(Mq^d) \geq c/q^d$.
:::

Với $\alpha = \sqrt 2$, chứng minh dùng $f = x^2 - 2$ và $M = 2(\sqrt 2 + 1)$, nên $c = 1/(2\sqrt 2 + 2) \approx 0.207$. Lập luận trực tiếp của @ex:aclo-sqrt2 cho hằng số tốt hơn là $0.261$. Định lý không cố tìm hằng số tốt nhất. Điều quan trọng là số mũ $d$.

## Các số Liouville

::: definition def:aclo-liouville (Số Liouville)
Một số thực $x$ là một **số Liouville** khi với mọi $n \geq 1$ có các số nguyên $p$ và $q \geq 2$ với
$$ 0 < \Big|x - \frac pq\Big| < \frac{1}{q^n} . $$
:::

::: corollary cor:aclo-liouville-transcendental (Các số Liouville là siêu việt)
Mọi số Liouville đều siêu việt.
:::

::: proof
Giả sử $x$ là một số Liouville và là số đại số bậc $d$. Cho $c$ là hằng số của @thm:aclo-liouville, và chọn $n > d$ với $2^{n-d} > 1/c$. Lấy $p$ và $q \geq 2$ với $0 < |x - p/q| < 1/q^n$. Khi đó $p/q \neq x$, và
$$ \frac{c}{q^d} \leq \Big|x - \frac pq\Big| < \frac{1}{q^n} = \frac{1}{q^d\,q^{n-d}} \leq \frac{1}{q^d\,2^{n-d}} < \frac{c}{q^d} . $$
Đây là một mâu thuẫn.
:::

::: example ex:aclo-liouville-constant (Số của Liouville)
Đặt
$$ L = \sum_{k=1}^{\infty} 10^{-k!} = 0.110001000000000000000001000\dots $$
với chữ số 1 ở các vị trí $1, 2, 6, 24, 120, \dots$ và chữ số 0 ở mọi vị trí khác. Cho $p_n/q_n$ là tổng riêng đến $k = n$, nên $q_n = 10^{n!}$. Với $n = 3$, đó là $p_3/q_3 = 110001/10^6$. Phần còn lại của chuỗi bắt đầu ở vị trí $(n + 1)!$, nên
$$ 0 < L - \frac{p_n}{q_n} < 2 \cdot 10^{-(n+1)!} = \frac{2}{q_n^{\,n+1}} . $$
Cho trước $m$, lấy $n \geq m$. Vì $q_n \geq 10$, ta được $2/q_n^{n+1} < 1/q_n^n \leq 1/q_n^m$. Vậy $L$ là một số Liouville, và nó siêu việt theo @cor:aclo-liouville-transcendental.
:::

Có thể đọc ra ngay độ lớn của sai số. Số $q_n^d\,|L - p_n/q_n|$ vào khoảng $10^{d \cdot n! - (n+1)!}$. Với $n = 3$, các số mũ là $-12$, $-6$ và $0$ với $d = 2, 3, 4$. Vậy $q_3^3|L - p_3/q_3| \approx 10^{-6}$, và khi $n$ tăng, $q_n^3|L - p_n/q_n|$ tiến tới 0. Vậy nó xuống dưới hằng số $c$ của mọi số vô tỉ bậc ba. Với mỗi $d$, số mũ tiến tới $-\infty$ khi $n$ tăng, và đó là lý do không bậc $d$ nào là khả dĩ (@fig:aclo-liouville).

::: algorithm alg:aclo-liouville (Các tổng riêng của số của Liouville và sai số của chúng)
1. $q \gets 10^{n!}$, và $p \gets \sum_{k=1}^{n} 10^{n! - k!}$, để $p/q = \sum_{k=1}^{n} 10^{-k!}$
2. trả về $p$, $q$ và số mũ $d \cdot n! - (n+1)!$, là logarit cơ số 10 của $q^d|L - p/q|$ sai khác một thừa số nhỏ hơn 2
:::

```go file=examples/A5/transcend/transcend.go region=liouville
// LiouvillePartial returns p and q = 10^(n!) with p/q the sum of 10^(-k!)
// for k = 1 to n, the n-th partial sum of Liouville's number.
func LiouvillePartial(n int) (p, q *big.Int) {
    ten := big.NewInt(10)
    q = new(big.Int).Exp(ten, big.NewInt(int64(factorial(n))), nil)
    p = new(big.Int)
    for k := 1; k <= n; k++ {
        e := factorial(n) - factorial(k)
        p.Add(p, new(big.Int).Exp(ten, big.NewInt(int64(e)), nil))
    }
    return p, q
}

// LogScaledError returns log10 of q^d |x - p/q| for the n-th partial sum
// p/q of Liouville's number x. The tail x - p/q is the sum of 10^(-k!) for
// k > n; the terms after the first change the logarithm by less than
// 10^(-(n+2)! + (n+1)!), so the first term gives the value.
func LogScaledError(n, d int) float64 {
    return float64(d*factorial(n) - factorial(n+1))
}
```

::: figure fig:aclo-liouville {fig=a5-aclo-liouville width=0.9}
Các tổng riêng $p_n/q_n$ của số của Liouville với $n = 1, \dots, 4$. Trục hoành là $\log_{10} q_n = n!$, và trục tung là $-\log_{10}|L - p_n/q_n|$, vào khoảng $(n+1)!$. Các đường thẳng có hệ số góc $d = 2, 3, 4$, dịch xuống một khoảng $\log_{10}$ của hằng số $c$, là các giới hạn mà định lý Liouville cho phép đối với một số đại số bậc $d$. Độ cao $(n+1)! - d \cdot n!$ của một điểm phía trên đường thẳng có hệ số góc $d$ tiến tới vô cùng, và điểm ứng với $n = 4$ nằm phía trên cả ba đường thẳng.
:::

::: pitfall pit:aclo-not-liouville (Phần lớn các số siêu việt không phải là số Liouville)
Định lý Liouville cho một phép thử chứng minh được tính siêu việt cho ít số. Các số Liouville không đếm được, nhưng chúng có độ dài bằng không trên đường thẳng thực, trong khi các số siêu việt lấp đầy gần như toàn bộ đường thẳng đó. Các số $e$ và $\pi$ không phải là số Liouville, và tính siêu việt của chúng cần các phương pháp khác.
:::

## Các số e và pi

Năm 1873, Hermite chứng minh $e$ siêu việt [@hermite1873], và năm 1882, Lindemann chứng minh $\pi$ siêu việt [@lindemann1882]. Cả hai chứng minh đều dùng tích phân của các đa thức nhân với $e^{-x}$. Ta phát biểu các kết quả mà không chứng minh. S16 đã dùng kết quả thứ hai để chỉ ra rằng không thể cầu phương hình tròn (@thm:cns-lindemann).

::: proposition prop:aclo-hermite-lindemann (Hermite và Lindemann) {lean="none: the proofs of Hermite and Lindemann are quoted for their consequences, and they need analysis beyond this volume"}
Các số $e$ và $\pi$ siêu việt. Tổng quát hơn, nếu $\alpha \neq 0$ là số đại số thì $e^\alpha$ siêu việt.
:::

Câu thứ hai cho câu thứ nhất: lấy $\alpha = 1$. Với $\pi$, lấy $\alpha = i\pi$: khi đó $e^{i\pi} = -1$ là số đại số, nên $i\pi$ không phải là số đại số, và $\pi$ cũng vậy, vì $i$ là số đại số. Cùng phát biểu đó chỉ ra rằng $\ln 2$ siêu việt, vì $e^{\ln 2} = 2$, và $\sin 1$ cũng siêu việt, theo @exr:aclo-sin-one.

::: check chk:aclo-countable
1. Giai đoạn 2 của @alg:aclo-enumerate xuất những số nào giữa 0 và 1? Với mỗi số, hãy đưa ra một đa thức bậc không quá 2 với hệ số trong $\{-2, \dots, 2\}$ nhận nó làm nghiệm.
2. Tìm hằng số $c$ của chứng minh @thm:aclo-liouville với $\alpha = 1/2$, và kiểm tra bất đẳng thức với $p/q = 1/3$.
3. Viết 30 chữ số đầu tiên của $L$, và tính số mũ $d \cdot n! - (n+1)!$ với $n = 4$ và $d = 4, 5$.
:::
