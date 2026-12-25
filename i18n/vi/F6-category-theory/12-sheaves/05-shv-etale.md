---
title: Không gian étalé
source: content/F6-category-theory/12-sheaves/05-shv-etale.md
source_hash: "ecc877e4"
translator: agent
reviewed_by: ""
---

Mục này dán các thớ của một tiền bó thành một không gian trên $X$. Các lát cắt liên tục của không gian ấy tạo thành một bó, và mọi bó đều nảy sinh theo cách này từ một không gian mà gần mỗi điểm trông giống như không gian nền.

## Mầm như các điểm

::: definition def:shv-etale (Không gian étalé)
Cho $F$ là một tiền bó trên $X$. **Không gian étalé** $\operatorname{Et}(F)$ của nó là hợp rời của các thớ $F_x$ với $x \in X$, cùng với ánh xạ $\pi \colon \operatorname{Et}(F) \to X$ gửi $F_x$ tới $x$. Tôpô của nó có cơ sở gồm các tập $\{ [s]_x : x \in U \}$ với các tập mở $U$ và các lát cắt $s \in F(U)$.
:::

::: lean def:shv-etale
:::

Các tập này tạo thành một cơ sở. Nếu một mầm $g$ nằm trong tập của $s \in F(U)$ và tập của $t \in F(V)$, thì $g = [s]_x = [t]_x$, nên $s$ và $t$ trùng nhau trên một tập mở $W$ quanh $x$. Tập của $s|_W$ chứa $g$ và nằm trong cả hai tập. Mỗi lát cắt $s \in F(U)$ cho ánh xạ $\hat{s} \colon U \to \operatorname{Et}(F)$, $x \mapsto [s]_x$, với $\pi \circ \hat{s} = 1_U$. Ánh xạ này liên tục, vì nghịch ảnh của tập của $t \in F(V)$ là tập các điểm tại đó $s$ và $t$ có cùng mầm, và tập này mở theo @eq:shv-germ.

Ánh xạ $\pi$ liên tục, và nó là một *phép đồng phôi địa phương*: mỗi mầm có một lân cận mở, là tập của một $s \in F(U)$ nào đó, mà $\pi$ ánh xạ song ánh lên tập mở $U$. Vì $\pi$ cũng ánh xạ các tập mở cơ sở thành các tập mở, song ánh này là một [[homeomorphism|phép đồng phôi]], với nghịch đảo $\hat{s}$.

## Bó và phép đồng phôi địa phương

Với một phép đồng phôi địa phương $p \colon E \to X$, các lát cắt $\Gamma(-, p)$ tạo thành một bó theo @prop:shv-continuous. Không gian étalé đi theo chiều ngược lại, và hai cách dựng này là nghịch đảo của nhau trên các bó.

::: theorem thm:shv-etale-equivalence (Bó chính là phép đồng phôi địa phương) {lean="none: Mathlib có không gian étalé như một kiểu nhưng không có tôpô trên nó, không có chứng minh rằng phép chiếu là một phép đồng phôi địa phương và không có phép tương đương giữa bó và các phép đồng phôi địa phương"}
Cho $X$ là một không gian.

1. Với một tiền bó $F$ trên $X$, các ánh xạ $s \mapsto \hat{s}$ tạo thành một cấu xạ $F \to \Gamma(-, \pi)$, và cấu xạ này là một đẳng cấu khi và chỉ khi $F$ là một bó.
2. Với một phép đồng phôi địa phương $p \colon E \to X$, ánh xạ gửi $e \in E$ tới mầm tại $p(e)$ của một lát cắt địa phương đi qua $e$ là một phép đồng phôi $E \to \operatorname{Et}(\Gamma(-, p))$ trên $X$.

Vậy $\mathsf{Sh}(X)$ tương đương với phạm trù các phép đồng phôi địa phương $E \to X$, với các cấu xạ là các ánh xạ liên tục trên $X$.
:::

::: proof
Với 1, $\widehat{s|_V} = \hat{s}|_V$, nên các ánh xạ tạo thành một cấu xạ vào một bó. Nếu cấu xạ này là một đẳng cấu thì $F$ là một bó. Cho $F$ là một bó. Các lát cắt có cùng mầm thì bằng nhau theo @prop:shv-germs-equal, nên $s \mapsto \hat{s}$ là đơn ánh. Cho $\sigma \colon U \to \operatorname{Et}(F)$ là một lát cắt liên tục và $x \in U$. Khi đó $\sigma(x) = [s]_x$ với một $s \in F(V)$ nào đó, và $W_x = \sigma^{-1}(\text{tập của } s) \cap V$ là một tập mở quanh $x$ trên đó $\sigma = \hat{s}$. Các lát cắt địa phương này trùng nhau trên các phần giao theo @prop:shv-germs-equal, nên chúng dán được thành $t \in F(U)$ với $\hat{t} = \sigma$.

Với 2, mỗi $e \in E$ có một lân cận mở $V$ mà $p$ ánh xạ đồng phôi lên một tập mở $U$, và $(p|_V)^{-1}$ là một lát cắt đi qua $e$. Hai lát cắt đi qua $e$ trùng nhau trên tập mở gồm các điểm tại đó chúng gặp nhau, nên mầm không phụ thuộc vào cách chọn. Một lát cắt $s$ trên $U$ với $s(x) = e$ ánh xạ một tập mở nhỏ quanh $x$ vào $V$, và ở đó nó bằng $(p|_V)^{-1}$. Vậy mỗi mầm đến từ đúng một điểm của $E$. Các tập mở cơ sở tương ứng với các tập $s(U)$, vốn mở trong $E$. Hai cách dựng này có tính hàm tử, và phần 1 cùng phần 2 cho các đẳng cấu tự nhiên của phép tương đương.
:::

