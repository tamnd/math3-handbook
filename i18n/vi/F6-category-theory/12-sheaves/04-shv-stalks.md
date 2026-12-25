---
title: Thớ và mầm
source: content/F6-category-theory/12-sheaves/04-shv-stalks.md
source_hash: "c46c6578"
translator: agent
reviewed_by: ""
---

Mục này lấy đối giới hạn lọc của một tiền bó trên các tập mở quanh một điểm. Kết quả, tức thớ, chỉ thấy những gì xảy ra gần điểm đó, và các thớ phát hiện được các đẳng cấu giữa các bó.

## Thớ tại một điểm

Cho $x$ là một điểm của $X$. Các tập mở chứa $x$, với các bao hàm theo chiều ngược lại, tạo thành một phạm trù lọc (@def:lim-filtered). Hai tập như vậy, $U$ và $V$, đều chứa $U \cap V$, và giữa hai vật có nhiều nhất một cấu xạ.

::: definition def:shv-stalk (Thớ và mầm)
Cho $F$ là một tiền bó trên $X$ và $x \in X$. **Thớ** của $F$ tại $x$ là đối giới hạn lọc $F_x = \operatorname{colim}_{U \ni x} F(U)$ trên các tập mở $U$ chứa $x$. Ảnh của một lát cắt $s \in F(U)$ trong $F_x$ là **mầm** $[s]_x$ của $s$ tại $x$.
:::

::: lean def:shv-stalk
:::

