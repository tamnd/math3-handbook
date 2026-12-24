---
title: "Bổ đề lớp của Burnside"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/04-bpq-class-lemma.md
source_hash: "89acba75"
translator: agent
reviewed_by: ""
---

Giá trị $\chi(g)$ là tổng của $\chi(1)$ căn của đơn vị, nên $|\chi(g)| \le \chi(1)$. Mục này chỉ ra rằng một cỡ lớp nguyên tố cùng nhau với bậc đẩy giá trị về một trong hai đầu mút: $\chi(g) = 0$ hoặc $|\chi(g)| = \chi(1)$. Chứng minh dùng một sự kiện về trung bình của các căn của đơn vị. Ta chứng minh sự kiện này bằng các tổng trên các căn nguyên thủy, để không cần đến lý thuyết Galois.

## Tổng trên các căn nguyên thủy

Cố định $n \ge 1$ và đặt $\zeta = e^{2\pi i/n}$. Các căn bậc $n$ của đơn vị là $\zeta^j$ với $1 \le j \le n$. Căn $\zeta^j$ là [[primitive-root-of-unity|nguyên thủy]] khi $j$ nguyên tố cùng nhau với $n$. Khi đó các lũy thừa của nó cho mọi căn bậc $n$ của đơn vị. Gọi $s$ là số các $j$ như vậy, khi đó $s$ là giá trị của [[euler-phi|hàm phi Euler]] tại $n$.

::: proposition prop:bpq-primitive-sums (Tổng trên các căn nguyên thủy) {lean="none: chứng minh cần việc một tổng các căn của đơn vị được nhóm Galois của Q(zeta) cố định là số hữu tỉ, phần này dài và được để lại cho một lượt sau"}
Với mỗi số nguyên $k$, tổng $r_n(k) = \sum_j \zeta^{jk}$ trên các $j$ với $1 \le j \le n$ nguyên tố cùng nhau với $n$ là một số nguyên.
:::

::: proof
Ta quy nạp theo $n$. Với mỗi $k$, tổng của $\zeta^{jk}$ trên mọi $j$ từ $1$ đến $n$ bằng $n$ khi $n \mid k$, và bằng $0$ trong trường hợp còn lại, vì nó là một tổng cấp số nhân với công bội $\zeta^k$. Đặt $e = \gcd(j, n)$ và $d = n/e$. Khi đó $\zeta^j = \exp(2\pi i(j/e)/d)$ với $j/e$ nguyên tố cùng nhau với $d$, nên $\zeta^j$ là một căn nguyên thủy bậc $d$ của đơn vị. Số $d$ này là cấp của $\zeta^j$, nên nó duy nhất. Vậy các căn bậc $n$ của đơn vị tách thành các căn nguyên thủy bậc $d$ của đơn vị với các ước $d$ của $n$, và
$$ \sum_{d \mid n} r_d(k) = \sum_{j=1}^n \zeta^{jk} \in \{0, n\} . $$
Mỗi $r_d(k)$ với $d < n$ là một số nguyên theo giả thiết quy nạp. Vậy $r_n(k)$ là một số nguyên.
:::

Với $n = 4$ các căn nguyên thủy là $\pm i$, và $r_4(k) = i^k + (-i)^k$ nhận các giá trị $2, 0, -2, 0$. Với một số nguyên tố $n = p$, tổng là $r_p(k) = -1$ khi $p \nmid k$, và $r_p(k) = p - 1$ trong trường hợp còn lại.

::: lemma lem:bpq-galois-average (Giá trị bất biến là hữu tỉ) {lean="none: chứng minh cần tác động của một nhóm Galois lên các giá trị của đặc trưng, phần này dài và được để lại cho một lượt sau"}
Cho $c(x)$ là một đa thức với hệ số hữu tỉ. Nếu $c(\zeta^j) = c(\zeta)$ với mỗi $j$ nguyên tố cùng nhau với $n$, thì $c(\zeta)$ là số hữu tỉ.
:::

::: proof
Viết $c(x) = \sum_k c_kx^k$. Cộng $s$ số bằng nhau $c(\zeta^j)$:
$$ s\,c(\zeta) = \sum_j \sum_k c_k\zeta^{jk} = \sum_k c_k\,r_n(k) . $$
Vế phải hữu tỉ theo @prop:bpq-primitive-sums. Chia cho $s$.
:::

## Trung bình của các căn của đơn vị

