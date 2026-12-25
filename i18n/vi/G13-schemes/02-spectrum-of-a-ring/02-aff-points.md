---
title: "Các điểm và tôpô"
source: content/G13-schemes/02-spectrum-of-a-ring/02-aff-points.md
source_hash: "ddbbfd96"
translator: agent
reviewed_by: ""
---

## Các điểm và các trường của chúng

Nhắc lại từ A7 rằng các điểm của $\operatorname{Spec} A$ là các iđêan nguyên tố của $A$ (@def:prsp-spectrum). Khi nói về một điểm, ta thường viết $x$ cho điểm ấy và $\mathfrak{p}_x$ cho iđêan nguyên tố. Các tập đóng là các tập $V(I)$ gồm các iđêan nguyên tố chứa một iđêan $I$, và các tập
$$ D(f) = \{ x \in \operatorname{Spec} A : f \notin \mathfrak{p}_x \} , \qquad f \in A , $$
tạo thành một cơ sở của tôpô, với $D(f) \cap D(g) = D(fg)$. Mỗi $D(f)$ là tựa compact (@exr:prsp-basic-open). Vành không thì không có iđêan nguyên tố nào, nên phổ của nó là rỗng.

Iđêan nguyên tố $\mathfrak{p}_x$ có một trường thặng dư (@def:lclz-residue-field). Trong cuốn sách này trường đó thuộc về điểm.

::: definition def:aff-residue-field (Trường thặng dư và giá trị)
Cho $x$ là một điểm của $\operatorname{Spec} A$ với iđêan nguyên tố $\mathfrak{p} = \mathfrak{p}_x$. Ta gọi **trường thặng dư của một điểm** $x$ là trường
$$ \kappa(x) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}} , $$
đó cũng là trường các thương của $A/\mathfrak{p}$. *Giá trị* $f(x) \in \kappa(x)$ của một phần tử $f \in A$ tại $x$ là ảnh của $f$ qua $A \to A/\mathfrak{p} \to \kappa(x)$.
:::

::: lean def:aff-residue-field
:::

Hạt nhân của $A \to \kappa(x)$ là $\mathfrak{p}_x$. Vậy $f(x) = 0$ khi và chỉ khi $f \in \mathfrak{p}_x$. Như trong A7, $V(I)$ là tập các không điểm chung của các phần tử của $I$, và $D(f)$ là tập mà tại đó $f$ khác không. Một phân thức $a/s \in A_{\mathfrak{p}}$ cũng có một giá trị tại $x$, đó là thương $a(x)/s(x)$, vì $s(x) \ne 0$. Nếu $\mathfrak{p}$ là một iđêan tối đại thì $A/\mathfrak{p}$ đã là một trường, và nó là $\kappa(x)$. Các iđêan tối đại là các điểm đóng, vì bao đóng của $x$ là $V(\mathfrak{p}_x)$ (@ex:prsp-closure-point).

::: example ex:aff-z12 (Phổ của $\mathbb{Z}/12$)
Các iđêan nguyên tố của $\mathbb{Z}/12$ là $(2)$ và $(3)$. Cả hai đều tối đại, với các trường thặng dư $\mathbb{F}_2$ và $\mathbb{F}_3$. Vậy $\operatorname{Spec}\mathbb{Z}/12$ có hai điểm đóng. Giá trị của lớp của $n$ tại điểm thứ nhất là $n$ modulo $2$, và tại điểm thứ hai là $n$ modulo $3$. Có sáu cặp giá trị nhưng có mười hai phần tử. Phần tử $6$ có giá trị $0$ tại cả hai điểm, mà $6 \ne 0$ trong $\mathbb{Z}/12$. Điều này xảy ra được vì $6^2 = 36 = 0$. Theo @thm:prsp-nilradical, một phần tử của một vành có giá trị $0$ tại mọi điểm khi và chỉ khi nó lũy linh.
:::

## Đường thẳng afin trên một trường

Cho $k$ là một trường. Vành $k[x]$ là một miền iđêan chính. Vậy các iđêan nguyên tố của nó là $(0)$ và các iđêan $(f)$ với $f$ là một đa thức monic bất khả quy. Loại thứ hai là các điểm đóng, và trường thặng dư là $k[x]/(f)$, một mở rộng của $k$ có bậc $\deg f$. Điểm $\eta$ với iđêan nguyên tố $(0)$ là [[generic-point|điểm tổng quát]]. Bao đóng của nó là cả đường thẳng, và trường thặng dư của nó là $k(x)$. Giá trị của một đa thức tại $\eta$ là chính đa thức đó, xem như một phần tử của $k(x)$.