Theo @prop:lim-filtered-set, thớ là tập các lát cắt trên các tập mở quanh $x$, sai khác sự trùng nhau gần $x$:
$$ [s]_x = [t]_x \iff s|_W = t|_W \text{ với một tập mở } W \text{ có } x \in W \subseteq U \cap V , \qquad s \in F(U), \ t \in F(V) . $$ {#eq:shv-germ}
Mỗi phần tử của $F_x$ là một mầm, và $[s|_W]_x = [s]_x$ với $x \in W \subseteq U$. Một cấu xạ $\varphi \colon F \to G$ cho ánh xạ $\varphi_x \colon F_x \to G_x$ với $\varphi_x([s]_x) = [\varphi_U(s)]_x$, và ánh xạ này xác định tốt nhờ tính tự nhiên. Vậy thớ tại $x$ là một hàm tử $\mathsf{PSh}(X) \to \mathsf{Set}$. Với một tiền bó nhóm abel, thớ là một nhóm abel, vì các đối giới hạn lọc của nhóm abel được tính trên các tập nền.

::: example ex:shv-stalks (Ba loại thớ)
1. *Mầm của hàm.* Với bó $C$ trên $\mathbb{R}$, hai hàm có cùng mầm tại $0$ khi chúng trùng nhau trên một khoảng mở quanh $0$. Giá trị $[f]_0 \mapsto f(0)$ là một ánh xạ xác định tốt $C_0 \to \mathbb{R}$. Nó là toàn ánh nhưng không là đơn ánh, như @fig:shv-stalk cho thấy.
2. *Hằng.* Với tiền bó hằng $P_A$, mỗi tập mở quanh $x$ đều khác rỗng và mọi ánh xạ giữa chúng đều là ánh xạ đồng nhất. Vậy $(P_A)_x = A$ với mỗi $x$, trên mọi không gian.
3. *Không gian hữu hạn.* Trong một không gian hữu hạn, tập mở $U_x$ nằm trong mọi tập mở quanh $x$, nên nó là một vật cuối của phạm trù chỉ số. Một đối giới hạn trên một phạm trù có vật cuối là giá trị tại vật đó, nên $F_x = F(U_x)$ và $[s]_x = s|_{U_x}$. Với tiền bó $O$ trên không gian span, các thớ tại $a$, $b$ và $c$ có $2$, $2$ và $5$ phần tử.
:::

::: figure fig:shv-stalk {fig=f6-shv-stalk width=0.95}
Mầm của các hàm liên tục tại $0$. Bên trái: các hàm $|x|$ và $h(x) = \max(|x|, 2|x| - 1/2)$ trùng nhau trên khoảng mở $(-1/2, 1/2)$, nên chúng có cùng mầm tại $0$, dù chúng khác nhau bên ngoài khoảng đó. Bên phải: các hàm $|x|$ và $x^2$ đều nhận giá trị $0$ tại $0$, nhưng $|x| > x^2$ với $0 < |x| < 1$. Vậy chúng không trùng nhau trên khoảng mở nào quanh $0$, và mầm của chúng tại $0$ khác nhau.
:::

Trên một không gian hữu hạn, chương trình tính thớ và mầm theo ví dụ thứ ba, bằng các hàm `Stalk` và `Germ`.

::: algorithm alg:shv-stalks (Thớ và mầm trên một không gian hữu hạn)
1. với một điểm $x$, gọi $U_x$ là tập mở nhỏ nhất chứa $x$
2. trả về thớ $F_x = F(U_x)$
3. với một lát cắt $s \in F(U)$ có $x \in U$, trả về mầm $[s]_x = s|_{U_x}$
:::

::: lean alg:shv-stalks
:::

## Lát cắt được xác định bởi mầm

Trong một bó, một lát cắt được xác định bởi các mầm của nó. Trong một tiền bó thì không nhất thiết như vậy.

::: proposition prop:shv-germs-equal (Mầm xác định lát cắt)
Cho $F$ là một bó trên $X$, và cho $s, t \in F(U)$ với $[s]_x = [t]_x$ với mỗi $x \in U$. Khi đó $s = t$.
:::

::: proof
Với mỗi $x \in U$, @eq:shv-germ cho một tập mở $W_x$ với $x \in W_x \subseteq U$ và $s|_{W_x} = t|_{W_x}$. Các tập $W_x$ phủ $U$, nên tính địa phương cho $s = t$.
:::

::: lean prop:shv-germs-equal
:::

Với tiền bó $F$ trên không gian rời rạc $\{p, q\}$ trong @ex:shv-non-sheaves, với $F(\{p, q\}) = \{0, 1\}$, các thớ đều là điểm. Vậy hai lát cắt toàn cục có cùng mầm ở mọi nơi nhưng vẫn khác nhau.

::: theorem thm:shv-stalks-iso (Thớ phát hiện đẳng cấu)
Cho $\varphi \colon F \to G$ là một cấu xạ giữa các bó trên $X$. Mỗi $\varphi_U$ là đơn ánh đúng khi mỗi $\varphi_x$ là đơn ánh. Cấu xạ $\varphi$ là một đẳng cấu đúng khi mỗi $\varphi_x$ là một song ánh.
:::

::: proof
Giả sử mỗi $\varphi_U$ là đơn ánh. Nếu $\varphi_x([s]_x) = \varphi_x([t]_x)$ thì $\varphi_W(s|_W) = \varphi_W(t|_W)$ với một tập mở $W$ quanh $x$, nên $s|_W = t|_W$ và $[s]_x = [t]_x$. Ngược lại, giả sử mỗi $\varphi_x$ là đơn ánh, và $\varphi_U(s) = \varphi_U(t)$. Khi đó $\varphi_x([s]_x) = \varphi_x([t]_x)$, nên $[s]_x = [t]_x$ với mỗi $x \in U$, và $s = t$ theo @prop:shv-germs-equal.

Một đẳng cấu cho các song ánh trên các thớ, vì thớ là một hàm tử. Ngược lại, giả sử mỗi $\varphi_x$ là một song ánh. Khi đó mỗi $\varphi_U$ là đơn ánh, và ta chứng minh rằng nó là toàn ánh. Cho $t \in G(U)$. Với mỗi $x \in U$, $[t]_x = \varphi_x([s]_x)$ với một lát cắt $s$ nào đó gần $x$. Theo @eq:shv-germ, có một tập mở $W_x$ quanh $x$ và $s^x \in F(W_x)$ với $\varphi_{W_x}(s^x) = t|_{W_x}$. Trên $W_x \cap W_y$, cả $s^x$ và $s^y$ đều đi đến thu hẹp của $t$, nên chúng trùng nhau ở đó nhờ tính đơn ánh. Phép dán trong $F$ cho $s \in F(U)$ với $s|_{W_x} = s^x$. Khi đó $\varphi_U(s)$ và $t$ trùng nhau trên mỗi $W_x$, nên chúng bằng nhau theo tính địa phương trong $G$. Các ánh xạ ngược tạo thành một phép biến đổi tự nhiên theo @thm:fnt-componentwise-iso.
:::

::: lean thm:shv-stalks-iso
:::

::: example ex:shv-stalks-iso (Kiểm tra cấu xạ trên các thớ)
1. Phép bao hàm $D \to C$ của các hàm khả vi vào các hàm liên tục trên $\mathbb{R}$ là đơn ánh trên các thớ, và mỗi $D(U) \to C(U)$ là đơn ánh. Nó không là toàn ánh trên thớ tại $0$, vì mầm của $|x|$ không chứa hàm khả vi nào.
2. Trên không gian span, tiền bó hằng $P$ có giá trị $\{0, 1\}$ đi đến bó $Q$ của @prop:shv-finite với $Q(U_x) = \{0, 1\}$ với mỗi $x$. Ánh xạ này là ánh xạ đồng nhất trên mỗi $U_x$, nên nó là một song ánh trên các thớ. Thế nhưng $P(\{a, b\})$ có $2$ phần tử còn $Q(\{a, b\})$ có $4$, nên định lý cần $P$ là một bó.
3. Với tiền bó $F$ trên $\{p, q\}$ ở trên, cấu xạ từ $F$ đến bó có một điểm trên mỗi tập mở là một song ánh trên các thớ, nhưng không là song ánh trên các lát cắt toàn cục.
:::

Một cấu xạ giữa các bó là toàn ánh trên các thớ không nhất thiết là toàn ánh trên các lát cắt. @prop:shv-exponential đưa ra ví dụ chuẩn, hàm mũ của các hàm phức.

::: check chk:shv-stalks
1. Thớ tại $0$ của tiền bó $B$ các hàm liên tục bị chặn trên $\mathbb{R}$ là gì, so với thớ của $C$?
2. Trên không gian Sierpiński, các thớ của một bó $F$ tại $0$ và tại $1$ là gì?
3. Các hàm $0$ và $x \mapsto \max(0, x)$ có cùng mầm tại $0$ không? Tại $-1$ thì sao?
:::