Cho $\varepsilon_1, \dots, \varepsilon_d$ là các căn bậc $n$ của đơn vị, và cho $\alpha = (\varepsilon_1 + \dots + \varepsilon_d)/d$ là trung bình của chúng. Bất đẳng thức tam giác cho $|\alpha| \le 1$. Với $j$ nguyên tố cùng nhau với $n$, ta gọi
$$ \alpha_j = \frac{\varepsilon_1^j + \dots + \varepsilon_d^j}{d} $$
là một số đồng hành của $\alpha$. Vậy $\alpha_1 = \alpha$, và mỗi số đồng hành lại là trung bình của $d$ căn của đơn vị.

::: lemma lem:bpq-average (Trung bình của các căn của đơn vị) {lean="none: chứng minh cần tác động của một nhóm Galois lên các giá trị của đặc trưng, phần này dài và được để lại cho một lượt sau"}
Cho $\alpha$ là trung bình của $d$ căn bậc $n$ của đơn vị. Nếu mọi số đồng hành $\alpha_j$ của $\alpha$ đều là số nguyên đại số, thì $\alpha = 0$ hoặc $|\alpha| = 1$.
:::

::: proof
Viết $\varepsilon_i = \zeta^{k_i}$ và $a(x) = (x^{k_1} + \dots + x^{k_d})/d$, sao cho $\alpha_j = a(\zeta^j)$. Cho $j_1, \dots, j_s$ là các $j$ từ $1$ đến $n$ nguyên tố cùng nhau với $n$, và đặt
$$ P(x) = \prod_{t=1}^s (x - \alpha_{j_t}) . $$
Sai khác một dấu, hệ số của $x^{s-m}$ là hàm đối xứng sơ cấp $e_m(\alpha_{j_1}, \dots, \alpha_{j_s}) = c_m(\zeta)$, với
$$ c_m(x) = e_m\bigl(a(x^{j_1}), \dots, a(x^{j_s})\bigr) . $$
Đa thức $c_m(x)$ này có hệ số hữu tỉ. Cho $i$ nguyên tố cùng nhau với $n$. Khi đó $c_m(\zeta^i) = e_m(a(\zeta^{ij_1}), \dots, a(\zeta^{ij_s}))$. Phép nhân với $i$ hoán vị các số dư modulo $n$ nguyên tố cùng nhau với $n$, và $a(\zeta^{ij})$ chỉ phụ thuộc vào $ij$ modulo $n$. Vậy các số $a(\zeta^{ij_t})$ là các số $\alpha_{j_t}$ theo một thứ tự khác. Vì $e_m$ đối xứng, $c_m(\zeta^i) = c_m(\zeta)$, và $c_m(\zeta)$ hữu tỉ theo @lem:bpq-galois-average.

Ngoài ra $c_m(\zeta)$ là tổng của các tích của các số nguyên đại số $\alpha_j$, nên nó là một số nguyên đại số theo @thm:bpq-ring. Vậy nó là một số nguyên theo @prop:bpq-rational, và $P(x)$ có hệ số nguyên. Viết $P(x) = x^rQ(x)$ với $Q(0) \ne 0$. Khi đó $Q(0)$ là một số nguyên khác không, và
$$ |Q(0)| = \prod_{\alpha_j \ne 0} |\alpha_j| \le 1 . $$
Vậy $|Q(0)| = 1$, và mỗi số đồng hành khác không có giá trị tuyệt đối $1$. Điều này đúng với $\alpha = \alpha_1$.
:::

Với $n = 5$ trung bình $\alpha = (1 + \zeta)/2$ có $|\alpha| \approx 0.809$, không bằng $0$ cũng không bằng $1$. Vậy theo @lem:bpq-average, có một số đồng hành không phải là số nguyên đại số. @fig:bpq-average cho thấy bốn số đồng hành. Tích của chúng là $1/16$, là hệ số tự do của $P$, và nó không phải là số nguyên. Mục 7.8 chỉ ra rằng chính $\alpha$ không phải là số nguyên đại số.

::: figure fig:bpq-average {fig=a8-bpq-average width=0.85}
Bên trái: các căn bậc năm của đơn vị trên đường tròn đơn vị, và trung bình $\alpha = (1 + \zeta)/2$ cùng bốn số đồng hành $(1 + \zeta^j)/2$ của nó. Giá trị tuyệt đối của chúng là $0.809$ với $j = 1, 4$ và $0.309$ với $j = 2, 3$. Bên phải: các giá trị này dưới dạng cột, với tích $1/16$. Đa thức $P(x) = x^4 - \frac{3}{2}x^3 + x^2 - \frac{1}{4}x + \frac{1}{16}$ không có hệ số nguyên.
:::

