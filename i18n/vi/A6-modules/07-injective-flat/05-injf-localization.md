---
title: Địa phương hóa môđun
source: content/A6-modules/07-injective-flat/05-injf-localization.md
source_hash: "9c566958"
translator: agent
reviewed_by: ""
---

## Phân số với tử số trong một môđun

Trong mục này và mục sau, $R$ là một vành giao hoán. A4 đã dựng vành các thương $S^{-1}R$ của một miền nguyên. Bây giờ ta cho phép tử số của các phân số nằm trong một môđun. Lấy $M = \mathbb{Z}/12$ và cho các mẫu số là các số nguyên lẻ. Một phân số là $m/s$ với $m \in \mathbb{Z}/12$ và $s$ lẻ. Vì $3$ là một mẫu số, nó phải trở thành một phần tử khả nghịch. Nhưng $3 \cdot 4 = 0$ trong $\mathbb{Z}/12$, nên $4/1$ phải bằng $0$. Quy tắc của A4, $m/s = m'/s'$ khi $s'm = sm'$, không làm cho $4/1$ bằng $0/1$, và ở đây nó thậm chí không có tính bắc cầu. Thật vậy $4/1 \sim 0/3$, vì $3 \cdot 4 = 0 = 1 \cdot 0$ trong $\mathbb{Z}/12$, và $0/3 \sim 0/1$. Nhưng $1 \cdot 4 \neq 1 \cdot 0$. Một thừa số phụ $u$ lấy từ các mẫu số sửa được điều này.

