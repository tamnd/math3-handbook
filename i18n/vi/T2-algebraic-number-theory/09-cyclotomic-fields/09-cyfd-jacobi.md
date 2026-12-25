---
title: "Tổng Jacobi và một đường cong bậc ba"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/09-cyfd-jacobi.md
source_hash: "2fe005ef"
translator: agent
reviewed_by: ""
---

Phương trình Fermat $x^3 + y^3 = 1$ chỉ có hai điểm hữu tỉ. Trên một trường hữu hạn $\mathbb{F}_p$, nó có khoảng $p$ điểm, và độ lệch khỏi $p$ là một số có ý nghĩa số học. Trong mục này, ta tìm số đó bằng các tổng của các căn của đơn vị, và ta dùng vành $\mathbb{Z}[\omega]$ một lần nữa. Trong mục này $p$ là số nguyên tố của trường hữu hạn, và các căn của đơn vị trong $\mathbb{Z}[\omega]$ có cấp $3$.

## Các đặc trưng và các tổng

Một đặc trưng của $\mathbb{F}_p^\times$ là một đồng cấu $\chi$ từ nhóm này tới $\mathbb{C}^\times$. Các giá trị của nó là các căn của đơn vị. Đặc trưng tầm thường $\chi_0$ có mọi giá trị bằng $1$. Ta mở rộng các đặc trưng tới $0$ bằng $\chi_0(0) = 1$ và $\chi(0) = 0$ với $\chi \neq \chi_0$. Với $\chi \neq \chi_0$, ta có $\sum_t \chi(t) = 0$. Tổng Gauss của $\chi \neq \chi_0$ là $g(\chi) = \sum_{t \in \mathbb{F}_p}\chi(t)\zeta_p^t$. Trong T1, nó được định nghĩa cho ký hiệu Legendre (T1, @def:rcp-gauss-sum).

