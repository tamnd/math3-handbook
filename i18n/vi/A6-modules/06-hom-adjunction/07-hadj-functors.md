---
title: Phép liên hợp cho ta những gì
source: content/A6-modules/06-hom-adjunction/07-hadj-functors.md
source_hash: "f85ee196"
translator: agent
reviewed_by: ""
---

## Kiểm tra tính khớp bằng Hom

Chương 5 đã chứng minh rằng việc lấy tích tensor là khớp phải và bảo toàn tổng trực tiếp, bằng cách làm việc với phần tử sinh và quan hệ. Mục này chứng minh lại cả hai điều đó từ @thm:hadj-adjunction. Chứng minh chỉ dùng phép liên hợp, @thm:hadj-left-exact và @prop:hadj-sums-products, nên nó đúng cho mọi phép dựng có cùng tính chất. Bước đầu tiên kiểm tra tính khớp và các đẳng cấu bằng các ánh xạ vào mọi môđun.

::: proposition prop:hadj-left-adjoint (Phép liên hợp cho ta những gì)
Cho $R$ và $S$ là các vành và $M$ là một $(S, R)$-song môđun.

1. Một dãy $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ các $S$-môđun trái là khớp nếu, với mọi $S$-môđun trái $P$, dãy $0 \to \operatorname{Hom}(C, P) \xrightarrow{g^*} \operatorname{Hom}(B, P) \xrightarrow{f^*} \operatorname{Hom}(A, P)$ là khớp.
2. Một đồng cấu $u: X \to Y$ các $S$-môđun trái là một đẳng cấu nếu $u^*: \operatorname{Hom}(Y, P) \to \operatorname{Hom}(X, P)$ là đơn ánh và toàn ánh với mọi $S$-môđun trái $P$.
3. Với mỗi dãy khớp $N' \to N \to N'' \to 0$ các $R$-môđun trái, dãy $M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0$ là khớp.
4. Với mỗi họ $(N_i)_{i \in I}$ các $R$-môđun trái, ánh xạ $u: \bigoplus_i (M \otimes_R N_i) \to M \otimes_R \bigoplus_i N_i$ với các thành phần $1 \otimes \iota_i$ là một đẳng cấu.
:::

::: proof
1. Lấy $P = C/g(B)$ và ánh xạ thương $\pi: C \to P$. Khi đó $g^*(\pi) = \pi g = 0$, nên $\pi = 0$ và $g$ là toàn ánh. Lấy $P = C$. Khi đó $gf = f^*(g^*(1_C)) = 0$. Lấy $P = B/f(A)$ và ánh xạ thương $\pi: B \to P$. Khi đó $f^*(\pi) = \pi f = 0$, nên $\pi = g^*(h) = hg$ với một $h: C \to P$ nào đó. Nếu $g(b) = 0$ thì $\pi(b) = h(g(b)) = 0$, nên $b \in f(A)$.

2. Lấy $P = X$. Có $v: Y \to X$ với $u^*(v) = vu = 1_X$. Khi đó $u^*(uv) = uvu = u = u^*(1_Y)$. Vì $u^*$ là đơn ánh với $P = Y$, ta có $uv = 1_Y$.

3. Gọi các ánh xạ là $a: N' \to N$ và $b: N \to N''$, cho $P$ là một $S$-môđun trái và đặt $H = \operatorname{Hom}_S(M, P)$. Theo @thm:hadj-left-exact, dãy $0 \to \operatorname{Hom}_R(N'', H) \to \operatorname{Hom}_R(N, H) \to \operatorname{Hom}_R(N', H)$ là khớp. Các đẳng cấu $\Phi$ của @thm:hadj-adjunction biến dãy
$$ 0 \to \operatorname{Hom}_S(M \otimes N'', P) \xrightarrow{(1 \otimes b)^*} \operatorname{Hom}_S(M \otimes N, P) \xrightarrow{(1 \otimes a)^*} \operatorname{Hom}_S(M \otimes N', P) $$
lên dãy đó, và theo phần 3 của định lý đó, với $v = 1_P$, chúng biến $(1 \otimes b)^*$ thành $b^*$ và $(1 \otimes a)^*$ thành $a^*$. Vậy dãy này cũng khớp, với mọi $P$. Phần 1 cho khẳng định.

4. Cho $P$ là một $S$-môđun trái và $H = \operatorname{Hom}_S(M, P)$. Có các song ánh
$$ \begin{aligned} \operatorname{Hom}_S\bigl(M \otimes \textstyle\bigoplus_i N_i, P\bigr) &\cong \operatorname{Hom}_R\bigl(\textstyle\bigoplus_i N_i, H\bigr) \cong \textstyle\prod_i \operatorname{Hom}_R(N_i, H) \\ &\cong \textstyle\prod_i \operatorname{Hom}_S(M \otimes N_i, P) \cong \operatorname{Hom}_S\bigl(\textstyle\bigoplus_i (M \otimes N_i), P\bigr) , \end{aligned} $$
theo @thm:hadj-adjunction và @prop:hadj-sums-products. Theo dõi $f$ qua các song ánh này. Theo phần 3 của @thm:hadj-adjunction, nó đi đến $(\Phi(f)\iota_i)_i = (\Phi(f(1 \otimes \iota_i)))_i$, rồi đến $(f(1 \otimes \iota_i))_i$, và cuối cùng đến $fu$. Vậy hợp thành là $u^*$, và phần 2 cho khẳng định.
:::

::: lean prop:hadj-left-adjoint
:::

Các phần 3 và 4 là nửa thứ hai của @thm:tnsm-right-exact và của @prop:tnsm-direct-sums. Các nửa thứ nhất suy ra theo cùng cách từ phép liên hợp cho môđun phải (@exr:hadj-right-adjunction). Chứng minh không hề dùng đến cách dựng $M \otimes_R N$. Vậy các kết quả này cũng đúng cho mở rộng vô hướng và cho môđun cảm sinh: $S \otimes_R -$ và $\operatorname{Ind}_H^G$ bảo toàn đối hạt nhân và tổng trực tiếp.

## Phía bên kia

Phép liên hợp không cho thêm gì nữa. Việc lấy tích tensor không nhất thiết bảo toàn đơn ánh: $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ trở thành $0$ sau khi lấy tích tensor với $\mathbb{Z}/2$ (@sec:tnsm-right-exact). Ở phía bên kia của phép liên hợp, $\operatorname{Hom}_S(M, -)$ bảo toàn hạt nhân (@thm:hadj-left-exact) và tích (@prop:hadj-sums-products), nhưng không bảo toàn đối hạt nhân, và không bảo toàn tổng trực tiếp vô hạn (@sec:hadj-hom).

::: check chk:hadj-functors
1. Cho $\varphi: R \to S$ là một đồng cấu vành. Chứng minh rằng $S \otimes_R \bigl(\bigoplus_i N_i\bigr) \cong \bigoplus_i (S \otimes_R N_i)$.
2. Trong phần 2 của @prop:hadj-left-adjoint, vì sao chỉ cần dùng $P = X$ và $P = Y$?
3. Dùng phần 3 của @prop:hadj-left-adjoint, với $R = S = \mathbb{Z}$ và $M = \mathbb{Z}/4$, để tìm $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ từ dãy khớp $\mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$.
:::