::: definition def:injf-localized-module (Môđun địa phương hóa)
Cho $R$ là một vành giao hoán, $S$ là một tập nhân của $R$, và $M$ là một $R$-môđun. Trên $M \times S$, đặt $(m, s) \sim (m', s')$ khi $u(s'm - sm') = 0$ với một $u \in S$ nào đó. **Môđun địa phương hóa** $S^{-1}M$ là tập các lớp $m/s$ của các cặp, với
$$ \frac{m}{s} + \frac{m'}{s'} = \frac{s'm + sm'}{ss'}, \qquad \frac{r}{t} \cdot \frac{m}{s} = \frac{rm}{ts} . $$ {#eq:injf-operations}
Với một iđêan nguyên tố $\mathfrak{p}$ của $R$, $M_{\mathfrak{p}}$ là $S^{-1}M$ với $S = R \setminus \mathfrak{p}$. Với $R = \mathbb{Z}$ và một số nguyên tố $p$, ta viết $M_{(p)}$ thay cho $M_{p\mathbb{Z}}$.
:::

::: lean def:injf-localized-module
:::

Quan hệ này có tính bắc cầu. Nếu $u(s'm - sm') = 0$ và $v(s''m' - s'm'') = 0$, thì
$$ uvs'(s''m - sm'') = vs'' \cdot u(s'm - sm') + us \cdot v(s''m' - s'm'') = 0 , $$
và $uvs' \in S$. Việc kiểm tra rằng các phép toán @eq:injf-operations xác định tốt và tuân theo các quy tắc của một môđun cũng thuộc loại này. Với $M = R$, chúng cho vành $S^{-1}R$, và $S^{-1}M$ là một $S^{-1}R$-môđun. Nếu $R$ là một miền nguyên và $0 \notin S$, thì có thể giản ước thừa số $u$, và $S^{-1}R$ là vành các thương của @def:idom-ring-of-fractions. Vậy $\mathbb{Z}_{(p)}$ là vành các phân số $a/b$ với $p \nmid b$ (@ex:idom-rings-of-fractions).

Ánh xạ $\lambda: M \to S^{-1}M$, $\lambda(m) = m/1$, là $R$-tuyến tính. Hạt nhân của nó là tập các $m$ sao cho $um = 0$ với một $u \in S$ nào đó. Nếu $0 \in S$, thì $S^{-1}M = 0$.

::: example ex:injf-z12 (Các địa phương hóa của các số nguyên modulo 12)
Cho $M = \mathbb{Z}/12$. Tại số nguyên tố $2$, số lẻ $3$ triệt tiêu $4$ và $8$, và không số lẻ nào triệt tiêu các phần tử còn lại, nên $\ker \lambda = \{0, 4, 8\}$. Với $s$ lẻ, chọn $t$ sao cho $st \equiv 1 \pmod 4$. Khi đó $m/s = tm/1$, vì $3(m - stm) = 3(1 - st)m = 0$ trong $\mathbb{Z}/12$. Vậy $\lambda$ là toàn ánh, và $M_{(2)} \cong M/\{0, 4, 8\} \cong \mathbb{Z}/4$ (@fig:injf-localization). Tương tự, $4$ triệt tiêu $\{0, 3, 6, 9\}$, và $M_{(3)} \cong \mathbb{Z}/3$. Với một số nguyên tố $p \geq 5$, số $12$ nằm trong $S = \mathbb{Z} \setminus p\mathbb{Z}$ và triệt tiêu $M$, nên $M_{(p)} = 0$.
:::

::: figure fig:injf-localization {fig=a6-injf-localization width=0.9}
Các ánh xạ $\lambda$ từ $\mathbb{Z}/12$ tới các địa phương hóa của nó. (a) $\lambda: \mathbb{Z}/12 \to (\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$. (b) $\lambda: \mathbb{Z}/12 \to (\mathbb{Z}/12)_{(3)} \cong \mathbb{Z}/3$. Mỗi phần tử đi tới số dư của nó modulo $4$ hoặc modulo $3$. Các hạt nhân $\{0, 4, 8\}$ và $\{0, 3, 6, 9\}$ là các phần tử bị triệt tiêu bởi $3$ và bởi $4$, những số trở thành phần tử khả nghịch.
:::

## Địa phương hóa là một tích tensor

::: theorem thm:injf-localization-tensor (Địa phương hóa là một tích tensor)
Cho $R$ là một vành giao hoán, $S$ là một tập nhân và $M$ là một $R$-môđun. Có một đẳng cấu $S^{-1}R$-môđun
$$ S^{-1}R \otimes_R M \cong S^{-1}M, \qquad \frac{r}{s} \otimes m \mapsto \frac{rm}{s} , $$
với nghịch đảo $m/s \mapsto (1/s) \otimes m$.
:::

::: proof
Ánh xạ $\beta(r/s, m) = rm/s$ xác định tốt: nếu $u(s'r - sr') = 0$, thì $u(s'rm - sr'm) = 0$, nên $rm/s = r'm/s'$. Nó cộng tính theo từng biến, và $\beta((r/s)a, m) = \beta(r/s, am)$ với $a \in R$. Theo @thm:tnsm-universal, nó cho một đồng cấu $\varphi$ với $\varphi((r/s) \otimes m) = rm/s$.

Đặt $\psi(m/s) = (1/s) \otimes m$. Nếu $u(s'm - sm') = 0$, thì
$$ \frac1s \otimes m = \frac{us'}{uss'} \otimes m = \frac{1}{uss'} \otimes us'm = \frac{1}{uss'} \otimes usm' = \frac{1}{s'} \otimes m' , $$
nên $\psi$ xác định tốt. Nó cộng tính, vì $(1/ss') \otimes (s'm + sm') = (1/s) \otimes m + (1/s') \otimes m'$. Bây giờ $\varphi\psi(m/s) = m/s$, và $\psi\varphi((r/s) \otimes m) = (1/s) \otimes rm = (r/s) \otimes m$. Các tensor thuần sinh ra $S^{-1}R \otimes_R M$, nên $\psi\varphi$ là ánh xạ đồng nhất. Theo @eq:injf-operations, $\varphi$ là $S^{-1}R$-tuyến tính.
:::

::: lean thm:injf-localization-tensor
:::

Vậy $\mathbb{Q} \otimes M \cong S^{-1}M$ với $S = \mathbb{Z} \setminus \{0\}$, và phép địa phương hóa này triệt tiêu phần xoắn của $M$, như @prop:tnsm-q-torsion đã tìm ra. Cho $n = p^e m$ với $p \nmid m$. Theo @prop:snf-crt-split, $\mathbb{Z}/n \cong \mathbb{Z}/p^e \oplus \mathbb{Z}/m$. Số $m$ nằm trong $S = \mathbb{Z} \setminus p\mathbb{Z}$ và triệt tiêu $\mathbb{Z}/m$, nên $(\mathbb{Z}/m)_{(p)} = 0$. Mỗi $s \in S$ là phần tử khả nghịch modulo $p^e$, nên $\lambda: \mathbb{Z}/p^e \to (\mathbb{Z}/p^e)_{(p)}$ là đơn ánh, và nó là toàn ánh, vì $x/s = s^{-1}x/1$. Theo @prop:tnsm-direct-sums, phép địa phương hóa bảo toàn tổng trực tiếp, nên
$$ \mathbb{Z}_{(p)} \otimes \mathbb{Z}/n \cong (\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e . $$ {#eq:injf-zp-zn}
Điều này cho các địa phương hóa của mỗi nhóm abel hữu hạn từ các nhân tử bất biến của nó.

::: algorithm alg:injf-localize (Địa phương hóa một nhóm abel hữu hạn) {lean="none: chứng minh cần địa phương hóa của một nhóm cyclic hữu hạn tại một số nguyên tố và việc theo dõi các nhân tử bất biến, mà Mathlib không có"}
Đầu vào: các nhân tử bất biến $d_1 \mid d_2 \mid \dots \mid d_k$ của một nhóm abel hữu hạn $A$, và một số nguyên tố $p$. Đầu ra: các nhân tử bất biến của $A_{(p)}$.

1. với mỗi $i$: $e_i \gets$ số mũ của $p$ trong $d_i$
2. trả về các số $p^{e_i}$ với $e_i > 0$, theo thứ tự
:::

Vì $d_i$ chia hết $d_{i+1}$, ta có $e_i \leq e_{i+1}$, nên đầu ra lại là một xích các nhân tử bất biến. Với $A = \mathbb{Z}/6 \oplus \mathbb{Z}/60$, các địa phương hóa là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$ tại $2$, $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ tại $3$, và $\mathbb{Z}/5$ tại $5$. Cấp của chúng là $8$, $9$ và $5$, với tích $360 = 6 \cdot 60$. Tổng quát, $A \cong \bigoplus_p A_{(p)}$, theo @prop:snf-crt-split áp dụng cho từng nhân tử bất biến. Hàm `Localize` trong `examples/A6/injflat` làm theo thuật toán, và `TestLocalize` kiểm tra ví dụ này.

```go file=examples/A6/injflat/injflat.go region=localize
var out []int64
for _, di := range d {
    q := int64(1)
    for di%p == 0 {
        q, di = q*p, di/p
    }
    if q > 1 {
        out = append(out, q)
    }
}
```

## Địa phương hóa là khớp

::: proposition prop:injf-localization-exact (Địa phương hóa là khớp)
Cho $R$ là một vành giao hoán và $S$ là một tập nhân. Với một ánh xạ tuyến tính $f: A \to B$, đặt $S^{-1}f(a/s) = f(a)/s$.

1. Nếu $A \xrightarrow{f} B \xrightarrow{g} C$ khớp tại $B$, thì $S^{-1}A \xrightarrow{S^{-1}f} S^{-1}B \xrightarrow{S^{-1}g} S^{-1}C$ khớp tại $S^{-1}B$.
2. $S^{-1}R$ là một $R$-môđun phẳng.
:::

::: proof
1. Vì $gf = 0$, ta có $S^{-1}g\, S^{-1}f = 0$. Cho $g(b)/s = 0$ trong $S^{-1}C$. Khi đó $u\,g(b) = 0$ với một $u \in S$ nào đó, nên $g(ub) = 0$ và $ub = f(a)$ với một $a \in A$ nào đó. Do đó $b/s = ub/(us) = S^{-1}f(a/(us))$.

2. Cho $f: A \to B$ là đơn ánh. Theo @thm:injf-localization-tensor và đẳng cấu $a \otimes x \mapsto x \otimes a$ từ $A \otimes S^{-1}R$ tới $S^{-1}R \otimes A$, ánh xạ $f \otimes 1$ trở thành $S^{-1}f$. Theo phần 1, với dãy khớp $0 \to A \to B$, ánh xạ $S^{-1}f$ là đơn ánh.
:::

::: lean prop:injf-localization-exact
:::

Vậy $\mathbb{Z}_{(p)}$, $\mathbb{Z}[1/2]$ và $\mathbb{Q}$ là các $\mathbb{Z}$-môđun phẳng, và không môđun nào trong chúng là xạ ảnh (@prop:injf-q-not-projective, @exr:injf-zp-not-projective). Điều này cho một chứng minh thứ hai rằng $\mathbb{Q}$ phẳng, không cần @lem:injf-finite.

::: check chk:injf-localization
1. Tìm hạt nhân của $\lambda: \mathbb{Z}/18 \to (\mathbb{Z}/18)_{(3)}$, và nhóm $(\mathbb{Z}/18)_{(3)}$.
2. Tìm $(\mathbb{Z}/2 \oplus \mathbb{Z}/36)_{(2)}$ và $(\mathbb{Z}/2 \oplus \mathbb{Z}/36)_{(3)}$.
3. Chứng minh rằng $\mathbb{Z}[1/2] \otimes \mathbb{Z}/6 \cong \mathbb{Z}/3$, trong đó $\mathbb{Z}[1/2] = S^{-1}\mathbb{Z}$ với $S = \{1, 2, 4, 8, \dots\}$.
:::
