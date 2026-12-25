---
title: Các chu kỳ Gauss và đa giác đều 17 cạnh
source: content/A5-galois-theory/07-cyclotomic/05-cycl-periods.md
source_hash: "becc728d"
translator: agent
reviewed_by: ""
---

Các trường con của $\mathbb{Q}(\zeta_7)$ được sinh bởi các tổng các căn trên một nhóm con. Gauss dùng các tổng như vậy cho mọi số nguyên tố $p$, và gọi chúng là các chu kỳ. Chúng cho một phần tử sinh của mỗi trường con của $\mathbb{Q}(\zeta_p)$, cùng với đa thức tối tiểu của nó.

## Các chu kỳ

Cho $p$ là một số nguyên tố lẻ và $\zeta = \zeta_p$. Theo @thm:cycl-galois-group, ta đồng nhất $a \in (\mathbb{Z}/p\mathbb{Z})^\times$ với $\sigma_a$. Nhóm này cyclic cấp $p - 1$, nên nó có đúng một nhóm con $H$ cấp $f$ ứng với mỗi ước $f$ của $p - 1$.

::: definition def:cycl-gauss-period (Chu kỳ Gauss)
Cho $f \mid p - 1$, và cho $H$ là nhóm con cấp $f$ của $(\mathbb{Z}/p\mathbb{Z})^\times$. Với $a$ nguyên tố với $p$, **chu kỳ Gauss** độ dài $f$ qua $a$ là
$$ \eta_a = \sum_{h \in H} \zeta^{ah} . $$
:::

::: lean def:cycl-gauss-period
:::

Chu kỳ $\eta_a$ chỉ phụ thuộc vào lớp kề $aH$. Với một phần tử sinh $g$ modulo $p$ và $e = (p - 1)/f$, nhóm con là $H = \langle g^e\rangle$, và các lớp kề là $g^iH$ với $0 \leq i < e$. Vậy có $e$ chu kỳ độ dài $f$, và tổng của chúng là $\zeta + \zeta^2 + \dots + \zeta^{p-1} = -1$. Với $p = 7$ và $f = 3$, hai chu kỳ là $\eta$ và $\eta'$ của @sec:cycl-galois, và với $f = 2$ chúng là ba số $2\cos(2\pi k/7)$.

::: proposition prop:cycl-periods-fixed (Các chu kỳ sinh ra các trường con) {lean="none: phát biểu cần tác động của nhóm Galois lên các chu kỳ Gauss, phần này dài và được để lại cho một lượt sau"}
Cho $f \mid p - 1$ và $e = (p - 1)/f$, và cho $H$ là nhóm con cấp $f$.

1. $e$ chu kỳ độ dài $f$ phân biệt, và $\sigma_b(\eta_a) = \eta_{ab}$.
2. Trường cố định của $H$ là $\mathbb{Q}(\eta_1)$, và nó có bậc $e$ trên $\mathbb{Q}$.
3. Đa thức tối tiểu của $\eta_1$ là tích các $x - \eta_a$ trên $e$ lớp kề $aH$, và nó có hệ số nguyên.
:::

::: proof
Các số $\zeta, \zeta^2, \dots, \zeta^{p-1}$ tạo thành một cơ sở của $\mathbb{Q}(\zeta)$ trên $\mathbb{Q}$. Có $p - 1 = [\mathbb{Q}(\zeta) : \mathbb{Q}]$ số như vậy, và chúng sinh ra cả trường, vì $1 = -(\zeta + \dots + \zeta^{p-1})$.

1. Chu kỳ của các lớp kề khác nhau là tổng trên các tập rời nhau của các vectơ cơ sở, nên chúng khác nhau. Ngoài ra $\sigma_b(\eta_a) = \sum_h \zeta^{bah} = \eta_{ab}$.
2. Theo phần 1, $\sigma_b(\eta_1) = \eta_b$, và nó bằng $\eta_1$ đúng khi $bH = H$, tức là khi $b \in H$. Vậy $H$ là nhóm của mọi $\sigma$ giữ cố định $\mathbb{Q}(\eta_1)$. Theo @thm:ftgt-fundamental, $\mathbb{Q}(\eta_1)$ là trường cố định của $H$, có bậc $[G : H] = e$.
3. Quỹ đạo của $\eta_1$ dưới $G$ là tập $e$ chu kỳ, nên @prop:ftgt-orbit-minpoly cho đa thức tối tiểu. Các hệ số của nó hữu tỉ và nằm trong $\mathbb{Z}[\zeta]$. Một phần tử của $\mathbb{Z}[\zeta]$ có tọa độ nguyên trong cơ sở ở trên. Một số hữu tỉ $r$ có các tọa độ $-r, \dots, -r$, nên $r \in \mathbb{Z}$.
:::