Ý nghĩa của định lý là một bó chính là một không gian $\operatorname{Et}(F)$ trên $X$ có cùng hình dạng địa phương với $X$. Các lát cắt của bó trên $U$ là các lát cắt liên tục của $\pi$ trên $U$.

## Bó hằng và bó hằng địa phương

Với một tập $A$, các thớ của tiền bó hằng $P_A$ đều là $A$, và mầm của $a \in P_A(U)$ tại mỗi $x \in U$ là $a$. Vậy $\operatorname{Et}(P_A) = X \times A$, với các tập mở cơ sở $U \times \{a\}$, tức là tôpô tích ứng với tôpô rời rạc trên $A$.

::: definition def:shv-constant (Bó hằng và bó hằng địa phương)
Cho $A$ là một tập. **Bó hằng** $\underline{A}$ trên $X$ có các lát cắt trên $U$ là các hàm hằng địa phương $U \to A$, tức là các ánh xạ liên tục ứng với tôpô rời rạc trên $A$. Một bó $F$ là một **bó hằng địa phương** khi mỗi điểm có một lân cận mở $U$ sao cho thu hẹp của $F$ về các tập con mở của $U$ đẳng cấu với một bó hằng.
:::

::: lean def:shv-constant
:::

Với $A$ rời rạc, $\underline{A} = C(-, A)$, nên nó là một bó theo @prop:shv-continuous. Khi $U$ có các [[top-component|thành phần liên thông]] $U_1, \dots, U_n$, mỗi thành phần đều mở, một hàm hằng địa phương là một cách chọn một giá trị trên mỗi thành phần, và $\underline{A}(U) \cong A^n$. @fig:shv-etale vẽ không gian étalé của $\underline{\{0, 1\}}$ trên $\mathbb{R}$.

::: figure fig:shv-etale {fig=f6-shv-etale width=0.95}
Không gian étalé của bó hằng với giá trị $\{0, 1\}$ trên $\mathbb{R}$. Bên trái: không gian étalé là hai bản sao của $\mathbb{R}$, các tầng ở độ cao $0$ và $1$, cùng với phép chiếu xuống $\mathbb{R}$. Một lát cắt trên $U = (0, 1) \cup (2, 3)$ chọn một tầng trên mỗi khoảng trong hai khoảng, nên có $2^2 = 4$ lát cắt, và hình vẽ một trong số đó. Bên phải: trên tập liên thông $U = (0, 3)$, một lát cắt không thể nhảy từ tầng này sang tầng kia, vì bước nhảy không liên tục. Vậy có $2$ lát cắt, chính là hai tầng.
:::

::: example ex:shv-etale (Ba không gian étalé)
1. *Một phép phủ.* Với $p \colon \mathbb{R} \to S^1$, $p(t) = (\cos 2 \pi t, \sin 2 \pi t)$, mỗi cung mở $A \ne S^1$ có nghịch ảnh là một hợp rời của các khoảng mở, mỗi khoảng được ánh xạ đồng phôi lên $A$. Vậy $p$ là một phép đồng phôi địa phương, và theo @thm:shv-etale-equivalence không gian étalé của nó lại là $\mathbb{R}$. Bó các lát cắt $F$ của nó có $F(A) \cong \mathbb{Z}$ với mỗi cung mở $A \ne S^1$ và $F(S^1) = \varnothing$, như @fig:shv-covering cho thấy. Vậy $F$ là hằng địa phương, và nó không phải là bó hằng, vì $\underline{\mathbb{Z}}(S^1) = \mathbb{Z}$.
2. *Hàm liên tục.* Không gian étalé của bó $C$ trên $\mathbb{R}$ không phải là không gian [[hausdorff-space|Hausdorff]]. Các mầm của $0$ và của $\max(0, x)$ tại $0$ khác nhau, nhưng mỗi cặp tập mở cơ sở quanh chúng đều gặp nhau trên các điểm $x < 0$ gần $0$.
3. *Không gian span.* Trên không gian span, $\operatorname{Et}(P)$ với tiền bó hằng $P$ có giá trị $\{0, 1\}$ có $6$ điểm, hai điểm trên mỗi điểm. Các lát cắt liên tục của nó trên $\{a, b\}$ là $4$ cặp, như trong @fig:shv-equalizer.
:::

::: figure fig:shv-covering {fig=f6-shv-covering width=0.95}
Bó các lát cắt của đường xoắn ốc $p \colon \mathbb{R} \to S^1$, $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$. Bên trái: đường xoắn ốc nằm trên đường tròn, và một cung $A$ của đường tròn với ba trong số các phần nâng của $A$. Bên phải: đường tròn được cắt ra tại điểm $(1, 0)$, thành các góc $\theta$ trong $[0, 2 \pi)$. Trên một cung không chứa $(1, 0)$, các lát cắt là các hàm $s_n(\theta) = \theta / (2 \pi) + n$ với $n \in \mathbb{Z}$. Vậy $F(A) \cong \mathbb{Z}$ với mỗi cung mở $A \ne S^1$. Đi theo một lát cắt một vòng quanh đường tròn cộng thêm $1$ vào $n$, nên $F(S^1) = \varnothing$.
:::

::: check chk:shv-etale
1. $\underline{\{0, 1\}}$ có bao nhiêu lát cắt trên $(0, 1) \cup (1, 2) \cup (3, 4)$?
2. Ánh xạ $\mathbb{R} \to \mathbb{R}$, $t \mapsto t^2$, có phải là một phép đồng phôi địa phương không? Còn $\mathbb{R} \setminus \{0\} \to \mathbb{R}$, $t \mapsto t^2$ thì sao?
3. Vì sao $\pi \colon \operatorname{Et}(F) \to X$ là ánh xạ mở với mọi tiền bó $F$?
:::
