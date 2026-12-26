---
title: Các cấp 2p và pq
source: content/A3-groups/12-small-groups/03-cls-pq.md
source_hash: "fc7c3801"
translator: agent
reviewed_by: ""
---

Lấy một nhóm $G$ cấp 6. Theo định lý Cauchy, nó có một phần tử $r$ cấp 3 và một phần tử $s$ cấp 2. Nhóm con $\langle r \rangle$ có chỉ số 2, nên nó chuẩn tắc, và $s r s^{-1}$ bằng $r$ hoặc $r^2$. Nếu $s r s^{-1} = r$, thì $r$ và $s$ giao hoán, và $rs$ có cấp 6, nên $G$ là cyclic. Nếu $s r s^{-1} = r^2 = r^{-1}$, thì $r$ và $s$ thỏa mãn các quan hệ của $D_3$, các phép đối xứng của một tam giác. Vậy có hai nhóm cấp 6. Mục này làm điều tương tự cho mọi cấp $2p$, rồi cho mọi tích $pq$ của hai số nguyên tố.

## Các cấp 2p

::: proposition prop:cls-2p (Các nhóm cấp 2p)
Cho $p$ là một số nguyên tố lẻ. Mọi nhóm cấp $2p$ đều đẳng cấu với đúng một trong hai nhóm $\mathbb{Z}/2p$ và nhóm nhị diện $D_p$.
:::

::: proof
Cho $|G| = 2p$. Theo @thm:act-cauchy, $G$ có một phần tử $r$ cấp $p$ và một phần tử $s$ cấp 2. Đặt $N = \langle r \rangle$. Nó có chỉ số 2, nên nó chuẩn tắc (@prop:hom-index-two), và $s \notin N$, vì các phần tử của $N$ khác $e$ có cấp $p$. Vậy $G = N \cup N s$, và mọi phần tử có dạng $r^i$ hoặc $r^i s$ với $0 \leq i < p$.

Vì $N$ chuẩn tắc, $s r s^{-1} = r^k$ với một $k$ nào đó. Liên hợp bởi $s$ hai lần là liên hợp bởi $s^2 = e$, nên $r = s^2 r s^{-2} = r^{k^2}$, và $p$ chia hết $k^2 - 1 = (k - 1)(k + 1)$. Vì $p$ nguyên tố, $k \equiv 1$ hoặc $k \equiv -1 \pmod p$.

Nếu $k \equiv 1$, thì $s r = r s$, nên $G$ là abel. Phần tử $rs$ có $(rs)^j = r^j s^j$, và nó bằng $e$ chỉ khi $p \mid j$ và $2 \mid j$. Vậy $rs$ có cấp $2p$, và $G \cong \mathbb{Z}/2p$.

Nếu $k \equiv -1$, thì $s r s^{-1} = r^{-1}$, nên $(sr)^2 = (s r s^{-1}) r = e$, nhờ $s^{-1} = s$. Vậy $r$ và $s$ thỏa mãn các từ quan hệ của $\langle r, s \mid r^p, s^2, (sr)^2 \rangle$, đây là một phép trình bày của $D_p$ (@prop:pres-dihedral). Theo định lý von Dyck (@thm:pres-dyck) có một đồng cấu từ $D_p$ vào $G$ biến các phần tử sinh thành $r$ và $s$. Nó là toàn ánh, vì $r$ và $s$ sinh ra $G$, và cả hai nhóm đều có $2p$ phần tử, nên nó là một đẳng cấu.

Hai nhóm không đẳng cấu, vì $\mathbb{Z}/2p$ là abel còn $D_p$ thì không.
:::

Chứng minh cho nhiều hơn danh sách. Nó chỉ ra rằng một nhóm cấp $2p$ được xác định bởi một số, số $k$ với $s r s^{-1} = r^k$, và $k$ phải là một căn bậc hai của 1 theo môđun $p$. Hai căn bậc hai $1$ và $-1$ cho hai nhóm. Tới cấp 15 điều này bao gồm $6 = 2 \cdot 3$, $10 = 2 \cdot 5$ và $14 = 2 \cdot 7$. Phân bố của chúng là

