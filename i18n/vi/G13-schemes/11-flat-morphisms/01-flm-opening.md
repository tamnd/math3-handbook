---
title: "Những họ nào là tốt"
source: content/G13-schemes/11-flat-morphisms/01-flm-opening.md
source_hash: "f21fe8a2"
translator: agent
reviewed_by: ""
---

## Hai họ các vành

Ta so sánh hai họ của @fig:flm-opening qua các vành hàm của chúng. Cho $k$ là một trường.

Họ các hypebol là cấu xạ $\mathbb{A}^2_k \to \mathbb{A}^1_k$, $(x, y) \mapsto xy$. Vành của nó là $B = k[x, y]$, một môđun trên $A = k[t]$ với $t = xy$. Theo @eq:flt-xy-basis, môđun này tự do, với cơ sở
$$ 1,\ x,\ x^2,\ \dots,\ y,\ y^2,\ \dots . $$ {#eq:flm-xy-basis}
Vành của thớ trên $t = c$ là $k[x, y]/(xy - c)$, và nó có cùng cơ sở ấy trên $k$. Điều này đúng với $c \neq 0$, khi thớ là một đường cong trơn, và với $c = 0$, khi thớ là hai đường thẳng. Một hàm trên một thớ là một tổng hữu hạn $\sum a_ix^i + \sum b_jy^j$. Nếu các $a_i$ và $b_j$ phụ thuộc vào $t$ thì đó là một hàm trên mọi thớ. Không có hàm nào xuất hiện hay biến mất tại $t = 0$.

Phép nổ có một bản đồ với các tọa độ $x$ và $u$ và ánh xạ $(x, u) \mapsto (x, xu)$ vào mặt phẳng. Vành $k[x, u]$ của nó là một môđun trên $k[x, y]$ với $y = xu$. Hai hàm $1$ và $u$ thỏa mãn hệ thức
$$ y \cdot 1 - x \cdot u = 0 . $$ {#eq:flm-blow-up-relation}
Trên một điểm $(a, b)$ với $a \neq 0$, hệ thức này nói rằng $u$ là hằng số $b/a$. Trên gốc tọa độ nó nói rằng $0 = 0$, và ở đó $u$ được tự do di chuyển trên một đường thẳng. Vậy thớ trên gốc tọa độ có nhiều hàm hơn các thớ lân cận: $1, u, u^2, \dots$ trở thành độc lập. Hệ thức này có các hệ số triệt tiêu tại gốc tọa độ, và nó không đến từ những hệ thức đơn giản hơn không có khuyết điểm ấy. Tiêu chuẩn phương trình (A7, @thm:flt-equational) nói rằng một môđun là phẳng khi và chỉ khi điều này không bao giờ xảy ra.

## Nhiều điểm hơn và ít điểm hơn

::: example ex:flm-small (Bốn họ nhỏ)
1. Cho $B = k[t, y]/(ty)$ trên $k[t]$. Thớ trên $t = c$ là $\operatorname{Spec} k[y]/(cy)$, một điểm khi $c \neq 0$ và một đường thẳng khi $c = 0$. Hàm $y$ là $0$ ở ngoài $t = 0$, và nó khác $0$ tại $t = 0$. Ta có $t \cdot y = 0$, nên $B$ có phần tử xoắn khác không và không phẳng.
2. Cho $B = k[t, x]/(x^2 - t)$. Với $c \neq 0$, thớ có hai điểm $\pm\sqrt{c}$, nếu đặc số khác $2$ và $c$ là một bình phương. Với $c = 0$, thớ có một điểm. Nhưng $B$ là tự do trên $k[t]$ với cơ sở $1, x$. Thớ trên $0$ là $\operatorname{Spec} k[x]/(x^2)$, một điểm với một vành có số chiều $2$. Vậy nó vẫn được tính là hai điểm.
3. Cho $B = \mathbb{Z}[1/2]$ trên $\mathbb{Z}$, như trong @ex:aff-half-fibres. Thớ trên mỗi số nguyên tố lẻ là một điểm, và thớ trên $2$ là rỗng. Vành $B$ là một địa phương hóa của $\mathbb{Z}$, nên nó phẳng (@prop:flt-limits).
4. Cho $B = \mathbb{Z}[x]/(6x)$. Trên các số nguyên tố $2$ và $3$, thớ là một đường thẳng, và nó là một điểm trên mọi điểm khác của $\operatorname{Spec}\mathbb{Z}$. Phần tử $x$ là một phần tử xoắn, và $B$ không phẳng.
:::

Một họ phẳng có thể mất điểm: trong ví dụ thứ ba, điểm $x = 1/2$ trên $p$ đi ra vô cực khi $p = 2$. Trong @sec:aff-fibres, số điểm, đếm kèm theo bậc, là hằng với một đại số tự do có hạng hữu hạn. Tính phẳng không cho điều này. Nó cấm việc có gì đó *xuất hiện* trên một điểm đặc biệt. Với một cấu xạ phẳng hữu hạn, không có gì có thể đi ra vô cực, và số điểm là hằng (@exr:flm-degree).

::: check chk:flm-opening
1. Viết $x^3y^2 + xy + y^4$ theo cơ sở @eq:flm-xy-basis với các hệ số trong $k[t]$.
2. Với những $c$ nào thì vành $k[x, y]/(xy - c)$ là một miền nguyên? Tính phẳng có thấy sự khác nhau đó không?
3. Vành $k[t, x]/(tx - 1)$ có phẳng trên $k[t]$ không? Những thớ nào là rỗng?
4. Tìm một phần tử xoắn khác không của $k[t, x]/(t^2x - t)$ trên $k[t]$.
:::