::: definition def:cyfd-jacobi (Tổng Jacobi)
Ta gọi **tổng Jacobi** của hai đặc trưng $\chi$ và $\psi$ của $\mathbb{F}_p^\times$ là
$$ J(\chi, \psi) = \sum_{t \in \mathbb{F}_p}\chi(t)\psi(1 - t) . $$ {#eq:cyfd-jacobi}
:::

::: lean def:cyfd-jacobi
:::

Nếu các giá trị của $\chi$ và $\psi$ là các căn bậc $n$ của đơn vị thì $J(\chi, \psi)$ là một số nguyên chia đường tròn trong $\mathbb{Z}[\zeta_n]$. Giá trị tuyệt đối của nó được biết trong mọi trường hợp.

::: proposition prop:cyfd-jacobi (Các giá trị của tổng Jacobi)
Cho $\chi$ và $\psi$ là các đặc trưng không tầm thường của $\mathbb{F}_p^\times$.

(a) $J(\chi_0, \chi_0) = p$ và $J(\chi_0, \chi) = J(\chi, \chi_0) = 0$.

(b) $J(\chi, \bar\chi) = -\chi(-1)$.

(c) $g(\chi)g(\bar\chi) = \chi(-1)p$ và $\lvert g(\chi) \rvert = \sqrt p$.

(d) Nếu $\chi\psi \neq \chi_0$ thì $g(\chi)g(\psi) = J(\chi, \psi)\,g(\chi\psi)$ và $\lvert J(\chi, \psi) \rvert = \sqrt p$.
:::

::: lean prop:cyfd-jacobi
:::

@exr:cyfd-jacobi yêu cầu chứng minh này. Mọi phần là các phép đổi thứ tự lấy tổng. @fig:cyfd-jacobi cho thấy phần (d) với các đặc trưng cấp $3$.

## Đếm điểm

Cho $p \equiv 1 \pmod 3$, và cho $\chi$ là một đặc trưng cấp $3$. Số các $x \in \mathbb{F}_p$ với $x^3 = a$ là
$$ \chi_0(a) + \chi(a) + \bar\chi(a) . $$ {#eq:cyfd-cube-count}
Với $a = 0$, số này là $1$. Với $a \neq 0$, nó là $3$ hoặc $0$. Nếu $a$ là một lập phương thì cả ba số hạng là $1$, và có ba căn bậc ba vì $\mathbb{F}_p$ chứa ba căn bậc ba của đơn vị. Nếu $a$ không phải một lập phương thì $\chi(a)$ là $\omega$ hoặc $\omega^2$, và tổng là $1 + \omega + \omega^2 = 0$.

::: theorem thm:cyfd-cubic-count (Các điểm của một đường cong bậc ba) {lean="none: phép đếm các điểm modulo p qua cách viết 4p thành A bình phương cộng 27 lần B bình phương là một phép tính dài với các đặc trưng bậc ba mà Mathlib không có"}
Cho $p \equiv 1 \pmod 3$ là một số nguyên tố. Có các số nguyên $A$ và $B$ với
$$ 4p = A^2 + 27B^2 \quad \text{và} \quad A \equiv 1 \pmod 3 . $$ {#eq:cyfd-four-p}
Các điều kiện này xác định duy nhất $A$ và $\lvert B \rvert$. Số các cặp $(x, y) \in \mathbb{F}_p^2$ với $x^3 + y^3 = 1$ là $p - 2 + A$.
:::

::: proof
*Phép đếm.* Theo @eq:cyfd-cube-count, số điểm là
$$ \sum_{t \in \mathbb{F}_p}\bigl(\chi_0(t) + \chi(t) + \bar\chi(t)\bigr)\bigl(\chi_0(1 - t) + \chi(1 - t) + \bar\chi(1 - t)\bigr) . $$
Đây là một tổng của chín tổng Jacobi. Theo @prop:cyfd-jacobi, số hạng $J(\chi_0, \chi_0)$ là $p$, và bốn số hạng khác có $\chi_0$ là $0$. Ta có $\chi(-1) = \chi((-1)^3) = \chi(-1)^3 = 1$, nên $J(\chi, \bar\chi)$ và $J(\bar\chi, \chi)$ là $-1$. Còn lại hai số hạng cuối $J = J(\chi, \chi)$ và $J(\bar\chi, \bar\chi) = \bar J$. Vậy số điểm là $p - 2 + J + \bar J$. Ta đặt $A = J + \bar J$.

*Đồng dư.* Theo @prop:cyfd-jacobi, $g(\chi)^2 = J\,g(\bar\chi)$, và $g(\chi)g(\bar\chi) = p$. Vậy $g(\chi)^3 = pJ$. Modulo $3$ trong vành của mọi số nguyên đại số, lũy thừa bậc ba có tính cộng, nên
$$ g(\chi)^3 \equiv \sum_{t \neq 0}\chi(t)^3\zeta_p^{3t} = \sum_{t \neq 0}\zeta_p^{3t} = -1 \pmod 3 . $$
Với $p \equiv 1 \pmod 3$ ta được $J \equiv -1 \pmod 3$. Vậy $\frac{J+1}{3}$ là một số nguyên đại số trong $\mathbb{Q}(\omega)$, và nó nằm trong $\mathbb{Z}[\omega]$. Viết $J = a + b\omega$ với các số nguyên $a$ và $b$. Khi đó $a \equiv -1$ và $b \equiv 0 \pmod 3$. Vậy $A = J + \bar J = 2a - b \equiv 1 \pmod 3$. Cho $b = 3B$. Từ $\lvert J \rvert^2 = p$ ta được
$$ 4p = 4(a^2 - ab + b^2) = (2a - b)^2 + 3b^2 = A^2 + 27B^2 . $$

*Tính duy nhất.* Cho $4p = A^2 + 27B^2$. Khi đó $A$ và $B$ cùng tính chẵn lẻ. Vậy
$$ \pi = \frac{A + 3B\sqrt{-3}}{2} = \frac{A + 3B}{2} + 3B\omega $$
nằm trong $\mathbb{Z}[\omega]$, và $\operatorname{N}(\pi) = p$. Modulo $3$, nó đồng dư với một số nguyên, khác $0$ vì $3 \nmid p$. Vậy $\pi \equiv \pm1 \pmod 3$. Cho $\pi'$ đến từ một nghiệm thứ hai $A', B'$ theo cùng cách. Mỗi số trong hai số sinh ra một nguyên tố trên $p$, và chỉ có hai nguyên tố như vậy, $(\pi)$ và $(\bar\pi)$. Ta có thể đổi dấu của $B'$, nên cho $(\pi') = (\pi)$. Khi đó $\pi' = u\pi$ với một đơn vị $u$, và $u \equiv \pm1 \pmod 3$. Theo @lem:cyfd-unit-three, $u = \pm1$, nên $A' = \pm A$ và $B' = \pm B$. Nếu $A \equiv A' \equiv 1 \pmod 3$ thì $A' = A$.
:::

::: figure fig:cyfd-jacobi {fig=t2-cyfd-jacobi width=0.95}
Tổng Jacobi $J(\chi, \chi)$ của một đặc trưng cấp $3$ với $p = 7$, $13$ và $19$, trong vành $\mathbb{Z}[\omega]$. Nó nằm trên đường tròn bán kính $\sqrt p$. Số $A$ là hai lần phần thực của nó.
:::

::: example ex:cyfd-counts (Năm phép đếm)
| $p$ | $7$ | $13$ | $19$ | $31$ | $37$ |
|---|---|---|---|---|---|
| $A$ | $1$ | $-5$ | $7$ | $4$ | $-11$ |
| $\lvert B \rvert$ | $1$ | $1$ | $1$ | $2$ | $1$ |
| số điểm | $6$ | $6$ | $24$ | $33$ | $24$ |

Với $p = 7$, các lập phương là $0, 1, 6$. Tổng của hai số trong đó là $1$ chỉ dưới dạng $0 + 1$ và $1 + 0$, và mỗi cách cho $3$ điểm. Với $p = 13$, số điểm lại là $6$, nhỏ hơn $13$ nhiều. Ta đếm các điểm afin, tức là các cặp $(x, y)$. Đường cong xạ ảnh $x^3 + y^3 = z^3$ có thêm ba điểm với $z = 0$, nên có $p + 1 + A$ điểm.
:::

Từ $4p = A^2 + 27B^2$ ta được $\lvert A \rvert < 2\sqrt p$. Vậy số điểm lệch khỏi $p - 2$ ít hơn $2\sqrt p$ (@fig:cyfd-counts). Với $p \equiv 2 \pmod 3$, mọi phần tử có đúng một căn bậc ba, và số điểm đúng bằng $p$. Với $p = 3$, phương trình là $x + y = 1$, và có $3$ điểm.

::: figure fig:cyfd-counts {fig=t2-cyfd-counts width=0.95}
Số điểm của $x^3 + y^3 = 1$ trừ đi $p - 2$, với các số nguyên tố $p \equiv 1 \pmod 3$ dưới $200$. Số này là $A$. Các đường cong là $\pm2\sqrt p$.
:::

::: algorithm alg:cyfd-jacobi (Tổng Jacobi và các điểm) {lean="none: đầu ra của thuật toán dựa trên phép đếm điểm qua một tổng Jacobi, mà Mathlib không có"}
Đầu vào: một số nguyên tố $p \equiv 1 \pmod 3$. Đầu ra: các số nguyên $a, b$ với $J(\chi, \chi) = a + b\omega$ cho đặc trưng có $\chi(h) = \omega$ tại căn nguyên thủy nhỏ nhất $h$. Từ chúng ta được số điểm, $A$ và $B$.

```go file=examples/T2/cyclotomic/cyclotomic.go region=jacobi
// Jacobi returns a and b with J(chi, chi) = a + b*omega for a cubic character
// chi of F_p. The prime p must be 1 modulo 3.
func Jacobi(p int64) (a, b int64) {
    g := PrimitiveRoot(p)
    ind := make([]int64, p) // chi(x) = omega^ind[x]
    for k, x := int64(0), int64(1); k < p-1; k++ {
        ind[x] = k % 3
        x = x * g % p
    }
    var n [3]int64 // n[i] counts the t with chi(t)chi(1-t) = omega^i
    for t := int64(2); t < p; t++ {
        n[(ind[t]+ind[p+1-t])%3]++
    }
    return n[0] - n[2], n[1] - n[2] // omega^2 = -1 - omega
}

// CubicCount returns the number of points of x^3 + y^3 = 1 over F_p, and the
// integers A and B with 4p = A^2 + 27B^2 and A = 1 modulo 3.
func CubicCount(p int64) (points, A, B int64) {
    a, b := Jacobi(p)
    A, B = 2*a-b, b/3
    return p - 2 + A, A, B
}
```
:::

Đếm trực tiếp mọi cặp cần $p^2$ bước, còn chương trình này cần khoảng $p$ bước.

## Khi nào 2 là một lập phương?

Phép đếm có một tính đối xứng, và nó trả lời một câu hỏi từ Chương 4 (@sec:ramk-shapes).

::: corollary cor:cyfd-two-cube (Đặc trưng bậc ba của $2$) {lean="none: chứng minh dùng phép đếm điểm qua một tổng Jacobi, mà Mathlib không có"}
Cho $p \equiv 1 \pmod 3$. Khi đó $2$ là một lập phương modulo $p$ khi và chỉ khi $p = c^2 + 27d^2$ với các số nguyên $c$ và $d$.
:::

::: proof
Ánh xạ $(x, y) \mapsto (y, x)$ đưa các điểm tới các điểm. Vậy số điểm có cùng tính chẵn lẻ với số điểm bất động, là các $x$ với $2x^3 = 1$. Số này là $3$ nếu $2$ là một lập phương và $0$ nếu không. Vậy $2$ là một lập phương khi và chỉ khi $p - 2 + A$ lẻ, tức là khi $A$ chẵn. Khi đó $B$ cũng chẵn, và $p = (A/2)^2 + 27(B/2)^2$. Ngược lại, cho $p = c^2 + 27d^2$. Khi đó $4p = (2c)^2 + 27(2d)^2$, và theo tính duy nhất $A = \pm2c$ là chẵn.
:::

Các số nguyên tố đầu tiên như vậy là $31 = 2^2 + 27$, $43 = 4^2 + 27$, $109 = 1 + 27 \cdot 4$ và $127 = 10^2 + 27$. Chẳng hạn $4^3 = 64 \equiv 2 \pmod{31}$.

## Iđêan nguyên tố của một tổng Jacobi

Số $J = J(\chi, \chi)$ có chuẩn $p$, nên $(J)$ là một trong hai nguyên tố trên $p$. Đó là nguyên tố nào? Đặc trưng quyết định. Với một nguyên tố $\mathfrak{p}$ trên $p$, trường thặng dư $\mathbb{Z}[\omega]/\mathfrak{p}$ là $\mathbb{F}_p$, và $1, \omega, \omega^2$ khác nhau trong đó. Với $a \not\equiv 0$, lũy thừa $a^{(p-1)/3}$ là một căn bậc ba của $1$ trong $\mathbb{F}_p$. Vậy có đúng một đặc trưng với
$$ \chi(a) \equiv a^{(p-1)/3} \pmod{\mathfrak{p}} \quad \text{với mọi } a \in \mathbb{F}_p . $$ {#eq:cyfd-cubic-symbol}

::: proposition prop:cyfd-jacobi-prime (Nhân tử cho số mũ 3) {lean="none: sự phân tích tổng Jacobi trong vành các số nguyên Eisenstein cần sự phân tích của p trong vành đó cùng với một đặc trưng bậc ba, một lập luận dài mà Mathlib không có"}
Với đặc trưng của @eq:cyfd-cubic-symbol, ta có $(J(\chi, \chi)) = \mathfrak{p}$.
:::

::: proof
Cho $m = \frac{p-1}{3}$. Khi đó $J(\chi, \chi) \equiv \sum_{t \in \mathbb{F}_p}t^m(1 - t)^m \pmod{\mathfrak{p}}$. Đây là một tổng các giá trị của một đa thức bậc $2m < p - 1$. Với $0 \leq j < p - 1$, tổng $\sum_t t^j$ trên $\mathbb{F}_p$ là $0$. Với $j = 0$, nó là $p$, và với $j > 0$, nó được nhân với $h^j \neq 1$ nếu ta thay $t$ bởi $ht$ với một căn nguyên thủy $h$. Vậy $J(\chi, \chi) \in \mathfrak{p}$. Chuẩn của iđêan $(J(\chi, \chi))$ là $p$, nên iđêan này là $\mathfrak{p}$.
:::

Vậy tổng Jacobi là một phần tử sinh của $\mathfrak{p}$ mà ta có được từ một công thức. Với $n$ lớn hơn, cho $\chi$ và $\psi$ là các đặc trưng có cấp là ước của $n$ sao cho $\chi$, $\psi$ và $\chi\psi$ không tầm thường. Khi đó iđêan $(J(\chi, \psi))$ trong $\mathbb{Z}[\zeta_n]$ là một tích các liên hợp của $\mathfrak{p}$, nói chung là nhiều hơn một liên hợp. Ta phát biểu điều này mà không chứng minh. Nó là một hệ thức giữa các lớp iđêan, và mục sau nói thêm về nó.

::: check chk:cyfd-jacobi
1. Tính $J(\chi, \chi)$ với $p = 7$ và đặc trưng có $\chi(3) = \omega$, trực tiếp từ định nghĩa.
2. Tìm $A$ và $\lvert B \rvert$ với $p = 61$, và số điểm.
3. $x^3 + y^3 = 1$ có bao nhiêu điểm trên $\mathbb{F}_{11}$?
:::
