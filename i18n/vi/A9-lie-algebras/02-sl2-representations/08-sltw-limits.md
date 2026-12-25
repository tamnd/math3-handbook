---
title: "Nơi lý thuyết dừng lại"
source: content/A9-lie-algebras/02-sl2-representations/08-sltw-limits.md
source_hash: "a09ba97a"
translator: agent
reviewed_by: ""
---

Các chứng minh đã dùng ba sự kiện: $\dim V$ hữu hạn, $h$ có một vectơ riêng, và không số nguyên $k \ge 1$ nào bằng $0$ trong trường.

## Đặc số 3

Cho $K$ là một trường có đặc số $3$. Các toán tử @eq:sltw-operators có nghĩa trên $K$ và làm cho các đa thức bậc $3$ thành một môđun trên $\mathfrak{sl}_2(K)$. Các công thức @eq:sltw-on-monomials đúng, với các số nguyên được đọc trong $K$. Hai trong các hệ số trên chiếc thang bây giờ bằng $0$:
$$ f(x^3) = 3x^2y = 0, \qquad e(y^3) = 3xy^2 = 0 . $$
Ngoài ra $e(x^3) = 0$, $f(y^3) = 0$, và $h(x^3) = 3x^3 = 0$, $h(y^3) = -3y^3 = 0$. Vậy cả ba triệt tiêu không gian sinh $T = \langle x^3, y^3 \rangle$, và $T$ là một môđun con có số chiều $2$ (@fig:sltw-char-three). Môđun các đa thức bậc ba không bất khả quy.

::: figure fig:sltw-char-three {fig=a9-sltw-char-three width=0.95}
Các đa thức bậc $3$ trên một trường có đặc số $3$. Các hệ số trước đây là $3$ nay là $0$, nên không mũi tên nào rời khỏi $x^3$ hay $y^3$. Các đơn thức được tô nền sinh ra môđun con $T$.
:::

Các mũi tên đi vào $T$ vẫn còn: $e(x^2y) = x^3$ và $f(xy^2) = y^3$. Trong thương theo $T$ các lớp của $x^2y$ và $xy^2$ có các trị riêng đối với $h$ là $1$ và $-1$, với $f(x^2y) = 2xy^2$ và $e(xy^2) = 2x^2y$. Các hệ số này khác $0$ trong $K$. Thương là môđun tự nhiên $K^2$: đưa $x^2y$ đến $\mathbf{e}_1$ và $xy^2$ đến $2\mathbf{e}_2$, và dùng $2 \cdot 2 = 1$ trong $K$. Vậy các đa thức bậc ba có một dãy với các thương $T$ và $K^2$. @exr:sltw-char-three chỉ ra rằng $T$ không có phần bù, nên môđun không nửa đơn.

Hai chứng minh dừng lại ở đây. Trong chứng minh của @prop:sltw-primitive-exists các số $\lambda, \lambda + 2, \lambda + 4, \lambda + 6 = \lambda$ lặp lại. Trong chứng minh của @thm:sltw-classification vectơ $v_i = f^iv_0/i!$ không có nghĩa với $i \ge 3$. Hàm Go `Generated` tìm môđun con sinh bởi một đa thức trên $\mathbb{F}_p$. Trên $\mathbb{F}_3$, $x^3$ sinh ra số chiều $1$ và $x^2y$ sinh ra số chiều $4$, còn trên $\mathbb{F}_5$ đa thức $x^3$ sinh ra toàn bộ $4$ chiều.

## Số chiều vô hạn

Trở lại trên $\mathbb{C}$, các công thức @eq:sltw-action có nghĩa với mọi $\lambda \in \mathbb{C}$, và dãy các vectơ không nhất thiết dừng lại.

::: proposition prop:sltw-infinite (Các môđun bất khả quy vô hạn chiều) {lean="none: a construction of modules of infinite dimension in an explicit basis; Mathlib has no such modules"}
Cho $\lambda \in \mathbb{C}$, và cho $M$ là không gian vectơ phức với cơ sở $v_0, v_1, v_2, \dots$ Đặt $v_{-1} = 0$ và cho $e$, $h$, $f$ tác động theo @eq:sltw-action. Khi đó $M$ là một môđun trên $\mathfrak{sl}_2$. Nếu $\lambda$ không phải là một số nguyên $\ge 0$, thì $M$ là bất khả quy.
:::

::: proof
Ta kiểm tra các móc trên $v_i$. Trước hết,
$$ (ef - fe)v_i = (i + 1)(\lambda - i)v_i - i(\lambda - i + 1)v_i = (\lambda - 2i)v_i = hv_i . $$
Điều này cũng đúng với $i = 0$, vì khi đó số hạng thứ hai bằng $0$. Vectơ $ev_i$ là một bội của $v_{i-1}$, có trị riêng đối với $h$ lớn hơn $2$ đơn vị, nên $(he - eh)v_i = 2ev_i$. Tương tự $(hf - fh)v_i = -2fv_i$. Vậy $M$ là một môđun.