## Bổ đề lớp

::: theorem thm:bpq-class-lemma (Bổ đề lớp của Burnside) {lean="none: chứng minh cần tác động của một nhóm Galois lên các giá trị của đặc trưng, phần này dài và được để lại cho một lượt sau"}
Cho $\chi \in \operatorname{Irr}(G)$, và cho $C$ là một lớp của $G$ với $\gcd(|C|, \chi(1)) = 1$. Khi đó với $g \in C$, hoặc $\chi(g) = 0$ hoặc $|\chi(g)| = \chi(1)$.
:::

::: proof
Cho $\rho$ là một biểu diễn có đặc trưng $\chi$, đặt $d = \chi(1)$, và chọn các số nguyên $a, b$ với $a|C| + bd = 1$. Gọi $n$ là cấp của $g$. Theo @prop:chor-basic, phần 2, các trị riêng $\varepsilon_1, \dots, \varepsilon_d$ của $\rho(g)$ là các căn bậc $n$ của đơn vị, và $\alpha = \chi(g)/d$ là trung bình của chúng. Với $j$ nguyên tố cùng nhau với $n$, ma trận $\rho(g^j)$ có các trị riêng $\varepsilon_i^j$, nên số đồng hành $\alpha_j$ là $\chi(g^j)/d$.

Vì $j$ nguyên tố cùng nhau với $n$, $g$ là một lũy thừa của $g^j$, và $\langle g^j \rangle = \langle g \rangle$. Vậy $g$ và $g^j$ giao hoán với cùng các phần tử và có cùng tâm hóa tử. Theo A3, @prop:act-class-size, lớp $C_j$ của $g^j$ có cỡ $|C|$. Vậy
$$ \alpha_j = \bigl(a|C| + bd\bigr)\frac{\chi(g^j)}{d} = a\,\omega_\chi(C_j) + b\,\chi(g^j) . $$
Đây là một số nguyên đại số theo @prop:bpq-central-integral, @prop:bpq-character-values và @thm:bpq-ring. Theo @lem:bpq-average, $\alpha = 0$ hoặc $|\alpha| = 1$.
:::

Trường hợp thứ hai nghĩa là $\rho(g)$ là một ma trận vô hướng, theo phần 4 của @prop:chor-basic. Trong $A_5$, có năm ô của bảng có bậc lớn hơn $1$ và cỡ lớp lớn hơn $1$ nguyên tố cùng nhau. @fig:bpq-a5-check cho thấy chúng. Mỗi ô chứa $0$. Trong $S_4$, lớp của $(1\ 2)(3\ 4)$ có $3$ phần tử, và $\chi_2$ bậc $2$ nhận giá trị $2$ tại đó. Ở đây $\rho(g) = I$, vì $(1\ 2)(3\ 4)$ nằm trong hạt nhân $V_4$ của $\chi_2$.

::: figure fig:bpq-a5-check {fig=a8-bpq-a5-check width=0.95}
Bảng của $A_5$ với các cỡ lớp $1, 15, 20, 12, 12$ ở trên các cột. Một ô được đánh dấu khi bậc và cỡ lớp nguyên tố cùng nhau và cả hai đều lớn hơn $1$. Năm ô được đánh dấu là bậc $3$ tại lớp cỡ $20$, hai lần; bậc $4$ tại cỡ $15$; và bậc $5$ tại hai lớp cỡ $12$. Mỗi ô được đánh dấu chứa $0$.
:::

## Kiểm tra bằng máy

Gói `examples/A8/algint` kiểm tra cả hai kết quả trên các bảng của Chương 4. Nó lưu một giá trị dưới dạng một đa thức theo $\zeta_m$, như trong Chương 3. Một giá trị $c(\zeta_m)$ là một số nguyên đại số khi đa thức $\prod_j (x - c(\zeta_m^j))$ trên các $j$ nguyên tố cùng nhau với $m$ có hệ số nguyên, vì $c(\zeta_m)$ là một trong các nghiệm của nó.

