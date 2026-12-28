---
title: "Định lý triệt tiêu Grothendieck"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/05-shfc-vanishing.md
source_hash: "23f06690"
translator: agent
reviewed_by: ""
---

Đối đồng điều của một bó có thể khác không ở những bậc nào? Mục này đưa ra một cận chỉ dùng đến không gian. Trên một không gian Noether có số chiều $n$, mọi bó nhóm abel có $H^i = 0$ với $i > n$.

## Trước hết là một đường thẳng

Trước khi đọc chứng minh, bạn có thể thấy định lý trên một đường thẳng, cùng với một bó đạt đến cận.

::: example ex:shfc-sharp (Cận đạt được)
Cho $X$ là một không gian bất khả quy có số chiều $1$ với hai điểm đóng khác nhau $0$ và $1$, chẳng hạn đường thẳng afin trên một trường. Đặt $Y = \{0, 1\}$, gọi $i : Y \to X$ là phép bao hàm của $Y$, và gọi $j : U \to X$ là phép bao hàm của $U = X \setminus Y$. Theo @eq:shfc-open-closed, ta có dãy khớp
$$ 0 \to j_!\underline{\mathbb{Z}}_U \to \underline{\mathbb{Z}} \to i_\ast\underline{\mathbb{Z}}_Y \to 0 . $$ {#eq:shfc-sharp}
Mọi tập con mở khác rỗng của $X$ đều liên thông, nên $\underline{\mathbb{Z}}$ có nhóm các lát cắt là $\mathbb{Z}$ trên mỗi tập đó, và bó này là nhão. Bó $i_\ast\underline{\mathbb{Z}}_Y$ là tổng của hai bó chọc trời, nên cũng nhão. Vậy @eq:shfc-sharp là một giải thức nhão của $j_!\underline{\mathbb{Z}}_U$, và giải thức này kết thúc ở bậc $1$. Các lát cắt toàn cục của nó là $\mathbb{Z} \to \mathbb{Z}^2$, $n \mapsto (n, n)$. Ta được
$$ H^0(X, j_!\underline{\mathbb{Z}}_U) = 0 , \qquad H^1(X, j_!\underline{\mathbb{Z}}_U) = \mathbb{Z}^2/\mathbb{Z} \cong \mathbb{Z} , \qquad H^i(X, j_!\underline{\mathbb{Z}}_U) = 0 \ \text{ với } i \geq 2 . $$
Vậy một không gian có số chiều $1$ có thể có $H^1$ khác không. Đây lại là chiều còn thiếu của Mục 1.1, lần này đối với các hàm hằng địa phương.
:::

## Định lý

Nhắc lại rằng [[krull-dimension|số chiều]] của một không gian là số $n$ lớn nhất sao cho có một xích $Z_0 \subsetneq Z_1 \subsetneq \cdots \subsetneq Z_n$ các tập con đóng [[irreducible-space|bất khả quy]]. Không gian rỗng có số chiều $-\infty$.

::: theorem thm:shfc-vanishing (Định lý triệt tiêu Grothendieck) {lean="none: Mathlib không có định lý triệt tiêu nào cho đối đồng điều của các bó trên các không gian Noether"}
Cho $X$ là một không gian tôpô Noether có số chiều hữu hạn $n$, hoặc là không gian rỗng với $n = -\infty$. Khi đó $H^i(X, \mathcal{F}) = 0$ với mọi bó nhóm abel $\mathcal{F}$ trên $X$ và mọi $i > n$ thỏa mãn $i \geq 0$.
:::

Đây là **định lý triệt tiêu Grothendieck** [@grothendieck1957]. Chứng minh có bốn bước, được minh họa trong @fig:shfc-induction.

1. Cắt $X$ thành các thành phần bất khả quy của nó, mỗi lần một thành phần. Sau bước này chỉ còn trường hợp một không gian bất khả quy.
2. Viết $\mathcal{F}$ thành hợp của các bó con có hữu hạn phần tử sinh, rồi thêm từng phần tử sinh một. Sau bước này chỉ còn các bó có một phần tử sinh.
3. Một bó như vậy là một thương của $j_!\underline{\mathbb{Z}}_V$. Sau bước này chỉ còn các bó con $\mathcal{R}$ của bó hằng $\underline{\mathbb{Z}}$.
4. Trên một tập mở khác rỗng $V$, bó $\mathcal{R}$ là $d\underline{\mathbb{Z}}_V$ với một số nguyên $d > 0$. Bên ngoài $V$, số chiều nhỏ hơn, và ta áp dụng được phép quy nạp.

::: figure fig:shfc-induction {fig=g14-shfc-induction width=0.95}
Bốn bước của chứng minh. Ba bước đầu làm cho không gian và bó đơn giản hơn, và mỗi bước dùng công cụ được ghi bên dưới mũi tên của nó. Bước cuối quay về định lý cho một tập con đóng $Y$ có số chiều nhỏ hơn.
:::

::: proof
Ta dùng quy nạp theo $n$. Không gian rỗng chỉ có bó $0$. Cho $n \geq 0$, cho $X$ có số chiều $n$, và giả sử định lý đúng với mọi không gian Noether có số chiều nhỏ hơn $n$, kể cả không gian rỗng. Ta thường dùng nhận xét sau. Cho $Y \subseteq X$ là một tập đóng với phép bao hàm $i : Y \to X$, và cho $\mathcal{G}$ là một bó có thớ $0$ tại mọi điểm nằm ngoài $Y$. Khi đó $\mathcal{G} = i_\ast(\mathcal{G}|_Y)$ theo @eq:shfc-open-closed. Vậy $H^i(X, \mathcal{G}) = H^i(Y, \mathcal{G}|_Y)$ theo @prop:drvf-closed. Không gian $Y$ là Noether, và $\dim Y \leq \dim X$.

*Bước 1: chỉ cần xét các không gian bất khả quy.* Giả sử định lý đúng với các không gian bất khả quy có số chiều $n$. Một không gian Noether có hữu hạn [[irreducible-component|thành phần bất khả quy]] (@thm:prsp-components), và ta dùng quy nạp theo số $r$ các thành phần đó. Với $r = 1$ thì không có gì phải chứng minh. Cho $r > 1$, gọi $Z$ là một thành phần, $W$ là hợp của các thành phần còn lại, và $U = X \setminus Z$ với phép bao hàm $j$. Trong dãy
$$ 0 \to j_!(\mathcal{F}|_U) \to \mathcal{F} \to i_\ast(\mathcal{F}|_Z) \to 0 $$
bó bên phải có đối đồng điều của $\mathcal{F}|_Z$ trên không gian bất khả quy $Z$. Bó bên trái có thớ $0$ bên ngoài $U$, nên cũng có thớ $0$ bên ngoài tập đóng $W \supseteq U$. Nó có đối đồng điều của một bó trên $W$, mà $W$ có $r - 1$ thành phần. Số chiều của $Z$ và của $W$ không vượt quá $n$. Vậy với $i > n$, cả hai bó ở hai bên có $H^i = 0$, và bó ở giữa cũng vậy.

*Bước 2: chỉ cần xét một phần tử sinh.* Cho $X$ là bất khả quy. Với một tập hữu hạn $A$ các cặp $(V, s)$, trong đó $V$ là mở và $s \in \mathcal{F}(V)$, gọi $\mathcal{F}_A \subseteq \mathcal{F}$ là ảnh của $\bigoplus_{(V, s) \in A} j_!\underline{\mathbb{Z}}_V \to \mathcal{F}$. Các tập hữu hạn $A$ tạo thành một hệ lọc, và $\mathcal{F} = \operatorname{colim} \mathcal{F}_A$. Theo @thm:shfc-colimit, chỉ cần chỉ ra rằng $H^i(X, \mathcal{F}_A) = 0$. Ta thêm lần lượt từng cặp của $A$. Từ đó ta được một bộ lọc của $\mathcal{F}_A$ mà mỗi tầng là một thương của một bó $j_!\underline{\mathbb{Z}}_V$. Theo @lem:shfc-filtration, chỉ cần xét các tầng này.

*Bước 3: chỉ cần xét các bó con của $\underline{\mathbb{Z}}$.* Cho $0 \to \mathcal{R} \to j_!\underline{\mathbb{Z}}_V \to \mathcal{F} \to 0$ là một dãy khớp. Nhóm $H^i(X, \mathcal{F})$ đứng giữa $H^i(X, j_!\underline{\mathbb{Z}}_V)$ và $H^{i+1}(X, \mathcal{R})$. Cả hai bó $j_!\underline{\mathbb{Z}}_V$ và $\mathcal{R}$ đều là bó con của bó hằng $\underline{\mathbb{Z}}$. Vậy ta cần khẳng định sau: *với mỗi bó con $\mathcal{R} \subseteq \underline{\mathbb{Z}}$ trên không gian bất khả quy $X$ và mỗi $i > n$, ta có $H^i(X, \mathcal{R}) = 0$.*

*Bước 4: một bó con của $\underline{\mathbb{Z}}$.* Khẳng định đúng với $\mathcal{R} = 0$. Nếu $\mathcal{R} \neq 0$ thì có một thớ $\mathcal{R}_x \subseteq \mathbb{Z}$ khác $0$. Gọi $d$ là số nguyên dương nhỏ nhất xuất hiện trong các thớ của bó $\mathcal{R}$, và chọn $x$ sao cho $d \in \mathcal{R}_x$. Khi đó có một tập mở $V$ quanh $x$ sao cho lát cắt hằng $d$ thuộc $\mathcal{R}(V)$. Với $y \in V$, thớ $\mathcal{R}_y$ là một nhóm con $d'\mathbb{Z}$ chứa $d$. Vậy $0 < d' \leq d$, và $d' = d$ vì $d$ là số nhỏ nhất. Do đó $\mathcal{R}|_V = d\,\underline{\mathbb{Z}}_V \cong \underline{\mathbb{Z}}_V$.

Đặt $Y = X \setminus V$ và $j : V \to X$. Khi đó $Y$ là một tập con đóng với $Y \neq X$. Một xích các tập con đóng bất khả quy của $Y$ trở nên dài hơn khi ta thêm $X$ vào cuối xích. Vậy $\dim Y \leq n - 1$, và với $n = 0$ thì tập $Y$ là rỗng. Ta có hai dãy khớp:
$$ 0 \to j_!\underline{\mathbb{Z}}_V \xrightarrow{\ d\ } \mathcal{R} \to \mathcal{Q} \to 0 , \qquad 0 \to j_!\underline{\mathbb{Z}}_V \to \underline{\mathbb{Z}} \to i_\ast\underline{\mathbb{Z}}_Y \to 0 . $$ {#eq:shfc-two-vanishing}
Bó $\mathcal{Q}$ có thớ $0$ tại các điểm của $V$, nên $H^i(X, \mathcal{Q}) = H^i(Y, \mathcal{Q}|_Y) = 0$ với $i > n - 1$, theo giả thiết quy nạp. Trong dãy thứ hai, $\underline{\mathbb{Z}}$ là nhão, vì $X$ là bất khả quy (@exr:drvf-irreducible). Cho $i > n$. Nếu $i \geq 2$, phép dịch chuyển số chiều cho ta $H^i(X, j_!\underline{\mathbb{Z}}_V) \cong H^{i-1}(Y, \underline{\mathbb{Z}})$, và nhóm này bằng $0$ vì $i - 1 > n - 1$. Nếu $i = 1$ thì $n = 0$ và $Y = \varnothing$, và $j_!\underline{\mathbb{Z}}_V = \underline{\mathbb{Z}}$ có $H^1$ bằng $0$. Vậy trong dãy thứ nhất, cả hai bó ở hai bên có $H^i = 0$. Do đó $H^i(X, \mathcal{R}) = 0$.
:::

## Ý nghĩa của cận

Định lý đúng với tôpô của một lược đồ, nơi có ít tập đóng. Trên một lược đồ [[noetherian-space|Noether]] có số chiều $n$, định lý cho ta $H^i(X, \mathcal{F}) = 0$ với $i > n$, với mọi $\mathcal{O}_X$-môđun và mọi bó nhóm abel. Một đa tạp xạ ảnh trơn có số chiều $n$ trên $\mathbb{C}$ cũng là một đa tạp compact có số chiều thực $2n$, và ở đó bó hằng có đối đồng điều đến tận bậc $2n$. Tôpô của lược đồ không thấy đối đồng điều này: trên một lược đồ bất khả quy, $\underline{\mathbb{Z}}$ là nhão.

Với một bó có giá nhỏ, ta có kết quả mạnh hơn. Nếu các thớ của $\mathcal{F}$ bằng $0$ bên ngoài một tập con đóng $Y$ thì $H^i(X, \mathcal{F}) = 0$ với $i > \dim Y$. Ta đã dùng điều này cho $\mathcal{Q}$.

Ở bậc cao nhất, định lý làm cho hàm tử trở thành khớp phải. Nếu $\mathcal{G} \to \mathcal{H}$ là một toàn cấu với hạt nhân $\mathcal{F}$ thì $H^{n+1}(X, \mathcal{F}) = 0$. Vậy $H^n(X, \mathcal{G}) \to H^n(X, \mathcal{H})$ là toàn ánh.

::: example ex:shfc-top-degree (Các phép xoắn trên một đường thẳng)
Trong @eq:shfc-points, bó ở bên phải có giá gồm hữu hạn điểm đóng, một tập có số chiều $0$. Vậy $H^1(X, \mathcal{O}(d)|_Z) = 0$, và với mọi $e$, ánh xạ $H^1(\mathbb{P}^1_k, \mathcal{O}(e - 1)) \to H^1(\mathbb{P}^1_k, \mathcal{O}(e))$ là toàn ánh. Khi $e$ tăng, không gian $H^1(\mathbb{P}^1_k, \mathcal{O}(e))$ chỉ có thể nhỏ đi. Ở mọi bậc $i \geq 2$, đường thẳng hoàn toàn không có đối đồng điều.
:::

::: check chk:shfc-vanishing

1. Cho $X$ là một không gian Noether có số chiều $0$. Không dùng định lý, hãy chỉ ra trực tiếp rằng $H^i(X, \mathcal{F}) = 0$ với $i > 0$.
2. Trên đường thẳng $X = \mathbb{A}^1_{\mathbb{Q}}$, cho $\mathcal{R} \subseteq \underline{\mathbb{Z}}$ là bó con gồm các lát cắt có giá trị chẵn tại điểm $0$ và có giá trị chia hết cho $3$ tại điểm $1$. Trong bước 4, $d$, $V$ và $Y$ là gì? Có thể lấy $V$ lớn hơn không?
3. Vì sao bước 3 cần bậc $i + 1$, và vì sao điều này không gây khó khăn?
4. Trong @ex:shfc-sharp, thay hai điểm bằng $r \geq 1$ điểm. Tính $H^1$.
:::
