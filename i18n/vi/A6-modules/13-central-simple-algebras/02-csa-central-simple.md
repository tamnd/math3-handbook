---
title: Đại số đơn tâm
source: content/A6-modules/13-central-simple-algebras/02-csa-central-simple.md
source_hash: "61637ebd"
translator: agent
reviewed_by: ""
---

Các đại số quaternion có chung hai tính chất với các vành ma trận $M_n(k)$: chúng là đơn, và tâm (@def:rng-center) của chúng là $k$.

## Định nghĩa

::: definition def:csa-central-simple (Đại số đơn tâm)
Một đại số $A$ trên $k$ là một **đại số đơn tâm** trên $k$ khi $A$ có số chiều hữu hạn trên $k$, $A$ là một vành đơn (@def:artw-simple-ring), và tâm của $A$ là $k = k \cdot 1$. Một **đại số chia** trên $k$ là một đại số có số chiều hữu hạn trên $k$ mà là một vành chia. Ta nói nó là một đại số chia tâm khi tâm của nó là $k$.
:::

::: lean def:csa-central-simple
:::

Vậy $M_n(k)$ là đơn tâm trên $k$, theo @thm:artw-matrix-simple và @exr:artw-center-mnd. Mỗi đại số quaternion $(a, b)_k$ là đơn tâm theo @prop:csa-quaternion-simple. Trường $\mathbb{C}$ là đơn, nhưng tâm của nó là $\mathbb{C}$, nên nó không đơn tâm trên $\mathbb{R}$. Đại số $k \times k$ có tâm $k \times k$, và nó không đơn.

Cho $A$ là đơn tâm trên $k$. Nó là Artin trái, vì các iđêan trái của nó là các không gian con, nên $A \cong M_n(D)$ với một vành chia $D$ theo @thm:artw-wedderburn. Tâm của $M_n(D)$ là tâm của $D$, theo @exr:artw-center-mnd. Đẳng cấu này là $k$-tuyến tính, nên $k \subseteq Z(D)$ và $Z(D) \cong Z(A) = k$. Vậy $D$ là một đại số chia tâm trên $k$, và
$$ \dim_k A = n^2 \dim_k D . $$ {#eq:csa-dim-mnd}
Ngược lại, với mỗi đại số chia tâm $D$, vành $M_n(D)$ là đơn tâm trên $k$. Số nguyên $n$ và lớp của $D$ là duy nhất theo @thm:artw-wedderburn, và ta gọi $D$ là đại số chia của $A$. Mỗi $A$-môđun trái là một tổng trực tiếp của các bản sao của môđun cột $D^n$ (@thm:ssm-ring-modules). Vậy hai $A$-môđun trái có số chiều hữu hạn trên $k$ là đẳng cấu khi và chỉ khi chúng có cùng số chiều.

## Tích tensor

Tích tensor của hai đại số là một đại số theo @thm:tnsm-algebra. Trong chương này $\otimes$ nghĩa là $\otimes_k$. Phần 3 của @thm:tnsm-algebra dựng các ánh xạ đi ra từ $A \otimes B$ cho các đại số giao hoán. Chứng minh vẫn đúng mỗi khi hai ảnh giao hoán với nhau.

::: lemma lem:csa-commuting (Các ảnh giao hoán)
Cho $A$, $B$ và $C$ là các đại số, và cho $f : A \to C$ và $g : B \to C$ là các đồng cấu đại số thỏa $f(a)g(b) = g(b)f(a)$ với mọi $a \in A$ và $b \in B$. Có đúng một đồng cấu đại số $h : A \otimes B \to C$ thỏa $h(a \otimes b) = f(a)g(b)$.
:::

::: proof
Ánh xạ $(a, b) \mapsto f(a)g(b)$ là song tuyến tính, nên @thm:tnsm-universal cho một ánh xạ tuyến tính $h$. Khi đó $h(1 \otimes 1) = 1$, và
$$ h(a \otimes b)\, h(a' \otimes b') = f(a)g(b)f(a')g(b') = f(a)f(a')g(b)g(b') = h(aa' \otimes bb') . $$
Cả hai vế của $h(xy) = h(x)h(y)$ đều song tuyến tính theo $x$ và $y$, và các tensor thuần sinh ra $A \otimes B$. Vậy $h$ là một đồng cấu. Nó là duy nhất, vì các giá trị của nó trên các tensor thuần đã được xác định.
:::

::: lean lem:csa-commuting
:::

Trong định lý tiếp theo $B$ có thể có số chiều vô hạn, chẳng hạn một trường $K \supseteq k$.

::: theorem thm:csa-tensor (Tích tensor với một đại số đơn tâm) {lean="none: các iđêan và tâm của tích tensor cần một lập luận tổng ngắn nhất trên các tensor, một lập luận dài mà Lean chưa có"}
Cho $A$ là đơn tâm trên $k$, và cho $B$ là một đại số trên $k$.

1. Mỗi iđêan hai phía $J$ của $A \otimes B$ là $A \otimes I$, trong đó $I = \{ b \in B : 1 \otimes b \in J \}$ là một iđêan hai phía của $B$.
2. Tâm của $A \otimes B$ là $1 \otimes Z(B)$, trong đó $Z(B)$ là tâm của $B$.

Vậy $A \otimes B$ là đơn khi $B$ là đơn, và nó là đơn tâm khi $B$ là đơn tâm.
:::

::: proof
Ta dùng một sự kiện từ @thm:tnsm-free. Nếu $b_1, \dots, b_r \in B$ độc lập tuyến tính và $\sum_t a_t \otimes b_t = 0$, thì mọi $a_t = 0$.

**Phần 1.** Tập $I$ là một iđêan hai phía, vì $1 \otimes bb'c = (1 \otimes b)(1 \otimes b')(1 \otimes c)$. Vì $a \otimes b = (a \otimes 1)(1 \otimes b)$, ta có $A \otimes I \subseteq J$. Chọn một không gian con $W$ với $B = I \oplus W$. Khi đó $A \otimes B = (A \otimes I) \oplus (A \otimes W)$ theo @prop:tnsm-direct-sums. Giả sử $J \neq A \otimes I$. Một phần tử của $J$ nằm ngoài $A \otimes I$, trừ đi phần của nó trong $A \otimes I$, cho $0 \neq x \in J \cap (A \otimes W)$.

