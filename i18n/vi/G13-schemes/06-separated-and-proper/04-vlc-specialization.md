---
title: "Phép đặc biệt hóa"
source: content/G13-schemes/06-separated-and-proper/04-vlc-specialization.md
source_hash: "b4f6d6b6"
translator: agent
reviewed_by: ""
---

## Các điểm đi vào các điểm khác

Các điểm của một lược đồ không có cùng độ lớn. Trong mặt phẳng $\mathbb{A}^2_k$, điểm tổng quát $\eta$ là trù mật. Điểm tổng quát $\xi$ của đường thẳng $x = 0$ có bao đóng là đường thẳng này, và gốc tọa độ $o$ là đóng (@fig:vlc-specialization). Ta nói rằng $\eta$ đặc biệt hóa thành $\xi$, và $\xi$ đặc biệt hóa thành $o$. Mục 3.3 đã đưa ra các từ này, và bây giờ chúng trở thành một công cụ.

::: figure fig:vlc-specialization {fig=g13-vlc-specialization width=0.95}
Một xích các phép đặc biệt hóa. Điểm tổng quát $\eta$ của mặt phẳng đại diện cho cả mặt, điểm $\xi$ đại diện cho một đường cong trong đó, và $o$ là một điểm đóng trên đường cong. Bên dưới là các iđêan nguyên tố $(0) \subset (x) \subset (x, y)$ của $k[x, y]$. Một bước sang phải là một bước đến một bao đóng nhỏ hơn và một iđêan nguyên tố lớn hơn.
:::

::: definition def:vlc-specialization (Phép đặc biệt hóa)
Cho $X$ là một lược đồ và $x, y \in X$. Điểm $x$ là một **điểm đặc biệt hóa** của $y$, và $y$ là một *điểm tổng quát hóa* của $x$, nếu $x \in \overline{\{y\}}$. Một tập con $T$ của $X$ là *ổn định qua đặc biệt hóa* nếu cùng với mỗi điểm, nó chứa mọi điểm đặc biệt hóa của điểm đó.
:::

::: lean def:vlc-specialization
:::

Trong $\operatorname{Spec} A$, iđêan nguyên tố $\mathfrak{q}$ là một điểm đặc biệt hóa của $\mathfrak{p}$ khi và chỉ khi $\mathfrak{p} \subseteq \mathfrak{q}$. Nếu $x$ nằm trong một tập mở $U$ thì mọi điểm tổng quát hóa của $x$ nằm trong $U$. Một ánh xạ liên tục $f$ biến một điểm đặc biệt hóa của $y$ thành một điểm đặc biệt hóa của $f(y)$.

Mỗi tập đóng là ổn định qua đặc biệt hóa. Điều ngược lại là sai. Tập mọi điểm đóng của $\mathbb{A}^1_k$ là ổn định qua đặc biệt hóa, và nó không đóng. Nó là ảnh của hợp rời của các lược đồ $\operatorname{Spec}\kappa(x)$ lấy trên mọi điểm đóng $x$. Hợp này không tựa compact, và định lý tiếp theo cho thấy rằng đây chính là lý do.

