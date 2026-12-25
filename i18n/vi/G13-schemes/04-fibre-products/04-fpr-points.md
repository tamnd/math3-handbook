---
title: "Các điểm của một tích thớ"
source: content/G13-schemes/04-fibre-products/04-fpr-points.md
source_hash: "a2877408"
translator: agent
reviewed_by: ""
---

## Các điểm trên một cặp điểm

Một điểm $z$ của $X \times_S Y$ cho cặp $(p(z), q(z))$. Hai điểm này có cùng ảnh trong $S$. Cặp ấy có xác định $z$ không? Với các điểm có giá trị trong một vành cố định thì câu trả lời là có, theo định nghĩa. Với các điểm của không gian thì câu trả lời là không. Mệnh đề tiếp theo cho biết có bao nhiêu điểm nằm trên một cặp.

::: proposition prop:fpr-points (Các điểm trên một cặp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to S$ và $g : Y \to S$ là các cấu xạ, và cho $x \in X$ và $y \in Y$ với $f(x) = g(y) = s$. Các cấu xạ $i_x : \operatorname{Spec}\kappa(x) \to X$ và $i_y : \operatorname{Spec}\kappa(y) \to Y$ của @prop:schm-points cho một cấu xạ
$$ \operatorname{Spec}\big( \kappa(x) \otimes_{\kappa(s)} \kappa(y) \big) \to X \times_S Y . $$ {#eq:fpr-points}

1. Nó là một phép đồng phôi lên tập các điểm $z$ với $p(z) = x$ và $q(z) = y$, được trang bị tôpô con. Một điểm ở vế trái và ảnh của nó có cùng trường thặng dư.
2. Vành $\kappa(x) \otimes_{\kappa(s)} \kappa(y)$ khác không. Vậy có ít nhất một điểm nằm trên mỗi cặp $(x, y)$ với $f(x) = g(y)$.
:::

::: proof
1. Theo phần 2 của @thm:fpr-existence, mọi điểm trên $(x, y)$ nằm trong một tập mở afin $\operatorname{Spec}(A \otimes_R B)$, trong đó $\operatorname{Spec} R$, $\operatorname{Spec} A$ và $\operatorname{Spec} B$ là các lân cận của $s$, $x$ và $y$. Vậy ta có thể giả sử $S = \operatorname{Spec} R$, $X = \operatorname{Spec} A$ và $Y = \operatorname{Spec} B$.

   *Các điểm trên $x$.* Ta dùng @prop:aff-fibre cho $p : \operatorname{Spec}(A \otimes_R B) \to \operatorname{Spec} A$. Phổ của $(A \otimes_R B) \otimes_A \kappa(x) = \kappa(x) \otimes_R B$ đồng phôi với tập $p^{-1}(x)$, và các trường thặng dư là như nhau (@sec:aff-fibres).

   *Các điểm trên $x$ và $y$.* Ta dùng cùng mệnh đề đó cho $\operatorname{Spec}(\kappa(x) \otimes_R B) \to \operatorname{Spec} B$ và điểm $y$. Phổ của $\kappa(x) \otimes_R \kappa(y)$ đồng phôi với tập các điểm trên $x$ và $y$, lại với cùng các trường thặng dư, như trong @sec:aff-fibres.

   *Trường cơ sở.* Một đồng cấu từ $\kappa(s)$ đến một vành được xác định bởi hợp thành của nó với $R \to \kappa(s)$. Lý do là các phần tử của $\kappa(s)$ là các phân thức của ảnh các phần tử của $R$. Vậy hai đồng cấu từ $\kappa(x)$ và $\kappa(y)$ đến một vành trùng nhau trên $R$ khi và chỉ khi chúng trùng nhau trên $\kappa(s)$. Theo phần 3 của @thm:tnsm-algebra, các vành $\kappa(x) \otimes_R \kappa(y)$ và $\kappa(x) \otimes_{\kappa(s)} \kappa(y)$ có cùng tính chất phổ dụng. Vậy chúng bằng nhau.
2. Cả hai nhân tử là các không gian vectơ khác không trên $\kappa(s)$. Theo @thm:tnsm-free, các tensor của các phần tử thuộc hai cơ sở là một cơ sở của tích tensor.
:::

Vậy các điểm của $X \times_S Y$ trên $(x, y)$ là các iđêan nguyên tố của tích tensor của hai trường. Vành này có thể có một, nhiều hoặc vô hạn iđêan nguyên tố. Nó có thể có các phần tử lũy linh, mặc dù cả hai nhân tử là trường. Nhưng nó không bao giờ bằng không.

::: example ex:fpr-fields (Tích của các phổ của trường)
1. *Hai điểm.* Theo @prop:tnsm-cc, $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} = \mathbb{C} \times \mathbb{C}$. Vậy $\operatorname{Spec}\mathbb{C} \times_{\mathbb{R}} \operatorname{Spec}\mathbb{C}$ có hai điểm, trên cùng một cặp. Tập $\operatorname{Hom}_{\mathbb{R}}(\operatorname{Spec}\mathbb{C}, \operatorname{Spec}\mathbb{C})$ có hai phần tử, cấu xạ đồng nhất và phép liên hợp $c$. Hai điểm này là ảnh của các cấu xạ $(\mathrm{id}, \mathrm{id})$ và $(\mathrm{id}, c)$.
2. *Một hàm lũy linh.* Cho $k = \mathbb{F}_p(t)$ và $K = k(u)$ với $u^p = t$, nên $K = \mathbb{F}_p(t^{1/p})$. Theo @ex:tnsm-inseparable, $K \otimes_k K = K[\varepsilon]/(\varepsilon^p)$ với $\varepsilon = u \otimes 1 - 1 \otimes u$. Vậy $\operatorname{Spec} K \times_k \operatorname{Spec} K$ có một điểm, và nó không rút gọn.
3. *Vô hạn điểm.* Cho $n \ge 1$ và $K_n = \mathbb{Q}(\sqrt[n]{2}) = \mathbb{Q}[x]/(x^n - 2)$. Đa thức $x^n - 2$ bất khả quy trên $\mathbb{Q}$ và có $n$ nghiệm trong $\mathbb{C}$. Vậy $K_n \otimes_{\mathbb{Q}} \mathbb{C} = \mathbb{C}^n$ theo @thm:tnsm-fields. Do đó $\mathbb{C} \otimes_{\mathbb{Q}} \mathbb{C} = \mathbb{C} \otimes_{K_n} (K_n \otimes_{\mathbb{Q}} \mathbb{C})$ là một tích của $n$ vành $\mathbb{C} \otimes_{K_n} \mathbb{C}$, và không vành nào trong số đó là $0$. Điều này đúng với mỗi $n$, nên $\operatorname{Spec}\mathbb{C} \times_{\mathbb{Q}} \operatorname{Spec}\mathbb{C}$ có vô hạn điểm.
4. *Không có điểm nào.* Với các số nguyên tố khác nhau $p$ và $q$ ta có $\mathbb{F}_p \otimes_{\mathbb{Z}} \mathbb{F}_q = 0$, vì $p$ và $q$ bằng $0$ trong đó. Vậy $\operatorname{Spec}\mathbb{F}_p \times_{\mathbb{Z}} \operatorname{Spec}\mathbb{F}_q = \varnothing$. Hai điểm có các ảnh khác nhau trong $\operatorname{Spec}\mathbb{Z}$, nên không có cặp nào. Tương tự, $X \times_{\mathbb{Z}} Y = \varnothing$ với mọi lược đồ $X$ trên $\mathbb{F}_p$ và mọi lược đồ $Y$ trên $\mathbb{F}_q$.
:::

## Tích của hai đường thẳng

::: example ex:fpr-plane (Nhiều điểm hơn số cặp)
Cho $k$ là một trường đóng đại số. Mặt phẳng là $\mathbb{A}^2_k = \mathbb{A}^1_k \times_k \mathbb{A}^1_k$, và các phép chiếu là các tọa độ $x$ và $y$. Gọi $\eta$ là điểm tổng quát của đường thẳng. Ta sắp xếp các điểm của mặt phẳng theo các cặp của chúng.

1. *Trên một cặp $(a, b)$ gồm các điểm đóng.* Ở đây $k \otimes_k k = k$, nên có một điểm, đó là $(x - a, y - b)$.
2. *Trên $(a, \eta)$.* Ở đây $k \otimes_k k(y) = k(y)$. Điểm duy nhất là điểm tổng quát của đường thẳng đứng $x = a$. Trên $(\eta, b)$ ta tìm được điểm tổng quát của một đường thẳng nằm ngang.
3. *Trên $(\eta, \eta)$.* Vành $k(x) \otimes_k k(y)$ là địa phương hóa của $k[x, y]$ tại các tích $g(x)h(y)$ của các đa thức khác không. Các iđêan nguyên tố của nó là các iđêan nguyên tố của $k[x, y]$ không chứa tích nào như vậy. Chúng là $(0)$ và các iđêan $(F)$ của mọi đường cong bất khả quy $F = 0$ không phải là đường thẳng đứng và cũng không phải là đường thẳng nằm ngang.

Vậy các điểm tổng quát của đường chéo $x = y$, của parabol $y = x^2$ và của cả mặt phẳng đều nằm trên cặp $(\eta, \eta)$ (@fig:fpr-product-points). Tôpô cũng không phải là tôpô tích. Đường chéo là đóng trong mặt phẳng. Trong tích của hai không gian, mỗi tập mở chứa một cặp $(a, b)$ với $a \neq b$ đều chứa các cặp $(c, c)$, vì hai tập mở khác rỗng bất kỳ của đường thẳng luôn cắt nhau. Vậy ở đó đường chéo không đóng.
:::

::: figure fig:fpr-product-points {fig=g13-fpr-product-points width=0.72}
Các điểm của mặt phẳng trên các cặp điểm của hai đường thẳng, với một trường đóng đại số $k$. Các điểm tổng quát của hai đường thẳng được vẽ bằng các chấm rỗng ở hai đầu. Trên $(\eta, \eta)$ có điểm tổng quát của mặt phẳng và các điểm tổng quát của mọi đường cong không phải là đường thẳng đứng hay nằm ngang, chẳng hạn đường chéo. Khung cho thấy ba trong số các điểm trên $(\eta, \eta)$.
:::

Một cấu xạ từ phổ của một trường giải thích trường hợp thứ ba. Với một trường $K$ trên $k$, một $k$-cấu xạ từ $\operatorname{Spec} K$ đến mặt phẳng là một cặp $(a, b) \in K^2$. Nếu cả $a$ và $b$ đều siêu việt trên $k$ thì cả hai đi đến $\eta$. Điểm của mặt phẳng vẫn nhớ được $a$ và $b$ có thỏa mãn một phương trình $F(a, b) = 0$ hay không.

## Thớ trên một điểm

::: definition def:fpr-fibre (Thớ của một cấu xạ)
Cho $f : X \to S$ là một cấu xạ và $s \in S$. **Thớ của một cấu xạ** $f$ trên $s$ là $\kappa(s)$-lược đồ
$$ X_s = X \times_S \operatorname{Spec}\kappa(s) . $$ {#eq:fpr-fibre}
:::

::: lean def:fpr-fibre
:::

Theo @prop:fpr-points, áp dụng cho điểm duy nhất của $\operatorname{Spec}\kappa(s)$, các điểm của $X_s$ là các điểm $x \in X$ với $f(x) = s$, mỗi $x$ cho một điểm, với cùng các trường thặng dư. Phép chiếu $X_s \to X$ là một phép đồng phôi lên $f^{-1}(s)$. Để kiểm tra điều này cho tôpô, ta lấy các tập mở afin $\operatorname{Spec} R \ni s$ và $\operatorname{Spec} B \subseteq f^{-1}(\operatorname{Spec} R)$. Mảnh mở của $X_s$ trên $\operatorname{Spec} B$ là $\operatorname{Spec}(B \otimes_R \kappa(s))$, và @prop:aff-fibre áp dụng được cho nó. Vậy thớ mới chính là thớ của @sec:aff-fibres trên các mảnh afin. Nói riêng, $X_s = \varnothing$ khi và chỉ khi $s$ không nằm trong ảnh của $f$.

Một cấu xạ $f : X \to S$ là một họ các lược đồ $X_s$, mỗi điểm $s$ có một lược đồ nằm trên nó. Ngay cả với một ánh xạ giữa hai đường thẳng, các lược đồ trong họ có thể khác nhau.

::: example ex:fpr-square-map (Các thớ của ánh xạ bình phương)
Cho $f : \mathbb{A}^1_{\mathbb{R}} \to \mathbb{A}^1_{\mathbb{R}}$ là cấu xạ $x \mapsto x^2$, tức là $\mathbb{R}[t] \to \mathbb{R}[x]$ với $t \mapsto x^2$. Thớ trên điểm $t = a$ là $\operatorname{Spec}\mathbb{R}[x]/(x^2 - a)$ (@fig:fpr-square-map).

1. Với $a = 1$ vành là $\mathbb{R} \times \mathbb{R}$, hai điểm với trường thặng dư $\mathbb{R}$.
2. Với $a = 0$ nó là $\mathbb{R}[x]/(x^2)$. Thớ là một điểm với bội $2$.
3. Với $a = -1$ nó là $\mathbb{C}$. Thớ là một điểm với trường thặng dư bậc $2$.
4. Trên điểm tổng quát, vành là $\mathbb{R}(t)[x]/(x^2 - t) = \mathbb{R}(x)$, một trường bậc $2$ trên $\mathbb{R}(t)$.

Giải tích thực thấy hai điểm, một điểm và không điểm nào. Trong mọi trường hợp, các vành của các thớ có số chiều $2$ trên trường thặng dư, như @prop:aff-fibre-degree nói.
:::

::: figure fig:fpr-square-map {fig=g13-fpr-square-map width=0.95}
Các thớ của $x \mapsto x^2$ trên $a = -1$, $0$ và $1$. Đồ thị của ánh xạ được xoay sao cho một thớ là tập các điểm nằm phía trên $a$. Trên $-1$ có một điểm với trường thặng dư $\mathbb{C}$, trên $0$ có một điểm kép, và trên $1$ có hai điểm.
:::

::: example ex:fpr-hyperbolas (Một họ các hypebol)
Cho $k$ là một trường, và cho $f : \mathbb{A}^2_k \to \mathbb{A}^1_k$ là cấu xạ $(x, y) \mapsto xy$. Thớ trên $t = c$ là đường cong $xy = c$ (@fig:fpr-hyperbolas).

1. Với $c \in k^\times$ vành là $k[x, y]/(xy - c) = k[x, x^{-1}]$, vì $y = cx^{-1}$. Vậy tất cả các thớ này đẳng cấu với đường thẳng bỏ đi một điểm.
2. Với $c = 0$ vành là $k[x, y]/(xy)$, và thớ là hợp của hai trục. Nó liên thông và khả quy.
3. Trên điểm tổng quát, vành là $k(t)[x, x^{-1}]$. Ở đây $k[x, y] \otimes_{k[t]} k(t)$ là địa phương hóa của $k[x, y]$ tại các đa thức khác không của $xy$.

Thớ tổng quát trông giống các thớ trong phần 1. Thớ đặc biệt trên $0$ thì khác: một hypebol trở thành hai đường thẳng cắt nhau.
:::

::: figure fig:fpr-hyperbolas {fig=g13-fpr-hyperbolas width=0.95}
Các điểm thực của các thớ của $(x, y) \mapsto xy$ trên $t = -1$, $-1/4$, $0$, $1/4$ và $1$. Khi $t \to 0$ các hypebol tiến gần đến hai trục.
:::

::: check chk:fpr-points
1. Lược đồ $\operatorname{Spec}\mathbb{Q}(\sqrt[3]{2}) \times_{\mathbb{Q}} \operatorname{Spec}\mathbb{Q}(\sqrt[3]{2})$ có bao nhiêu điểm? Các trường thặng dư có bậc bao nhiêu trên $\mathbb{Q}$?
2. Cho $k$ là đóng đại số. Những điểm nào của $\mathbb{A}^2_k$ nằm trên cùng một cặp với điểm tổng quát của $xy = 1$?
3. Tìm thớ của $\mathbb{A}^1_k \to \mathbb{A}^1_k$, $x \mapsto x^3 - x^2$, trên $0$, trong đó $k$ là một trường.
4. Những điểm nào của $\mathbb{A}^1_{\mathbb{R}} \times_{\mathbb{R}} \mathbb{A}^1_{\mathbb{R}}$ nằm trên cặp gồm các điểm $(x^2 + 1)$ và $(y^2 + 1)$?
:::