Mệnh đề là một thuật toán. Chọn một phần tử sinh $g$, cộng các lũy thừa của $\zeta$ trên mỗi lớp kề bằng số, và làm tròn các hệ số của $\prod (x - \eta_a)$ thành số nguyên.

::: algorithm alg:cycl-periods (Các chu kỳ Gauss và đa thức của chúng)
1. $g \gets$ một phần tử sinh modulo $p$, và $e \gets (p - 1)/f$
2. với $j = 0, \dots, e - 1$: $\theta_j \gets \sum_{k=0}^{f-1} \exp(2\pi i\, g^{j + ek}/p)$
3. khai triển $\prod_j (x - \theta_j)$, và làm tròn mỗi hệ số thành số nguyên gần nhất
:::

```go file=examples/A5/cyclotomic/cyclotomic.go region=periods
// Periods returns the Gauss periods of length f for the prime p, where f
// divides p - 1. With g a generator mod p and e = (p-1)/f, the i-th period
// is the sum of zeta^(g^(i + e k)) for k = 0, ..., f-1, with zeta the root
// exp(2 pi i/p). The e periods are the sums over the cosets of the
// subgroup of order f.
func Periods(p, f int) []complex128 {
    e := (p - 1) / f
    g := PrimitiveRootMod(p)
    pow := make([]int, p-1) // pow[k] = g^k mod p
    pow[0] = 1
    for k := 1; k < p-1; k++ {
        pow[k] = pow[k-1] * g % p
    }
    eta := make([]complex128, e)
    for i := 0; i < e; i++ {
        for k := 0; k < f; k++ {
            a := float64(pow[i+e*k])
            eta[i] += cmplx.Exp(complex(0, 2*math.Pi*a/float64(p)))
        }
    }
    return eta
}

// PeriodPolynomial returns the coefficients, constant term first, of the
// product of x - eta over the periods eta of length f for p. The Galois
// group permutes the periods, so the coefficients are integers; the
// function rounds the floating values to the nearest integer.
func PeriodPolynomial(p, f int) []int64 {
    c := []complex128{1}
    for _, eta := range Periods(p, f) {
        d := make([]complex128, len(c)+1)
        for i, a := range c {
            d[i+1] += a     // x times a x^i
            d[i] -= eta * a // -eta times a x^i
        }
        c = d
    }
    out := make([]int64, len(c))
    for i, a := range c {
        out[i] = int64(math.Round(real(a)))
    }
    return out
}
```

Phép thử `TestPeriods` tìm ra $x^2 + x - 1$ với $p = 5$, các đa thức $x^2 + x + 2$ và $x^3 + x^2 - 2x - 1$ với $p = 7$, và $x^2 + x - 3$ với $p = 13$. Đa thức bậc ba là đa thức của @prop:rcc-heptagon.

## Số nguyên tố 17

Với $p = 17$, nhóm là cyclic cấp 16, sinh bởi 3. Các nhóm con của nó tạo thành một dây chuyền, mỗi nhóm con có một trong các cấp 16, 8, 4, 2 và 1, mỗi nhóm có chỉ số 2 trong nhóm kế trước. Các trường cố định của chúng tạo thành một dây chuyền các bước bậc hai từ $\mathbb{Q}$ lên tới $\mathbb{Q}(\zeta_{17})$ (@fig:cycl-zeta17-chain).

::: figure fig:cycl-zeta17-chain {fig=a5-cycl-zeta17-chain width=0.95}
Các nhóm con của $(\mathbb{Z}/17\mathbb{Z})^\times$ (trái) và các trường con của $\mathbb{Q}(\zeta_{17})$ (phải). Mỗi nhóm con được liệt kê bằng các phần tử của nó, và mỗi trường bằng một phần tử sinh: các chu kỳ $\eta_0$, $\xi_0$ và $\lambda_0 = 2\cos(2\pi/17)$ có độ dài 8, 4 và 2. Mỗi bước có chỉ số 2 và bậc 2.
:::

