---
title: "Các điểm trơn"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/04-tspc-smooth.md
source_hash: "a38e8292"
translator: agent
reviewed_by: ""
---


## Định nghĩa

Theo @eq:tspc-dim-bound không gian tiếp xúc tại $p$ có số chiều ít nhất bằng số chiều của $X$ tại $p$. Những điểm tốt là những điểm có dấu bằng.

::: definition def:tspc-smooth (Điểm trơn)
Cho $X$ là một đa tạp tựa xạ ảnh. Một điểm $p \in X$ là một **điểm trơn của một đa tạp** $X$ nếu $\dim T_pX = \dim_p X$. Nếu không thì $p$ là *kỳ dị*. Tập các điểm này là **tập các điểm kỳ dị** $\operatorname{Sing} X$. Nếu nó rỗng thì $X$ là một **đa tạp đại số trơn**.
:::

::: lean def:tspc-smooth
:::

Ở đây $\dim_p X$ là số chiều lớn nhất của một thành phần đi qua $p$. Với một mặt phẳng cùng với một đường thẳng không gặp nó, các điểm của đường thẳng là trơn, vì ở đó $\dim_p X = 1$.

Theo @thm:tspc-cotangent, $p$ là trơn khi và chỉ khi $\operatorname{edim} \mathcal{O}_{X,p} = \dim \mathcal{O}_{X,p}$. Điều này nói rằng $\mathcal{O}_{X,p}$ là một [[regular-local-ring|vành địa phương chính quy]] (A7, @def:rlr-regular-local). Với $X \subseteq \mathbb{A}^n$ và các phần tử sinh $f_1, \dots, f_m$ của $I(X)$, @eq:tspc-kernel lại cho tiêu chuẩn Jacobi:
$$ p \text{ là trơn} \iff \operatorname{rank} J(p) = n - \dim_p X . $$ {#eq:tspc-smooth-rank}

Hạng không bao giờ lớn hơn $n - \dim_p X$. Vậy để có tính trơn chỉ cần tìm $n - \dim_p X$ đa thức trong $I(X)$ có các phần tuyến tính tại $p$ độc lập. Chúng không nhất thiết sinh ra $I(X)$.

::: example ex:tspc-threefold (Một điểm kỳ dị)
Cho $X = V(f) \subseteq \mathbb{A}^4$ với $f = xy - z^2 - w^3$. Xem như một đa thức theo $x$, $f$ có bậc $1$, và các hệ số $y$ và $-z^2 - w^3$ của nó không có nhân tử chung. Vậy $f$ bất khả quy, $I(X) = (f)$, và $\dim X = 3$. Các đạo hàm riêng là
$$ \frac{\partial f}{\partial x} = y , \quad \frac{\partial f}{\partial y} = x , \quad \frac{\partial f}{\partial z} = -2z , \quad \frac{\partial f}{\partial w} = -3w^2 . $$
Một điểm kỳ dị có $x = y = 0$. Nếu $\operatorname{char} k \ne 2, 3$, ta cũng được $z = w = 0$. Trong đặc số $2$ đạo hàm thứ ba bằng $0$. Ta được $w = 0$, và khi đó phương trình $f = 0$ cho $z^2 = 0$. Trong đặc số $3$ đạo hàm thứ tư bằng $0$. Ta được $z = 0$, và $f = 0$ cho $w^3 = 0$. Vậy trong mọi đặc số gốc tọa độ là điểm kỳ dị duy nhất.
:::

Hai trường hợp cuối cho thấy một quy tắc: một điểm kỳ dị cũng phải thỏa mãn phương trình, chứ không chỉ các đạo hàm.

Các mặt có thể có những đường cong gồm các điểm kỳ dị (@fig:tspc-singular).

::: figure fig:tspc-singular {fig=g7-tspc-singular width=0.95}
Ba mặt và các tập điểm kỳ dị của chúng: đỉnh của mặt nón $xz = y^2$, đường thẳng chung của hai mặt phẳng $xy = 0$, và đường thẳng $x = y = 0$ của cái ô $x^2 = y^2z$. Trong một hình vẽ thực, phần $z < 0$ của đường thẳng cuối là một cái cán mảnh nằm ngoài các tấm mặt.
:::

Tại một điểm mà hai thành phần cắt nhau có quá nhiều hướng. Đó là một định lý (@fig:tspc-singular, ở giữa).

::: proposition prop:tspc-one-component (Một thành phần) {lean="none: Mathlib has no regular local rings of varieties at points and no components through a point, so this statement is not there"}
Một điểm trơn của $X$ chỉ nằm trên một thành phần của $X$.
:::

::: proof
Nếu $p$ là trơn thì $\mathcal{O}_{X,p}$ là một vành địa phương chính quy, vậy nó là một miền nguyên (A7, @thm:rlr-domain). Khi đó nó chỉ có một iđêan nguyên tố cực tiểu, đó là $0$. Các iđêan nguyên tố cực tiểu của $\mathcal{O}_{X,p}$ ứng với các thành phần của $X$ đi qua $p$.
:::

Mệnh đề đảo không đúng. Đường cong có điểm lùi $y^2 = x^3$ là bất khả quy, và gốc tọa độ của nó là kỳ dị.

## Hầu hết các điểm là trơn

::: theorem thm:tspc-smooth-dense (Các điểm trơn là trù mật) {lean="none: Mathlib has no Jacobian criterion over a variety, so the openness and density of the smooth points have no statement there"}
Cho $X$ là một đa tạp tựa xạ ảnh khác rỗng. Tập các điểm trơn của $X$ là mở và trù mật trong $X$. Nói riêng $\operatorname{Sing} X$ là một tập đóng.
:::

::: proof
*$X$ bất khả quy: đóng.* Đặt $r = \dim X$. Khi đó $\dim_p X = r$ với mọi $p$. Phủ $X$ bằng hữu hạn tập mở afin. Trong mỗi tập đó, được nhúng vào một $\mathbb{A}^n$ nào đó, một điểm là kỳ dị khi và chỉ khi $\operatorname{rank} J(p) \le n - r - 1$. Điều này được cho bởi các định thức con của $J$ có cỡ $n - r$, vậy đó là một điều kiện đóng.

*$X$ bất khả quy: không phải mọi điểm.* Theo @thm:vdim-hypersurface-model $X$ song hữu tỉ với một siêu mặt bất khả quy $Y = V(G) \subseteq \mathbb{A}^{r + 1}$. Vậy các tập mở khác rỗng $U \subseteq X$ và $U' \subseteq Y$ là đẳng cấu (@cor:mrat-birational). Tính trơn chỉ phụ thuộc vào vành địa phương, và các tập con mở khác rỗng của $Y$ gặp nhau. Vậy chỉ cần tìm một điểm trơn trên $Y$, vì các điểm trơn của $Y$ lập thành một tập mở.

Giả sử mọi điểm của $Y$ đều kỳ dị. Khi đó mỗi $\partial G/\partial x_i$ triệt tiêu trên $Y$, vậy nó là một bội của $G$. Bậc của nó nhỏ hơn bậc của $G$, vậy $\partial G/\partial x_i = 0$ với mọi $i$. Trong đặc số $0$ điều này làm cho $G$ là hằng. Trong đặc số $p$ nó có nghĩa là chỉ các lũy thừa bậc $p$ của các biến xuất hiện trong $G$. Các hệ số cũng là lũy thừa bậc $p$, vì $k$ đóng đại số. Vậy $G$ là lũy thừa bậc $p$ của một đa thức. Cả hai đều mâu thuẫn với việc $G$ bất khả quy.

*$X$ tổng quát.* Cho $X_1, \dots, X_l$ là các thành phần. Nếu $p$ chỉ nằm trên một thành phần, chẳng hạn trên $X_i$, thì $X$ và $X_i$ trùng nhau gần $p$, vậy $p$ trơn trên $X$ khi và chỉ khi nó trơn trên $X_i$. Nếu $p$ nằm trên hai thành phần thì nó kỳ dị theo @prop:tspc-one-component. Do đó
$$ \operatorname{Sing} X = \bigcup_i \operatorname{Sing} X_i \ \cup \ \bigcup_{i < j} (X_i \cap X_j) . $$ {#eq:tspc-sing-union}
Đây là một hợp hữu hạn các tập đóng, và nó không chứa $X_i$ nào: các tập đóng $\operatorname{Sing} X_i$ và $X_i \cap X_j$ với $j \ne i$ là các tập con thực sự của tập bất khả quy $X_i$. Vậy các điểm trơn của $X$ gặp mỗi $X_i$ theo một tập mở khác rỗng của $X_i$, và tập này trù mật trong $X_i$.
:::

Đôi khi một điểm trơn là đủ cho mọi điểm. Trong một nhóm cho bởi các đa thức, phép nhân đưa mỗi điểm đến mỗi điểm khác, vậy mọi điểm đều trơn (@exr:tspc-group). Do đó $\mathrm{SL}_n(k)$ là một đa tạp đại số trơn có số chiều $n^2 - 1$.

::: pitfall pit:tspc-real-picture (Một hình vẽ trơn không phải là một chứng minh)
Trên $\mathbb{R}$ đường cong $y^3 = x^4$ là đồ thị của $y = x^{4/3}$, một hàm có đạo hàm liên tục. Hình vẽ không cho thấy chỗ gãy nào tại gốc tọa độ. Nhưng các đạo hàm riêng của $y^3 - x^4$ triệt tiêu ở đó, vậy gốc tọa độ là kỳ dị. Trên $\mathbb{C}$ có ba giá trị nhỏ của $y$ ứng với mỗi $x \ne 0$ nhỏ. Hình vẽ thực chỉ cho thấy một trong số đó.
:::

::: check chk:tspc-smooth
1. Tìm các điểm kỳ dị của $y^2 = x^3 + x$ trong $\mathbb{A}^2$ trong mọi đặc số.
2. Cho $X \subseteq \mathbb{A}^4$ là hợp của hai mặt phẳng $x = y = 0$ và $z = w = 0$. Tìm $\operatorname{Sing} X$ và số chiều của không gian tiếp xúc ở đó.
3. Cho $X$ và $Y$ là các đa tạp khác rỗng. Chứng tỏ rằng $(p, q)$ là một điểm trơn của $X \times Y$ khi và chỉ khi $p$ và $q$ là các điểm trơn.
:::
