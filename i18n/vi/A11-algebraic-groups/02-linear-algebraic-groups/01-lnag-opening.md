---
title: 'Hai quỹ đạo của $\mathrm{SL}_2$'
source: content/A11-algebraic-groups/02-linear-algebraic-groups/01-lnag-opening.md
source_hash: "07690966"
translator: agent
reviewed_by: ""
---

Cho $G = \mathrm{SL}_2$ tác động lên $k^2$ bởi $g \cdot v = gv$. Ta tìm các quỹ đạo của tác động này, rồi tìm các quỹ đạo của $G$ trên các ma trận lũy linh của $\mathfrak{sl}_2$.

## Các quỹ đạo trên mặt phẳng

Quỹ đạo của $0$ là $\{0\}$. Cho $w = (a, c) \neq 0$. Nếu $a \neq 0$, thì ma trận có các hàng $(a, 0)$ và $(c, a^{-1})$ có định thức $1$ và đưa $e_1$ đến $w$. Nếu $c \neq 0$, thì ma trận có các hàng $(a, -c^{-1})$ và $(c, 0)$ cũng làm như vậy. Vậy $k^2 \setminus \{0\}$ là một quỹ đạo.

Quỹ đạo này là mở, vì một điểm là đóng. Quỹ đạo này không đóng: $k^2$ bất khả quy, nên mỗi tập con mở khác rỗng là trù mật (@prop:avar-dense), và bao đóng của quỹ đạo là $k^2$. Quỹ đạo đóng $\{0\}$ có số chiều $0$ và quỹ đạo mở có số chiều $2$. Nhóm con ổn định của $e_1$ là nhóm các ma trận có các hàng $(1, b)$ và $(0, 1)$, có số chiều $1$. Ở đây $\dim G = 3 = 2 + 1$, và Mục 2.7 chỉ ra rằng tổng này không phải là một sự tình cờ.

## Nón lũy linh

Bây giờ cho $G$ tác động lên $\mathfrak{sl}_2$ bởi $g \cdot X = gXg^{-1}$. Tác động này bảo toàn tập các ma trận lũy linh. Với $X$ có các hàng $(a, b)$ và $(c, -a)$ ta có
$$ X^2 = (a^2 + bc) \cdot 1 , $$ {#eq:lnag-square}
nên $X$ lũy linh khi và chỉ khi $a^2 + bc = 0$. Các ma trận này tạo thành *nón lũy linh* $\mathcal{N} = V(a^2 + bc)$ trong $\mathfrak{sl}_2 = k^3$. Đa thức $a^2 + bc$ bất khả quy, nên $\mathcal{N}$ bất khả quy, và nón này có số chiều $2$ theo @thm:vdim-hypersurface.

Cho $e = E_{12}$, và cho $X \in \mathcal{N}$ khác không. Chọn $v$ với $Xv \neq 0$. Khi đó $X(Xv) = X^2v = 0$, nên $Xv$ và $v$ độc lập tuyến tính. Cho $P$ là ma trận có các cột $Xv$ và $v$. Cả $XP$ và $Pe$ đều có các cột $0$ và $Xv$, nên $P^{-1}XP = e$. Nếu ta thay $v$ bởi $sv$, thì $\det P$ trở thành $s^2 \det P$; với $s^2 = 1/\det P$ ta được $P \in G$. Vậy $\mathcal{N} \setminus \{0\}$ là quỹ đạo của $e$, và $\mathcal{N}$ là hợp của hai quỹ đạo.

Quỹ đạo của $e$ trù mật trong tập bất khả quy $\mathcal{N}$, vì quỹ đạo này là phần bù của một điểm. Vậy bao đóng của quỹ đạo này có thêm quỹ đạo $\{0\}$ (@fig:lnag-orbit-closure). Một ma trận $g$ có các hàng $(x, y)$ và $(z, w)$ giao hoán với $e$ khi và chỉ khi $z = 0$ và $x = w$. Vậy nhóm con ổn định của $e$ là tập các ma trận $\pm(1 + yE_{12})$. Nhóm con này có số chiều $1$. Nhóm con này có hai thành phần khi $\operatorname{char} k \neq 2$, và có một thành phần khi $\operatorname{char} k = 2$, vì khi đó $-1 = 1$. Trong cả hai trường hợp $3 = 2 + 1$.

::: figure fig:lnag-orbit-closure {fig=a11-lnag-orbit-closure width=0.55}
Các điểm thực của nón lũy linh $a^2 + bc = 0$ trong $\mathfrak{sl}_2$, với các tọa độ $b = u + v$ và $c = u - v$. Trên $k$, nón bỏ đi đỉnh là một quỹ đạo, và đỉnh là quỹ đạo đóng $\{0\}$.
:::

Trên $\mathbb{R}$, bước $s^2 = 1/\det P$ cần $\det P > 0$, và các điểm thực của nón bỏ đi đỉnh tạo thành hai quỹ đạo của $\mathrm{SL}_2(\mathbb{R})$, đó là quỹ đạo của $e$ và quỹ đạo của $-e$. Trên $k$ chỉ có một quỹ đạo.

Trong cả hai ví dụ, một quỹ đạo là đóng và có số chiều nhỏ nhất, và mỗi quỹ đạo khác là mở trong bao đóng của quỹ đạo đó. Bao đóng có thêm các quỹ đạo có số chiều nhỏ hơn. Câu hỏi của chương này là điều đó có đúng cho mỗi tác động của một nhóm đại số lên một đa tạp hay không, và số chiều của một quỹ đạo được tính như thế nào. Mục 2.4 trả lời phần thứ nhất, và Mục 2.7 trả lời phần thứ hai.

::: check chk:lnag-opening
1. Tìm $g \in \mathrm{SL}_2$ với $ge_1 = (0, 2)$.
2. Tìm nhóm con ổn định của $e_2$ trong $\mathrm{SL}_2$.
3. Cho $X$ có các hàng $(1, 1)$ và $(-1, -1)$. Chứng minh rằng $X$ lũy linh, và tìm $P \in \mathrm{SL}_2$ với $P^{-1}XP = e$.
:::
