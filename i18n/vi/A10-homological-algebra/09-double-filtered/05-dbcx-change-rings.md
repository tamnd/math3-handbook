---
title: "Đổi vành"
source: content/A10-homological-algebra/09-double-filtered/05-dbcx-change-rings.md
source_hash: "ea0f85ca"
translator: agent
reviewed_by: ""
---

## Hai vành

Cho $f\colon R \to S$ là một đồng cấu vành. Mỗi $S$-môđun là một $R$-môđun. Ta so sánh $\operatorname{Tor}^R$ và $\operatorname{Tor}^S$. Vành $S$ là một $R$-môđun ở cả hai phía. Vậy với một $R$-môđun phải $A$, các nhóm $\operatorname{Tor}_q^R(A, S)$ là các $S$-môđun phải, và với một $R$-môđun trái $B$, các nhóm $\operatorname{Ext}_R^q(S, B)$ là các $S$-môđun trái. Với $q = 0$, chúng là $A \otimes_R S$ và $\operatorname{Hom}_R(S, B)$, với $(sh)(t) = h(ts)$.

::: theorem thm:dbcx-change-rings (Đổi vành) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $f\colon R \to S$ là một đồng cấu vành. Có hai **dãy phổ đổi vành**.

1. Với một $R$-môđun phải $A$ và một $S$-môđun trái $B$,
$$ E^2_{p,q} = \operatorname{Tor}_p^S\big(\operatorname{Tor}_q^R(A, S), B\big) \Rightarrow \operatorname{Tor}_{p+q}^R(A, B) . $$ {#eq:dbcx-change-tor}
2. Với một $S$-môđun trái $A$ và một $R$-môđun trái $B$,
$$ E_2^{p,q} = \operatorname{Ext}_S^p\big(A, \operatorname{Ext}_R^q(S, B)\big) \Rightarrow \operatorname{Ext}_R^{p+q}(A, B) . $$ {#eq:dbcx-change-ext}
:::

::: proof
*Phần 1.* Cho $P \to A$ là một giải thức xạ ảnh trên $R$ và $Q \to B$ là một giải thức xạ ảnh trên $S$. Đặt
$$ C_{p,q} = P_q \otimes_R Q_p = (P_q \otimes_R S) \otimes_S Q_p , $$
với $1 \otimes d_Q$ theo chiều ngang và $d_P \otimes 1$ theo chiều dọc. Trong cột $p$, phức $P \otimes_R S$ được lấy tích tensor với $S$-môđun phẳng $Q_p$. Vậy đồng điều là $\operatorname{Tor}_q^R(A, S) \otimes_S Q_p$, và đồng điều của nó theo chiều ngang là $\operatorname{Tor}_p^S(\operatorname{Tor}_q^R(A, S), B)$. Đây là $E^2$ của dãy thứ nhất.

Trong hàng $q$, phức $Q \to B$ được lấy tích tensor trên $R$ với $R$-môđun phẳng $P_q$. Vậy đồng điều là $P_q \otimes_R B$ với $p = 0$, và $0$ với $p > 0$. Dãy thứ hai có một hàng, và $H_n(\operatorname{Tot}(C)) \cong H_n(P \otimes_R B) = \operatorname{Tor}_n^R(A, B)$.

*Phần 2.* Cho $P \to A$ là một giải thức xạ ảnh trên $S$ và $B \to I$ là một giải thức nội xạ trên $R$. Đặt
$$ C^{p,q} = \operatorname{Hom}_R(P_p, I^q) = \operatorname{Hom}_S\big(P_p, \operatorname{Hom}_R(S, I^q)\big) , $$
với các ánh xạ mà $d_P$ và $d_I$ cảm sinh. Hàm tử $\operatorname{Hom}_S(P_p, -)$ là khớp, nên cột $p$ có đối đồng điều $\operatorname{Hom}_S(P_p, \operatorname{Ext}_R^q(S, B))$. Điều này cho $E_2$ trong @eq:dbcx-change-ext. Hàm tử $\operatorname{Hom}_R(-, I^q)$ là khớp, nên hàng $q$ chỉ có đối đồng điều $\operatorname{Hom}_R(A, I^q)$ tại $p = 0$. Vậy giới hạn là $H^n(\operatorname{Hom}_R(A, I)) = \operatorname{Ext}_R^n(A, B)$.
:::

Nếu $S$ là phẳng như một $R$-môđun trái, chỉ còn hàng $q = 0$, và $\operatorname{Tor}_n^R(A, B) \cong \operatorname{Tor}_n^S(A \otimes_R S, B)$. Trường hợp này gồm các địa phương hóa, các vành đa thức và các vành nhóm của các nhóm con. Nếu $S$ là xạ ảnh như một $R$-môđun trái, thì $\operatorname{Ext}_R^n(A, B) \cong \operatorname{Ext}_S^n(A, \operatorname{Hom}_R(S, B))$.

## Thương theo một phần tử

Cho $x \in R$ là một phần tử tâm không là ước của không, và $S = R/xR$. Theo giải thức $0 \to R \xrightarrow{x} R \to S \to 0$,
$$ \operatorname{Tor}_0^R(A, S) = A/Ax, \qquad \operatorname{Tor}_1^R(A, S) = \{a \in A : ax = 0\} , $$
và $\operatorname{Tor}_q^R(A, S) = 0$ với $q \geq 2$. Nếu $A$ là một $S$-môđun, thì cả hai nhóm là $A$.

::: corollary cor:dbcx-quotient (Hai hàng) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $x$ là một phần tử tâm của $R$ không là ước của không, và $S = R/xR$. Với các $S$-môđun $A$ và $B$ có các dãy khớp dài
$$ \cdots \to \operatorname{Tor}_{n-1}^S(A, B) \to \operatorname{Tor}_n^R(A, B) \to \operatorname{Tor}_n^S(A, B) \xrightarrow{d^2} \operatorname{Tor}_{n-2}^S(A, B) \to \operatorname{Tor}_{n-1}^R(A, B) \to \cdots , $$ {#eq:dbcx-quotient-tor}
$$ \cdots \to \operatorname{Ext}_S^n(A, B) \to \operatorname{Ext}_R^n(A, B) \to \operatorname{Ext}_S^{n-1}(A, B) \xrightarrow{d_2} \operatorname{Ext}_S^{n+1}(A, B) \to \operatorname{Ext}_R^{n+1}(A, B) \to \cdots . $$ {#eq:dbcx-quotient-ext}
:::

::: proof
Trong @eq:dbcx-change-tor, chỉ các hàng $q = 0$ và $q = 1$ khác không, và cả hai là $\operatorname{Tor}_p^S(A, B)$. Mỗi lớp tại $(n, 0)$ có $d^2$ đến $(n - 2, 1)$, và không có vi phân nào khác. Vậy $H_n = \operatorname{Tor}_n^R(A, B)$ có môđun con $\operatorname{coker}(d^2\colon E^2_{n+1,0} \to E^2_{n-1,1})$, với thương $\ker(d^2\colon E^2_{n,0} \to E^2_{n-2,1})$. Đây là @prop:spsq-two-rows trong ký hiệu của đồng điều, và nó cho @eq:dbcx-quotient-tor. Với $\operatorname{Ext}$, cùng giải thức đó của $S$ cho $\operatorname{Ext}_R^0(S, B) = B$ và $\operatorname{Ext}_R^1(S, B) = B/xB = B$. Vi phân $d_2$ đi từ $(n - 1, 1)$ đến $(n + 1, 0)$.
:::

Nếu $\operatorname{Tor}_n^R(A, B) = 0$ với mọi $n > m$, thì $d^2$ là một đẳng cấu với $n > m + 1$. Vậy các nhóm $\operatorname{Tor}_n^S(A, B)$ lặp lại với chu kỳ $2$ ở các bậc cao, kể cả khi $S$ có chiều toàn cục vô hạn.

::: example ex:dbcx-dual-numbers (Trường trên các số đối ngẫu)
Cho $R = k[x]$, $f = x^2$ và $S = k[x]/(x^2)$, với phân bậc trong đó $x$ có bậc $1$. Cho $A = B = k$. Mọi giải thức có thể được phân bậc, và khi đó mọi ánh xạ giữ bậc trong. Ánh xạ thứ nhất của $0 \to R(-2) \xrightarrow{f} R \to S \to 0$ cho thấy rằng $\operatorname{Tor}_1^R(k, S)$ là $k$ ở bậc trong $2$. Vậy hàng $1$ của trang là hàng $0$ với bậc trong được tăng thêm $2$.

Các nhóm $\operatorname{Tor}_0^R(k, k)$ và $\operatorname{Tor}_1^R(k, k)$ là $k$ ở các bậc trong $0$ và $1$, và mọi nhóm khác là $0$. Đoạn cuối của @eq:dbcx-quotient-tor là
$$ 0 \to \operatorname{Tor}_2^S(k, k) \xrightarrow{d^2} \operatorname{Tor}_0^S(k, k) \to \operatorname{Tor}_1^R(k, k) \to \operatorname{Tor}_1^S(k, k) \to 0 . $$
Số hạng thứ hai ở bậc trong $2$ và số hạng thứ ba ở bậc trong $1$, nên ánh xạ giữa chúng là $0$. Do đó $\operatorname{Tor}_1^S(k, k)$ là $k$ ở bậc trong $1$, và $\operatorname{Tor}_2^S(k, k)$ là $k$ ở bậc trong $2$. Với $n \geq 3$, ánh xạ $d^2\colon \operatorname{Tor}_n^S \to \operatorname{Tor}_{n-2}^S$ là một đẳng cấu giảm bậc trong đi $2$. Vậy $\operatorname{Tor}_n^S(k, k) = k$ ở bậc trong $n$, với mọi $n \geq 0$ (@fig:dbcx-two-rows).
:::

::: figure fig:dbcx-two-rows {fig=a10-dbcx-two-rows width=0.95}
Trang $E^2$ cho $k[x] \to k[x]/(x^2)$ và $A = B = k$. Số tại một vị trí là bậc trong của lớp. Mọi $d^2$ là đẳng cấu. Các lớp tại $(0, 0)$ và $(1, 0)$ ở lại, và chúng là $\operatorname{Tor}_0$ và $\operatorname{Tor}_1$ trên $k[x]$.
:::

::: check chk:dbcx-change-rings
1. Viết trang @eq:dbcx-change-tor cho $R \to R[t]$. Nó nói gì?
2. Trong @ex:dbcx-dual-numbers, cho $f = x^m$ với $m \geq 2$. $\operatorname{Tor}_2^S(k, k)$ và $\operatorname{Tor}_3^S(k, k)$ ở các bậc trong nào?
3. Viết dãy năm số hạng của @eq:dbcx-change-ext.
:::
