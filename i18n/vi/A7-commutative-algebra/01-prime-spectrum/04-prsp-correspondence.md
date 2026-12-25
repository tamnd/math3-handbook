---
title: "Iđêan và tập đóng"
source: content/A7-commutative-algebra/01-prime-spectrum/04-prsp-correspondence.md
source_hash: "9cd070be"
translator: agent
reviewed_by: ""
---

Ánh xạ $I \mapsto V(I)$ gửi các iđêan đến các tập đóng, và nó đảo ngược bao hàm. Các iđêan khác nhau có thể cho cùng một tập đóng, như $V(I) = V(\operatorname{rad}(I))$ cho thấy. Để đi ngược lại, ta lấy các phần tử triệt tiêu trên một tập điểm. Với một tập con $Y$ của $\operatorname{Spec} A$, đặt
$$ I(Y) = \bigcap_{\mathfrak{p} \in Y} \mathfrak{p} = \{ f \in A : f \in \mathfrak{p} \text{ với mọi } \mathfrak{p} \in Y \} , $$ {#eq:prsp-ideal-of-set}
với $I(\emptyset) = A$. Là một giao của các iđêan nguyên tố, $I(Y)$ là một iđêan căn. Nếu $Y \subseteq Y'$, thì $I(Y') \subseteq I(Y)$.

::: theorem thm:prsp-correspondence (Iđêan căn và tập đóng)
Cho $A$ là một vành.

1. Với mọi iđêan $I$ của $A$, $I(V(I)) = \operatorname{rad}(I)$.
2. Với mọi tập con $Y$ của $\operatorname{Spec} A$, $V(I(Y))$ là bao đóng của $Y$.
3. Các ánh xạ $I \mapsto V(I)$ và $Y \mapsto I(Y)$ là các song ánh ngược nhau giữa các iđêan căn của $A$ và các tập con đóng của $\operatorname{Spec} A$. Cả hai đều đảo ngược bao hàm.
:::

::: lean thm:prsp-correspondence
:::

Phần 1 là @cor:prsp-radical-primes nói bằng lời mới, vì $I(V(I))$ là giao của các iđêan nguyên tố chứa $I$. Chứng minh các phần 2 và 3 là @exr:prsp-correspondence. Phần 3 nói rằng một iđêan căn được xác định bởi các điểm mà nó triệt tiêu, và một tập đóng được xác định bởi các phần tử triệt tiêu trên nó. @fig:prsp-correspondence cho thấy năm iđêan căn của $k[x, y]$ cùng các tập đóng của chúng.

::: figure fig:prsp-correspondence {fig=a7-prsp-correspondence width=0.95}
Trái: các iđêan căn $(0) \subsetneq (xy) \subsetneq (x) \subsetneq (x, y) \subsetneq (1)$ của $k[x, y]$. Phải: các tập đóng của chúng, được vẽ qua các điểm thực, từ toàn bộ mặt phẳng qua hai trục tọa độ, đường thẳng $x = 0$ và gốc tọa độ đến tập rỗng. Iđêan lớn hơn cho tập nhỏ hơn.
:::