| nhóm | phân bố | nhóm | phân bố |
| --- | --- | --- | --- |
| $\mathbb{Z}/6$ | $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$ | $D_3$ | $1{:}1 \ 2{:}3 \ 3{:}2$ |
| $\mathbb{Z}/10$ | $1{:}1 \ 2{:}1 \ 5{:}4 \ 10{:}4$ | $D_5$ | $1{:}1 \ 2{:}5 \ 5{:}4$ |
| $\mathbb{Z}/14$ | $1{:}1 \ 2{:}1 \ 7{:}6 \ 14{:}6$ | $D_7$ | $1{:}1 \ 2{:}7 \ 7{:}6$ |

và $D_3 \cong S_3$, vì $S_3$ là một nhóm cấp 6 không abel.

## Các cấp pq

Với hai số nguyên tố lẻ, cùng ý tưởng đó dùng được với tích nửa trực tiếp. Chương 5 và Chương 7 đã làm phần việc này.

::: theorem thm:cls-pq (Các nhóm cấp pq)
Cho $p < q$ là các số nguyên tố.

1. Nếu $p \nmid q - 1$, mọi nhóm cấp $pq$ đều cyclic.
2. Nếu $p \mid q - 1$, có đúng hai nhóm cấp $pq$ sai khác đẳng cấu: $\mathbb{Z}/pq$, và $\mathbb{Z}/q \rtimes_\varphi \mathbb{Z}/p$ với $\varphi_1(x) = bx$, trong đó $b$ là một phần tử bất kỳ cấp $p$ trong $U(q)$. Nhóm thứ hai không abel.
:::

::: proof
Phần 1 là @prop:syl-order-pq-cyclic, và phần 2 là @prop:sdp-order-pq.
:::

::: lean thm:cls-pq
:::

Trường hợp $p = 2$ là @prop:cls-2p, vì phần tử cấp 2 trong $U(q)$ là $-1$. Phần tử $b$ ở phần 2 tác động lên $\mathbb{Z}/q$ bằng phép nhân, và @fig:cls-order-pq vẽ tác động này với $q = 7$. Phép nhân với $2$ dời sáu phần tử $x \neq 0$ theo hai chu trình độ dài 3, vì $2^3 = 8 = 1$ trong $U(7)$. Nó dựng nên nhóm cấp 21. Phép nhân với $-1$ đổi chỗ $x$ và $-x$, một phép phản xạ của 7 điểm, và nó dựng nên $D_7$.

::: figure fig:cls-order-pq {fig=a3-cls-order-pq width=0.9}
Hai tự đẳng cấu của $\mathbb{Z}/7$, vẽ trên bảy phần tử của nó. (a) $x \mapsto 2x$ có cấp 3 trong $U(7)$, với các chu trình $(1\ 2\ 4)$ và $(3\ 6\ 5)$; nó cho $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$, cấp 21. (b) $x \mapsto -x$ có cấp 2, với các chu trình $(1\ 6)$, $(2\ 5)$ và $(3\ 4)$; nó cho $D_7$.
:::

Trong phạm vi của chương này, cấp $pq$ duy nhất với hai số nguyên tố lẻ là $15 = 3 \cdot 5$. Ở đây $3 \nmid 4$, nên mọi nhóm cấp 15 đều cyclic, với phân bố $1{:}1 \ 3{:}2 \ 5{:}4 \ 15{:}8$. Cấp lẻ đầu tiên có một nhóm không abel là $21 = 3 \cdot 7$, vì $3 \mid 6$.

::: check chk:cls-pq
1. Những cấp nào trong các cấp 15, 21, 33, 35, 39 và 55 có một nhóm không abel?
2. Trong $D_5$, cho $r$ là một phép quay cấp 5 và $s$ là một phép phản xạ. Tìm $k$ với $s r s^{-1} = r^k$.
3. Tìm các phần tử cấp 2 trong $U(11)$ và các phần tử cấp 5 trong $U(11)$.
:::
