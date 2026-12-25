---
title: "Vành định giá rời rạc"
source: content/A7-commutative-algebra/10-valuations-dedekind/03-dede-dvr.md
source_hash: "e355e831"
translator: agent
reviewed_by: ""
---

Khi nhóm giá trị là $\mathbb{Z}$, một phần tử của vành định giá là một phần tử khả nghịch nhân với một lũy thừa của cùng một phần tử. Mục này chỉ ra rằng những vành như vậy xuất hiện mỗi khi một miền nguyên Noether địa phương có số chiều $1$ là đóng nguyên.

::: definition def:dede-dvr (Vành định giá rời rạc)
Một **vành định giá rời rạc**, hay **DVR**, là vành định giá $V = \{\alpha \in K : v(\alpha) \ge 0\}$ của một định giá rời rạc $v$ trên một trường $K$.
:::

::: lean def:dede-dvr
:::

::: definition def:dede-uniformizer (Phần tử đơn trị hóa)
Cho $V$ là một DVR với định giá rời rạc $v$. Một **phần tử đơn trị hóa** của $V$, còn gọi là một **tham số đơn trị hóa**, là một phần tử $\pi \in V$ với $v(\pi) = 1$.
:::

::: lean def:dede-uniformizer
:::

Theo phần 3 của @prop:dede-value-group, vành $V$ xác định $v$, vì tự đẳng cấu duy nhất của nhóm sắp thứ tự $\mathbb{Z}$ là ánh xạ đồng nhất. Một trường không phải là một DVR. Nhóm giá trị là $\mathbb{Z}$ chứ không phải $0$, nên $v$ nhận giá trị $-1$. Vậy $V \ne K$, trong khi $K$ là trường các thương của $V$.

