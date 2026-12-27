---
title: "Ba nguyên lý"
source: content/F13-proof-theory/08-fragments/02-frag-principles.md
source_hash: "a126af04"
translator: agent
reviewed_by: ""
---

Trong mục này, ta xác định các lý thuyết. Ta định nghĩa các lớp công thức theo các lượng từ của chúng. Sau đó ta so sánh ba cách dùng thứ tự của các số: phép quy nạp, số nhỏ nhất, và một cận chung cho hữu hạn số.

## Đếm lượng từ

Nhắc lại rằng một công thức của $\mathcal{L}_A$ là *bị chặn* nếu mỗi lượng từ trong nó có dạng $\forall x < t$ hoặc $\exists x < t$ (@def:pa-delta-zero). Với các số cho trước, một phép kiểm tra hữu hạn quyết định một công thức bị chặn. Ta viết $x \le t$ thay cho $x < S(t)$, và viết $\vec{y}$ cho một danh sách các biến.

::: definition def:frag-classes (Các lớp công thức) {lean="none: Mathlib không có các lớp công thức số học theo lượng từ"}
Một công thức của $\mathcal{L}_A$ thuộc $\Sigma_0$ và thuộc $\Pi_0$ nếu nó bị chặn. Với $n \ge 0$,

1. lớp $\Sigma_{n + 1}$ là tập các công thức $\exists \vec{y} \, A$ với $A$ thuộc $\Pi_n$,
2. lớp $\Pi_{n + 1}$ là tập các công thức $\forall \vec{y} \, A$ với $A$ thuộc $\Sigma_n$.

Danh sách $\vec{y}$ có thể rỗng. Nếu một lý thuyết $T$ chứng minh rằng $A$ tương đương với một công thức thuộc $\Sigma_n$ thì ta nói rằng $A$ *là $\Sigma_n$ trong $T$*.
:::

Vậy $\exists y \, P(x, y)$ thuộc $\Sigma_1$ nếu $P$ bị chặn, và $\forall y \, \exists z \, B$ thuộc $\Pi_2$ nếu $B$ bị chặn. Ta đếm các lần đổi giữa $\exists$ và $\forall$ chứ không đếm các biến. Một danh sách rỗng là được phép, nên mỗi công thức thuộc $\Sigma_n$ hoặc $\Pi_n$ đều thuộc $\Sigma_{n + 1}$ và thuộc $\Pi_{n + 1}$. Mọi công thức của $\mathcal{L}_A$ đều tương đương với một công thức thuộc một $\Sigma_n$ nào đó, vì mỗi công thức đều có một dạng tiền tố.

Có ba phép toán không mất gì trong mọi lý thuyết. Phủ định của một công thức $\Sigma_n$ là $\Pi_n$, và ngược lại. Nếu $A$ và $B$ là $\Sigma_n$ thì $A \wedge B$ và $A \vee B$ cũng vậy, và $\exists y \, A$ cũng vậy khi $n \ge 1$. Để thấy điều này, hãy đổi tên các biến và đưa các lượng từ ra phía trước, trước hết là các danh sách ngoài cùng của cả hai công thức cùng một lúc, rồi đến các danh sách kế tiếp. Nhưng thêm một lượng từ *bị chặn* ở phía trước thì phải trả giá. Công thức $\forall x \le a \, \exists y \, \theta$ có các lượng từ theo thứ tự sai đối với $\Sigma_1$. Ta sẽ sớm trở lại vấn đề này.

## Phép quy nạp và số nhỏ nhất