::: example ex:prsp-closure-point (Bao đóng của một điểm)
Với một điểm, $I(\{\mathfrak{p}\}) = \mathfrak{p}$, nên phần 2 cho
$$ \overline{\{\mathfrak{p}\}} = V(\mathfrak{p}) = \{ \mathfrak{q} \in \operatorname{Spec} A : \mathfrak{p} \subseteq \mathfrak{q} \} . $$ {#eq:prsp-closure-point}
Vậy $\mathfrak{q}$ nằm trong bao đóng của $\mathfrak{p}$ đúng khi $\mathfrak{q} \supseteq \mathfrak{p}$. Iđêan nguyên tố lớn hơn là điểm đặc biệt hơn. Trong $\operatorname{Spec}\mathbb{Z}$, bao đóng của $(0)$ là toàn bộ không gian, và mỗi $(p)$ là đóng. Trong $\operatorname{Spec}\mathbb{Z}[x]$, bao đóng của $(p)$ là thớ $V(p)$, và bao đóng của $(x^2 + 1)$ là đường cong của @fig:prsp-opening, cùng với mọi điểm đóng của nó.
:::

Điểm $\{\mathfrak{p}\}$ là đóng đúng khi $V(\mathfrak{p}) = \{\mathfrak{p}\}$, tức là khi không có iđêan nguyên tố nào lớn hơn $\mathfrak{p}$. Nếu $\mathfrak{p}$ là tối đại, điều này đúng. Nếu $\mathfrak{p}$ không tối đại, nó nằm trong một iđêan tối đại $\mathfrak{m} \ne \mathfrak{p}$ (A4, @prop:rquo-maximal-exists), và $\mathfrak{m} \in V(\mathfrak{p})$. Vậy các điểm đóng của $\operatorname{Spec} A$ là các iđêan tối đại. Mọi tập đóng khác rỗng $V(I)$ đều chứa một điểm đóng, vì $I$ nằm trong một iđêan tối đại.

## Tích và phần tử lũy đẳng

Cho $A$ và $B$ là các vành và $C = A \times B$ là tích của chúng (A4, @def:rcrt-product-ring). Đặt $e = (1, 0)$, khi đó $1 - e = (0, 1)$ và $e(1 - e) = 0$. Một iđêan nguyên tố của $C$ chứa $e(1 - e) = 0$, nên nó chứa đúng một trong hai phần tử $e$ và $1 - e$, vì $e + (1 - e) = 1$. Bây giờ $1 - e$ sinh ra $0 \times B$, và $C/(0 \times B) \cong A$. Theo @prop:prsp-functorial, các iđêan nguyên tố chứa $1 - e$ tạo thành một bản sao của $\operatorname{Spec} A$, đó là các iđêan nguyên tố $\mathfrak{p} \times B$. Tương tự, $V(e)$ là một bản sao của $\operatorname{Spec} B$. Vậy
$$ \operatorname{Spec}(A \times B) = V(1 - e) \cup V(e) , \qquad V(1 - e) \cap V(e) = \emptyset . $$ {#eq:prsp-spec-product}
Cả hai phần đều đóng, và vì là phần bù của nhau nên cả hai đều mở. Vậy phổ của một tích là hợp rời của hai phổ.

Chiều ngược lại đi qua các phần tử lũy đẳng (A4, @def:rng-idempotent). Một vành có một phần tử lũy đẳng $e \neq 0, 1$ là một tích $A/(1 - e) \times A/(e)$ của hai vành khác không (A4, @prop:rcrt-idempotent-split), nên phổ của nó tách thành hai mảnh. Mệnh đề tiếp theo nói rằng mọi cách tách phổ đều đến từ một phần tử lũy đẳng.

::: proposition prop:prsp-idempotents (Phần tử lũy đẳng và các mảnh của phổ)
Cho $A$ là một vành. Ánh xạ $e \mapsto V(1 - e)$ là một song ánh từ các phần tử lũy đẳng của $A$ đến các tập con của $\operatorname{Spec} A$ vừa mở vừa đóng. Vậy với $A \neq 0$, $\operatorname{Spec} A$ là liên thông, tức là nó không là hợp của hai tập đóng khác rỗng rời nhau, đúng khi $0$ và $1$ là các phần tử lũy đẳng duy nhất của $A$.
:::

::: lean prop:prsp-idempotents
:::

Tập $V(1 - e)$ chính là tập $D(e)$, vì một iđêan nguyên tố chứa đúng một trong hai phần tử $e$ và $1 - e$. Vậy nó vừa mở vừa đóng. Chứng minh rằng mọi tập vừa mở vừa đóng xuất hiện đúng một lần là @exr:prsp-idempotents. Bước chính của nó dùng định lý phần dư Trung Hoa (A4, @thm:rcrt-crt).

::: example ex:prsp-z12-idempotents (Hai mảnh của $\operatorname{Spec}\mathbb{Z}/12$)
Các phần tử lũy đẳng của $\mathbb{Z}/12$ là $0, 1, 4, 9$ (A4, @prop:rcrt-idempotents-zn). Phần tử $4$ bằng $0$ theo môđun $2$ và bằng $1$ theo môđun $3$. Vậy $4 \in (2)$ và $4 \notin (3)$, và $D(4) = \{(3)\}$. Tương tự $D(9) = \{(2)\}$, và $D(0) = \emptyset$, $D(1) = \operatorname{Spec}\mathbb{Z}/12$. Đây là bốn tập vừa mở vừa đóng của không gian hai điểm với tôpô rời rạc. Chúng ứng với $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$.
:::

Phổ không nhìn thấy các phần tử lũy linh: $A$ và $A/\operatorname{nil}(A)$ có cùng phổ (@exr:prsp-dual-numbers), như $\mathbb{Z}/12$ và $\mathbb{Z}/6$. Chương 2 gắn với mỗi điểm một vành địa phương, vành này nhìn thấy chúng.

::: check chk:prsp-correspondence
1. Tìm bao đóng của điểm $(x - y)$ trong $\operatorname{Spec}\mathbb{C}[x, y]$. Nó có chứa $(x - 1, y - 1)$ không?
2. Tìm iđêan căn của $\mathbb{Z}$ ứng với tập đóng $\{(2), (5)\}$.
3. Tìm các phần tử lũy đẳng của $\mathbb{Z}/30$ và các tập vừa mở vừa đóng của $\operatorname{Spec}\mathbb{Z}/30$.
:::