Lấy một phần tử $x = \sum_{t=1}^r a_t \otimes w_t$ như vậy với $w_t \in W$ và $r$ nhỏ nhất có thể. Khi đó các $w_t$ độc lập tuyến tính, và $a_1 \neq 0$. Vì $A$ đơn, iđêan $A a_1 A$ là $A$, nên $1 = \sum_s c_s a_1 d_s$ với các $c_s, d_s \in A$ nào đó. Đặt $x' = \sum_s (c_s \otimes 1)\, x\, (d_s \otimes 1) = \sum_t a'_t \otimes w_t$. Khi đó $x' \in J \cap (A \otimes W)$, và $a'_1 = 1$, nên $x' \neq 0$.

Với $c \in A$, phần tử $(c \otimes 1)x' - x'(c \otimes 1) = \sum_{t \geq 2} (ca'_t - a'_t c) \otimes w_t$ nằm trong $J \cap (A \otimes W)$ và có ít hơn $r$ số hạng. Vậy nó bằng $0$, và mỗi $a'_t$ giao hoán với mọi $c$. Vì tâm của $A$ là $k$, mỗi $a'_t = \lambda_t \in k$. Khi đó $x' = 1 \otimes w$ với $w = \sum_t \lambda_t w_t \neq 0$. Vậy $w \in I \cap W = 0$, mâu thuẫn.

**Phần 2.** Cho $z$ nằm trong tâm, và viết $z = \sum_t a_t \otimes b_t$ với các $b_t$ độc lập tuyến tính. Với $c \in A$, $0 = (c \otimes 1)z - z(c \otimes 1) = \sum_t (ca_t - a_tc) \otimes b_t$, nên mỗi $a_t \in k$ như trong phần 1. Vậy $z = 1 \otimes b$ với một $b \in B$ nào đó. Với $b' \in B$, $1 \otimes (bb' - b'b) = 0$, nên $bb' = b'b$ và $b \in Z(B)$. Ngược lại $1 \otimes Z(B)$ nằm trong tâm.

Nếu $B$ đơn, phần 1 chỉ để lại các iđêan $0$ và $A \otimes B$. Nếu thêm nữa $Z(B) = k$, phần 2 cho tâm là $k$.
:::

Điều kiện về tâm của $A$ là cần thiết trong phần 1. Trên $\mathbb{R}$, đại số $\mathbb{C}$ là đơn, nhưng $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \cong \mathbb{C} \times \mathbb{C}$ theo @prop:tnsm-cc, và vành này không đơn. Chứng minh hỏng ở bước $a'_t \in k$.

