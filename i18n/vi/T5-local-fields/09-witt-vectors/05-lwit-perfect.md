---
title: "Vành hoàn chỉnh"
source: content/T5-local-fields/09-witt-vectors/05-lwit-perfect.md
source_hash: "ee23c49c"
translator: agent
reviewed_by: ""
---

Một vành $A$ có đặc số $p$ là *hoàn chỉnh* nếu ánh xạ Frobenius $a \mapsto a^p$ là song ánh trên $A$. Khi đó mỗi $a \in A$ có đúng một căn bậc $p^n$ trong $A$, ký hiệu là $a^{1/p^n}$. Các trường hoàn chỉnh có đặc số $p$ là hoàn chỉnh theo nghĩa này. Vành các đa thức trên $\mathbb{F}_p$ theo $t$, $t^{1/p}$, $t^{1/p^2}, \ldots$ cũng vậy. Với các vành như thế, ta biết rõ vành $W(A)$.

::: theorem thm:lwit-perfect (Vectơ Witt trên một vành hoàn chỉnh) {lean="none: Mathlib có vectơ Witt của một trường hoàn thiện như một vành định giá rời rạc, nhưng không có trường hợp một vành hoàn thiện"}
Cho $A$ là một vành hoàn chỉnh có đặc số $p$.

