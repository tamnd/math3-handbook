---
title: Vành địa phương
source: content/A6-modules/09-length-krull-schmidt/06-flen-local.md
source_hash: "a3d0e798"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Một phần tử khả nghịch của một vành có nghịch đảo ở cả hai phía (@def:rng-unit). Trong $\mathbb{Z}_{(2)}$, tức là các phân số $a/b$ với $b$ lẻ, các phần tử khả nghịch là các phân số mà $a$ cũng lẻ, và các phần tử không khả nghịch là các phân số với $a$ chẵn (@prop:idom-local). Tổng của hai phân số như vậy lại có tử số chẵn (@fig:flen-local). Đây là tính chất ta cần cho chứng minh định lý Krull-Schmidt.

::: definition def:flen-local-ring (Vành địa phương)
Một vành $R \neq 0$ là một **vành địa phương** khi tổng của hai phần tử không khả nghịch của $R$ là một phần tử không khả nghịch.
:::

::: lean def:flen-local-ring
:::

::: figure fig:flen-local {fig=a6-flen-local width=0.85}
Các phân số $a/b$ của $\mathbb{Z}_{(2)}$ với $|a| \leq 6$ và $b \in \{1, 3, 5, 7\}$, đặt tại điểm $(a, b)$. Các phần tử không khả nghịch, với $a$ chẵn, tạo thành các cột màu nhấn. Chúng đóng với phép cộng, và chúng tạo thành iđêan $2\mathbb{Z}_{(2)}$.
:::

::: proposition prop:flen-local-ideal (Iđêan tối đại của một vành địa phương) {lean="none: Mathlib chỉ có iđêan tối đại của một vành địa phương cho các vành giao hoán"}
Cho $R$ là một vành địa phương, và $\mathfrak{m}$ là tập các phần tử không khả nghịch của nó.

1. Một phần tử có nghịch đảo ở một phía là một phần tử khả nghịch.
2. $\mathfrak{m}$ là một iđêan hai phía, và nó là iđêan trái tối đại duy nhất của $R$.
3. $R/\mathfrak{m}$ là một vành chia.
:::

::: proof
Trước hết, $0$ và $1$ là các lũy đẳng duy nhất. Thật vậy, nếu $e^2 = e$ và $e \neq 0, 1$, thì $e(1 - e) = 0$ với $1 - e \neq 0$, nên $e$ không khả nghịch, và tương tự $1 - e$ không khả nghịch. Nhưng tổng của chúng là $1$, một phần tử khả nghịch.

Với phần 1, cho $yx = 1$. Khi đó $(xy)^2 = x(yx)y = xy$, nên $xy = 0$ hoặc $xy = 1$. Nếu $xy = 0$ thì $x = x(yx) = (xy)x = 0$, và $1 = yx = 0$, điều này sai vì $R \neq 0$. Vậy $xy = 1$, và $x$ khả nghịch. Nếu thay vào đó $x$ có nghịch đảo phải, ta đổi vai trò.

Với phần 2, cho $x \in \mathfrak{m}$ và $r \in R$. Nếu $rx$ là một phần tử khả nghịch $u$, thì $(u^{-1}r)x = 1$, và theo phần 1, $x$ sẽ khả nghịch. Vậy $rx \in \mathfrak{m}$, và tương tự $xr \in \mathfrak{m}$. Ngoài ra $0 \in \mathfrak{m}$, và $-x = (-1)x \in \mathfrak{m}$. Cùng với định nghĩa, $\mathfrak{m}$ là một iđêan hai phía, và $\mathfrak{m} \neq R$ vì $1 \notin \mathfrak{m}$. Một iđêan trái $L \neq R$ không chứa phần tử khả nghịch nào, nên $L \subseteq \mathfrak{m}$. Vậy $\mathfrak{m}$ là iđêan trái tối đại duy nhất. Với phần 3, nếu $x \notin \mathfrak{m}$ thì $x$ khả nghịch, nên $x + \mathfrak{m}$ là một phần tử khả nghịch của $R/\mathfrak{m}$.
:::

## Ví dụ