::: definition def:frag-sigma-induction (Quy nạp Σₙ và nguyên lý số nhỏ nhất) {lean="none: Mathlib không có các mảnh của số học"}
Lý thuyết $\mathsf{I}\Sigma_0$ có các tiên đề từ Q1 đến Q8 của $\mathsf{Q}$ (@def:pa-robinson) và tiên đề quy nạp
$$ A(0) \wedge \forall x \, \bigl( A(x) \rightarrow A(S(x)) \bigr) \rightarrow \forall x \, A(x) $$ {#eq:frag-induction}
cho mỗi công thức bị chặn $A(x)$, và công thức này có thể có thêm các biến tự do khác. Đối với một lớp công thức $\Gamma$:

1. **Quy nạp Σₙ** là lược đồ @eq:frag-induction cho mọi $A$ thuộc $\Sigma_n$. Lý thuyết $\mathsf{I}\Sigma_n$ là $\mathsf{I}\Sigma_0$ cùng với lược đồ này, và $\mathsf{I}\Pi_n$ là $\mathsf{I}\Sigma_0$ cùng với lược đồ cho $\Pi_n$.
2. **Nguyên lý số nhỏ nhất** cho một lớp công thức $\Gamma$ là lược đồ
$$ \exists x \, A(x) \rightarrow \exists x \, \bigl( A(x) \wedge \forall y < x \; \neg A(y) \bigr) $$ {#eq:frag-least}
cho mọi $A$ thuộc $\Gamma$. Các lý thuyết $\mathsf{L}\Sigma_n$ và $\mathsf{L}\Pi_n$ là $\mathsf{I}\Sigma_0$ cùng với lược đồ này cho $\Sigma_n$ và cho $\Pi_n$.
:::

Mọi lý thuyết ở đây đều có cùng một lý thuyết nền $\mathsf{I}\Sigma_0$. Các tiên đề của $\mathsf{Q}$ không đủ để làm nền, vì $\mathsf{Q}$ thậm chí không chứng minh được rằng phép cộng có tính giao hoán (@prop:pa-q-not-commutative). Trong $\mathsf{I}\Sigma_0$, ta có các luật của $+$ và $\cdot$ từ @prop:pa-add-commutative và các luật của thứ tự từ @prop:pa-order. Các phép quy nạp trong chứng minh của chúng không cần lượng từ, nếu bạn giữ các biến còn lại làm tham số. Ta cũng có phép chia có dư, nhờ chứng minh thứ hai trong @ex:frag-four-proofs. Ta dùng những điều này mà không nhắc lại.

Lý thuyết $\mathsf{PA}$ chứng minh cùng các công thức như tất cả các $\mathsf{I}\Sigma_n$ gộp lại. Một chứng minh chỉ dùng hữu hạn tiên đề, nên mỗi định lý của $\mathsf{PA}$ là một định lý của một $\mathsf{I}\Sigma_n$ nào đó. Các lý thuyết này là các *mảnh* (fragment) của $\mathsf{PA}$.

Phép quy nạp cho “tồn tại” và phép quy nạp cho “với mọi” có khác nhau không? Ví dụ tiếp theo cho thấy cách biến phép này thành phép kia.

::: example ex:frag-turn (Đi xuống thay vì đi lên)
Cho $P(y)$ là một công thức $\Sigma_1$, và cho $D(x)$ nói rằng “không có $y$ nào nhỏ hơn $x$ có tính chất $P$”. Đó là $\forall y < x \; \neg P(y)$, một công thức $\Pi_1$. Giả sử $D(0)$ đúng và $D(x)$ luôn kéo theo $D(S(x))$. Ta muốn có $D(a)$, mà ta chỉ có phép quy nạp cho các công thức $\Sigma_1$.

Giả sử $D(a)$ sai. Ta đi xuống từ $a$ và mang chỗ sai theo mình. Xét
$$ E(x) = \exists z \, \bigl( z + x = a \wedge \exists y < z \; P(y) \bigr) , $$
công thức này nói rằng $D$ sai tại vị trí $a - x$. Đó là một công thức $\Sigma_1$. Ta có $E(0)$. Nếu $D$ sai tại $S(z)$ thì nó sai tại $z$, nên $E(x)$ kéo theo $E(S(x))$. Theo quy nạp $\Sigma_1$, $E(a)$ đúng. Nhưng $E(a)$ nói rằng $D(0)$ sai, mâu thuẫn.

Bây giờ hãy lấy các con số. Giả sử $P$ chỉ đúng với 4 và 9, và $a = 6$. Khi đó $D(0), \dots, D(4)$ đúng, còn $D(5)$ và $D(6)$ sai. Các công thức $E(0)$ và $E(1)$ đúng, còn $E(2)$ sai. Vậy trên đường đi xuống, bước quy nạp thất bại giữa $E(1)$ và $E(2)$. Đó là bước từ $D(4)$ đến $D(5)$, và 4 là số nhỏ nhất có tính chất $P$.
:::

Nguyên lý số nhỏ nhất là thứ còn lại của một phép quy nạp nếu bạn đọc nó theo chiều ngược lại. Một tính chất không đúng ở khắp nơi thì có một chỗ đầu tiên mà tại đó nó sai.

::: theorem thm:frag-induction-least (Bốn dạng của một nguyên lý) {lean="none: Mathlib không có các mảnh của số học"}
Với mỗi $n \ge 0$, các lý thuyết $\mathsf{I}\Sigma_n$, $\mathsf{I}\Pi_n$, $\mathsf{L}\Sigma_n$ và $\mathsf{L}\Pi_n$ chứng minh cùng các công thức.
:::

::: proof
Với $n = 0$, các chữ $\Sigma$ và $\Pi$ có cùng một nghĩa, và bước 1 cùng bước 2 là đủ.

1. *Phép quy nạp cho ta số nhỏ nhất: $\mathsf{I}\Pi_n$ chứng minh $\mathsf{L}\Sigma_n$.* Cho $A$ thuộc $\Sigma_n$. Giả sử $A(a)$ đúng, và giả sử không có $x$ nhỏ nhất nào với $A(x)$. Cho $D(x)$ là $\forall y \, (y < x \rightarrow \neg A(y))$. Công thức này là $\Pi_n$ khi $n \ge 1$, và bị chặn khi $n = 0$. Ta có $D(0)$. Nếu $D(x)$ đúng thì $A(x)$ sai, vì nếu $A(x)$ đúng thì $x$ sẽ là số nhỏ nhất. Vậy $D(S(x))$ đúng. Theo quy nạp, $D(S(a))$ đúng, trái với $A(a)$.
2. *Số nhỏ nhất cho ta phép quy nạp: $\mathsf{L}\Sigma_n$ chứng minh $\mathsf{I}\Pi_n$, và $\mathsf{L}\Pi_n$ chứng minh $\mathsf{I}\Sigma_n$.* Giả sử $B(0)$ đúng và $B(x) \rightarrow B(S(x))$ đúng với mọi $x$, nhưng $B(a)$ sai. Lấy số $b$ nhỏ nhất với $\neg B(b)$. Số này khác 0, nên $b = S(c)$. Vì $c < b$, ta có $B(c)$, và do đó $B(b)$. Đây là một mâu thuẫn. Nếu $B$ thuộc $\Pi_n$ thì $\neg B$ là $\Sigma_n$, và ngược lại.
3. *Hai lý thuyết $\mathsf{I}\Sigma_n$ và $\mathsf{I}\Pi_n$ chứng minh lẫn nhau.* Đây là @ex:frag-turn trong trường hợp tổng quát. Giả sử $B(0)$ đúng và $B(x) \rightarrow B(S(x))$ đúng với mọi $x$, nhưng $B(a)$ sai. Nếu $B$ thuộc $\Pi_n$, dùng quy nạp $\Sigma_n$ cho $\exists z \, ( z + x = a \wedge \neg B(z) )$. Nếu $B$ thuộc $\Sigma_n$, dùng quy nạp $\Pi_n$ cho $\forall z \, ( z + x = a \rightarrow \neg B(z) )$. Trong cả hai trường hợp, công thức nói rằng $B$ sai tại $a - x$. Công thức này đúng với $x = 0$. Nếu $B$ sai tại $S(z)$ thì nó sai tại $z$, nên bước quy nạp đúng. Với $x = a$, ta được $\neg B(0)$, mâu thuẫn.
4. *Lý thuyết $\mathsf{I}\Sigma_n$ chứng minh $\mathsf{L}\Pi_n$, với $n \ge 1$.* Cho $A$ thuộc $\Pi_n$. Ta muốn lặp lại bước 1. Bây giờ công thức $D(x) = \forall y < x \; \neg A(y)$ là một lượng từ bị chặn đứng trước một công thức $\Sigma_n$. Nếu công thức này là $\Sigma_n$ trong $\mathsf{I}\Sigma_n$ thì bước 1 dùng được với quy nạp $\Sigma_n$. Đó là điều mà @lem:frag-bounded nói (hãy viết $y < x$ thành $y \le x$ với $y \ne x$ trong phần thân), cho một lý thuyết mà $\mathsf{I}\Sigma_n$ chứa theo phần 1 của @thm:frag-collection. Chứng minh của cả hai kết quả này không dùng bước 4.
:::

## Một cận chung cho hữu hạn số

Bước 4 dẫn đến nguyên lý thứ ba. Giả sử với mỗi $x \le a$ có một $y$ với $A(x, y)$. Chỉ có hữu hạn số $x \le a$. Hãy chọn một $y$ cho mỗi số ấy, và gọi $w$ là số lớn nhất trong các $y$ đã chọn. Khi đó với mỗi $x \le a$ có một $y \le w$. Vậy một lượng từ không có cận nhận được một cận, và một số $w$ thay cho nhiều số. @fig:frag-collection cho thấy điều này.

::: figure fig:frag-collection {fig=f13-frag-collection width=0.95}
Bảy số $x$, trên mỗi số có một nhân chứng $y$. Đường thẳng ở độ cao $w = 9$ đi qua nhân chứng cao nhất, và không có điểm nào khác ở phía trên đường này. Sau khi thu thập, phép tìm kiếm mỗi $y$ có thể dừng ở đường này.
:::

::: definition def:frag-collection (Thu thập) {lean="none: Mathlib không có các mảnh của số học"}
**Lược đồ thu thập** cho một lớp công thức $\Gamma$ là
$$ \forall x \le a \; \exists \vec{y} \, A(x, \vec{y}) \rightarrow \exists w \; \forall x \le a \; \exists \vec{y} \le w \; A(x, \vec{y}) $$ {#eq:frag-collection}
cho mọi $A$ thuộc $\Gamma$, và $A$ có thể có thêm các biến tự do khác. Với $n \ge 1$, lý thuyết $\mathsf{B}\Sigma_n$ là $\mathsf{I}\Sigma_0$ cùng với phép thu thập cho $\Sigma_n$. Với $n \ge 0$, lý thuyết $\mathsf{B}\Pi_n$ là $\mathsf{I}\Sigma_0$ cùng với phép thu thập cho $\Pi_n$.
:::

Chữ B lấy từ “bound” (cận). Hai lý thuyết $\mathsf{B}\Sigma_{n + 1}$ và $\mathsf{B}\Pi_n$ là một. Nếu $A$ là $\exists \vec{z} \, A'$ với $A'$ thuộc $\Pi_n$, hãy áp dụng phép thu thập cho $A'$ và danh sách dài hơn $\vec{y}, \vec{z}$. Cận $w$ mà bạn nhận được dùng được cho $\vec{y}$, và bạn có thể quên cận cho $\vec{z}$.

::: example ex:frag-pigeonhole (Vô hạn con bồ câu)
Mỗi số nhận một trong $k$ màu. Khi đó có một màu được dùng lại mãi, vượt qua mọi cận. Cho công thức bị chặn $C(z, i)$ nói rằng $z$ có màu $i$, và giả sử điều ngược lại:
$$ \forall i < k \; \exists y \; \forall z \, \bigl( z > y \rightarrow \neg C(z, i) \bigr) . $$
Vậy mỗi màu dừng lại tại một vị trí $y$ nào đó. Công thức đứng sau $\exists y$ là $\Pi_1$. Phép thu thập cho công thức ấy cho ta một số $w$ sao cho sau $w$ không màu nào nhỏ hơn $k$ được dùng nữa. Khi đó số $w + 1$ không có màu, mâu thuẫn. Đây là một chứng minh trong $\mathsf{B}\Sigma_2$.

Chẳng hạn, giả sử 3 màu dừng lại tại các vị trí 12, 40 và 7. Khi đó $w = 40$, và số 41 không còn màu nào.
:::

Phép thu thập giải quyết vấn đề của các lượng từ bị chặn.

::: lemma lem:frag-bounded (Lượng từ bị chặn) {lean="none: Mathlib không có các mảnh của số học"}
Cho $m \ge 1$. Trong $\mathsf{B}\Sigma_m$, công thức $\forall x \le t \, A$ là $\Sigma_m$ với mỗi $A$ thuộc $\Sigma_m$, và công thức $\exists x \le t \, A$ là $\Pi_m$ với mỗi $A$ thuộc $\Pi_m$.
:::

::: proof
Khẳng định thứ hai suy ra từ khẳng định thứ nhất bằng cách lấy phủ định. Ta quy nạp theo $m$. Cho $A$ là $\exists \vec{y} \, A'$ với $A'$ thuộc $\Pi_{m - 1}$. Theo phép thu thập,
$$ \forall x \le t \; \exists \vec{y} \, A' \;\; \leftrightarrow \;\; \exists w \; \forall x \le t \; \exists \vec{y} \le w \; A' . $$
Chiều từ phải sang trái đúng theo logic. Nếu $m = 1$ thì phần đứng sau $\exists w$ bị chặn. Nếu $m > 1$ thì $\mathsf{B}\Sigma_m$ chứa $\mathsf{B}\Sigma_{m - 1}$, và theo giả thiết quy nạp, $\exists \vec{y} \le w \, A'$ là $\Pi_{m - 1}$. Một lượng từ $\forall x \le t$ đứng trước một công thức $\Pi_{m - 1}$ cho ta một công thức $\Pi_{m - 1}$. Vậy cả công thức là $\Sigma_m$.
:::

Hai trường hợp còn lại, $\exists x \le t$ đứng trước $\Sigma_m$ và $\forall x \le t$ đứng trước $\Pi_m$, không cần phép thu thập. Phép thu thập đứng ở đâu giữa các mức của phép quy nạp?

::: theorem thm:frag-collection (Thu thập đứng giữa hai mức) {lean="none: Mathlib không có các mảnh của số học"}
Cho $n \ge 0$.

1. Lý thuyết $\mathsf{I}\Sigma_{n + 1}$ chứng minh mọi tiên đề của $\mathsf{B}\Sigma_{n + 1}$.
2. Lý thuyết $\mathsf{B}\Sigma_{n + 1}$ chứng minh mọi tiên đề của $\mathsf{I}\Sigma_n$.
:::

Trong phần 1, ta thu thập các nhân chứng, hết nhân chứng này đến nhân chứng khác, bằng quy nạp. Phần 2 có một ý tưởng hay hơn. Một phép quy nạp cho $\exists \vec{y} \, \theta$ chỉ đi đến một số $a$ nào đó. Đối với các vị trí không vượt quá $a$, một cận chung $w$ là đủ. Vậy ta có thể thay công thức ấy bằng $\exists \vec{y} \le w \, \theta$, một công thức đơn giản hơn.

::: proof

1. Ta quy nạp theo $n$, ở bên ngoài các lý thuyết. Chỉ cần chứng minh phép thu thập cho một công thức $A$ thuộc $\Pi_n$. Hãy làm việc trong $\mathsf{I}\Sigma_{n + 1}$, giả sử $\forall x \le a \, \exists \vec{y} \, A(x, \vec{y})$, và đặt
$$ C(z) = \exists w \; \forall x \le z \; \bigl( x \le a \rightarrow \exists \vec{y} \le w \; A(x, \vec{y}) \bigr) . $$
*Công thức $C$ là $\Sigma_{n + 1}$.* Với $n = 0$, phần đứng sau $\exists w$ bị chặn. Với $n \ge 1$, lý thuyết này chứa $\mathsf{I}\Sigma_n$, và do đó theo giả thiết quy nạp, nó chứa $\mathsf{B}\Sigma_n$. Theo @lem:frag-bounded, phần đứng sau $\exists w$ là $\Pi_n$.

   *Quy nạp.* Với $C(0)$, lấy $w$ là số lớn nhất trong một danh sách $\vec{y}$ với $A(0, \vec{y})$. Nếu $w$ dùng được cho $C(z)$ và $S(z) \le a$, hãy lấy một danh sách $\vec{y}$ cho $S(z)$. Số lớn nhất trong $w$ và $\vec{y}$ dùng được cho $C(S(z))$. Nếu $S(z) > a$ thì chính $w$ dùng được. Vậy $C(a)$ đúng, và đó là khẳng định cần chứng minh.

2. Ta lại quy nạp theo $n$. Với $n = 0$, không có gì phải chứng minh. Cho $n \ge 1$. Khi đó $\mathsf{B}\Sigma_{n + 1}$ chứa $\mathsf{B}\Sigma_n$, và do đó theo giả thiết quy nạp, nó chứng minh $\mathsf{I}\Sigma_{n - 1}$ và cùng với đó là $\mathsf{I}\Pi_{n - 1}$. Cho $A(x) = \exists \vec{y} \, \theta(x, \vec{y})$ với $\theta$ thuộc $\Pi_{n - 1}$. Giả sử $A(0)$ đúng và $A(x) \rightarrow A(S(x))$ đúng với mọi $x$. Ta muốn có $A(a)$.

   *Một cận.* Với mỗi $x$, có một danh sách $\vec{y}$ với $\theta(x, \vec{y}) \vee \neg A(x)$: nếu $A(x)$ đúng, hãy lấy một nhân chứng, còn nếu $A(x)$ sai, hãy lấy một danh sách bất kỳ. Công thức $\theta(x, \vec{y}) \vee \neg A(x)$ là $\Pi_n$. Vậy phép thu thập cho ta một số $w$ sao cho với mỗi $x \le a$, có một danh sách $\vec{y} \le w$ dùng được. Điều này có nghĩa là
$$ \forall x \le a \; \bigl( A(x) \leftrightarrow A_w(x) \bigr) \qquad \text{với} \qquad A_w(x) = \exists \vec{y} \le w \; \theta(x, \vec{y}) . $$ {#eq:frag-bounded-copy}
*Quy nạp cho bản sao.* Với $n = 1$, công thức $A_w$ bị chặn. Với $n \ge 2$, công thức này là $\Pi_{n - 1}$ theo @lem:frag-bounded. Trong cả hai trường hợp, ta có phép quy nạp cho $x \le a \rightarrow A_w(x)$. Công thức này đúng với $x = 0$, vì $A(0)$ đúng. Nếu nó đúng với $x$ và $S(x) \le a$ thì ta có $A_w(x)$, do đó $A(x)$, do đó $A(S(x))$, và do đó $A_w(S(x))$. Với $x = a$, ta được $A_w(a)$ và $A(a)$.
:::

Với $n = 0$, ta cũng có thể chỉ đòi hỏi phép thu thập cho các công thức bị chặn. Đó là $\mathsf{B}\Pi_0$, và lý thuyết này trùng với $\mathsf{B}\Sigma_1$. Vậy không có một bậc $\mathsf{B}\Sigma_0$ riêng. @fig:frag-ladder cho thấy kết quả: một cái thang trong đó phép quy nạp và phép thu thập thay phiên nhau.

::: figure fig:frag-ladder {fig=f13-frag-ladder width=0.9}
Cái thang các mảnh. Mỗi mũi tên đi từ một lý thuyết đến một lý thuyết yếu hơn. Bốn lý thuyết trong cùng một khung là một, và hai lý thuyết trong mỗi khung ở giữa cũng vậy. Không mũi tên nào đảo ngược được.
:::

::: theorem thm:frag-strict (Cái thang tăng ngặt; Parsons, Lessan, Paris và Kirby) {lean="none: phát biểu không kèm chứng minh"}
Với mỗi $n \ge 0$, lý thuyết $\mathsf{I}\Sigma_n$ không chứng minh được mọi tiên đề của $\mathsf{B}\Sigma_{n + 1}$, và $\mathsf{B}\Sigma_{n + 1}$ không chứng minh được mọi tiên đề của $\mathsf{I}\Sigma_{n + 1}$.
:::

Ta không chứng minh định lý này. Nửa thứ nhất là của H. Lessan và, một cách độc lập, của J. Paris và L. Kirby, bằng các mô hình của số học [@pariskirby1978]. Nửa thứ hai đã có trong bài báo của C. Parsons [@parsons1970]. Nó cũng suy ra từ các kết quả của chương này, và ta chỉ ra điều đó trong @sec:frag-outlook. Các bước từ $\mathsf{I}\Sigma_n$ đến $\mathsf{I}\Sigma_{n + 1}$ cũng tăng ngặt, và với $n \ge 1$, ta đưa ra một chứng minh đầy đủ trong @sec:frag-consistency.

::: check chk:frag-principles

1. Những lớp nào chứa $\exists y \, (x = y + y)$, và những lớp nào chứa $\exists y \le x \, (x = y + y)$?
2. Vì sao bước 1 trong chứng minh của @thm:frag-induction-least không cần phép thu thập, còn bước 4 thì cần?
3. Trong chứng minh phần 2 của @thm:frag-collection, ta dùng phép thu thập cho $\theta \vee \neg A$ chứ không phải cho $\theta$. Với $\theta$ thì có gì không ổn?
:::
