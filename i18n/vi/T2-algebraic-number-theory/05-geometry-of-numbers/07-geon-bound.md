---
title: "Cận Minkowski"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/07-geon-bound.md
source_hash: "007bec12"
translator: agent
reviewed_by: ""
---

## Một phần tử nhỏ trong mỗi iđêan

Với một trường số $K$ có bậc $n$ và ký số $(r_1, r_2)$, đặt
$$ M_K = \Bigl( \frac4\pi \Bigr)^{r_2}\frac{n!}{n^n}\sqrt{\lvert d_K \rvert} . $$ {#eq:geon-mk}
Số này là **cận Minkowski** của $K$. Nó chỉ phụ thuộc vào $n$, $r_2$ và $d_K$.

::: theorem thm:geon-small-element (Một phần tử nhỏ trong mỗi iđêan)
Mọi iđêan khác không $\mathfrak{a}$ của $\mathcal{O}_K$ chứa một phần tử $\alpha \neq 0$ với
$$ \lvert\operatorname{N}(\alpha)\rvert \leq M_K \operatorname{N}\mathfrak{a} . $$
:::

::: proof
Chọn $t > 0$ sao cho vật $B_{r_1,r_2}(t)$ của @eq:geon-body có thể tích đúng bằng $2^n\operatorname{covol}(j_K(\mathfrak{a}))$. Theo @lem:geon-volume và @thm:geon-covolume, điều này có nghĩa là
$$ 2^{r_1}\Bigl( \frac\pi2 \Bigr)^{r_2}\frac{t^n}{n!} = 2^{n-r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Vì $n - r_1 = 2r_2$, các lũy thừa của $2$ gộp lại thành $4^{r_2}$, và
$$ t^n = n!\,\Bigl( \frac4\pi \Bigr)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Vật này compact, lồi và đối xứng. Theo @cor:geon-compact, nó chứa $j_K(\alpha)$ với một $\alpha \neq 0$ nào đó trong $\mathfrak{a}$. Theo @eq:geon-norm và phần 2 của @lem:geon-volume, $\lvert\operatorname{N}(\alpha)\rvert \leq (t/n)^n = t^n/n^n$, và đây là $M_K\operatorname{N}\mathfrak{a}$.
:::

::: lean thm:geon-small-element
:::

Thương $\lvert\operatorname{N}(\alpha)\rvert/\operatorname{N}\mathfrak{a}$ là một số nguyên dương. Vậy định lý nói rằng ta có thể làm cho số nguyên này nhiều nhất là $\lfloor M_K \rfloor$, với một cận cho mọi iđêan của $K$. Đây là điều Chương 6 cần cho nhóm lớp.

::: algorithm alg:geon-bound (Cận Minkowski)
Đầu vào: bậc $n$, số $r_2$ và biệt thức $d_K$. Đầu ra: $M_K$ dưới dạng một số dấu phẩy động.

```go file=examples/T2/lattice/lattice.go region=bound
// Bound returns the constant M_K of a number field of degree n with r2 pairs
// of complex embeddings and the discriminant d.
func Bound(n, r2 int, d int64) float64 {
    m := math.Sqrt(math.Abs(float64(d)))
    for i := 1; i <= n; i++ {
        m *= float64(i) / float64(n) // together n!/n^n
    }
    for range r2 {
        m *= 4 / math.Pi
    }
    return m
}
```
:::

::: lean alg:geon-bound
:::

| $K$ | $n$ | $r_2$ | $d_K$ | $M_K$ |
| --- | --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt{-5})$ | $2$ | $1$ | $-20$ | $2.847$ |
| $\mathbb{Q}(\sqrt{-23})$ | $2$ | $1$ | $-23$ | $3.053$ |
| $\mathbb{Q}(\sqrt{10})$ | $2$ | $0$ | $40$ | $3.162$ |
| $\mathbb{Q}(\sqrt[3]2)$ | $3$ | $1$ | $-108$ | $2.940$ |

Với $\mathbb{Q}(\sqrt{-5})$, đây là cận @eq:geon-opening-bound thu được từ các đĩa. Với các trường bậc hai, $M_K$ là $\frac2\pi\sqrt{\lvert d_K \rvert}$ hoặc $\frac12\sqrt{d_K}$ (@fig:geon-bound). Một trường thực có hằng số tốt hơn.

::: figure fig:geon-bound {fig=t2-geon-bound width=0.85}
Cận Minkowski của các trường bậc hai với $\lvert d_K \rvert \leq 200$, mỗi trường một chấm. Đường cong trên là $\frac2\pi\sqrt{\lvert d \rvert}$ cho các trường ảo, và đường cong dưới là $\frac12\sqrt d$ cho các trường thực. Dưới đường thẳng $M_K = 2$, mọi iđêan khác không chứa một phần tử với $\lvert\operatorname{N}(\alpha)\rvert = \operatorname{N}\mathfrak{a}$, nên mọi iđêan là iđêan chính.
:::

::: example ex:geon-two-ideals (Hai iđêan)
1. Cho $K = \mathbb{Q}(\sqrt{-23})$ và $\omega = \frac12(1 + \sqrt{-23})$, nên $\operatorname{N}(x + y\omega) = x^2 + xy + 6y^2$. Theo định lý, mỗi iđêan chứa $\alpha$ với $\operatorname{N}(\alpha) = k\operatorname{N}\mathfrak{a}$ và $1 \leq k \leq 3$. Iđêan $(2, \omega)$ có chuẩn $2$. Không phần tử nào có chuẩn $2$, vì $y \neq 0$ cho một chuẩn ít nhất là $\frac{23}{4}$. Vậy $k = 1$ là không thể, và phần tử $2$ có chuẩn $4$ cho $k = 2$.
2. Cho $K = \mathbb{Q}(\sqrt{10})$. Iđêan $\mathfrak{a} = (3, 1 + \sqrt{10})$ có chuẩn $3$, và lại có $\lvert\operatorname{N}(\alpha)\rvert = k\operatorname{N}\mathfrak{a}$ với $k \leq 3$ với một $\alpha$ nào đó. Phương trình $a^2 - 10b^2 = \pm3$ vô nghiệm, vì $\pm3$ không phải một bình phương modulo $10$. Phần tử $4 + \sqrt{10} = 3 + (1 + \sqrt{10})$ của $\mathfrak{a}$ có chuẩn $6$, nên $k = 2$ là có thể và là giá trị nhỏ nhất. Phần tử này là $7.16\ldots$ và liên hợp của nó là $0.83\ldots$. Vậy nó không gần $0$ trên mặt phẳng, nhưng chuẩn của nó nhỏ.
:::

## Phần tử ngắn nhất, trong trường hợp bậc hai ảo

Định lý nói rằng $\alpha$ tồn tại. Trong một trường bậc hai ảo, một phương pháp gần như thuật toán Euclid tìm được phần tử tốt nhất. Chuẩn là $\lvert\alpha\rvert^2$, nên ta tìm một vectơ ngắn nhất của một dàn phẳng. Với các vectơ $v, w$ trong mặt phẳng, $\operatorname{Re}(v\bar w)$ là tích trong của chúng.

::: lemma lem:geon-reduced (Một cơ sở rút gọn của một dàn phẳng)
Cho $v, w$ là một cơ sở của một dàn $\Lambda$ trong $\mathbb{C} = \mathbb{R}^2$ với $\lvert v \rvert \leq \lvert w \rvert$ và $2\lvert\operatorname{Re}(v\bar w)\rvert \leq \lvert v \rvert^2$. Khi đó không vectơ khác không nào của $\Lambda$ ngắn hơn $v$.
:::

::: proof
Cho $a, b$ là các số nguyên, không đồng thời bằng $0$. Khi đó
$$ \lvert av + bw \rvert^2 = a^2\lvert v \rvert^2 + 2ab\operatorname{Re}(v\bar w) + b^2\lvert w \rvert^2 \geq (a^2 - \lvert ab \rvert + b^2)\lvert v \rvert^2 , $$
và $a^2 - \lvert ab \rvert + b^2$ là một số nguyên dương, vì nó ít nhất là $\frac12(a^2 + b^2) > 0$.
:::

::: lean lem:geon-reduced
:::

::: algorithm alg:geon-short (Một phần tử ngắn nhất của một iđêan) {lean="none: đầu vào là dạng chuẩn Hermite của một iđêan, mà Mathlib không có"}
Đầu vào: một iđêan khác không $\mathfrak{a}$ của vành các số nguyên của một trường bậc hai ảo, ở dạng chuẩn Hermite. Đầu ra: một cơ sở rút gọn $v, w$ của $\mathfrak{a}$, nên $v$ là một phần tử có chuẩn nhỏ nhất.

```go file=examples/T2/lattice/lattice.go region=short
// Short returns a reduced basis v, w of the ideal a in the ring Z[w] of an
// imaginary quadratic field. The first vector v is a shortest nonzero element
// of a, so N(v) is the smallest norm.
func Short(r ideals.Ring, a ideals.Ideal) (v, w ideals.Elem) {
    v = ideals.Elem{a[0][0], a[0][1]}
    w = ideals.Elem{a[1][0], a[1][1]}
    for {
        if Pairing(r, w, w) < Pairing(r, v, v) {
            v, w = w, v
        }
        q := nearest(Pairing(r, v, w), Pairing(r, v, v))
        if q == 0 {
            return v, w
        }
        w = ideals.Elem{w[0] - q*v[0], w[1] - q*v[1]}
    }
}
```
:::

Mỗi bước thay $w$ bởi $w - qv$, trong đó $q$ là một số nguyên gần nhất với $\operatorname{Re}(v\bar w)/\lvert v \rvert^2$. Vậy $v, w$ vẫn là một cơ sở. Khi $q = 0$, cả hai điều kiện của bổ đề đều đúng. Chương trình kết thúc, vì $\operatorname{N}(v) + \operatorname{N}(w)$ là một số nguyên dương nhỏ đi ở mỗi bước, trừ một ngoại lệ. Nếu thương đúng bằng $\frac12$ thì $\operatorname{N}(w)$ không đổi, thương tiếp theo là $-\frac12$, và chương trình dừng ở đó.

::: example ex:geon-short (Một iđêan có chuẩn $103$)
Cho $\omega = \sqrt{-5}$ và $\mathfrak{a} = (103, 43 + \omega)$, với $43^2 + 5 = 18 \cdot 103$. Phần tử dài hơn trong hai phần tử cơ sở là $103$. Trừ hai lần $43 + \omega$, còn lại $17 - 2\omega$ có chuẩn $309$. Trừ phần tử này hai lần khỏi $43 + \omega$, còn lại $9 + 5\omega$ có chuẩn $206$. Khi đó $v = 9 + 5\omega$ và $17 - 2\omega$ có tích trong $153 - 50 = 103 = \frac12\operatorname{N}(v)$, nên cơ sở là rút gọn. Chuẩn nhỏ nhất trong $\mathfrak{a}$ là $206 = 2 \cdot 103$, và $\mathfrak{a}$ không phải iđêan chính.
:::

Các phép thử của gói chương trình so sánh chương trình với một cách tìm trực tiếp. Chúng kiểm tra @thm:geon-small-element cho mọi iđêan có chuẩn nhiều nhất là $200$ trong các trường $\mathbb{Q}(\sqrt d)$ với $d = -1, -5, -23, -26, -163$.

## Mọi trường khác có một số nguyên tố phân nhánh

Định lý cho $\mathfrak{a} = \mathcal{O}_K$ có một hệ quả về biệt thức.

::: theorem thm:geon-ramified-prime (Biệt thức khác $\pm1$)
Cho $K$ là một trường số bậc $n$. Khi đó
$$ \lvert d_K \rvert \geq \Bigl( \frac\pi4 \Bigr)^{2r_2}\Bigl( \frac{n^n}{n!} \Bigr)^2 \geq \frac{\pi^n}{4} . $$ {#eq:geon-lower}
Nếu $K \neq \mathbb{Q}$ thì $\lvert d_K \rvert > 1$, và ít nhất một số nguyên tố phân nhánh trong $K$.
:::

::: proof
Iđêan $\mathcal{O}_K$ chứa $\alpha \neq 0$ với $1 \leq \lvert\operatorname{N}(\alpha)\rvert \leq M_K$. Vậy $M_K \geq 1$, và đây là bất đẳng thức thứ nhất. Vì $2r_2 \leq n$ và $\frac\pi4 < 1$, số hạng ở giữa ít nhất là
$$ a_n = \Bigl( \frac\pi4 \Bigr)^n\Bigl( \frac{n^n}{n!} \Bigr)^2 . $$
Ở đây $a_1 = \frac\pi4$, và
$$ \frac{a_{n+1}}{a_n} = \frac\pi4\Bigl( 1 + \frac1n \Bigr)^{2n} \geq \frac\pi4 \cdot 2^2 = \pi , $$
vì $(1 + \frac1n)^n \geq 1 + n \cdot \frac1n = 2$. Vậy $a_n \geq \frac\pi4\pi^{n-1} = \frac{\pi^n}{4}$.

Với $n \geq 2$, số này ít nhất là $\frac{\pi^2}{4} = 2.46\ldots > 1$. Vậy $d_K \neq \pm1$, và một số nguyên tố $p$ nào đó chia hết $d_K$. Theo @thm:ramk-discriminant, nó phân nhánh trong $K$.
:::

::: lean thm:geon-ramified-prime
:::

Vậy $\mathbb{Q}$ không có mở rộng không phân nhánh nào ngoài chính nó. Lý do là hình học. Nếu $\lvert d_K \rvert$ bằng $1$ với một $n \geq 2$ nào đó thì dàn $j_K(\mathcal{O}_K)$ sẽ có đối thể tích nhỏ đến mức một số nguyên của $K$ khác $0$ có chuẩn nằm giữa $-1$ và $1$.

::: check chk:geon-bound
1. Tính $M_K$ với $K = \mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$ và $\mathbb{Q}(\sqrt{-7})$. Từ đó suy ra điều gì về các iđêan của các trường này?
2. Iđêan $(2, 1 + \sqrt{-5})$ có chuẩn $2$. Áp dụng @alg:geon-short cho nó bằng tay.
3. Chứng tỏ rằng một trường bậc ba có $\lvert d_K \rvert \geq 13$, và một trường bậc ba với ba phép nhúng thực có $d_K \geq 21$.
:::
