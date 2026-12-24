---
title: "Môđun đơn và môđun không phân tích được"
source: content/A8-representations-of-finite-groups/11-modular-representations/02-modr-indecomposable.md
source_hash: "28149764"
translator: agent
reviewed_by: ""
---

Trong mục này, $k$ là một trường có đặc số $p$, và mọi môđun đều hữu hạn chiều. Khi không có định lý Maschke, hai loại khối xây dựng tách khỏi nhau: các môđun đơn, tức là các nhân tử của một dãy hợp thành, và các môđun không phân tích được, tức là các hạng tử của một tổng trực tiếp.

## Các hạng tử không phân tích được

Theo A6, @thm:flen-krull-schmidt, mỗi $k[G]$-môđun là một tổng trực tiếp của các môđun không phân tích được, và các hạng tử là duy nhất sai khác đẳng cấu và thứ tự. Theo A6, @thm:flen-jordan-holder, các nhân tử hợp thành cũng duy nhất. Với $p \nmid |G|$, hai danh sách này trùng nhau. Với $p \mid |G|$, chúng khác nhau: môđun $J_p$ của @prop:modr-cyclic-p không phân tích được nhưng có $p$ nhân tử hợp thành tầm thường.

## Căn

Cho $J = J(k[G])$ là căn của A6, @def:jrad-jacobson-radical. Theo A6, @thm:jrad-characterizations, $J$ là tập các phần tử tác động như $0$ trên mọi môđun đơn. Theo A6, @thm:jrad-semisimple-quotient, $k[G]/J$ là nửa đơn. Vậy các $k[G]$-môđun đơn chính là các môđun đơn của $k[G]/J$.

Nếu $p \mid |G|$ thì $J \ne 0$. Thật vậy, $N = \sum_{g \in G} g$ sinh một iđêan hai phía với $N^2 = |G| N = 0$ (@prop:msk-converse), nên $N \in J$ theo A6, @prop:jrad-nil-in-radical. Nếu $p \nmid |G|$ thì $k[G]$ là nửa đơn (@cor:msk-semisimple), và $J = 0$. Với một nhóm cyclic, A6, @prop:jrad-group-algebra tính được $J$: với $C_p$, đó là iđêan $(g - 1)$.

Đại số $\mathbb{F}_2[S_3]$ cho thấy căn hoạt động ra sao (@fig:modr-loewy). Cho $r = (1\,2\,3)$ và $s = (1\,2)$. Phần tử $e = 1 + r + r^2$ thuộc tâm, và $re = e$, nên $e^2 = 3e = e$ trong đặc số $2$. Iđêan $P_1 = k[G]e$ có cơ sở $e, se$. Ở đây $r$ tác động như $1$ và $s$ đổi chỗ hai vectơ, nên $P_1$ là môđun $J_2$ của $S_3/C_3 \cong C_2$. Trên mặt phẳng $V_0$ của @sec:modr-opening, $e$ tác động như $0$, vì ở đó $r^2 + r + 1 = 0$. Sáu ma trận của $S_3$ trên $V_0$ là sáu phần tử của $\mathrm{GL}_2(\mathbb{F}_2)$, và chúng sinh $M_2(\mathbb{F}_2)$. Vậy $k[G](1 - e) \cong M_2(\mathbb{F}_2)$, là tổng của hai bản sao của $V_0$. Tác động trên $k \oplus V_0$ ánh xạ $k[G]$ lên $k \times M_2(\mathbb{F}_2)$, có số chiều $5$. Thương này là nửa đơn, nên $J$ nằm trong hạt nhân, tức là đường thẳng $kN$ với $N = e(1 + s)$. Vì $N^2 = 0$, ta được $J = kN$ và $J^2 = 0$.

::: figure fig:modr-loewy {fig=a8-modr-loewy width=0.9}
Đại số $\mathbb{F}_2[S_3]$ viết thành tổng các iđêan trái không phân tích được, theo từng tầng. Iđêan $P_1 = k[G]e$ có tầng trên $P_1/JP_1$ và tầng dưới $JP_1 = kN$, cả hai đều tầm thường. Hai bản sao của $V_0$ mỗi bản có một tầng, và $J$ triệt tiêu chúng.
:::

