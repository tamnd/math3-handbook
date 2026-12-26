---
title: Xấp xỉ tốt nhất
source: content/T1-elementary-number-theory/07-continued-fractions/04-cfr-best.md
source_hash: "7ab740fa"
translator: agent
reviewed_by: ""
---

Các phân số có mẫu số nhỏ có thể xấp xỉ một số vô tỉ $x$ tốt đến mức nào? Mỗi $x$ nằm trong khoảng cách $1/(2q)$ tính từ một phân số $p/q$ nào đó, với mỗi $q$. Các phân số hội tụ làm tốt hơn nhiều, vì $|x - p_n/q_n| < 1/q_n^2$. Mục này chứng tỏ rằng chúng là các phân số tốt nhất trong tất cả.

## Phân số hội tụ là tốt nhất

Thước đo chất lượng là $|qx - p|$, tức sai số nhân với mẫu số.

::: definition def:cfr-best-approximation (Xấp xỉ tốt nhất)
Cho $x$ là số thực. Một phân số $p/q$ với $q \geq 1$ là một **xấp xỉ tốt nhất** của $x$ nếu $|q' x - p'| > |qx - p|$ với mọi phân số $p'/q' \neq p/q$ có $1 \leq q' \leq q$.
:::

::: lean def:cfr-best-approximation
:::

::: theorem thm:cfr-best-approximation (Phân số hội tụ là xấp xỉ tốt nhất)
Cho $x$ là số vô tỉ với các phân số hội tụ $p_n/q_n$, và cho $n \geq 0$. Nếu $1 \leq q < q_{n+1}$ và $p/q \neq p_n/q_n$, thì $|qx - p| > |q_n x - p_n|$. Vậy mỗi phân số hội tụ $p_n/q_n$ với $n \geq 1$ là một xấp xỉ tốt nhất của $x$, và đồng thời $|x - p/q| > |x - p_n/q_n|$ với mọi phân số khác có $q \leq q_n$.
:::

::: proof
Ma trận có các cột $(p_n, q_n)$ và $(p_{n+1}, q_{n+1})$ có định thức $\pm 1$, nên có các số nguyên $u$ và $v$ với $p = u p_n + v p_{n+1}$ và $q = u q_n + v q_{n+1}$. Nếu $v = 0$, thì $p/q = p_n/q_n$, trường hợp này bị loại. Nếu $u = 0$, thì $q = v q_{n+1} \geq q_{n+1}$, trường hợp này cũng bị loại. Ngoài ra, $u$ và $v$ trái dấu, vì $0 < q < q_{n+1}$. Theo @thm:cfr-error, $q_n x - p_n$ và $q_{n+1} x - p_{n+1}$ cũng trái dấu. Vậy hai số hạng của
$$
qx - p = u (q_n x - p_n) + v (q_{n+1} x - p_{n+1})
$$
cùng dấu, và $|qx - p| \geq |q_n x - p_n| + |q_{n+1} x - p_{n+1}| > |q_n x - p_n|$. Với các khẳng định cuối, cho $n \geq 1$, để $q_n < q_{n+1}$, rồi chia cho $q \leq q_n$.
:::

Chiều ngược lại cũng đúng: mọi xấp xỉ tốt nhất của $x$ đều là một phân số hội tụ (@exr:cfr-best-converse). @fig:cfr-lattice-sail cho ý nghĩa hình học. Số $|qx - p|/\sqrt{1 + x^2}$ là khoảng cách từ điểm lưới $(q, p)$ đến đường thẳng $p = xq$. Vậy các xấp xỉ tốt nhất là các điểm lưới đến gần đường thẳng hơn mọi điểm trước chúng.

::: figure fig:cfr-lattice-sail {fig=t1-cfr-lattice-sail width=0.6}
Các điểm lưới $(q, p)$ và đường thẳng $p = \sqrt 2\, q$. Bao lồi của các điểm nằm dưới đường thẳng (màu xanh) có các đỉnh tại $(1, 1)$, $(5, 7)$, $(29, 41), \dots$, các phân số hội tụ chẵn; bao lồi của các điểm nằm trên (màu xanh mòng két) có các đỉnh tại $(2, 3)$, $(12, 17), \dots$, các phân số hội tụ lẻ.
:::

## Dirichlet và Legendre

Nguyên lý chuồng bồ câu cho các phân số tốt với mọi số vô tỉ, không cần liên phân số.

::: proposition prop:cfr-dirichlet (Định lý xấp xỉ Dirichlet)
Cho $x$ là số vô tỉ và $N \geq 1$. Có các số nguyên $p$ và $q$ với $1 \leq q \leq N$ và $|qx - p| < 1/N$. Vậy có vô hạn phân số $p/q$ với $|x - p/q| < 1/q^2$.
:::

