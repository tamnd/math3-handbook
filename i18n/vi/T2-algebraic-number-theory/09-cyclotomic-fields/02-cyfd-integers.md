---
title: "Vành các số nguyên của một trường chia đường tròn"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/02-cyfd-integers.md
source_hash: "dacdbf55"
translator: agent
reviewed_by: ""
---

Kummer tính toán trong $\mathbb{Z}[\zeta_n]$ vì các phần tử của nó dễ viết ra. Thoạt nhìn, vành các số nguyên của $\mathbb{Q}(\zeta_n)$ có thể lớn hơn. Với các trường bậc hai, vành $\mathbb{Z}[\sqrt d]$ quá nhỏ khi $d \equiv 1 \pmod 4$, và trong Chương 2 ta đã thấy một trường bậc ba không có cơ sở lũy thừa. Với $n = p$ nguyên tố, ta đã chứng minh đẳng thức trong @ex:nrmd-cyclotomic. Bây giờ ta chứng minh nó cho mọi $n$, như các Chương 1, 2 và 4 đã hứa.

## Có những trường nào

Trường $\mathbb{Q}(\zeta_n)$ có bậc $\varphi(n)$ trên $\mathbb{Q}$ (A5, @thm:cycl-irreducible). Với $n = 1$ và $n = 2$, nó là $\mathbb{Q}$. Nếu $n = 2s$ với $s$ lẻ thì $-\zeta_s$ có cấp $2s$, nên $\mathbb{Q}(\zeta_{2s}) = \mathbb{Q}(\zeta_s)$, và cũng có $\mathbb{Z}[\zeta_{2s}] = \mathbb{Z}[\zeta_s]$. Vậy ta có thể bỏ qua các số $n \equiv 2 \pmod 4$. Các $n$ khác cho các trường khác nhau, vì theo @ex:nfld-cyclotomic-w số các căn của đơn vị trong $\mathbb{Q}(\zeta_n)$ là $n$ với $n$ chẵn và $2n$ với $n$ lẻ.

## Lũy thừa của số nguyên tố

Cho $q = p^k$ là một lũy thừa của một số nguyên tố với $q > 2$, và cho $m = \varphi(q) = p^{k-1}(p - 1)$. Đa thức tối tiểu của $\zeta_q$ là
$$ \Phi_q(x) = \Phi_p\bigl(x^{q/p}\bigr) = 1 + x^{q/p} + x^{2q/p} + \dots + x^{(p-1)q/p} . $$

::: lemma lem:cyfd-lambda (Nguyên tố trên $p$)
Cho $\lambda = 1 - \zeta_q$. Khi đó $\operatorname{N}(\lambda) = p$, và $(p) = (\lambda)^m$ trong vành các số nguyên của $\mathbb{Q}(\zeta_q)$. Vậy $p$ phân nhánh hoàn toàn, và $(\lambda)$ là nguyên tố duy nhất trên $p$. Trường thặng dư của nó là $\mathbb{F}_p$.
:::

