---
title: Phép dựng
source: content/A6-modules/05-tensor-modules/02-tnsm-construction.md
source_hash: "6ecfe6ca"
translator: agent
reviewed_by: ""
---

## Nhóm tự do và các quan hệ

Cho $R$ là một vành, $M$ là một $R$-môđun phải và $N$ là một $R$-môđun trái. Như trong A2, ta áp đặt các quy tắc của một ánh xạ cân bằng lên các tổng hình thức của các cặp.

Cho $F$ là [[free-abelian-group|nhóm abel tự do]] trên tập $M \times N$, tức là $\mathbb{Z}$-môđun tự do (@def:modh-free), với các phần tử cơ sở $[m, n]$. Trong $F$, $[m + m', n]$ và $[m, n] + [m', n]$ là hai phần tử khác nhau.

Cho $K$ là nhóm con của $F$ sinh bởi mọi phần tử
$$ [m + m', n] - [m, n] - [m', n], \qquad [m, n + n'] - [m, n] - [m, n'], \qquad [mr, n] - [m, rn] $$ {#eq:tnsm-relations}
với $m, m' \in M$, $n, n' \in N$ và $r \in R$. Đây là ba quy tắc của @def:tnsm-balanced-map, dưới dạng các phần tử phải trở thành $0$.

::: definition def:tnsm-tensor-product (Tích tensor của các môđun)
Cho $R$ là một vành, $M$ là một $R$-môđun phải và $N$ là một $R$-môđun trái. **Tích tensor của các môđun** $M$ và $N$ trên $R$ là nhóm abel
$$ M \otimes_R N = F / K, $$
trong đó $F$ là nhóm abel tự do trên $M \times N$ và $K$ là nhóm con sinh bởi các phần tử @eq:tnsm-relations. Lớp của $[m, n]$ được viết là $m \otimes n$, và ánh xạ $\otimes : M \times N \to M \otimes_R N$, $(m, n) \mapsto m \otimes n$, là ánh xạ tensor.
:::

::: lean def:tnsm-tensor-product
:::

Ta thường viết $M \otimes N$. Các phần tử $m \otimes n$ là các [[pure-tensor|tensor thuần]], như trong A2 (@def:tp-pure-tensor), và chúng sinh ra $M \otimes_R N$. Trong $M \otimes_R N$,
$$ (m + m') \otimes n = m \otimes n + m' \otimes n, \qquad m \otimes (n + n') = m \otimes n + m \otimes n', \qquad mr \otimes n = m \otimes rn . $$
Vậy ánh xạ tensor là cân bằng, và như sau @def:tnsm-balanced-map, $0 \otimes n = m \otimes 0 = 0$ và $(km) \otimes n = k(m \otimes n) = m \otimes (kn)$ với mỗi số nguyên $k$. Vì $-(m \otimes n) = (-m) \otimes n$, mỗi phần tử là một tổng hữu hạn $\sum_i m_i \otimes n_i$.

::: example ex:tnsm-z2-z2 (Nhóm $\mathbb{Z}/2 \otimes_{\mathbb{Z}} \mathbb{Z}/2$)
Ở đây $F \cong \mathbb{Z}^4$ có cơ sở $[a, b]$ với $a, b \in \{0, 1\}$, và trên $\mathbb{Z}$ loại quan hệ thứ ba suy ra từ hai loại đầu (trường hợp 3 của @ex:tnsm-balanced). Quan hệ $[0 + 0, b] - [0, b] - [0, b] = -[0, b]$ đưa $[0, b]$ vào $K$, và tương tự $[1, 0] \in K$. Khi đó $[1 + 1, 1] - [1, 1] - [1, 1] = [0, 1] - 2[1, 1]$ đưa $2[1, 1]$ vào $K$. Bốn phần tử này sinh ra một nhóm con $L \subseteq K$ có chỉ số $2$. Modulo $L$, mỗi $[a, b]$ bằng $ab\,[1, 1]$, nên mỗi quan hệ loại thứ nhất hay thứ hai là một bội chẵn của $[1, 1]$, vì $(a + a') \bmod 2 - a - a'$ và $(b + b') \bmod 2 - b - b'$ là các số chẵn. Vậy $K = L$ và $\mathbb{Z}/2 \otimes \mathbb{Z}/2 = \{0, 1 \otimes 1\} \cong \mathbb{Z}/2$ (@fig:tnsm-construction).
:::

::: figure fig:tnsm-construction {fig=a6-tnsm-construction width=0.95}
Phép dựng cho $\mathbb{Z}/2 \otimes \mathbb{Z}/2$. Bên trái: bốn phần tử cơ sở $[a, b]$ của nhóm tự do $F = \mathbb{Z}^4$; ba phần tử vẽ rỗng nằm trong $K$. Giữa: ba quan hệ đưa $[0, b]$, $[a, 0]$ và $2[1, 1]$ vào $K$. Bên phải: thương $F/K$ có hai phần tử $0$ và $1 \otimes 1$.
:::

Một tensor thuần có thể bằng $0$ dù cả hai thừa số đều khác không: trong $\mathbb{Z}/2 \otimes \mathbb{Z}/3$, $1 \otimes 1 = 3 \otimes 1 = 1 \otimes 3 = 1 \otimes 0 = 0$. Để chứng minh một tensor khác $0$, ta cần định lý tiếp theo.

## Tính chất phổ dụng

::: theorem thm:tnsm-universal (Tính chất phổ dụng của tích tensor)
Cho $R$ là một vành, $M$ là một $R$-môđun phải và $N$ là một $R$-môđun trái.

1. Với mỗi nhóm abel $A$ và mỗi ánh xạ cân bằng $\beta : M \times N \to A$, có đúng một đồng cấu nhóm $\tilde\beta : M \otimes_R N \to A$ với
$$ \tilde\beta(m \otimes n) = \beta(m, n) \qquad \text{với mọi } m \in M, \ n \in N . $$ {#eq:tnsm-universal}
2. Cho $T$ là một nhóm abel cùng một ánh xạ cân bằng $\tau : M \times N \to T$ có tính chất ở mục 1. Khi đó đồng cấu $\varphi : M \otimes_R N \to T$ với $\varphi(m \otimes n) = \tau(m, n)$ là một đẳng cấu.
:::

::: proof
1. Sự tồn tại. Vì $F$ tự do, có một đồng cấu $\Phi : F \to A$ với $\Phi([m, n]) = \beta(m, n)$ (@thm:modh-free-universal). Các quy tắc 1 đến 3 của @def:tnsm-balanced-map nói rằng $\Phi$ triệt tiêu trên $K$, nên $\Phi$ cảm sinh $\tilde\beta$ thỏa mãn @eq:tnsm-universal (@thm:modh-isomorphism-theorems, trên $\mathbb{Z}$). Tính duy nhất. Các tensor thuần sinh ra $M \otimes_R N$, và @eq:tnsm-universal xác định $\tilde\beta$ trên chúng.

2. Mục 1 cho $\varphi$, và tính chất của $T$ cho $\psi : T \to M \otimes_R N$ với $\psi(\tau(m, n)) = m \otimes n$. Khi đó $\psi\varphi$ giữ nguyên mỗi $m \otimes n$, nên $\psi\varphi = \mathrm{id}$ theo tính duy nhất trong mục 1. Tương tự, $\varphi\psi = \mathrm{id}$.
:::

::: lean thm:tnsm-universal
:::

Mục 2 có cùng chứng minh với @thm:tp-universal. Chẳng hạn, ánh xạ cân bằng $(a, b) \mapsto ab$ từ $\mathbb{Z}/2 \times \mathbb{Z}/2$ đến $\mathbb{Z}/2$ gửi $(1, 1)$ đến $1$, nên $1 \otimes 1 \neq 0$, như @ex:tnsm-z2-z2 đã tìm ra.

## Trên một vành giao hoán

Khi $R$ giao hoán, mỗi $R$-môđun cũng là một môđun phải với $mr = rm$.

::: proposition prop:tnsm-commutative (Tích tensor trên một vành giao hoán)
Cho $R$ là một vành giao hoán và cho $M$ và $N$ là các $R$-môđun.

1. $M \otimes_R N$ là một $R$-môđun với $r(m \otimes n) = (rm) \otimes n = m \otimes (rn)$.
2. Ánh xạ tensor là $R$-song tuyến tính. Với mỗi $R$-môđun $P$ và mỗi ánh xạ song tuyến tính $\beta : M \times N \to P$, đồng cấu $\tilde\beta$ của @thm:tnsm-universal là $R$-tuyến tính.
:::

::: proof
1. Cố định $r \in R$ và đặt $\beta_r(m, n) = (rm) \otimes n$. Nó cộng tính theo từng biến, và với $s \in R$,
$$ \beta_r(ms, n) = (rs)m \otimes n = (sr)m \otimes n = (rm)s \otimes n = (rm) \otimes sn = \beta_r(m, sn), $$
khi dùng $rs = sr$. Vậy @thm:tnsm-universal cho $\lambda_r$ với $\lambda_r(m \otimes n) = (rm) \otimes n$, và ta đặt $rx = \lambda_r(x)$. Các quy tắc môđun đúng với các tensor thuần, và cả hai vế đều cộng tính theo $x$, nên chúng đúng với mọi $x$. Cuối cùng $(rm) \otimes n = mr \otimes n = m \otimes rn$.
2. Theo mục 1, ánh xạ tensor là song tuyến tính. Nếu $\beta$ song tuyến tính thì $\tilde\beta(r(m \otimes n)) = \beta(rm, n) = r\tilde\beta(m \otimes n)$, và cả hai vế của $\tilde\beta(rx) = r\tilde\beta(x)$ đều cộng tính theo $x$.
:::

::: lean prop:tnsm-commutative
:::

Vậy trên một trường, $M \otimes_R N$ là tích tensor của A2 (@def:tp-tensor-product).

## Song môđun cho ta môđun

Một tác động bổ sung lên $M$ từ bên trái, hoặc lên $N$ từ bên phải, làm cho $M \otimes_R N$ thành một môđun.

::: proposition prop:tnsm-bimodule (Song môđun cho ta môđun)
Cho $R$, $S$ và $T$ là các vành, cho $M$ là một $(S, R)$-song môđun (@def:lmod-bimodule) và cho $N$ là một $R$-môđun trái.

1. $M \otimes_R N$ là một $S$-môđun trái với $s(m \otimes n) = (sm) \otimes n$.
2. Nếu $N$ là một $(R, T)$-song môđun thì $M \otimes_R N$ là một $T$-môđun phải với $(m \otimes n)t = m \otimes (nt)$, và cùng với mục 1, nó là một $(S, T)$-song môđun.
:::

::: proof
1. Cố định $s \in S$ và đặt $\beta_s(m, n) = (sm) \otimes n$. Nó cộng tính theo từng biến, và luật song môđun $(sm)r = s(mr)$ cho
$$ \beta_s(mr, n) = (s(mr)) \otimes n = ((sm)r) \otimes n = (sm) \otimes rn = \beta_s(m, rn). $$
Vậy @thm:tnsm-universal cho $\lambda_s$ với $\lambda_s(m \otimes n) = (sm) \otimes n$, và các quy tắc môđun suy ra như trong chứng minh của @prop:tnsm-commutative.
2. Tương tự, $(m, n) \mapsto m \otimes (nt)$ là cân bằng và cho một tác động phải của $T$. Trên các tensor thuần, $(s(m \otimes n))t = (sm) \otimes (nt) = s((m \otimes n)t)$, nên $(sx)t = s(xt)$ ở mọi nơi.
:::

::: lean prop:tnsm-bimodule
:::

Mỗi vành $R$ là một $(R, R)$-song môđun với phép nhân ở cả hai phía.

::: proposition prop:tnsm-unit (Lấy tích tensor với vành)
Cho $R$ là một vành và $N$ là một $R$-môđun trái. Ánh xạ $r \otimes n \mapsto rn$ là một đẳng cấu $R$-môđun trái $R \otimes_R N \cong N$, với nghịch đảo $n \mapsto 1 \otimes n$. Tương tự, $M \otimes_R R \cong M$ với một $R$-môđun phải $M$.
:::

::: proof
Ánh xạ cân bằng $(r, n) \mapsto rn$ (trường hợp 1 của @ex:tnsm-balanced) cho $\varphi$ với $\varphi(r \otimes n) = rn$. Nó là $R$-tuyến tính (@prop:tnsm-bimodule), vì $\varphi(s(r \otimes n)) = (sr)n = s\varphi(r \otimes n)$. Với $\psi(n) = 1 \otimes n$, ta có $\varphi\psi(n) = n$ và $\psi\varphi(r \otimes n) = 1 \otimes rn = r \otimes n$. Vậy $\psi\varphi$ là ánh xạ đồng nhất trên các tensor thuần, do đó trên toàn bộ môđun. Trường hợp $M \otimes_R R$ cũng tương tự.
:::

::: lean prop:tnsm-unit
:::

::: check chk:tnsm-construction
1. Trong nhóm tự do $F$ ứng với $\mathbb{Z}/2 \otimes \mathbb{Z}/2$, hãy viết $[1, 0]$ thành một tổ hợp nguyên của các phần tử sinh của $K$.
2. Từ các quan hệ @eq:tnsm-relations, chứng minh rằng $(-m) \otimes (-n) = m \otimes n$.
3. Chứng minh rằng mỗi tensor thuần trong $\mathbb{Z}/3 \otimes \mathbb{Z}/5$ đều bằng $0$.
4. Qua đẳng cấu $\mathbb{Z} \otimes_{\mathbb{Z}} \mathbb{Z}/6 \cong \mathbb{Z}/6$ của @prop:tnsm-unit, hãy tìm ảnh của $4 \otimes 5$.
:::