## Các nhóm có cấp là lũy thừa của một số nguyên tố

Với một $p$-nhóm, căn lớn hết mức có thể. Cho $\varepsilon: k[G] \to k$ gửi $\sum a_gg$ tới $\sum a_g$. Hạt nhân $I$ của nó là iđêan bổ sung, với cơ sở gồm các $g - 1$ với $g \ne 1$.

::: proposition prop:modr-p-group (Các nhóm có cấp là lũy thừa của $p$) {lean="none: chứng minh cần một vectơ cố định của một p-nhóm trong đặc số p và căn Jacobson của k[G], phần này dài và được để lại cho một lượt sau"}
Cho $\operatorname{char} k = p$.

1. Nếu $G$ là một $p$-nhóm thì môđun tầm thường là $k[G]$-môđun đơn duy nhất.
2. Nếu $G$ là một $p$-nhóm thì $J(k[G]) = I$, có số chiều $|G| - 1$.
3. Với $G$ bất kỳ, một $p$-nhóm con chuẩn tắc $P$ tác động như ánh xạ đồng nhất trên mọi $k[G]$-môđun đơn.
:::

::: proof
1. Ta quy nạp theo $|G|$. Cho $S$ là một môđun đơn, và cho $G \ne 1$. Theo A3, @prop:act-p-group-center, $Z(G) \ne 1$, nên nó có một phần tử $z$ cấp $p$. Trên $S$, $(z - 1)^p = z^p - 1 = 0$, nên $z - 1$ có hạt nhân $K \ne 0$. Vì $z$ thuộc tâm, $K$ là một môđun con, nên $K = S$ và $z$ tác động như $1$. Vậy $S$ là một môđun đơn của $G/\langle z \rangle$, và theo giả thiết quy nạp nó là tầm thường.

2. Theo phần 1 và A6, @thm:jrad-characterizations, $J$ là tập các phần tử tác động như $0$ trên môđun tầm thường, tức là $J = \ker \varepsilon = I$.

3. Cho $S$ là môđun đơn. Theo phần 1, một $k[P]$-môđun con đơn của $S$ là tầm thường, nên không gian $S^P$ gồm các vectơ được $P$ giữ cố định khác $0$. Với $g \in G$ và $v \in S^P$, ta có $x(gv) = g(g^{-1}xg)v = gv$ với $x \in P$, vì $P$ chuẩn tắc. Vậy $S^P$ là một môđun con, và $S^P = S$.
:::

Với $S_4$ và $p = 2$, phần 3 áp dụng cho nhóm con chuẩn tắc $V_4$ cấp $4$. Vậy các $\mathbb{F}_2[S_4]$-môđun đơn là các môđun đơn của $S_4/V_4 \cong S_3$: môđun tầm thường và mặt phẳng $V_0$.

Có bao nhiêu môđun đơn? Vì $k[G]/J$ là nửa đơn, @cor:artw-closed của A6 cho $k[G]/J \cong M_{n_1}(k) \times \dots \times M_{n_l}(k)$ khi $k$ đóng đại số, với $l$ môđun đơn có các số chiều $n_1, \dots, n_l$. Mục tiếp theo chứng tỏ rằng $l$ là số lớp $p$-chính quy, nên $l$ không vượt quá số lớp.

::: check chk:modr-indecomposable
1. Hãy tìm số chiều của $J(\mathbb{F}_2[C_2 \times C_2])$, và một cơ sở.
2. Vì sao $\mathbb{F}_2[S_3]$ có số chiều $6 = 2 + 2 \cdot 2$ trong @fig:modr-loewy?
3. Cho $G = \langle g \rangle \cong C_6$ và $k = \mathbb{F}_3$. Hãy dùng phần 3 của @prop:modr-p-group với $P = \langle g^2 \rangle$ để tìm các $k[G]$-môđun đơn.
:::