::: proof
Chuẩn của $\lambda$ là tích các liên hợp $1 - \zeta_q^a$ của nó với $1 \leq a < q$ và $p \nmid a$. Đây là $\Phi_q(1) = p$. Với một $a$ như vậy, chọn $b \geq 1$ với $ab \equiv 1 \pmod q$. Khi đó
$$ \frac{1 - \zeta_q^a}{1 - \zeta_q} = 1 + \zeta_q + \dots + \zeta_q^{a-1} , \qquad \frac{1 - \zeta_q}{1 - \zeta_q^a} = \frac{1 - \zeta_q^{ab}}{1 - \zeta_q^a} = 1 + \zeta_q^a + \dots + \zeta_q^{a(b-1)} . $$ {#eq:cyfd-ratio}
Vậy thương và nghịch đảo của nó đều là các số nguyên, và thương là một đơn vị. Do đó $p$ là một đơn vị nhân $\lambda^m$, và $(p) = (\lambda)^m$. Bậc là $m$, nên $\sum e_i f_i = m$ (@thm:ramk-fundamental) chỉ để lại một nguyên tố với $e = m$ và $f = 1$.
:::

::: lean lem:cyfd-lambda
:::

::: proposition prop:cyfd-prime-power (Các số nguyên cho một lũy thừa của số nguyên tố)
Vành các số nguyên của $\mathbb{Q}(\zeta_q)$ là $\mathbb{Z}[\zeta_q]$, và biệt thức là $\pm$ một lũy thừa của $p$.
:::

::: proof
Trước hết, ta xét biệt thức $D$ của $1, \zeta_q, \dots, \zeta_q^{m-1}$. Theo @prop:nrmd-power-basis, nó là $\pm\operatorname{N}(\Phi_q'(\zeta_q))$. Ta lấy đạo hàm $x^q - 1 = \Phi_q(x)h(x)$, trong đó $h(x) = x^{q/p} - 1$, rồi đặt $x = \zeta_q$. Điều này cho $q\zeta_q^{q-1} = \Phi_q'(\zeta_q)h(\zeta_q)$. Cả ba nhân tử là các số nguyên, nên $\operatorname{N}(\Phi_q'(\zeta_q))$ chia hết $\operatorname{N}(q) = q^m$. Vậy $D$ là $\pm$ một lũy thừa của $p$. Theo @thm:nrmd-index, chỉ số của $\mathbb{Z}[\zeta_q]$ trong vành các số nguyên có bình phương chia hết $D$, nên chỉ số là một lũy thừa của $p$.

Bây giờ ta chứng tỏ rằng $p$ không chia hết chỉ số. Vành $\mathbb{Z}[\zeta_q]$ cũng là $\mathbb{Z}[\zeta_q - 1]$, và đa thức tối tiểu của $\zeta_q - 1$ là $g(x) = \Phi_q(x + 1)$. Modulo $p$ ta có $\Phi_q(x) \cdot (x - 1)^{q/p} = (x - 1)^q$, nên $\Phi_q(x) \equiv (x - 1)^m$ và $g(x) \equiv x^m$. Hệ số tự do là $g(0) = \Phi_q(1) = p$. Vậy $g$ là một đa thức Eisenstein tại $p$, và theo @lem:nrmd-eisenstein, $p$ không chia hết chỉ số. Chỉ số là $1$.
:::

::: lean prop:cyfd-prime-power
:::

## Trường hợp tổng quát

Bước đi từ các lũy thừa của số nguyên tố tới mọi $n$ dùng trường hợp thành của hai trường có biệt thức nguyên tố cùng nhau.

::: theorem thm:cyfd-integers (Các số nguyên của trường chia đường tròn)
Với mọi $n \geq 1$, vành các số nguyên của $\mathbb{Q}(\zeta_n)$ là $\mathbb{Z}[\zeta_n]$, và các số $1, \zeta_n, \dots, \zeta_n^{\varphi(n)-1}$ là một cơ sở nguyên. Chỉ các số nguyên tố chia hết $n$ mới có thể chia hết biệt thức.
:::

::: proof
Ta dùng quy nạp theo số các số nguyên tố chia hết $n$. Với $n = 1$ và $n = 2$, vành là $\mathbb{Z}$. Với một lũy thừa của số nguyên tố $n > 2$, khẳng định là @prop:cyfd-prime-power. Bây giờ cho $n = qs$ với một lũy thừa của số nguyên tố $q = p^k > 1$, $p \nmid s$ và $s > 1$. Cho $K = \mathbb{Q}(\zeta_q)$ và $L = \mathbb{Q}(\zeta_s)$.

Theo A5, @prop:cycl-compositum, trường hợp thành $KL$ là $\mathbb{Q}(\zeta_n)$. Bậc của nó là $\varphi(n) = \varphi(q)\varphi(s)$, tích của các bậc. Biệt thức của $K$ là $\pm$ một lũy thừa của $p$ hoặc $1$, và theo quy nạp biệt thức của $L$ chỉ có các ước nguyên tố của $s$. Vậy hai biệt thức nguyên tố cùng nhau. Theo @thm:nrmd-composite, các tích $\zeta_q^i\zeta_s^j$ là một cơ sở nguyên của $\mathbb{Q}(\zeta_n)$, và biệt thức là $d_K^{\varphi(s)}d_L^{\varphi(q)}$. Các ước nguyên tố của nó chia hết $n$. Mỗi tích $\zeta_q^i\zeta_s^j$ là một lũy thừa của $\zeta_n$, nên vành các số nguyên nằm trong $\mathbb{Z}[\zeta_n]$. Bao hàm kia rõ ràng, vì $\zeta_n$ là một số nguyên. Các lũy thừa $\zeta_n^i$ với $i < \varphi(n)$ sinh ra nhóm $\mathbb{Z}[\zeta_n]$, vì $\Phi_n$ là đa thức monic, và chúng độc lập tuyến tính.
:::

::: lean thm:cyfd-integers
:::

Vậy $\mathbb{Q}(\zeta_n)$ có một cơ sở nguyên lũy thừa với mọi $n$. Chứng minh này cũng cho một công thức cho biệt thức.

::: proposition prop:cyfd-discriminant (Biệt thức của một trường chia đường tròn)
Với $n \geq 3$, biệt thức của $\mathbb{Q}(\zeta_n)$ là
$$ d = (-1)^{\varphi(n)/2} \, \frac{n^{\varphi(n)}}{\prod_{p \mid n} p^{\varphi(n)/(p-1)}} , $$ {#eq:cyfd-discriminant}
trong đó tích lấy trên các số nguyên tố chia hết $n$.
:::

::: lean prop:cyfd-discriminant
:::

@exr:cyfd-discriminant yêu cầu chứng minh này. Về dấu, lưu ý rằng $\mathbb{Q}(\zeta_n)$ không có phép nhúng thực nào với $n \geq 3$, nên $r_2 = \varphi(n)/2$, và @prop:nrmd-sign cho dấu. Với $n = 1$ và $n = 2$, biệt thức là $1$.

::: example ex:cyfd-discriminants (Các trường chia đường tròn nhỏ)
| $n$ | $\varphi(n)$ | công thức | biệt thức |
|---|---|---|---|
| $5$ | $4$ | $5^4/5$ | $125$ |
| $7$ | $6$ | $-7^6/7$ | $-16807$ |
| $8$ | $4$ | $8^4/2^4$ | $256$ |
| $9$ | $6$ | $-9^6/3^3$ | $-19683$ |
| $12$ | $4$ | $12^4/(2^4 \cdot 3^2)$ | $144$ |

Với $n = 12$, trường này là trường hợp thành của $\mathbb{Q}(i)$ và $\mathbb{Q}(\sqrt{-3})$. Các biệt thức là $-4$ và $-3$, và $(-4)^2(-3)^2 = 144$. Với $n = 6$, công thức cho $-6^2/(2^2 \cdot 3) = -3$. Đây là biệt thức của $\mathbb{Q}(\zeta_3)$, đúng như phải thế.
:::

::: corollary cor:cyfd-ramified (Các số nguyên tố phân nhánh)
Cho $n \not\equiv 2 \pmod 4$. Một số nguyên tố $p$ phân nhánh trong $\mathbb{Q}(\zeta_n)$ khi và chỉ khi $p$ chia hết $n$.
:::

::: proof
Nếu $p \nmid n$ thì $p$ không phân nhánh theo @thm:ramk-cyclotomic. Cho $p \mid n$, và cho $q$ là lũy thừa lớn nhất của $p$ chia hết $n$. Theo giả thiết $q > 2$, nên $\varphi(q) > 1$. Số nguyên tố $p$ phân nhánh hoàn toàn trong $\mathbb{Q}(\zeta_q)$, nên theo @eq:ramk-tower-ef nó phân nhánh trong $\mathbb{Q}(\zeta_n)$.
:::

::: lean cor:cyfd-ramified
:::

Trong phần còn lại của chương, đôi khi một cơ sở nguyên khác với $1, \zeta, \dots, \zeta^{p-2}$ thì tốt hơn. Với $\zeta = \zeta_p$ và $p$ lẻ, hệ thức duy nhất giữa $p$ lũy thừa của $\zeta$ là $1 + \zeta + \dots + \zeta^{p-1} = 0$, sai khác một nhân tử.

::: lemma lem:cyfd-basis (Lấy $p - 1$ lũy thừa bất kỳ) {lean="none: chứng minh rằng p trừ 1 lũy thừa bất kỳ của một căn của đơn vị tạo thành một cơ sở cần một phép tính định thức mà Mathlib không có"}
Bất kỳ $p - 1$ số nào trong các số $1, \zeta, \dots, \zeta^{p-1}$ cũng là một cơ sở nguyên của $\mathbb{Q}(\zeta_p)$. Nếu một tổng $\sum_{i=0}^{p-1} a_i\zeta^i$ với các số nguyên $a_i$ chia hết cho $p$ trong $\mathbb{Z}[\zeta]$ và một trong các $a_i$ bằng $0$ thì $p$ chia hết mọi $a_i$.
:::

::: proof
Lũy thừa còn thiếu là số đối của tổng các lũy thừa khác. Vậy $p - 1$ số đã chọn sinh ra nhóm $\mathbb{Z}[\zeta]$, là nhóm tự do hạng $p - 1$. Do đó chúng là một cơ sở. Một phần tử chia hết cho $p$ khi và chỉ khi mọi tọa độ của nó trong một cơ sở nguyên chia hết cho $p$. Ta dùng cơ sở không có lũy thừa mà hệ số $a_i$ của nó là $0$.
:::

::: check chk:cyfd-integers
1. Tìm biệt thức của $\mathbb{Q}(\zeta_{16})$ và của $\mathbb{Q}(\zeta_{20})$.
2. $\frac{1 + \sqrt5}{2}$ có nằm trong $\mathbb{Z}[\zeta_5]$ không? Viết nó thành tổng các lũy thừa của $\zeta_5$.
3. Trong $\mathbb{Z}[\zeta_5]$, số $1 + \zeta + \zeta^2 + \zeta^3 + \zeta^4$ chia hết cho $5$, nhưng các hệ số của nó thì không. Vì sao điều này không mâu thuẫn với @lem:cyfd-basis?
:::
