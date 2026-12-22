---
title: "Một chiếc thang gồm các đơn thức"
source: content/A9-lie-algebras/02-sl2-representations/01-sltw-opening.md
source_hash: "0936f408"
translator: agent
reviewed_by: ""
---

## Ba toán tử trên các đa thức

Trong chương này $\mathfrak{sl}_2$ là đại số Lie $\mathfrak{sl}_2(\mathbb{C})$ với cơ sở $e, h, f$ của @eq:lalg-efh và các móc @eq:lalg-sl2-table, trừ khi một mục nêu một trường khác. Trên các đa thức theo $x$ và $y$ với hệ số phức, đặt
$$ e = x \frac{\partial}{\partial y}, \qquad h = x \frac{\partial}{\partial x} - y \frac{\partial}{\partial y}, \qquad f = y \frac{\partial}{\partial x} . $$ {#eq:sltw-operators}

Mỗi toán tử là một phép suy dẫn: nó tuân theo quy tắc tích $D(pq) = D(p)q + pD(q)$. Hoán tử của hai phép suy dẫn là một phép suy dẫn, vì các số hạng chéo triệt tiêu trong $D_1(D_2(pq)) - D_2(D_1(pq))$. Vậy các hoán tử được xác định bởi giá trị của chúng tại $x$ và $y$. Ta có
$$ e x = 0, \quad e y = x, \qquad h x = x, \quad h y = -y, \qquad f x = y, \quad f y = 0 . $$ {#eq:sltw-on-xy}
Khi đó $(ef - fe)x = ey = x$ và $(ef - fe)y = -fx = -y$, nên $[e, f] = h$. Tương tự, $(he - eh)x = 0$ và $(he - eh)y = x + x = 2x$, nên $[h, e] = 2e$. Cuối cùng, $(hf - fh)x = -y - y = -2y$ và $(hf - fh)y = 0$, nên $[h, f] = -2f$. Đây là các móc của $\mathfrak{sl}_2$, nên các đa thức tạo thành một [[lie-module|môđun Lie]] của $\mathfrak{sl}_2$.

Ba toán tử giữ nguyên bậc. Vậy với mỗi $m \ge 0$ các đa thức thuần nhất bậc $m$, cùng với đa thức không, tạo thành một môđun con. Nó có cơ sở $x^m, x^{m-1}y, \dots, y^m$ và số chiều $m + 1$. Với $m = 1$ nó là môđun tự nhiên $\mathbb{C}^2$, với $x = \mathbf{e}_1$ và $y = \mathbf{e}_2$.

## Lên và xuống chiếc thang

Trên một đơn thức,
$$ \begin{aligned} h(x^{m-i}y^i) &= (m - 2i)\, x^{m-i}y^i, \\ e(x^{m-i}y^i) &= i\, x^{m-i+1}y^{i-1}, \\ f(x^{m-i}y^i) &= (m - i)\, x^{m-i-1}y^{i+1} . \end{aligned} $$ {#eq:sltw-on-monomials}
Vậy các đơn thức là các [[eigenvector|vectơ riêng]] của $h$, với các trị riêng $m, m - 2, \dots, -m$. Toán tử $e$ đi lên một bước, về phía $x^m$, và $f$ đi xuống một bước, về phía $y^m$.

::: example ex:sltw-cubics (Các đa thức bậc 3)
Với $m = 3$ chiếc thang là $x^3$, $x^2y$, $xy^2$, $y^3$, với các trị riêng $3, 1, -1, -3$, như trong @fig:sltw-opening.

Môđun này bất khả quy. Lấy một đa thức khác không trong một môđun con, chẳng hạn $p = x^2y + 5xy^2$. Khi đó $e(p) = x^3 + 10x^2y$ và $e^2(p) = 10x^3$. Vậy $x^3$ nằm trong môđun con, và áp dụng $f$ ba lần cho $3x^2y$, $6xy^2$ và $6y^3$. Vậy môđun con chứa cả cơ sở.
:::

Các bước ấy dùng được cho mọi $p \ne 0$ và mọi bậc, vì các hệ số của @eq:sltw-on-monomials ở bên trong chiếc thang đều khác $0$.

Vậy $\mathfrak{sl}_2$ có một môđun bất khả quy với mỗi số chiều $m + 1 \ge 1$. Đó có phải là mọi môđun bất khả quy hữu hạn chiều trên $\mathbb{C}$ không? Mục 2.3 trả lời là có. Chứng minh tìm, trong một môđun chưa biết, vectơ đóng vai trò của $x^m$, rồi dựng lại chiếc thang từ vectơ đó.

::: check chk:sltw-opening
1. Tính $e$, $h$ và $f$ của $x^4y$.
2. Những đa thức bậc $3$ nào bị $e$ đưa đến $0$?
3. Không gian sinh bởi mọi đa thức có bậc không quá $3$ có phải là một môđun bất khả quy không?
:::