Nếu $k$ đóng đại số thì các đa thức monic bất khả quy là các $x - a$ với $a \in k$. Vậy các điểm đóng là các phần tử của $k$, mọi trường thặng dư của các điểm đóng đều là $k$, và giá trị của $f$ tại $(x - a)$ là $f(a)$. Nếu không kể điểm $\eta$, đây là đường thẳng afin của G7.

Trên $\mathbb{R}$ có hai loại điểm đóng. Các iđêan $(x - a)$ với $a \in \mathbb{R}$ có trường thặng dư $\mathbb{R}$. Các iđêan $(x^2 + bx + c)$ với $b^2 < 4c$ có trường thặng dư $\mathbb{R}[x]/(x^2 + bx + c) \cong \mathbb{C}$. Một đa thức như vậy có hai nghiệm $z$ và $\bar z$ trong $\mathbb{C} \setminus \mathbb{R}$. Vậy các điểm đóng của $\operatorname{Spec}\mathbb{R}[x]$ là các quỹ đạo của phép liên hợp phức trên $\mathbb{C}$ (@exr:prsp-real-line), và ta có thể vẽ chúng thành một nửa mặt phẳng đóng. Đó là phía bên phải của @fig:aff-line.

::: figure fig:aff-line {fig=g13-aff-line width=0.95}
Trái: các điểm đóng của $\operatorname{Spec}\mathbb{C}[x]$ là các số phức. Phải: các điểm đóng của $\operatorname{Spec}\mathbb{R}[x]$ là các số thực, nằm trên bờ, và các cặp số phức liên hợp, nằm bên trong nửa mặt phẳng. Các điểm $1 + i$ và $1 - i$ ở bên trái nằm trên cùng một điểm $(x^2 - 2x + 2)$ ở bên phải. Chấm rỗng là điểm tổng quát.
:::

Các hình vẽ che khuất hai điều. Điểm tổng quát không có chỗ nào trong đó. Nó nằm trong mọi tập mở khác rỗng. Ngoài ra, tôpô không phải là tôpô của tờ giấy. Một tập đóng khác cả không gian là một tập hữu hạn các điểm đóng. Vậy các điểm đóng của hình tròn đơn vị trù mật trong $\operatorname{Spec}\mathbb{C}[x]$, và không có hai tập mở khác rỗng nào rời nhau.

## Đường thẳng afin trên các số nguyên

Không gian $\operatorname{Spec}\mathbb{Z}[x]$ là **đường thẳng afin trên các số nguyên**. Theo @exr:prsp-dim-zx nó có bốn loại điểm. Trong bảng, $p$ là một số nguyên tố, $f \in \mathbb{Z}[x]$ là một đa thức nguyên thủy bất khả quy có bậc dương, còn $g \in \mathbb{Z}[x]$ là monic và có thu gọn $\bar g$ modulo $p$ bất khả quy.

| iđêan nguyên tố | trường thặng dư | bao đóng của điểm |
| --- | --- | --- |
| $(0)$ | $\mathbb{Q}(x)$ | cả không gian |
| $(p)$ | $\mathbb{F}_p(x)$ | thớ trên $p$, một bản sao của $\operatorname{Spec}\mathbb{F}_p[x]$ |
| $(f)$ | $\mathbb{Q}[x]/(f)$ | đường cong $V(f)$ |
| $(p, g)$ | $\mathbb{F}_p[x]/(\bar g)$ | chính điểm đó |

Phép bao hàm $\mathbb{Z} \to \mathbb{Z}[x]$ cho một ánh xạ $\operatorname{Spec}\mathbb{Z}[x] \to \operatorname{Spec}\mathbb{Z}$, và ánh xạ này gửi một iđêan nguyên tố $P$ đến $P \cap \mathbb{Z}$. Nằm trên điểm $(p)$ là các iđêan nguyên tố chứa $p$. Chúng là các điểm của đường thẳng afin trên $\mathbb{F}_p$. Nằm trên điểm $(0)$ là các iđêan nguyên tố $(0)$ và $(f)$, và chúng là các điểm của đường thẳng afin trên $\mathbb{Q}$. Vậy đường thẳng afin trên $\mathbb{Z}$ là họ các đường thẳng afin trên mọi trường nguyên tố. Một đa thức $F \in \mathbb{Z}[x]$ là một hàm trên họ này. Nếu $F$ là đa thức nguyên thủy có bậc dương thì các không điểm của nó tạo thành một đường cong cắt mọi thớ, trừ hữu hạn thớ. Trong @fig:aff-zx ta thấy đường cong $x^2 + 1 = 0$ và hàm $2x - 1$.