1. Phần tử $p$ không phải là ước của không trong $W(A)$.
2. Ta có $p^nW(A) = V^nW(A)$ với mọi $n \geq 0$. Do đó $W(A)/p^nW(A) \cong W_n(A)$ với $n \geq 1$, và $W(A)/pW(A) \cong A$ qua $x \mapsto x_0$.
3. Ánh xạ $W(A) \to \varprojlim W(A)/p^nW(A)$ là song ánh.
4. Với mỗi $x \in W(A)$ và mỗi $n \geq 1$, ta có
$$ x \equiv \sum_{i = 0}^{n - 1} [x_i^{1/p^i}]\,p^i \pmod{p^nW(A)} . $$ {#eq:lwit-teichmuller-series}
:::

::: proof
Theo @eq:lwit-times-p, $px = 0$ có nghĩa là $x_i^p = 0$ với mọi $i$, và khi đó $x_i = 0$, vì ánh xạ Frobenius là đơn ánh. Điều này chứng minh phần 1. Theo phần 5 của @prop:lwit-frobenius, $p^nx = V^nF^n(x)$. Ánh xạ $F^n$ là song ánh trên $W(A)$, vì nó nâng mỗi thành phần lên lũy thừa bậc $p^n$. Do đó $p^nW(A) = V^nW(A)$, và @eq:lwit-ideals cho phần 2. Theo phần 2, giới hạn trong phần 3 là giới hạn của các vành $W_n(A)$, và giới hạn này là $W(A)$.

Với phần 4, đặt $b = x_i^{1/p^i}$. Khi đó $V^i[x_i] = V^iF^i([b]) = p^i[b]$, và @eq:lwit-expansion cho ta khẳng định cần chứng minh.
:::

Lấy giới hạn, ta được $x = \sum_{i \geq 0} [x_i^{1/p^i}]p^i$. Đây chính là các tọa độ trong @eq:lwit-coordinates. Ta đặt tên cho các vành có ba tính chất này của $W(A)$.

::: definition def:lwit-strict (p-vành ngặt) {lean="none: thư viện này chưa có p-vành ngặt"}
Một vành $B$ là một **p-vành ngặt** nếu $p$ không phải là ước của không trong $B$, ánh xạ $B \to \varprojlim B/p^nB$ là song ánh, và $B/pB$ là một vành hoàn chỉnh có đặc số $p$.
:::

Vậy $W(A)$ là một $p$-vành ngặt với mỗi vành hoàn chỉnh $A$ có đặc số $p$. Ta sẽ chứng tỏ rằng không có $p$-vành ngặt nào khác, và rằng ta có thể nâng các ánh xạ. Để dùng về sau, ta xét vành đích với một lọc tổng quát hơn.

::: theorem thm:lwit-universal (Nâng các ánh xạ lên các vectơ Witt) {lean="none: Mathlib không có tính chất phổ dụng của vectơ Witt của một vành hoàn thiện"}
Cho $A$ là một vành hoàn chỉnh có đặc số $p$. Cho $B$ là một vành với một iđêan $J$ sao cho $p \in J$ và ánh xạ $B \to \varprojlim B/J^n$ là song ánh. Cho $h: A \to B/J$ là một đồng cấu vành.

1. Có đúng một đồng cấu vành $H: W(A) \to B$ sao cho $H(x)$ nằm trong lớp $h(x_0)$ modulo $J$ với mọi $x \in W(A)$.
2. Có đúng một ánh xạ nhân tính $\tau: A \to B$ sao cho $\tau(a)$ nằm trong lớp $h(a)$ với mọi $a \in A$. Ta có $\tau(a) = H([a])$, và
$$ H(x) \equiv \sum_{i = 0}^{n} \tau(x_i^{1/p^i})\,p^i \pmod{J^{n + 1}} \qquad \text{với mọi } n \geq 0 . $$ {#eq:lwit-lift}
3. Nếu $J = pB$, $B$ là một $p$-vành ngặt và $h$ là một đẳng cấu thì $H$ là một đẳng cấu.
:::

::: proof
Kế hoạch như sau. Trước hết ta dựng $\tau$ như trong Chương 4. Sau đó ta chứng tỏ rằng @eq:lwit-lift xác định một đồng cấu modulo $J^{n + 1}$, vì đó là một giá trị của thành phần ma thứ $n$. Giới hạn của các đồng cấu này là $H$.

*Ánh xạ $\tau$.* Cho $a \in A$. Với mỗi $n$, chọn $b_n \in B$ trong lớp $h(a^{1/p^n})$. Khi đó $b_{n + 1}^p \equiv b_n$ modulo $J$, và theo @lem:lwit-congruence, $b_{n + 1}^{p^{n + 1}} \equiv b_n^{p^n}$ modulo $J^{n + 1}$. Vì $B$ là giới hạn của các $B/J^n$, có đúng một $\tau(a) \in B$ với
$$ \tau(a) \equiv b_n^{p^n} \pmod{J^{n + 1}} \qquad \text{với mọi } n \geq 0 . $$ {#eq:lwit-tau}
Theo @lem:lwit-congruence, phần tử này không phụ thuộc vào cách chọn các $b_n$. Khi $n = 0$, ta thấy rằng $\tau(a)$ nằm trong lớp $h(a)$. Tích của các phần tử đã chọn cho $a$ và $a'$ là một phần tử có thể chọn cho $aa'$, nên $\tau$ là nhân tính. Nếu $\tau'$ là một ánh xạ nhân tính khác có tính chất này thì $\tau'(a) = \tau'(a^{1/p^n})^{p^n}$, và ta có thể chọn $b_n$ là $\tau'(a^{1/p^n})$. Do đó $\tau' = \tau$.

*Đồng cấu modulo $J^{n + 1}$.* Ánh xạ $w_n: W(B) \to B$ là một đồng cấu vành. Nếu ta cộng vào các thành phần $y_i$ của $y \in W(B)$ những phần tử của $J$ thì $y_i^{p^{n - i}}$ thay đổi một lượng thuộc $J^{n - i + 1}$, và $p^iy_i^{p^{n - i}}$ thay đổi một lượng thuộc $J^{n + 1}$. Do đó lớp của $w_n(y)$ trong $B/J^{n + 1}$ chỉ phụ thuộc vào ảnh của $y$ trong $W(B/J)$. Ánh xạ $W(B) \to W(B/J)$ là một đồng cấu toàn ánh. Do đó $w_n$ cho một đồng cấu vành $\omega_n: W(B/J) \to B/J^{n + 1}$. Đặt
$$ H_n = \omega_n \circ W(h) \circ F^{-n} : \; W(A) \to W(A) \to W(B/J) \to B/J^{n + 1} . $$
Đây là một đồng cấu vành. Vectơ $F^{-n}(x)$ có các thành phần $x_i^{1/p^n}$, và $\tau(x_i^{1/p^n})$ là một phần tử nâng của $h(x_i^{1/p^n})$ lên $B$. Do đó $H_n(x)$ là lớp của
$$ \sum_{i = 0}^{n} p^i\,\tau(x_i^{1/p^n})^{p^{n - i}} = \sum_{i = 0}^{n} p^i\,\tau(x_i^{1/p^i}) . $$

*Giới hạn.* Hạng tử với $i = n$ nằm trong $J^n$. Do đó $H_n(x)$ và $H_{n - 1}(x)$ có cùng ảnh trong $B/J^n$. Vì vậy các $H_n$ xác định một đồng cấu vành $H: W(A) \to \varprojlim B/J^n = B$ thỏa mãn @eq:lwit-lift. Với $n = 0$, ta thấy rằng $H(x)$ nằm trong lớp $h(x_0)$, và với $x = [a]$, ta được $H([a]) = \tau(a)$.

*Tính duy nhất.* Cho $H'$ là một đồng cấu như trong phần 1. Ánh xạ $a \mapsto H'([a])$ là nhân tính và nâng $h$, nên nó là $\tau$. Theo @eq:lwit-teichmuller-series, $H'(x) \equiv \sum_{i \leq n} \tau(x_i^{1/p^i})p^i$ modulo $p^{n + 1}B \subseteq J^{n + 1}$ với mọi $n$. Do đó $H' = H$.

*Phần 3.* Cho $x \neq 0$. Theo phần 2 của @thm:lwit-perfect, $x = p^my$ với $y_0 \neq 0$. Khi đó $H(y) \notin pB$, vì $h(y_0) \neq 0$. Nói riêng, $H(y) \neq 0$, và $H(x) = p^mH(y) \neq 0$ vì $p$ không phải là ước của không trong $B$. Do đó $H$ là đơn ánh. Cho $b \in B$. Vì $h$ là toàn ánh, có $x^{(0)} \in W(A)$ với $b - H(x^{(0)}) = pb_1$, rồi có $x^{(1)}$ với $b_1 - H(x^{(1)}) = pb_2$, và cứ tiếp tục như vậy. Theo phần 3 của @thm:lwit-perfect, có $x \in W(A)$ sao cho $x \equiv \sum_{i \leq n} p^ix^{(i)}$ modulo $p^{n + 1}$ với mọi $n$. Khi đó $H(x) \equiv b$ modulo $p^{n + 1}B$ với mọi $n$, và $H(x) = b$.
:::

Định lý này được dùng theo hai cách. Khi $B = W(A')$ với một vành hoàn chỉnh $A'$, nó nói rằng mỗi đồng cấu $A \to A'$ có đúng một đồng cấu nâng $W(A) \to W(A')$, và đó là $W(h)$. @fig:lwit-perfect cho thấy hình vuông tương ứng. Khi $B$ là một $p$-vành ngặt, nó nói rằng $B \cong W(B/pB)$. Nói riêng, $W(A)$ là $p$-vành ngặt duy nhất với vành thặng dư $A$, sai khác một đẳng cấu: giữa hai vành như vậy có đúng một đẳng cấu cảm sinh ánh xạ đồng nhất trên $A$.

::: figure fig:lwit-perfect {fig=t5-lwit-perfect width=0.8}
Một đồng cấu $h$ giữa các vành hoàn chỉnh có đặc số $p$ và đồng cấu nâng $H = W(h)$ của nó. Các ánh xạ dọc là các phép rút gọn modulo $p$, $x \mapsto x_0$. Mũi tên nét đứt là đồng cấu vành duy nhất làm cho hình vuông giao hoán.
:::

::: corollary cor:lwit-unramified (Các trường hữu hạn) {lean="none: thư viện này chỉ có trường nguyên tố, chưa có các trường hữu hạn khác"}
1. Ta có $W(\mathbb{F}_p) \cong \mathbb{Z}_p$ và $W_n(\mathbb{F}_p) \cong \mathbb{Z}/p^n$.
2. Đặt $q = p^f$, và gọi $K_f$ là mở rộng không phân nhánh bậc $f$ của $\mathbb{Q}_p$. Khi đó $W(\mathbb{F}_q) \cong \mathcal{O}_{K_f}$. Đẳng cấu này biến $[a]$ thành đại diện Teichmüller của $a$, và biến $F$ thành phần tử sinh $\varphi$ của $\operatorname{Gal}(K_f/\mathbb{Q}_p)$ trong @cor:lunr-each-degree.
:::

::: proof
Vành $\mathcal{O}_{K_f}$ đầy đủ, $p$ là một phần tử đơn trị hóa và khác không, và trường thặng dư $\mathbb{F}_q$ là hoàn chỉnh. Do đó đây là một $p$-vành ngặt, và phần 3 của định lý cho $W(\mathbb{F}_q) \cong \mathcal{O}_{K_f}$. Theo tính duy nhất trong @thm:lcdv-teichmuller, ánh xạ $\tau$ là $a \mapsto [a]$. Cả $F$ và $\varphi$ đều nâng ánh xạ $a \mapsto a^p$ của $\mathbb{F}_q$, nên theo phần 1, chúng trùng nhau. Khi $f = 1$, đây là khẳng định thứ nhất, và ta rút gọn modulo $p^n$.
:::

::: example ex:lwit-components-of-two (Thành phần và chữ số)
Theo @ex:lcdv-digits-of-two, số $2 \in \mathbb{Z}_5$ có các chữ số Teichmüller $2, 4, 3, 0, \ldots$ Trong $\mathbb{F}_5$, ta có $a^{1/5^i} = a$. Do đó $2 = (2, 4, 3, 0, \ldots)$ trong $W(\mathbb{F}_5)$.

Trên $\mathbb{F}_4$, các chữ số và các thành phần khác nhau. Theo @ex:lwit-first-carries, phần tử $1 + \omega \in \mathbb{Z}_2[\omega]$ có các chữ số $a_0 = \omega^2$ và $a_1 = \omega^2$. Các thành phần của nó là $x_0 = \omega^2$ và $x_1 = a_1^2 = \omega$. Đa thức $S_1$ cho cùng kết quả: với $(1, 0) + (\omega, 0)$, giá trị của nó là $-1 \cdot \omega = \omega$.
:::

::: corollary cor:lwit-dvr (Các trường hoàn chỉnh) {lean="none: thư viện này chưa phát biểu tính đầy đủ, trường thặng dư và tính duy nhất"}
Cho $k$ là một trường hoàn chỉnh có đặc số $p$. Khi đó $W(k)$ là một [[discrete-valuation-ring|vành định giá rời rạc]] đầy đủ có đặc số $0$, với phần tử đơn trị hóa $p$ và trường thặng dư $k$. Với mỗi vành $B$ khác như vậy, có đúng một đẳng cấu từ $B$ đến $W(k)$ cảm sinh ánh xạ đồng nhất trên $k$.
:::

::: proof
Cho $x \in W(k)$ với $x_0 \neq 0$. Có $y$ với $y_0 = x_0^{-1}$, và khi đó $xy = 1 - pz$ với một $z$ nào đó. Chuỗi $\sum p^iz^i$ hội tụ theo phần 3 của @thm:lwit-perfect, và nó là nghịch đảo của $1 - pz$. Do đó $x$ là một phần tử khả nghịch. Mỗi phần tử khác không có dạng $p^mx$ với một $x$ như vậy. Vì thế $W(k)$ là một miền nguyên trong đó mỗi phần tử khác không là tích của một phần tử khả nghịch và một lũy thừa của $p$, và $p$ không khả nghịch. Đây là một vành định giá rời rạc, và nó đầy đủ. Vì $p$ không phải là ước của không, đặc số là $0$. Một vành $B$ như vậy là một $p$-vành ngặt với $B/pB = k$, và ta áp dụng @thm:lwit-universal.
:::

::: pitfall pit:lwit-nonperfect (Đừng quên từ "hoàn chỉnh")
Lấy $k = \mathbb{F}_p(s)$. Phần tử $V([s])$ không nằm trong $pW(k)$, vì theo @eq:lwit-times-p, thành phần $x_1$ của một phần tử của $pW(k)$ là một lũy thừa bậc $p$. Do đó $W(k)/pW(k)$ không phải là $k$, và $p$ không sinh ra hạt nhân $VW(k)$ của $W(k) \to k$. Vành $W(k)$ không phải là một vành định giá rời rạc. Nó thậm chí không phải là vành Noether (@exr:lwit-not-noetherian). Có một vành định giá rời rạc đầy đủ với phần tử đơn trị hóa $p$ và trường thặng dư $k$ [@cohen1946], nhưng vành đó không phải là $W(k)$.
:::

::: check chk:lwit-perfect
1. Trong các vành sau, những vành nào hoàn chỉnh: $\mathbb{F}_9$, $\mathbb{F}_p[t]$, $\mathbb{F}_p \times \mathbb{F}_p$, $\mathbb{F}_p[t]/(t^2)$?
2. Hãy mô tả $W(\mathbb{F}_p \times \mathbb{F}_p)$.
3. Có bao nhiêu đồng cấu vành $W(\mathbb{F}_4) \to W(\mathbb{F}_{16})$?
:::
