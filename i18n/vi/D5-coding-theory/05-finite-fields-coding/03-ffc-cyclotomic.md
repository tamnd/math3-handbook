---
title: "Lớp kề chia đường tròn và các nhân tử của x^n - 1"
source: content/D5-coding-theory/05-finite-fields-coding/03-ffc-cyclotomic.md
source_hash: "e0cc1cf4"
translator: agent
reviewed_by: ""
---

Trong Chương 6, một mã đóng với phép quay ứng với một ước của $x^n - 1$ trên $\mathbb{F}_q$. Vì vậy ta cần các nhân tử bất khả quy của đa thức này và nghiệm của chúng.

Trong mục này, $n \ge 1$ và $\gcd(n, q) = 1$. Nếu không, các nghiệm không phân biệt: nếu $q$ là một lũy thừa của $p$ và $n = p n'$ thì $x^n - 1 = (x^{n'} - 1)^p$. @exr:ffc-repeated-roots xét trường hợp này.

## Các lớp kề

::: definition def:ffc-cyclotomic-coset (Lớp kề chia đường tròn)
Cho $\gcd(n, q) = 1$. **Lớp kề chia đường tròn** của $q$ modulo $n$ chứa $s$ là tập
$$ K_s = \{ s, qs, q^2 s, \dots \} \subseteq \mathbb{Z}/n\mathbb{Z} . $$
:::

::: lean def:ffc-cyclotomic-coset
:::

Nhiều sách viết $C_s$, nhưng trong cuốn sách này $C$ là một mã. Phép nhân với $q$ là một hoán vị của $\mathbb{Z}/n\mathbb{Z}$, và các lớp kề là các chu trình của nó. Vậy chúng tạo thành một phân hoạch của $\mathbb{Z}/n\mathbb{Z}$. Chúng không phải là các lớp kề của một nhóm con.

::: algorithm alg:ffc-cosets (Các lớp kề chia đường tròn)
1. đầu vào: $q$ và $n$ với $\gcd(n, q) = 1$
2. với $s = 0, \dots, n - 1$, nếu $s$ chưa được đánh dấu:
3. | $i \leftarrow s$, $K \leftarrow$ danh sách rỗng
4. | trong khi $i$ chưa được đánh dấu: đánh dấu $i$, thêm $i$ vào cuối $K$, $i \leftarrow q i \bmod n$
5. | xuất $K$
:::

::: lean alg:ffc-cosets
:::

::: example ex:ffc-cosets (Các lớp kề của 2 modulo 15 và modulo 23)
Modulo 15 có năm lớp kề của 2, còn modulo 23 có ba lớp kề, là $\{0\}$, $K_1$ và $K_5$ (@fig:ffc-cosets).
:::

::: figure fig:ffc-cosets {fig=d5-ffc-cosets width=1}
Các thặng dư modulo 15 (trái) và modulo 23 (phải) trên một đường tròn. Mỗi đường khép kín đi theo phép nhân với 2, nên nó là một lớp kề chia đường tròn.
:::

## Các nghiệm của $x^n - 1$

Cấp của $q$ modulo $n$ là số $m \ge 1$ nhỏ nhất với $q^m \equiv 1 \pmod n$. Với $n = 1$, cấp này bằng 1.