Ta gọi tên các chu kỳ theo độ dài, và đánh số chúng theo các lớp kề $g^jH$ với phần tử sinh $g = 3$. Vậy trong mục này, $\eta_0$ là chu kỳ qua 1, được viết là $\eta_1$ trong @def:cycl-gauss-period, và $\eta_1$ là chu kỳ qua 3. Nhóm con cấp 8 là tập các bình phương $\{1, 2, 4, 8, 9, 13, 15, 16\}$. Các chu kỳ của nó là $\eta_0$, tổng trên các bình phương, và $\eta_1$, tổng trên tám số còn lại. Nhóm con cấp 4 là $\{1, 4, 13, 16\}$, với bốn chu kỳ
$$ \xi_0 = \zeta + \zeta^4 + \zeta^{13} + \zeta^{16}, \quad \xi_1 = \zeta^3 + \zeta^5 + \zeta^{12} + \zeta^{14}, \quad \xi_2 = \zeta^2 + \zeta^8 + \zeta^9 + \zeta^{15}, \quad \xi_3 = \zeta^6 + \zeta^7 + \zeta^{10} + \zeta^{11} . $$
Nhóm con cấp 2 là $\{1, 16\}$, với các chu kỳ $\zeta^a + \zeta^{-a} = 2\cos(2\pi a/17)$. Viết $\lambda_0 = \zeta + \zeta^{16}$ và $\lambda_4 = \zeta^4 + \zeta^{13}$. @fig:cycl-periods-17 tô màu các căn theo các cách nhóm này.

::: figure fig:cycl-periods-17 {fig=a5-cycl-periods-17 width=0.95}
Mười sáu căn $\zeta^a$, $\zeta = e^{2\pi i/17}$, được tô màu theo các chu kỳ chứa chúng. Trái: hai chu kỳ độ dài 8, các bình phương và các số còn lại. Giữa: bốn chu kỳ độ dài 4. Phải: tám chu kỳ độ dài 2, các cặp $\zeta^a, \zeta^{-a}$. Mỗi cách nhóm làm mịn cách nhóm trước nó.
:::

::: proposition prop:cycl-periods-17 (Các chu kỳ của 17 qua các bước bậc hai) {lean="none: phát biểu là một phép tính với các chu kỳ Gauss của 17, được để lại cho một lượt sau"}
Với các tên gọi ở trên:

1. $\eta_0$ và $\eta_1$ là các nghiệm của $x^2 + x - 4$;
2. $\xi_0$ và $\xi_2$ là các nghiệm của $x^2 - \eta_0x - 1$, và $\xi_1$ và $\xi_3$ là các nghiệm của $x^2 - \eta_1x - 1$;
3. $\lambda_0$ và $\lambda_4$ là các nghiệm của $x^2 - \xi_0x + \xi_1$;
4. $\zeta$ là một nghiệm của $x^2 - \lambda_0x + 1$.
:::

::: proof
Trong mỗi phần, ta tính tổng và tích của hai nghiệm.

1. $\eta_0 + \eta_1 = -1$. Tích $\eta_0\eta_1$ là một tổng của 64 số hạng $\zeta^{a + b}$, với $a$ là một bình phương và $b$ thì không. Vì $-1 = 4^2$ là một bình phương, $a + b \neq 0$. Nhân $(a, b)$ với một bình phương $s$ cho thấy số các số hạng $\zeta^c$ là như nhau với $c$ và với $sc$. Với $c = 1$, các cặp là $(4, 14)$, $(8, 10)$, $(13, 5)$ và $(15, 3)$, nên mỗi bình phương $c$ xuất hiện 4 lần. 32 số hạng còn lại chia đều cho tám số không phải bình phương. Vậy $\eta_0\eta_1 = 4\eta_0 + 4\eta_1 = -4$.
2. $\xi_0 + \xi_2 = \eta_0$, vì hai lớp kề hợp lại thành các bình phương. 16 tổng của một số mũ của $\xi_0$ và một số mũ của $\xi_2$ là $1, 2, \dots, 16$ modulo 17, mỗi số một lần. Vậy $\xi_0\xi_2 = -1$. Áp dụng $\sigma_3$, đưa $\xi_0, \xi_2, \eta_0$ tới $\xi_1, \xi_3, \eta_1$, cho phương trình bậc hai thứ hai.
3. $\lambda_0 + \lambda_4 = \xi_0$, và $\lambda_0\lambda_4 = (\zeta + \zeta^{-1})(\zeta^4 + \zeta^{-4}) = \zeta^5 + \zeta^{-3} + \zeta^3 + \zeta^{-5} = \xi_1$.
4. $\zeta + \zeta^{-1} = \lambda_0$ và $\zeta\zeta^{-1} = 1$.
:::

Các giá trị số $\eta_0 \approx 1.562$, $\xi_0 \approx 2.050$, $\xi_1 \approx 0.344$ và $\lambda_0 \approx 1.865$ quyết định nghiệm nào của mỗi phương trình bậc hai là số nào.

