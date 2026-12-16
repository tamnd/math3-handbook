---
title: Nguyên lý tràn
source: content/F2-logic/10-peano-arithmetic/05-pa-overspill.md
source_hash: "8974549d"
translator: agent
reviewed_by: ""
---

Trong một mô hình không chuẩn, phần chuẩn chứa $0$ và đóng với $S$, nhưng nó không phải là toàn bộ mô hình. Theo lược đồ quy nạp, không công thức nào định nghĩa được nó. Mục này biến nhận xét đó thành một công cụ để tìm các phần tử không chuẩn.

::: theorem thm:pa-overspill (Nguyên lý tràn)
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$, cho $\varphi(x, y_1, \dots, y_m)$ là một công thức, và cho $b_1, \dots, b_m \in M$. Nếu $\mathfrak{M} \models \varphi[\bar{n}^{\mathfrak{M}}, \bar{b}]$ với mỗi $n \in \mathbb{N}$, thì có một $c$ không chuẩn sao cho $\mathfrak{M} \models \varphi[a, \bar{b}]$ với mỗi $a \leq c$.
:::

::: proof
Cho $\psi(x)$ là $\forall z \, (z \leq x \to \varphi(z, \bar{b}))$, với các tham số $\bar{b}$. Mỗi phần tử chuẩn thỏa $\psi$, vì các phần tử nằm dưới nó đều chuẩn (@prop:pa-standard-initial). Nếu mỗi phần tử của $M$ đều thỏa $\psi$, thì bất kỳ $c$ không chuẩn nào cũng được. Ngược lại, theo nguyên lý số nhỏ nhất (@prop:pa-least-number), có một phần tử nhỏ nhất $e$ với $\neg \psi(e)$. Khi đó $e$ không chuẩn, và $e \neq 0$, nên $e = S(c)$ với một $c$ nào đó theo Q3. Phần tử $c$ cũng không chuẩn, vì $S$ biến phần tử chuẩn thành phần tử chuẩn. Và $\psi(c)$ đúng, vì $c < e$ và $e$ là nhỏ nhất. Vậy $\varphi$ đúng tại mỗi $a \leq c$.
:::

Tính chất này của các mô hình không chuẩn được gọi là **tràn**. Cái tên nói rằng công thức, đúng trên toàn bộ phần chuẩn, tràn sang phần không chuẩn. @fig:pa-overspill cho thấy hình ảnh này.

::: figure fig:pa-overspill {fig=f2-pa-overspill width=0.95}
Nguyên lý tràn. Công thức $\varphi$ đúng tại mỗi số chuẩn $0, 1, 2, \dots$, vẽ thành các điểm tô đặc. Trong một mô hình của $\mathsf{PA}$, nó không thể dừng đúng tại chỗ kết thúc của phần chuẩn, nên nó đúng trên một khoảng chạm tới một phần tử không chuẩn $c$.
:::

::: proposition prop:pa-standard-not-definable (Phần chuẩn không định nghĩa được)
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$. Phần chuẩn của $\mathfrak{M}$ không định nghĩa được trong $\mathfrak{M}$, kể cả khi có tham số. Tập các phần tử không chuẩn cũng vậy.
:::

::: proof
Nếu $\varphi(x, \bar{b})$ đúng tại đúng các phần tử chuẩn, thì theo @thm:pa-overspill nó sẽ đúng tại một phần tử không chuẩn nào đó. Nếu $\varphi(x, \bar{b})$ định nghĩa tập các phần tử không chuẩn, thì $\neg \varphi(x, \bar{b})$ sẽ định nghĩa phần chuẩn.
:::

Tập các phần tử không chuẩn khác rỗng và không có phần tử nhỏ nhất, theo @lem:pa-blocks. Điều này không mâu thuẫn với nguyên lý số nhỏ nhất, vì nguyên lý đó chỉ nói về các tập định nghĩa được. Tương tự, phần chuẩn bị chặn trên bởi mỗi phần tử không chuẩn, nhưng nó không có cận trên nhỏ nhất (@exr:pa-no-sup). @fig:pa-standard-cut cho thấy nhát cắt giữa phần chuẩn và phần còn lại.

::: figure fig:pa-standard-cut {fig=f2-pa-standard-cut width=0.95}
Phần chuẩn như một đoạn đầu. Các số $0, 1, 2, \dots$ đi tiếp không dừng ở bên trái. Ở bên phải, mỗi phần tử không chuẩn $c$ có một phần tử liền trước $c - 1$ cũng không chuẩn, nên không có phần tử đầu tiên sau nhát cắt, và không công thức nào đánh dấu được nó.
:::

## Tìm phần tử bằng nguyên lý tràn

Nguyên lý tràn biến một họ các sự kiện hữu hạn thành một phần tử không chuẩn. Các sự kiện hữu hạn thường là các câu $\Sigma_1$ đúng, chúng đúng trong mỗi mô hình của $\mathsf{PA}$ theo @prop:pa-delta-zero-absolute.

::: proposition prop:pa-divisible-element (Một phần tử chia hết cho mọi số chuẩn)
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$. Có một $d \in M$ không chuẩn sao cho $\bar{n}^{\mathfrak{M}}$ chia hết $d$ với mỗi $n \geq 1$.
:::

::: proof
Cho $\varphi(x)$ là công thức
$$ \exists y \, \bigl( y \neq 0 \wedge \forall z < S(x) \; (z \neq 0 \to \exists w < S(y) \; (z \cdot w = y)) \bigr) , $$
nói rằng có một $y \neq 0$ chia hết cho $1, 2, \dots, x$. Với mỗi $n \in \mathbb{N}$, câu $\varphi(\bar{n})$ đúng trong $\mathfrak{N}$, với $y = n!$. Nó là câu $\Sigma_1$, nên $\mathfrak{M} \models \varphi(\bar{n})$. Theo @thm:pa-overspill, $\mathfrak{M} \models \varphi[c]$ với một $c$ không chuẩn nào đó. Cho $d$ là một phần tử chứng cho $y$. Mỗi $\bar{n}$ chuẩn với $n \geq 1$ nằm dưới $c$, nên nó chia hết $d$. Và $d$ không chuẩn: nếu $d = \bar{m}^{\mathfrak{M}}$, thì $\overline{m + 1}$ chia hết $\bar{m}$ trong $\mathfrak{M}$, và theo @prop:pa-delta-zero-absolute, $m + 1$ chia hết $m \neq 0$ trong $\mathbb{N}$, điều này sai.
:::

Khi đó phần tử $d + \bar{1}$ không có ước chuẩn nào khác $\bar{1}$: nếu $\bar{n}$ với $n \geq 2$ chia hết cả $d$ và $d + \bar{1}$, thì nó chia hết $\bar{1}$. Vậy một mô hình không chuẩn có những số không chuẩn không có thừa số nguyên tố nhỏ. @exr:pa-nonstandard-prime tìm một số nguyên tố không chuẩn theo cùng cách đó.

::: check chk:pa-overspill
1. Cho $\mathfrak{M}$ không chuẩn, và cho $d \in M$ không chuẩn. Dùng nguyên lý tràn để chỉ ra rằng có một $c$ không chuẩn thỏa $c \cdot c < d$.
2. Tại sao cần $d \neq 0$ trong chứng minh của @prop:pa-divisible-element?
3. Tập các phần tử chẵn có định nghĩa được trong một mô hình không chuẩn không? Tập các phần tử chẵn chuẩn thì sao?
:::