::: proof
$N + 1$ số $kx - \lfloor kx \rfloor$ với $k = 0, \dots, N$ nằm trong $[0, 1)$. Chia $[0, 1)$ thành $N$ khoảng $[j/N, (j + 1)/N)$. Theo nguyên lý chuồng bồ câu (@cor:card-pigeonhole), có hai trong các số đó, ứng với $k < l$, nằm trong cùng một khoảng. Khi đó $q = l - k$ và $p = \lfloor lx \rfloor - \lfloor kx \rfloor$ cho $|qx - p| < 1/N$, và $|x - p/q| < 1/(qN) \leq 1/q^2$. Vì $x$ vô tỉ, $|qx - p| > 0$. Lấy $N > 1/|qx - p|$ thì được một phân số mới, và cứ thế.
:::

::: lean prop:cfr-dirichlet
:::

Các phân số hội tụ cho cùng cận đó theo @thm:cfr-error. Một chiều ngược lại một phần cho phép quyết định một phân số cho trước có là phân số hội tụ hay không.

::: theorem thm:cfr-legendre-criterion (Tiêu chuẩn Legendre)
Cho $x$ là số vô tỉ. Nếu $q \geq 1$ và $|x - p/q| < 1/(2q^2)$, thì $p/q$ là một phân số hội tụ của $x$.
:::

::: proof
Ta có thể lấy $p/q$ tối giản, vì một $q$ nhỏ hơn vẫn giữ bất đẳng thức. Giả sử $p/q$ không là phân số hội tụ. Vì $q_0 = 1 \leq q$ và $q_n \to \infty$, có $n \geq 0$ với $q_n \leq q < q_{n+1}$. Theo @thm:cfr-best-approximation, $|q_n x - p_n| < |qx - p| < 1/(2q)$, nên $|x - p_n/q_n| < 1/(2 q q_n)$. Vì $p/q \neq p_n/q_n$, số nguyên $p q_n - p_n q$ khác 0, nên
$$
\frac{1}{q q_n} \leq \left| \frac{p}{q} - \frac{p_n}{q_n} \right| \leq \left| x - \frac{p}{q} \right| + \left| x - \frac{p_n}{q_n} \right| < \frac{1}{2q^2} + \frac{1}{2 q q_n} .
$$
Điều này cho $1/(2 q q_n) < 1/(2q^2)$, nên $q < q_n$, mâu thuẫn.
:::

::: lean thm:cfr-legendre-criterion
:::

Trong hai phân số hội tụ liên tiếp, ít nhất một phân số thỏa mãn $|x - p/q| < 1/(2q^2)$ (@exr:cfr-two-consecutive). Vậy tiêu chuẩn này bắt được vô hạn phân số hội tụ. Hurwitz tìm ra hằng số tốt nhất.

::: proposition prop:cfr-hurwitz (Định lý Hurwitz)
Mọi số vô tỉ $x$ có vô hạn phân số $p/q$ với $|x - p/q| < 1/(\sqrt 5\, q^2)$. Với $x = \varphi$, không thể thay hằng số $\sqrt 5$ bằng một hằng số lớn hơn.
:::

::: lean prop:cfr-hurwitz
:::

Đây là **định lý Hurwitz**, được Hurwitz chứng minh năm 1891 bằng các phân số Farey [@hurwitz1891]. Một chứng minh cho thấy trong mỗi ba phân số hội tụ liên tiếp có một phân số thỏa mãn cận này (@exr:cfr-hurwitz-proof). Với $\varphi$, các phân số hội tụ là $F_{n+2}/F_{n+1}$, và $F_{n+1}^2 |\varphi - F_{n+2}/F_{n+1}| \to 1/\sqrt 5$, nên không có hằng số lớn hơn nào dùng được.

## Số $\pi$ và lịch

Khai triển $\pi = [3; 7, 15, 1, 292, 1, 1, 1, 2, \dots]$ có các phân số hội tụ $3$, $\frac{22}{7}$, $\frac{333}{106}$, $\frac{355}{113}$, $\frac{103993}{33102}$, $\dots$. Thương riêng lớn 292 làm cho $355/113$ cực kỳ tốt: $|\pi - 355/113| < 2.7 \cdot 10^{-7}$, trong khi $1/113^2 \approx 7.8 \cdot 10^{-5}$. Tổ Xung Chi, ở Trung Quốc thế kỷ thứ năm, đưa ra $22/7$ làm giá trị gần đúng của $\pi$ và $355/113$ làm giá trị chính xác, và chứng tỏ $3.1415926 < \pi < 3.1415927$ [@oconnor2003zc]. @fig:cfr-best-pi cho thấy các phân số gần $\pi$ so sánh với nhau ra sao.