::: example ex:cycl-gauss-formula (Công thức của Gauss từ đâu mà có)
Giải lần lượt các phương trình bậc hai. Phần 1 cho $\eta_0 = (-1 + \sqrt{17})/2$ và $\eta_1 = (-1 - \sqrt{17})/2$. Khi đó $\eta_0^2 + 4 = (34 - 2\sqrt{17})/4$, và phần 2 cho
$$ \xi_0 = \frac{-1 + \sqrt{17} + s}{4}, \qquad \xi_1 = \frac{-1 - \sqrt{17} + t}{4}, \qquad s = \sqrt{34 - 2\sqrt{17}}, \quad t = \sqrt{34 + 2\sqrt{17}} . $$
Phần 3 cho $16\cos(2\pi/17) = 8\lambda_0 = 4\xi_0 + 2\sqrt{4\xi_0^2 - 16\xi_1}$. Khai triển,
$$ 4\xi_0^2 - 16\xi_1 = 17 + 3\sqrt{17} + \frac{(\sqrt{17} - 1)s}{2} - 4t . $$
Vì $st = \sqrt{34^2 - 4 \cdot 17} = 8\sqrt{17}$, ta kiểm tra được $(\sqrt{17} + 1)s = 4t$. Điều này biến hai số hạng cuối thành $-s - 2t$, và
$$ 16\cos\frac{2\pi}{17} = -1 + \sqrt{17} + \sqrt{34 - 2\sqrt{17}} + 2\sqrt{17 + 3\sqrt{17} - \sqrt{34 - 2\sqrt{17}} - 2\sqrt{34 + 2\sqrt{17}}} . $$
Đây là công thức của @ex:rcc-gauss-17. Phép thử `TestPeriods` kiểm tra $\lambda_0$ và giá trị của $\xi_0$ bằng số, và @fig:cycl-17-gon biến bốn phương trình bậc hai thành một phép dựng.
:::

::: figure fig:cycl-17-gon {fig=a5-cycl-17-gon width=0.95}
Đa giác đều 17 cạnh từ các phương trình bậc hai. Trái: đường tròn có đường kính từ $(0, 1)$ tới $(s, c)$ cắt trục hoành tại các nghiệm của $x^2 - sx + c$. Bốn đường tròn như vậy cho $\eta_0, \eta_1$, rồi $\xi_0$, rồi $\xi_1$, rồi $\lambda_0 = 2\cos(2\pi/17)$. Phải: đường vuông góc tại $\lambda_0/2$ cắt đường tròn đơn vị tại đỉnh $\zeta$, và các cung cùng độ dài cho các đỉnh còn lại.
:::

## Những đa giác nào dựng được

Đa giác đều 17 cạnh dựng được vì nhóm của $\mathbb{Q}(\zeta_{17})$ có cấp 16, một lũy thừa của 2. Điều tương tự đúng với mọi $n$.

::: theorem thm:cycl-gauss-wantzel (Định lý Gauss-Wantzel) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Cho $n \geq 3$. Đa giác đều $n$ cạnh dựng được bằng thước và compa đúng khi $\varphi(n)$ là một lũy thừa của 2. Điều này xảy ra đúng khi $n = 2^kp_1 \cdots p_r$ với $k \geq 0$ và $p_1, \dots, p_r$ là các số nguyên tố Fermat phân biệt.
:::

::: proof
Theo @sec:rcc-polygons, đa giác đều $n$ cạnh dựng được đúng khi $\zeta_n$ là một số dựng được. Đa thức tối tiểu của $\zeta_n$ là $\Phi_n$ (@thm:cycl-irreducible), và trường phân rã của nó là $\mathbb{Q}(\zeta_n)$, có bậc $\varphi(n)$. Theo @thm:ftgt-constructible-2group, $\zeta_n$ dựng được đúng khi $\varphi(n)$ là một lũy thừa của 2. Dạng thứ hai của điều kiện là @exr:rcc-phi-power-two.
:::

Chương 3 đã chứng minh một chiều (@thm:rcc-polygon-necessary) bằng cách đếm bậc. Chiều kia cần đến nhóm. Khi $\varphi(n) = 2^k$, nhóm $(\mathbb{Z}/n\mathbb{Z})^\times$ có một dây chuyền các nhóm con, mỗi nhóm có chỉ số 2 trong nhóm kế trước, như @prop:jh-p-group-series cho. Các trường cố định của chúng là một tháp các bước bậc hai. Với $n = 17$, các bước đó là các bước của @prop:cycl-periods-17. Chỉ có năm số nguyên tố Fermat được biết: 3, 5, 17, 257 và 65537.

::: check chk:cycl-periods
1. Liệt kê các chu kỳ độ dài 3 với $p = 13$. Có bao nhiêu chu kỳ như vậy, và mỗi chu kỳ có bậc bao nhiêu trên $\mathbb{Q}$?
2. Đa giác đều 51 cạnh có dựng được không? Đa giác đều 63 cạnh? Đa giác đều 1020 cạnh?
3. Kiểm tra rằng $\xi_0\xi_1\xi_2\xi_3 = 1$, dùng phần 1 và phần 2 của @prop:cycl-periods-17.
:::