::: proposition prop:ffc-xn-splits (Đa thức phân rã ở đâu) {lean="none: chứng minh cần một phần tử cấp n trong trường mở rộng, và các trường con của một trường hữu hạn cho cấp của q modulo n; chứng minh dài"}
Cho $\gcd(n, q) = 1$, và gọi $m$ là cấp của $q$ modulo $n$. Với $k \ge 1$, đa thức $x^n - 1$ là tích của các nhân tử tuyến tính trên $\mathbb{F}_{q^k}$ đúng khi $m$ chia hết $k$. Khi đó $\mathbb{F}_{q^k}$ có một phần tử $\alpha$ cấp $n$, và
$$ x^n - 1 = \prod_{i=0}^{n-1} (x - \alpha^i) . $$ {#eq:ffc-xn-linear}
:::

::: proof
Cấp $m$ chia hết $k$ đúng khi $n$ chia hết $q^k - 1$. Trong trường hợp đó, gọi $g$ là một phần tử sinh của $\mathbb{F}_{q^k}^\times$. Khi đó $\alpha = g^{(q^k - 1)/n}$ có cấp $n$. Có $n$ lũy thừa của $\alpha$, và chúng là các nghiệm phân biệt của $x^n - 1$, nên @thm:pring-roots cho tích trên.

Ngược lại, giả sử $x^n - 1$ phân rã trên $\mathbb{F}_{q^k}$. Đạo hàm $n x^{n-1}$ của nó chỉ có nghiệm 0, hoặc không có nghiệm nào khi $n = 1$, vì $n \ne 0$ trong trường. Vậy các nghiệm của $x^n - 1$ là nghiệm đơn (@thm:sepn-multiple-root), và có $n$ nghiệm như vậy. Chúng tạo thành một nhóm con của $\mathbb{F}_{q^k}^\times$, nên $n$ chia hết $q^k - 1$.
:::

## Mỗi lớp kề một nhân tử

Cố định một phần tử $\alpha$ cấp $n$ trong $\mathbb{F}_{q^m}$, và gọi $M_s$ là đa thức tối tiểu của $\alpha^s$ trên $\mathbb{F}_q$.

::: proposition prop:ffc-coset-degree (Bậc bằng kích thước của lớp kề) {lean="none: chứng minh cần đa thức tối tiểu của các lũy thừa của một phần tử cấp n và các liên hợp của chúng qua ánh xạ Frobenius; chứng minh dài"}
Các nghiệm của $M_s$ là các $\alpha^i$ với $i \in K_s$, mỗi nghiệm xuất hiện một lần. Vậy $\deg M_s = |K_s|$. Số này là cấp của $q$ modulo $n/\gcd(n, s)$, và nó chia hết $m$.
:::

::: proof
Các liên hợp của $\alpha^s$ trên $\mathbb{F}_q$ là $\alpha^{s}, \alpha^{qs}, \alpha^{q^2 s}, \dots$. Vì $\alpha$ có cấp $n$, hai liên hợp bằng nhau đúng khi các số mũ bằng nhau modulo $n$. Vậy khẳng định thứ nhất là @eq:ffc-minpoly. Kích thước của $K_s$ là số $d \ge 1$ nhỏ nhất với $s(q^d - 1) \equiv 0 \pmod n$. Đồng dư thức này nói rằng $n/\gcd(n, s)$ chia hết $q^d - 1$. Nó đúng với $d = m$, nên số $d$ nhỏ nhất chia hết $m$.
:::

::: theorem thm:ffc-xn-factor (Phân tích x^n - 1 thành nhân tử) {lean="none: dựa trên prop:ffc-coset-degree"}
Cho $S$ chứa một phần tử của mỗi lớp kề chia đường tròn của $q$ modulo $n$. Khi đó
$$ x^n - 1 = \prod_{s \in S} M_s , $$
và các $M_s$ là các đa thức monic bất khả quy phân biệt trên $\mathbb{F}_q$. Vậy số nhân tử bất khả quy bằng số lớp kề.
:::

::: proof
Các lớp kề phân hoạch các số mũ $0, \dots, n - 1$. Hãy nhóm các nhân tử tuyến tính của @eq:ffc-xn-linear theo các lớp kề. Theo @prop:ffc-coset-degree, các nhân tử của một lớp kề $K_s$ có tích là $M_s$. Các đa thức tối tiểu là bất khả quy, và các lớp kề khác nhau cho các đa thức không có nghiệm chung.
:::

A5 đã phân tích đa thức chia đường tròn $\Phi_n$ modulo một số nguyên tố $q$ thành $\varphi(n)/e$ nhân tử bậc $e$, tức bậc bằng cấp của $q$ modulo $n$ (@thm:cycl-mod-q). Định lý ở đây còn cho các nghiệm của mỗi nhân tử, và các mã cần đến chúng.

::: example ex:ffc-xn (Ba phép phân tích)
1. Modulo 7, các lớp kề của 2 là $\{0\}$, $\{1, 2, 4\}$ và $\{3, 6, 5\}$. Nếu $\alpha^3 = \alpha + 1$ trong $\mathbb{F}_8$ thì $M_1 = x^3 + x + 1$ và $M_3 = x^3 + x^2 + 1$. Vậy $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$ trên $\mathbb{F}_2$.
2. Cấp của 2 modulo 23 là 11. Trên $\mathbb{F}_2$, đa thức $x^{23} - 1$ là tích của $x + 1$, $x^{11} + x^9 + x^7 + x^6 + x^5 + x + 1$ và $x^{11} + x^{10} + x^6 + x^5 + x^4 + x^2 + 1$.
3. Modulo 11, các lớp kề của 3 là $\{0\}$, $\{1, 3, 9, 5, 4\}$ và $\{2, 6, 7, 10, 8\}$. Trên $\mathbb{F}_3$, đa thức $x^{11} - 1$ là tích của $x - 1$, $x^5 + x^4 - x^3 + x^2 - 1$ và $x^5 - x^3 + x^2 - x - 1$.
:::

Các độ dài 23 và 11 là độ dài của hai mã Golay. Chương 6 dựng các mã này từ các nhân tử bậc 11 và bậc 5.

::: check chk:ffc-cyclotomic
1. Tìm bậc của các nhân tử bất khả quy của $x^5 - 1$ trên $\mathbb{F}_2$, trên $\mathbb{F}_4$ và trên $\mathbb{F}_{11}$.
2. Với những $n$ nào nguyên tố cùng nhau với $q$ thì mọi lớp kề chia đường tròn của $q$ modulo $n$ đều có kích thước 1?
:::