::: figure fig:cfr-best-pi {fig=t1-cfr-best-pi width=0.95}
Với mỗi $q \leq 120$, khoảng cách từ $\pi$ đến phân số $p/q$ gần nhất, trên thang lôgarit. Các chấm màu xanh mòng két là các kỷ lục, gần hơn mọi phân số có mẫu số nhỏ hơn. Bốn chấm màu cam là các phân số hội tụ $3$, $\frac{22}{7}$, $\frac{333}{106}$ và $\frac{355}{113}$.
:::

Các kỷ lục trong @fig:cfr-best-pi đo $|x - p/q|$, không phải $|qx - p|$, và một số kỷ lục không là phân số hội tụ. Chúng là các phân số trung gian $(p_{n-1} + t p_n)/(q_{n-1} + t q_n)$ với $1 \leq t < a_{n+1}$, chẳng hạn $311/99$. Phân số gần nhất với $q \leq N$ luôn là phân số hội tụ cuối cùng có $q_n \leq N$ hoặc một phân số trung gian như vậy, và thuật toán thử cả hai.

::: algorithm alg:cfr-best (Phân số gần nhất có mẫu số bị chặn)
1. cho $x$ và một cận $N \geq 1$
2. tính các phân số hội tụ $p_n/q_n$ của $x$ cho đến khi $q_{n+1} > N$
3. đặt $t = \lfloor (N - q_{n-1})/q_n \rfloor$
4. trả về phân số gần $x$ hơn trong hai phân số $p_n/q_n$ và $(p_{n-1} + t p_n)/(q_{n-1} + t q_n)$
:::

```go file=examples/T1/contfrac/contfrac.go region=best
// Best returns the fraction p/q nearest to x among those with 1 <= q <= n.
// It walks the convergents until the next denominator exceeds n, then
// compares the last convergent with the best intermediate fraction
// (p_{k-1} + t p_k)/(q_{k-1} + t q_k).
func Best(x *big.Rat, n int64) *big.Rat {
    a := ExpandRat(x)
    N := big.NewInt(n)
    p0, q0 := big.NewInt(1), big.NewInt(0)
    p1, q1 := new(big.Int).Set(a[0]), big.NewInt(1)
    for _, an := range a[1:] {
        q2 := new(big.Int).Add(new(big.Int).Mul(an, q1), q0)
        if q2.Cmp(N) > 0 {
            break
        }
        p2 := new(big.Int).Add(new(big.Int).Mul(an, p1), p0)
        p0, q0, p1, q1 = p1, q1, p2, q2
    }
    best := new(big.Rat).SetFrac(p1, q1)
    t := new(big.Int).Quo(new(big.Int).Sub(N, q0), q1)
    if t.Sign() > 0 {
        pt := new(big.Int).Add(p0, new(big.Int).Mul(t, p1))
        qt := new(big.Int).Add(q0, new(big.Int).Mul(t, q1))
        cand := new(big.Rat).SetFrac(pt, qt)
        if dist(x, cand).Cmp(dist(x, best)) < 0 {
            best = cand
        }
    }
    return best
}
```

Các phép kiểm thử so sánh `Best` với một phép tìm kiếm trên mọi mẫu số đến 300, cho $\pi$, $\sqrt 2$, $e$ và hai số hữu tỉ. Với $\pi$, kết quả là $311/99$ khi $N = 100$, và $355/113$ khi $113 \leq N \leq 16603$. Phân số tốt hơn đầu tiên là $52163/16604$.

Một bộ lịch cũng gặp cùng bài toán này. Một năm có khoảng $365.2422$ ngày, nên mỗi năm cần khoảng $0.2422$ ngày nhuận. Khai triển $0.2422 = [0; 4, 7, 1, 3, 4, 1, 1, 1, 2]$ có các phân số hội tụ $\frac14, \frac{7}{29}, \frac{8}{33}, \frac{31}{128}, \dots$. Lịch Julius thêm một ngày nhuận mỗi 4 năm. Lịch Gregory bỏ 3 ngày trong số đó trong 400 năm, thành $97/400$, đây không là phân số hội tụ. @fig:cfr-calendar so sánh các quy tắc.

::: figure fig:cfr-calendar {fig=t1-cfr-calendar width=0.95}
Năm quy tắc năm nhuận với $p$ năm nhuận trong $q$ năm, và số năm $1/|p/q - 0.2422|$ cho đến khi mỗi quy tắc lệch một ngày. Các phân số hội tụ $\frac14$, $\frac{7}{29}$, $\frac{8}{33}$ và $\frac{31}{128}$ có màu xanh; quy tắc Gregory $\frac{97}{400}$ có màu cam.
:::

::: check chk:cfr-best
1. $\frac{7}{5}$ có là một xấp xỉ tốt nhất của $\sqrt 2$ không? Còn $\frac{4}{3}$ thì sao?
2. Kiểm tra tiêu chuẩn Legendre với $p/q = 22/7$ và $x = \pi$.
3. Chạy @alg:cfr-best với $x = \sqrt 2$ và $N = 10$.
:::