Cho $K \supseteq k$ là một trường, và đặt $A_K = A \otimes K$. Trường $K$ tác động lên nhân tử bên phải, nên $A_K$ là một đại số trên $K$, và một cơ sở của $A$ trên $k$ là một cơ sở của $A_K$ trên $K$ (@thm:tnsm-free). Theo @thm:csa-tensor, $A_K$ là đơn với tâm $1 \otimes K$. Vậy $A_K$ là đơn tâm trên $K$, với $\dim_K A_K = \dim_k A$. Chẳng hạn $(a, b)_k \otimes K \cong (a, b)_K$, theo @lem:csa-quaternion-maps trên $K$ với $i \mapsto i \otimes 1$ và $j \mapsto j \otimes 1$: ánh xạ này là đơn ánh vì $(a, b)_K$ là đơn, và cả hai vế có số chiều $4$.

## Đại số đối

Vành đối $A^{\mathrm{op}}$ (@def:lmod-opposite-ring) là một đại số trên $k$ với cùng các vô hướng. Các iđêan hai phía và tâm của nó trùng với các iđêan hai phía và tâm của $A$, nên $A^{\mathrm{op}}$ là đơn tâm khi $A$ là đơn tâm.

::: proposition prop:csa-opposite (Một đại số đơn tâm và đại số đối của nó) {lean="none: chứng minh dựa vào tính đơn của một tích tensor với một đại số đơn tâm, mà Lean chưa có"}
Cho $A$ là đơn tâm trên $k$ với $\dim_k A = N$. Ánh xạ $A \otimes A^{\mathrm{op}} \to \operatorname{End}_k(A)$ với $a \otimes b \mapsto (x \mapsto axb)$ là một đẳng cấu đại số. Vậy $A \otimes A^{\mathrm{op}} \cong M_N(k)$.
:::

::: proof
Cho $f(a)$ là ánh xạ $x \mapsto ax$, và $g(b)$ là ánh xạ $x \mapsto xb$. Khi đó $f$ là một đồng cấu $A \to \operatorname{End}_k(A)$. Ánh xạ $g$ là một đồng cấu $A^{\mathrm{op}} \to \operatorname{End}_k(A)$, vì $g(b)g(b')$ đưa $x$ tới $xb'b$, giống như $g(b'b)$, và $b'b$ là tích của $b$ và $b'$ trong $A^{\mathrm{op}}$. Ngoài ra $f(a)g(b) = g(b)f(a)$, vì $(ax)b = a(xb)$. Vậy @lem:csa-commuting cho ánh xạ $h$. Miền xác định của nó là đơn theo @thm:csa-tensor, và $\ker h$ là một iđêan không chứa $1$, nên $h$ là đơn ánh. Cả hai vế có số chiều $N^2$.
:::

## Số chiều là một số chính phương

::: proposition prop:csa-dimension-square (Số chiều là một số chính phương) {lean="none: chứng minh cần phép đổi cơ sở của một đại số đơn tâm lên một bao đóng đại số, một lập luận dài mà Lean chưa có"}
Cho $A$ là đơn tâm trên $k$. Khi đó $\dim_k A = n^2$ với một số nguyên $n \geq 1$. Nếu $\bar k$ là một bao đóng đại số của $k$, thì $A \otimes \bar k \cong M_n(\bar k)$.
:::

::: proof
Một bao đóng đại số $\bar k$ tồn tại theo @thm:aclo-existence. Đại số $A_{\bar k}$ là đơn tâm trên $\bar k$, với $\dim_{\bar k} A_{\bar k} = \dim_k A$. Nó là $M_n(D)$ với một vành chia $D$, và do đó nửa đơn theo @thm:artw-matrix-simple. Theo @cor:artw-closed, $A_{\bar k} \cong M_{n_1}(\bar k) \times \dots \times M_{n_r}(\bar k)$. Một tích của $r \geq 2$ vành có iđêan $M_{n_1}(\bar k) \times 0 \times \dots \times 0$, nên $r = 1$ và $\dim_k A = n_1^2$.
:::

Số nguyên $n = \sqrt{\dim_k A}$ là bậc của $A$. Một đại số quaternion có bậc $2$. Theo @eq:csa-dim-mnd, một đại số chia tâm $D$ cũng có số chiều là một số chính phương $d^2$, và $A = M_n(D)$ có bậc $nd$.

::: check chk:csa-central-simple
1. Đại số các ma trận tam giác trên cỡ $2 \times 2$ có là đơn tâm trên $k$ không?
2. Số chiều của $(a, b)_k \otimes (c, d)_k$ là bao nhiêu, và nó có là đơn tâm không?
3. Vì sao $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{H}$ là đơn?
:::
