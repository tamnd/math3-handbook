---
title: "Các bổ đề Whitehead"
source: content/A10-homological-algebra/07-lie-hochschild/05-lieh-whitehead.md
source_hash: "9a2764e9"
translator: agent
reviewed_by: ""
---

## Một phần tử nằm trong tâm triệt tiêu đối đồng điều

Một phần tử của tâm của $U(\mathfrak{g})$ tác động lên $H^q(\mathfrak{g}, M)$ qua $k$ và qua $M$, và hai tác động trùng nhau. Nếu một tác động là $0$ và tác động kia khả nghịch, thì không còn gì cả.

::: lemma lem:lieh-central (Công dụng của một phần tử nằm trong tâm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $c$ nằm trong tâm của $U(\mathfrak{g})$ với $\varepsilon(c) = 0$, và cho $M$ là một $\mathfrak{g}$-môđun mà trên đó $c$ tác động như một song ánh. Khi đó $H^q(\mathfrak{g}, M) = 0$ với mọi $q \geq 0$.
:::

::: proof
Cho $P \to k$ là một giải thức gồm các $U$-môđun tự do. Phép nhân với $c$ là một ánh xạ $U$-tuyến tính $P \to P$, vì $c$ nằm trong tâm. Nó nâng ánh xạ $\varepsilon(c) = 0$ của $k$, nên nó đồng luân với $0$ (@thm:resl-comparison). Vậy nó cảm sinh $0$ trên $H^q(\operatorname{Hom}_U(P, M))$. Nhưng với $f \in \operatorname{Hom}_U(P_q, M)$, ta có $f(cp) = cf(p)$. Vậy ánh xạ cảm sinh cũng là ánh xạ đến từ song ánh $m \mapsto cm$ của $M$, và nó là một song ánh. Một song ánh bằng $0$ có nguồn là $0$.
:::

## Đại số $\mathfrak{sl}_2$

Từ đây đến cuối mục này, $k$ có đặc số $0$, $\mathfrak{g} = \mathfrak{sl}_2$, và mọi môđun có số chiều hữu hạn. Một *môđun con* là một không gian con mà $\mathfrak{g}$ gửi vào chính nó. Một môđun $V \neq 0$ là *đơn* khi $0$ và $V$ là các môđun con duy nhất của nó. Phần tử Casimir $c$ của @eq:lieh-casimir nằm trong tâm, và $\varepsilon(c) = 0$.

::: theorem thm:lieh-casimir (Phần tử Casimir trên các môđun đơn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $V$ là một $\mathfrak{sl}_2$-môđun đơn có số chiều hữu hạn. Nếu $V$ không tầm thường, thì $c$ tác động lên $V$ như một song ánh.
:::

::: proof
Trước hết cho $k$ đóng đại số. Cho $v$ là một vectơ riêng của $h$ với $hv = \lambda v$. Theo @eq:lieh-sl2,
$$ h(ev) = e(hv) + 2ev = (\lambda + 2)ev . $$ {#eq:lieh-raise}
Vậy $v, ev, e^2v, \dots$ có các giá trị riêng khác nhau $\lambda, \lambda + 2, \lambda + 4, \dots$ chừng nào chúng còn khác $0$. Vì $\dim V$ hữu hạn, có một $e^iv$ là $0$. Vậy có $w \neq 0$ với $hw = \mu w$ và $ew = 0$. Đặt $w_j = f^jw$. Tương tự, $hw_j = (\mu - 2j)w_j$, và bằng quy nạp
$$ ew_j = j(\mu - j + 1)w_{j-1} , $$ {#eq:lieh-lower}
vì $ew_{j+1} = few_j + hw_j$ và $j(\mu - j + 1) + \mu - 2j = (j + 1)(\mu - j)$. Cho $m \geq 0$ là số nhỏ nhất với $w_{m+1} = 0$. Khi đó @eq:lieh-lower cho $0 = (m + 1)(\mu - m)w_m$, nên $\mu = m$. Theo @eq:lieh-casimir,
$$ cw = 2few + hw + \tfrac12h^2w = \tfrac12m(m + 2)w . $$ {#eq:lieh-casimir-value}
Tập mọi $v' \in V$ với $cv' = \tfrac12m(m + 2)v'$ là một môđun con, vì $c$ nằm trong tâm. Nó chứa $w$, nên nó là $V$. Nếu $m \geq 1$, thì $c$ là một vô hướng khác $0$. Nếu $m = 0$, thì $w$ là bất biến, nên $V = kw$ là tầm thường.

Bây giờ cho $k$ là một trường bất kỳ có đặc số $0$. Hạt nhân của $c$ trên $V$ là một môđun con, nên nó là $0$ hoặc $V$. Giả sử $c = 0$ trên $V$. Cho $K$ là bao đóng đại số của $k$. Khi đó $c = 0$ trên $K \otimes_k V$ và trên mỗi môđun con của nó. Một môđun con đơn $W$ có một vectơ $w$ như trên, với $m = 0$ theo @eq:lieh-casimir-value. Vậy hệ phương trình tuyến tính $xv = 0$ với $x \in \{e, f, h\}$ có một nghiệm khác $0$ trên $K$, do đó trên $k$. Vậy $V^{\mathfrak{g}} \neq 0$, và $V$ là tầm thường.
:::

Giá trị @eq:lieh-casimir-value trên $V(m)$ có trong @fig:lieh-casimir. Các công thức trong chứng minh cũng cho thấy $V \cong V(m)$ nếu $k$ đóng đại số.

::: figure fig:lieh-casimir {fig=a10-lieh-casimir width=0.85}
Vô hướng $\tfrac12m(m + 2)$ của phần tử Casimir trên $V(m)$. Nó là $0$ chỉ với môđun tầm thường $V(0)$, nên chỉ môđun này có đối đồng điều.
:::

Hai số không ở các bậc $1$ và $2$ của định lý sau là **các bổ đề Whitehead**.

::: theorem thm:lieh-whitehead (Các bổ đề Whitehead cho $\mathfrak{sl}_2$) {lean="none: phát biểu dùng đối đồng điều đại số Lie như Ext trên đại số bao phổ dụng, mà Mathlib không có"}
Cho $M$ là một $\mathfrak{sl}_2$-môđun có số chiều hữu hạn trên một trường có đặc số $0$. Khi đó $H^1(\mathfrak{sl}_2, M) = 0$ và $H^2(\mathfrak{sl}_2, M) = 0$. Nếu $M$ là đơn và không tầm thường, thì $H^q(\mathfrak{sl}_2, M) = 0$ với mọi $q$.
:::

::: proof
Khẳng định cuối cùng suy ra từ @lem:lieh-central và @thm:lieh-casimir. Tiếp theo cho $M = k$. Theo @eq:lieh-sl2, mọi phần tử là một tổng các móc, nên $H^1(\mathfrak{sl}_2, k) = 0$ theo @prop:lieh-h1. Không gian $C^1$ có số chiều $3$, và $d\colon k \to C^1$ là $0$. Vậy $d\colon C^1 \to C^2$ là đơn ánh. Vì $\dim C^2 = 3$, nó là một song ánh, và $H^2(\mathfrak{sl}_2, k) = 0$.

Bây giờ dùng quy nạp theo $\dim M$. Nếu $M$ không đơn và khác $0$, lấy một môđun con $N$ với $0 \neq N \neq M$. Trong dãy khớp dài
$$ H^q(\mathfrak{sl}_2, N) \to H^q(\mathfrak{sl}_2, M) \to H^q(\mathfrak{sl}_2, M/N) $$
các số hạng ở hai đầu là $0$ với $q = 1, 2$, nên số hạng ở giữa là $0$.
:::

::: remark rem:lieh-h3 (Bậc 3)
Trong chứng minh, $d\colon C^2 \to C^3$ là $0$ với $M = k$, nên $H^3(\mathfrak{sl}_2, k) \cong k$.
:::

::: corollary cor:lieh-reducible (Tính hoàn toàn khả quy) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ có đặc số $0$, và cho $W$ là một môđun con của một $\mathfrak{sl}_2$-môđun $V$ có số chiều hữu hạn. Khi đó $V = W \oplus W'$ với một môđun con $W'$. Vậy $V$ là một tổng trực tiếp các môđun đơn.
:::

::: proof
Cho $p\colon V \to V/W$ là phép chiếu. Dãy các môđun
$$ 0 \to \operatorname{Hom}_k(V/W, W) \to \operatorname{Hom}_k(V/W, V) \to \operatorname{Hom}_k(V/W, V/W) \to 0 $$
là khớp. Các phần tử bất biến là các đồng cấu của các môđun, và $H^1(\mathfrak{sl}_2, \operatorname{Hom}_k(V/W, W)) = 0$. Vậy $\operatorname{id}_{V/W}$ là ảnh của một đồng cấu $s\colon V/W \to V$ với $ps = 1$. Lấy $W' = s(V/W)$. Khẳng định thứ hai suy ra bằng quy nạp theo $\dim V$.
:::

::: example ex:lieh-char-p (Đặc số $p$)
Cho $k$ có đặc số $p > 2$ và lấy $V(p - 2)$, có số chiều $p - 1$. Ở đây $\tfrac12m(m + 2) = \tfrac12(p - 2)p = 0$. Chương trình của @alg:lieh-ce cho $H^1(\mathfrak{sl}_2, V(p - 2)) \neq 0$ với $p = 3, 5, 7$. Vậy các bổ đề và @cor:lieh-reducible cần đặc số $0$. @exr:lieh-char-p tìm một môđun con không có phần bù.
:::

::: check chk:lieh-whitehead
1. Tính $c$ trên $V(1)$ từ các ma trận.
2. Chỉ ra rằng $H^q(\mathfrak{sl}_2, M) \cong H^q(\mathfrak{sl}_2, k) \otimes M^{\mathfrak{sl}_2}$ trong đặc số $0$ nếu $\dim M$ hữu hạn.
3. Chứng minh của @thm:lieh-casimir dùng đặc số $0$ ở đâu?
:::