::: algorithm alg:bpq-central-character (Đặc trưng trung tâm)
Đầu vào: các lớp của $G$ và một bảng $T$ với các giá trị trong $\mathbb{Q}(\zeta_m)$. Đầu ra: bảng các giá trị $\omega_\chi(C)$, hoặc giá trị đầu tiên không đạt.

1. Với mỗi hàng $\chi$ và lớp $C$ với $g \in C$, lập $w = |C|\chi(g)/\chi(1)$.
2. Nếu $w$ hữu tỉ, kiểm tra rằng nó là một số nguyên.
3. Nếu không, lập đa thức $\prod_j (x - c(\zeta_m^j))$ với $w = c(\zeta_m)$, và kiểm tra rằng các hệ số của nó là số nguyên.
:::

```go file=examples/A8/algint/algint.go region=central
omega := make([][]characters.Cyc, len(T))
for n, chi := range T {
    d, _ := chi[0].Rational()
    for k, v := range chi {
        r := new(big.Rat).Quo(big.NewRat(int64(cl.Size[k]), 1), d)
        w := v.Scale(r)
        ok, err := Integral(w)
        if err != nil {
            return nil, err
        }
        if !ok {
            return nil, fmt.Errorf("the value of row %d at class %d is not an algebraic integer", n, k)
        }
        omega[n] = append(omega[n], w)
    }
}
return omega, nil
```

Phép kiểm tra đạt với $S_4$, $A_5$, $S_5$ và $\mathrm{GL}_2(\mathbb{F}_3)$. Với $S_5$ mọi giá trị đều là số nguyên. Với $\mathrm{GL}_2(\mathbb{F}_3)$, các đặc trưng trung tâm của hai đặc trưng trung thành bậc $2$ nhận các giá trị $\pm 3i\sqrt 2$ trên các lớp của các phần tử cấp $8$, và đây là các nghiệm của $x^2 + 18$.

::: algorithm alg:bpq-class-lemma (Các ô nguyên tố cùng nhau)
Đầu vào: các lớp của $G$ và một bảng $T$. Đầu ra: các ô $(\chi, C)$ với $\gcd(|C|, \chi(1)) = 1$, mỗi ô được đánh dấu là $0$ hoặc không, hoặc ô đầu tiên không thỏa @thm:bpq-class-lemma.

1. Với mỗi hàng $\chi$ và lớp $C$ với $\gcd(|C|, \chi(1)) = 1$, lấy $v = \chi(g)$ với $g \in C$.
2. Nếu $v = 0$, ghi ô là $0$. Nếu $v\bar v = \chi(1)^2$, ghi nó là đầy. Nếu không, báo thất bại.
:::

```go file=examples/A8/algint/algint.go region=class-lemma
var cells []Cell
for n, chi := range T {
    d, _ := chi[0].Rational()
    deg := d.Num().Int64()
    for k, v := range chi {
        if gcd(cl.Size[k], int(deg)) != 1 {
            continue
        }
        zero := characters.Equal(v, characters.Int(v.M, 0))
        full := characters.Equal(v.Mul(v.Conj()), characters.Int(v.M, deg*deg))
        if !zero && !full {
            return nil, fmt.Errorf("row %d, class %d: the value is not 0 and not of modulus %d", n, k, deg)
        }
        cells = append(cells, Cell{n, k, zero})
    }
}
return cells, nil
```

Lớp của $1$ và các đặc trưng tuyến tính cho các ô đầy trong mỗi bảng. Bỏ chúng đi, $S_5$ có bốn ô, tất cả đều bằng $0$: bậc $4$ tại $15$ phần tử kiểu $2^21$, và bậc $5$ tại $24$ phần tử cấp $5$. Trong $\mathrm{GL}_2(\mathbb{F}_3)$, hai đặc trưng bậc $3$ triệt tiêu trên hai lớp cỡ $8$, gồm các phần tử cấp $3$ và cấp $6$.

::: check chk:bpq-class-lemma
1. Tính các số đồng hành của $\alpha = (1 + i)/2$ với $n = 4$, và xác định xem $\alpha$ có phải là số nguyên đại số không.
2. Trong $S_4$, những ô nào có bậc lớn hơn $1$ và cỡ lớp lớn hơn $1$ nguyên tố cùng nhau? Chúng chứa những giá trị nào?
3. Cho $\chi(1) = 5$ và $|C| = 12$. Có thể có $\chi(g) = 1$ với $g \in C$ không?
:::