Cho $\pi$ là một phần tử đơn trị hóa và $\alpha \in K^\times$ với $v(\alpha) = n$. Khi đó $v(\alpha\pi^{-n}) = 0$, nên
$$ \alpha = u\pi^n \quad\text{với } u \in V^\times \text{ và } n = v(\alpha) , $$ {#eq:dede-unit-power}
và $\alpha$ xác định $n$ và $u$. Nói riêng, $(\pi)$ là iđêan tối đại, và các phần tử đơn trị hóa là các phần tử sinh của iđêan tối đại.

Cho $I$ là một iđêan khác không của $V$, và cho $n$ là giá trị nhỏ nhất của các phần tử khác không của nó. Theo @eq:dede-unit-power, iđêan $I$ chứa $\pi^n$, và mọi phần tử của $I$ là một bội của $\pi^n$. Vậy $I = (\pi^n)$. Do đó một DVR là một miền iđêan chính. Nó là vành Noether, các iđêan nguyên tố của nó là $0$ và $(\pi)$, và số chiều của nó là $1$.

::: example ex:dede-dvrs (Ba vành định giá rời rạc)
- Vành $\mathbb{Z}_{(p)}$ là DVR của $v_p$ trên $\mathbb{Q}$, với phần tử đơn trị hóa $p$.
- Vành $k[x]_{(x)}$ là DVR của cấp tại $0$ trên $k(x)$, với phần tử đơn trị hóa $x$. Với $c \in k$, vành $k[x]_{(x - c)}$ là DVR của cấp tại $c$.
- Vành $k[[x]]$ là một DVR với phần tử đơn trị hóa $x$. Một chuỗi khác không là $x^nu$ với $u(0) \ne 0$, và $u$ khả nghịch (@exr:dede-power-series).
:::

Vậy các iđêan của một DVR tạo thành một xích, như @fig:dede-dvr cho thấy với $k[[x]]$. Định lý chính cần điều này cho một vành mà ở đó ta chỉ có một phần tử sinh của iđêan tối đại, chưa có định giá nào.

::: lemma lem:dede-powers (Khi iđêan tối đại là iđêan chính)
Cho $A$ là một miền nguyên Noether địa phương có iđêan tối đại $\mathfrak{m} = (\pi)$ với $\pi \ne 0$. Khi đó mọi $a \in A$ khác không là $u\pi^n$ với một phần tử khả nghịch $u$ và một số nguyên $n \ge 0$, cả hai được xác định bởi $a$. Các iđêan khác không của $A$ là các iđêan $(\pi^n) = \mathfrak{m}^n$ với $n \ge 0$, và chúng đôi một khác nhau.
:::

::: proof
Trước hết ta chỉ ra rằng $a \ne 0$ không thể nằm trong mọi $\mathfrak{m}^n$. Giả sử $a = \pi^nb_n$ với $b_n \in A$ với mọi $n \ge 0$. Khi đó $\pi^nb_n = \pi^{n+1}b_{n+1}$, nên $b_n = \pi b_{n+1}$. Xích tăng $(b_0) \subseteq (b_1) \subseteq \cdots$ phải dừng, nên $b_{n+1} = cb_n$ với một $n$ và một $c \in A$ nào đó. Do đó $b_{n+1} = c\pi b_{n+1}$. Vì $b_{n+1} \ne 0$, ta được $1 = c\pi$, điều này sai.

Bây giờ cho $n$ là số nguyên lớn nhất với $a \in \mathfrak{m}^n$, và viết $a = u\pi^n$. Khi đó $u \notin \mathfrak{m}$, nên $u$ khả nghịch. Nếu $u\pi^n = w\pi^m$ với $w$ khả nghịch và $m \ge n$, thì $\pi^{m-n}$ khả nghịch, nên $m = n$ và $w = u$.

Cũng như với một DVR, một iđêan khác không là $(\pi^n)$, trong đó $n$ là số mũ nhỏ nhất của các phần tử khác không của nó. Các iđêan này khác nhau, vì $\pi^n \in (\pi^m)$ chỉ xảy ra khi $n \ge m$.
:::

::: lean lem:dede-powers
:::

::: figure fig:dede-dvr {fig=a7-dede-dvr width=0.8}
Các iđêan của $k[[x]]$. Chúng tạo thành một xích, $(1) \supset (x) \supset (x^2) \supset (x^3) \supset \cdots \supset 0$, và mỗi thương của hai lũy thừa liên tiếp có số chiều $1$ trên $k$. Vành này có hai iđêan nguyên tố, là iđêan tối đại $(x)$ và $0$, được vẽ với một vòng tròn quanh điểm.
:::

## Định lý chính

::: theorem thm:dede-dvr (Các đặc trưng của một DVR)
Cho $A$ là một miền nguyên Noether địa phương có số chiều $1$ với iđêan tối đại $\mathfrak{m}$. Các điều sau là tương đương.

1. Vành $A$ là một vành định giá rời rạc.
2. Vành $A$ đóng nguyên.
3. Iđêan $\mathfrak{m}$ là một iđêan chính.
4. Mọi iđêan khác không của $A$ là một lũy thừa $\mathfrak{m}^n$ với $n \ge 0$.
:::

::: proof
Vì $\dim A = 1$, ta có $\mathfrak{m} \ne 0$, và các iđêan nguyên tố chỉ gồm $0$ và $\mathfrak{m}$. Cho $K$ là trường các thương.

*Từ 1 suy ra 2.* Một vành định giá đóng nguyên, theo @prop:dede-valuation-local.

*Từ 2 suy ra 3.* Kế hoạch là tìm $\beta \in K$ với $\beta\mathfrak{m} = A$. Lấy một phần tử khác không $a \in \mathfrak{m}$. Iđêan nguyên tố duy nhất chứa $a$ là $\mathfrak{m}$, nên $\operatorname{rad}((a)) = \mathfrak{m}$, và $\mathfrak{m}^n \subseteq (a)$ với một $n \ge 1$ nào đó (@prop:nart-radical-power). Lấy $n$ nhỏ nhất có thể. Khi đó có $b \in \mathfrak{m}^{n-1}$ với $b \notin (a)$. Đặt $\beta = b/a$. Khi đó $\beta \notin A$, và $\beta\mathfrak{m} \subseteq A$ vì $b\mathfrak{m} \subseteq \mathfrak{m}^n \subseteq (a)$.

Vậy $\beta\mathfrak{m}$ là một iđêan của $A$. Giả sử $\beta\mathfrak{m} \subseteq \mathfrak{m}$. Khi đó $\mathfrak{m}$ là một môđun trên $A[\beta]$. Nó hữu hạn sinh trên $A$, vì $A$ là vành Noether. Nó trung thành, vì nó là một tập con khác không của trường $K$. Theo @thm:intx-integral-criteria, $\beta$ nguyên trên $A$, nên $\beta \in A$, mâu thuẫn. Do đó $\beta\mathfrak{m} = A$. Vậy $\beta \neq 0$ và $\mathfrak{m} = \beta^{-1}A$, được sinh bởi $\beta^{-1} \in \mathfrak{m}$.

*Từ 3 suy ra 4.* Đây là @lem:dede-powers.

*Từ 4 suy ra 1.* Nếu $\mathfrak{m} = \mathfrak{m}^2$, thì $\mathfrak{m} = 0$ theo bổ đề Nakayama (A6, @thm:jrad-nakayama), điều này sai. Lấy $\pi \in \mathfrak{m}$ với $\pi \notin \mathfrak{m}^2$. Theo 4, ta có $(\pi) = \mathfrak{m}^n$ với một $n$ nào đó. Vì $\pi$ không khả nghịch, $n \ge 1$, còn $n \ge 2$ bị loại do cách chọn $\pi$. Vậy $\mathfrak{m} = (\pi)$, và @lem:dede-powers áp dụng được. Với $a = u\pi^n$ khác không trong $A$, đặt $v(a) = n$. Khi đó $v(ab) = v(a) + v(b)$, và $a, b \in (\pi^n)$ cho $a + b \in (\pi^n)$. Vậy $v(a/b) = v(a) - v(b)$ được xác định tốt và là một định giá trên $K$, với $v(\pi) = 1$. Một phần tử $u\pi^n$ của $K$ với $u \in A^\times$ và $n \in \mathbb{Z}$ nằm trong $A$ đúng khi $n \ge 0$. Thật vậy, nếu $n < 0$ và $u\pi^n \in A$, thì $\pi^{-1} = u^{-1}\pi^{-n-1} \cdot u\pi^n \in A$, điều này sai, vì $\pi$ không khả nghịch. Vậy $A$ là vành của $v$.
:::

::: lean thm:dede-dvr
:::

Các bước từ 3 đến 1 chỉ dùng việc $\mathfrak{m}$ là iđêan chính và khác không. Vì vậy một vành định giá Noether $V$ không phải là trường thì là một DVR: iđêan tối đại của nó hữu hạn sinh, nên nó là iđêan chính theo @prop:dede-valuation-local.

::: example ex:dede-cusp (Các giả thiết là cần thiết)
- Đường cong lùi. Cho $R = k[x^2, x^3]$, $\mathfrak{n} = (x^2, x^3)$ và $A = R_{\mathfrak{n}}$. Đây là một miền nguyên Noether địa phương có số chiều $1$, vì $R \subset k[x]$ là một mở rộng nguyên. Nó không phải là một DVR: $x = x^3/x^2$ nguyên trên $A$ và không nằm trong $A$. Nếu $x = f/s$ với $f, s \in R$ và $s(0) \ne 0$, thì $f = sx$ có hệ số khác không tại $x$, điều mà không phần tử nào của $R$ có. Iđêan tối đại cần hai phần tử sinh, vì $\mathfrak{n}/\mathfrak{n}^2$ có cơ sở $x^2, x^3$ trên $k$.
- Số chiều $2$. Vành $k[x, y]_{(x, y)}$ là một vành Noether địa phương đóng nguyên, và nó không phải là một DVR.
- Không Noether. Vành định giá của @ex:dede-lex có iđêan tối đại $(y)$ là iđêan chính, và nó không phải là một DVR.
:::

::: check chk:dede-dvr
1. Những phần tử nào của $\mathbb{Z}_{(3)}$ là phần tử đơn trị hóa: $3$, $6$, $18$, $3/2$, $12/5$?
2. Trong $k[[x]]$, tìm $n$ với $(x^2 + x^5, x^3) = (x^n)$.
3. Vì sao $0$ không phải là một lũy thừa của iđêan tối đại trong một DVR?
:::