Cho $\lambda$ không phải là số nguyên $\ge 0$, và cho $W \ne 0$ là một môđun con. Lấy $w = a_0v_0 + \dots + a_Nv_N \in W$ với $a_N \ne 0$. Như trong @eq:sltw-climb, $e^Nw = a_N\lambda(\lambda - 1) \cdots (\lambda - N + 1)v_0$. Không thừa số nào bằng $0$, nên $v_0 \in W$. Khi đó $f^iv_0 = i!\, v_i \in W$ với mọi $i$, và $W = M$.
:::

Nếu $\lambda = m$ là một số nguyên $\ge 0$, chiếc thang bị đứt. Vì $ev_{m+1} = (m - m)v_m = 0$, các vectơ $v_{m+1}, v_{m+2}, \dots$ sinh ra một môđun con, và thương theo nó là $V(m)$. @exr:sltw-verma chỉ ra rằng môđun con này không có phần bù, nên @prop:sltw-complete-reducibility cũng không còn đúng trong số chiều vô hạn. Chương 11 gọi $M$ là một môđun Verma.

## Các trường khác có đặc số 0

Cho $K$ là một trường có đặc số $0$, chẳng hạn $\mathbb{Q}$ hay $\mathbb{R}$, và cho $V \ne 0$ là một môđun hữu hạn chiều trên $\mathfrak{sl}_2(K)$. Mở rộng các vô hướng lên một trường đóng đại số $\overline{K}$ chứa $K$. Mọi chứng minh của chương này đúng khi $\overline{K}$ thay cho $\mathbb{C}$. Vậy đa thức đặc trưng của $h$ chỉ có các nghiệm nguyên. Các nghiệm này nằm trong $K$, nên $h$ có một vectơ riêng trong chính $V$, và các chứng minh vẫn dùng được trên $K$, với @exr:sltw-c-scalar thay cho bổ đề Schur. Vậy $\mathfrak{sl}_2(\mathbb{R})$ có cùng các môđun bất khả quy $V(m)$, với các hệ số thực.

Lập luận này dùng các phần tử $e$, $h$, $f$ trong đại số trên $K$. Một đại số Lie thực có thể thiếu chúng dù nó trở thành $\mathfrak{sl}_2$ trên $\mathbb{C}$. Theo @prop:lalg-so4, $\mathfrak{so}_3(\mathbb{C}) \cong \mathfrak{sl}_2(\mathbb{C})$. Trong đại số thực $\mathfrak{so}_3(\mathbb{R})$, theo @prop:lalg-so3-cross, $\operatorname{ad} u$ với $u = \hat{\mathbf{u}}$ là ánh xạ $w \mapsto \mathbf{u} \times w$ của $\mathbb{R}^3$. Nếu $\mathbf{u} \times w = \mu w$ với $\mu$ thực và $w \ne 0$, thì
$$ \mu\, (w \cdot w) = (\mathbf{u} \times w) \cdot w = 0 , $$
nên $\mu = 0$. Không $\operatorname{ad} u$ nào có một trị riêng thực khác $0$. Trong một bộ ba sl2 $(x, t, y)$, được định nghĩa trên $\mathbb{R}$ bởi cùng các quy tắc @eq:sltw-triple, ánh xạ $\operatorname{ad} t$ có trị riêng $2$. Vậy $\mathfrak{so}_3(\mathbb{R})$ không chứa bộ ba sl2 nào, và không có chiếc thang nào gồm các vectơ riêng thực. Môđun phụ hợp $\mathbb{R}^3$ là bất khả quy: một môđun con với $w \ne 0$ chứa $w$ và mọi $\mathbf{u} \times w$, chúng lấp đầy mặt phẳng $w^\perp$, nên nó là $\mathbb{R}^3$. Nó chỉ trở thành $V(2)$ trên $\mathbb{C}$.

::: check chk:sltw-limits
1. Trong đặc số $5$, những hệ số nào trên chiếc thang của các đa thức bậc $5$ bằng $0$?
2. Môđun $M$ của @prop:sltw-infinite có bất khả quy với $\lambda = -2$ không? $c$ là vô hướng nào trên nó?
3. Tìm một vectơ nguyên thủy trong môđun $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{R}^3$ của $\mathfrak{so}_3(\mathbb{C})$, với $e' = L_1 + iL_2$ và $h' = 2iL_3$ như trong @prop:lalg-so4.
:::