::: figure fig:aff-zx {fig=g13-aff-zx width=0.95}
Không gian $\operatorname{Spec}\mathbb{Z}[x]$ với các thớ của nó trên $2$, $3$, $5$ và $7$. Một chương trình đã tìm ra các điểm. Điểm $(p, x - r)$ có độ cao $r/p$ trong thớ của nó. Các chấm trên đường cong: các điểm của $V(x^2 + 1)$. Trên $2$ có một điểm, được đếm hai lần. Trên $3$ và $7$ có một điểm với trường thặng dư bậc $2$, được vẽ bằng một chấm rỗng. Trên $5$ có hai điểm. Các ô vuông: các không điểm của $2x - 1$. Trên $2$ không có không điểm nào. Giữa các thớ, đường cong chỉ là một nét vẽ. Các chỗ cắt nhau trên $3$ và $7$ không phải là các điểm kỳ dị.
:::

::: example ex:aff-gauss-points (Các điểm của $x^2 + 1 = 0$ trên $2$, $3$ và $5$)
Các điểm $(p, g)$ của $V(x^2 + 1)$ trên $p$ được cho bởi các nhân tử bất khả quy $\bar g$ của $x^2 + 1$ trong $\mathbb{F}_p[x]$.

1. Với $p = 2$, ta có $x^2 + 1 = (x + 1)^2$. Điểm duy nhất là $(2, x + 1)$, với trường thặng dư $\mathbb{F}_2$.
2. Với $p = 3$, các bình phương trong $\mathbb{F}_3$ là $0$ và $1$, nên $-1 = 2$ không phải là một bình phương, và $x^2 + 1$ là bất khả quy. Điểm duy nhất là $(3, x^2 + 1)$. Trường thặng dư của nó có $9$ phần tử.
3. Với $p = 5$, ta có $2^2 = 4 = -1$, nên $x^2 + 1 = (x - 2)(x - 3)$. Hai điểm là $(5, x - 2)$ và $(5, x - 3)$, với trường thặng dư $\mathbb{F}_5$.

Đường cong còn một điểm nữa, đó là chính iđêan nguyên tố $(x^2 + 1)$. Nó nằm trên $(0)$ và có trường thặng dư $\mathbb{Q}(i)$. Tất cả các điểm này gộp lại là tập đóng $V(x^2 + 1)$, một bản sao của $\operatorname{Spec}\mathbb{Z}[x]/(x^2 + 1) = \operatorname{Spec}\mathbb{Z}[i]$ theo @prop:prsp-functorial. Trong @sec:aff-fibres ta đếm chúng với mọi $p$.
:::

::: example ex:aff-half (Hàm $2x - 1$)
Ta tìm các điểm đóng mà tại đó $F = 2x - 1$ có giá trị $0$. Tại một điểm $(p, x - r)$, giá trị là $2r - 1 \in \mathbb{F}_p$. Với $p$ lẻ, giá trị này bằng $0$ với đúng một lớp $r$, đó là nghịch đảo của $2$, tức là $r = (p + 1)/2$. Vậy các không điểm là $(3, x - 2)$, $(5, x - 3)$, $(7, x - 4)$ và tiếp tục như vậy, mỗi số nguyên tố lẻ cho một điểm. Trong $\mathbb{F}_p[x]$ đa thức $2x - 1$ có bậc $1$. Vậy không có điểm $(p, g)$ nào với $\deg g \ge 2$ là không điểm.

Với $p = 2$ đa thức này là $-1 = 1$. Vậy trên thớ trên $2$ hàm có giá trị $1$ tại mọi điểm, và nó không có không điểm nào ở đó. Đường cong là đồ thị của số $1/2$, số này có cực điểm tại $2$.
:::

::: pitfall pit:aff-fibre-dot (Trong một thớ, đường cong có thể có nhiều điểm hơn hình vẽ cho thấy)
Điểm của $V(x^2 + 1)$ trên $3$ không có tọa độ trong $\mathbb{F}_3$, nên một hình vẽ với các độ cao $0$, $1$, $2$ không có chỗ cho nó. Nếu chỉ tìm các nghiệm trong $\mathbb{F}_p$, bạn bỏ sót mọi điểm có bậc ít nhất $2$. Các điểm của thớ là các nhân tử bất khả quy, không phải là các nghiệm.
:::

::: check chk:aff-points
1. Tìm các điểm của $\operatorname{Spec}\mathbb{Q}[x]$ mà tại đó $x^4 - 4$ bằng không, cùng với các trường thặng dư của chúng.
2. Lớp của $10$ bằng không tại những điểm nào của $\operatorname{Spec}\mathbb{Z}/12$? Những phần tử nào của $\mathbb{Z}/12$ có cùng các giá trị với $10$ tại mọi điểm?
3. Cho $k$ đóng đại số. Giá trị của $x^2 + 1$ tại điểm tổng quát của $\operatorname{Spec} k[x]$ là gì? Nó có bằng không với một $k$ nào đó không?
4. Tìm các điểm của $V(3x - 1) \subseteq \operatorname{Spec}\mathbb{Z}[x]$ trên $2$, $3$ và $5$.
:::