::: theorem thm:vlc-closed-image (Ảnh và phép đặc biệt hóa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ tựa compact.

1. Mỗi điểm của $\overline{f(X)}$ là một điểm đặc biệt hóa của một điểm của $f(X)$.
2. Tập $f(X)$ là đóng trong $Y$ khi và chỉ khi nó ổn định qua đặc biệt hóa.
:::

::: proof
Phần 2 suy ra từ phần 1. Với phần 1, cho $y \in \overline{f(X)}$, và cho $V$ là một tập mở afin của $Y$ chứa $y$. Khi đó $y$ nằm trong bao đóng của $f(X) \cap V$ trong $V$. Vậy ta có thể thay $Y$ bằng $V$ và $X$ bằng $f^{-1}(V)$, và giả sử rằng $Y = \operatorname{Spec} A$ và $X$ là tựa compact. Khi đó $X$ là một hợp hữu hạn của các tập mở afin $U_i$. Ta thay $X$ bằng hợp rời của các $U_i$. Việc này không làm thay đổi ảnh. Một hợp rời hữu hạn của các lược đồ afin là afin, nên $X = \operatorname{Spec} B$.

Cho $I$ là hạt nhân của $A \to B$. Nếu $a \in A$ triệt tiêu trên $f(X)$ thì ảnh của nó trong $B$ là lũy linh, nên một lũy thừa nào đó của $a$ nằm trong $I$. Vậy $\overline{f(X)} = V(I)$, và iđêan nguyên tố $\mathfrak{p}$ của $y$ chứa $I$. Áp dụng @prop:prsp-minimal-exist cho $A/I$, ta có một iđêan nguyên tố $\mathfrak{q}$ với $I \subseteq \mathfrak{q} \subseteq \mathfrak{p}$, tối tiểu trong số các iđêan nguyên tố chứa $I$. Ta chứng tỏ rằng $\mathfrak{q} \in f(X)$. Vành $A/I$ là một vành con của $B$. Phép địa phương hóa tại $\mathfrak{q}$ là khớp, nên $(A/I)_{\mathfrak{q}} \subseteq B_{\mathfrak{q}}$, và $B_{\mathfrak{q}} \ne 0$. Một iđêan nguyên tố của $B_{\mathfrak{q}}$ nằm trên một iđêan nguyên tố của $(A/I)_{\mathfrak{q}}$, và vành này chỉ có một iđêan nguyên tố. Vậy có một iđêan nguyên tố của $B$ nằm trên $\mathfrak{q}$.
:::

Với cấu trúc rút gọn trên một tập con đóng, định lý mô tả các ánh xạ đóng.

::: corollary cor:vlc-closed-map (Ánh xạ đóng nâng các phép đặc biệt hóa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ tựa compact. Các điều sau tương đương.

1. Tập $f(Z)$ là đóng với mỗi tập con đóng $Z$ của $X$.
2. Với mỗi $x \in X$ và mỗi điểm đặc biệt hóa $y'$ của $f(x)$, có một điểm đặc biệt hóa $x'$ của $x$ với $f(x') = y'$.
:::

::: proof
Giả sử điều 1 đúng. Tập $f(\overline{\{x\}})$ là đóng và chứa $f(x)$. Vậy nó chứa $y'$. Bây giờ giả sử điều 2 đúng, và cho $Z$ là một tập con đóng, với cấu trúc rút gọn của nó (@prop:fpr-reduced). Phép nhúng đóng $Z \to X$ là tựa compact, nên $Z \to Y$ là tựa compact. Theo điều 2, ảnh của $Z$ ổn định qua đặc biệt hóa, vì $Z$ chứa mọi điểm đặc biệt hóa của các điểm của nó. Theo @thm:vlc-closed-image, ảnh này là đóng.
:::

## Mỗi phép đặc biệt hóa đến từ một vành định giá

Cho $R$ là một [[valuation-ring|vành định giá]] với trường các thương $K$. Nó là một miền nguyên địa phương, nên $\operatorname{Spec} R$ có một điểm tổng quát và một điểm đóng, và điểm thứ nhất đặc biệt hóa thành điểm thứ hai. Một cấu xạ $\operatorname{Spec} R \to X$ biến chúng thành hai điểm của $X$, trong đó điểm thứ hai là một điểm đặc biệt hóa của điểm thứ nhất. Mỗi phép đặc biệt hóa trong $X$ đều xuất hiện theo cách này, và ta có thể chọn trước trường $K$. Trong @fig:vlc-domination ta thấy các vành mà ta dùng.

::: figure fig:vlc-domination {fig=g13-vlc-domination width=0.95}
Trái: một tập đóng $Z$ với điểm tổng quát $\eta$ của nó và một điểm $x$ trên đó. Phải: vành địa phương $A$ của $x$ trên $Z$ nằm trong trường $\kappa(\eta)$, và trường này nằm trong $K$. Vành định giá $R$ nằm giữa $A$ và $K$. Iđêan tối đại của nó cắt $A$ theo iđêan tối đại của $A$.
:::

::: proposition prop:vlc-valuation (Phép đặc biệt hóa và vành định giá) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ, $\eta \in X$, và cho $x$ là một điểm đặc biệt hóa của $\eta$. Cho $\sigma : \kappa(\eta) \to K$ là một đồng cấu đến một trường $K$. Khi đó có một vành định giá $R$ của $K$ và một cấu xạ $h : \operatorname{Spec} R \to X$ sao cho

1. hợp thành $\operatorname{Spec} K \to \operatorname{Spec} R \to X$ là cấu xạ của cặp $(\eta, \sigma)$;
2. cấu xạ $h$ biến điểm đóng của $\operatorname{Spec} R$ thành $x$.
:::

::: proof
Cho $Z = \overline{\{\eta\}}$ với cấu trúc rút gọn của nó. Đây là một lược đồ nguyên với điểm tổng quát $\eta$, và $x \in Z$. Vành địa phương $A = \mathcal{O}_{Z,x}$ là một miền nguyên địa phương với trường các thương $\kappa(\eta)$. Vậy $\sigma$ nhúng $A$ vào $K$. Theo @thm:dede-existence, có một vành định giá $R$ của $K$ chứa $\sigma(A)$ và trội hơn nó. Cho $h$ là hợp thành
$$ \operatorname{Spec} R \to \operatorname{Spec}\mathcal{O}_{Z,x} \to Z \to X . $$ {#eq:vlc-valuation}
Trên $\operatorname{Spec} K$, nó được cho bởi $A \subseteq \kappa(\eta) \to K$, và đây là cặp $(\eta, \sigma)$. Nghịch ảnh trong $A$ của iđêan tối đại của $R$ là iđêan tối đại của $A$. Vậy điểm đóng đi đến điểm đóng của $\operatorname{Spec} A$, rồi đến $x$.
:::

Lược đồ $X$ có thể có các hàm lũy linh tại $\eta$, và $\eta$ không nhất thiết là điểm tổng quát của một thành phần của $X$. Lược đồ con đóng rút gọn $Z$ loại bỏ cả hai khó khăn này. Ta cho phép một trường $K$ lớn hơn $\kappa(\eta)$, vì trong các tiêu chuẩn, $K$ thuộc về một điểm của một lược đồ khác.

::: example ex:vlc-rank-two (Hai bước trong một vành định giá)
Lấy $X = \mathbb{A}^2_k = \operatorname{Spec} k[x, y]$ và định giá $v$ trên $K = k(x, y)$ của @ex:dede-lex. Giá trị của một đa thức là cặp $(i, j)$ nhỏ nhất theo thứ tự từ điển sao cho $x^iy^j$ xuất hiện trong đa thức đó. Cho $R$ là vành định giá. Khi đó $k[x, y] \subset R$, vì mọi cặp này đều lớn hơn hoặc bằng $(0, 0)$. Vành $R$ có các iđêan nguyên tố
$$ 0 \ \subset\ \mathfrak{p} = \{ \varphi : v(\varphi) = (i, j) \text{ với } i > 0 \text{, hoặc } \varphi = 0 \} \ \subset\ \mathfrak{m} = \{ \varphi : v(\varphi) > (0, 0) \text{, hoặc } \varphi = 0 \} . $$ {#eq:vlc-rank-two}
Một đa thức nằm trong $\mathfrak{p}$ khi $x$ xuất hiện trong mỗi hạng tử của nó, và nằm trong $\mathfrak{m}$ khi nó không có hạng tử tự do. Vậy các giao với $k[x, y]$ là $0$, $(x)$ và $(x, y)$. Cấu xạ $\operatorname{Spec} R \to \mathbb{A}^2_k$ chạy qua cả xích $\eta$, $\xi$, $o$ của @fig:vlc-specialization. Với một vành định giá rời rạc, $\operatorname{Spec} R$ có hai điểm, nên nó cho thấy một bước.
:::

Cho $X$ là Noether địa phương, cho $x \ne \eta$, và cho $K$ là một mở rộng hữu hạn sinh của $\kappa(\eta)$. Khi đó có thể chọn $R$ là một vành định giá rời rạc. Lý do là một dạng mạnh hơn của @thm:dede-existence cho các miền nguyên địa phương Noether [@stacksproject2026, Tag 00PH]. Ta không chứng minh dạng này, và các chứng minh của ta không dùng nó.

::: check chk:vlc-specialization
1. Liệt kê mọi cặp $(\mathfrak{p}, \mathfrak{q})$ trong $\operatorname{Spec}\mathbb{Z}$ sao cho $\mathfrak{q}$ là một điểm đặc biệt hóa của $\mathfrak{p}$.
2. Ảnh của $\operatorname{Spec}\mathbb{Z}_{(3)} \to \operatorname{Spec}\mathbb{Z}$ có ổn định qua đặc biệt hóa không? Nó có đóng không?
3. Cấu xạ $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ là tựa compact. Kiểm tra phần 1 của @thm:vlc-closed-image cho cấu xạ này.
4. Cho $X = \mathbb{A}^1_k = \operatorname{Spec} k[t]$ với điểm tổng quát $\eta$. Cho $x$ là điểm $0$, và cho $\sigma$ là ánh xạ đồng nhất của $K = \kappa(\eta) = k(t)$. Bạn được vành định giá $R$ nào trong @prop:vlc-valuation?
:::