1. Một vành chia là vành địa phương, với $\mathfrak{m} = 0$.
2. $\mathbb{Z}_{(p)}$ là vành địa phương, với $\mathfrak{m} = p\mathbb{Z}_{(p)}$, theo @prop:idom-local.
3. Vành $k[[x]]$ các chuỗi lũy thừa trên một trường là vành địa phương. Một chuỗi $a_0 + a_1x + \cdots$ khả nghịch khi và chỉ khi $a_0 \neq 0$, nên $\mathfrak{m} = (x)$.
4. $k[x]/(x^n)$ là vành địa phương, với $\mathfrak{m} = (x)/(x^n)$. Nếu $a_0 \neq 0$ thì $a = a_0(1 - y)$ với $y \in (x)$, và $y^n = 0$, nên $a^{-1} = a_0^{-1}(1 + y + \dots + y^{n-1})$. Tương tự, $\mathbb{Z}/p^k$ là vành địa phương, với $\mathfrak{m} = (p)$.
5. $\mathbb{Z}$, $\mathbb{Z}/6$ và $k \times k$ không là vành địa phương. Trong $\mathbb{Z}$, các phần tử không khả nghịch $3$ và $-2$ có tổng $1$. Trong $\mathbb{Z}/6$, $3 + 4 = 1$, và trong $k \times k$, $(1, 0) + (0, 1) = (1, 1)$.
6. Với $n \geq 2$, $T_n(k)$ không là vành địa phương. Đường chéo của một tích là tích của các đường chéo, nên ánh xạ lên đường chéo là một đồng cấu $T_n(k) \to k^n$. Nó ánh xạ phần tử khả nghịch thành phần tử khả nghịch, nên $E_{11}$ và $I - E_{11}$ là các phần tử không khả nghịch, với tổng $I$.

Một vành có một lũy đẳng $e \neq 0, 1$ không bao giờ là vành địa phương, theo bước đầu tiên của chứng minh. Vậy vành tự đồng cấu của một môđun phân tích được không là vành địa phương, theo @thm:lmod-summands-idempotents.

## Tự đồng cấu của các môđun không phân tích được

::: theorem thm:flen-local-endomorphisms (Vành tự đồng cấu địa phương) {lean="none: chứng minh cần lý thuyết vành địa phương không giao hoán, mà Mathlib không có"}
Cho $M$ có độ dài hữu hạn. Khi đó $M$ không phân tích được khi và chỉ khi $\operatorname{End}_R(M)$ là vành địa phương. Khi đó các phần tử không khả nghịch của $\operatorname{End}_R(M)$ là các tự đồng cấu lũy linh.
:::

::: proof
Nếu $\operatorname{End}_R(M)$ là vành địa phương thì nó khác $0$, nên $M \neq 0$, và các lũy đẳng duy nhất của nó là $0$ và $1$. Vậy $M$ không phân tích được theo @thm:lmod-summands-idempotents.

Bây giờ cho $M$ không phân tích được. Khi đó $\operatorname{End}_R(M) \neq 0$, và theo @cor:flen-nilpotent-or-unit, các phần tử không khả nghịch của nó là các tự đồng cấu lũy linh. Cho $f$ và $g$ là các phần tử không khả nghịch, và giả sử $f + g = u$ khả nghịch. Khi đó $u^{-1}f + u^{-1}g = 1$. Ánh xạ $h = u^{-1}f$ không khả nghịch, vì $f = uh$, nên $h^m = 0$ với một $m$ nào đó. Khi đó $u^{-1}g = 1 - h$ khả nghịch, với nghịch đảo $1 + h + \dots + h^{m-1}$. Vậy $g = u(1 - h)$ khả nghịch, điều này sai.
:::

Chẳng hạn, $\operatorname{End}(\mathbb{Z}/8) \cong \mathbb{Z}/8$ là vành địa phương, còn $\operatorname{End}(\mathbb{Z}) \cong \mathbb{Z}$ thì không, mặc dù $\mathbb{Z}$ không phân tích được.

::: check chk:flen-local
1. Vành nào trong các vành $\mathbb{Z}/9$, $\mathbb{Z}/10$ và $\mathbb{Q}[x]/(x^2 + 1)$ là vành địa phương?
2. Tìm các phần tử không khả nghịch của $\mathbb{F}_2[x]/(x^3)$, và kiểm tra rằng chúng tạo thành một iđêan.
3. Cho $R$ là vành các ma trận $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix}$ trên $k$. Chứng minh rằng $R$ là vành địa phương, và tìm $\mathfrak{m}$.
:::
