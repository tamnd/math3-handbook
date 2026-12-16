---
title: Bài tập
source: content/F2-logic/10-peano-arithmetic/exercises.md
source_hash: "d78f0b47"
translator: agent
reviewed_by: ""
---

::: exercise exr:pa-numerals {level=1}
Làm việc trong $\mathsf{Q}$ và nêu tên tiên đề ở mỗi bước.

1. Suy ra $\bar{2} + \bar{2} = \bar{4}$ và $\bar{2} \cdot \bar{2} = \bar{4}$.
2. Suy ra $\bar{1} \neq \bar{3}$.
3. Suy ra $\bar{1} < \bar{3}$, với một phần tử chứng $z$ cho Q8.
:::

::: exercise exr:pa-bounded {level=1}
1. Công thức nào trong các công thức sau là bị chặn? $\exists y < x \; (y \cdot y = x)$; $\forall y \, (y < x \to y + y < x + x)$; $\exists y < y \; (x = y)$; $\exists y \, (x < y)$.
2. Viết các công thức bị chặn nói rằng: $x$ chia hết $y$; $x$ là một số chính phương; $z$ là ước chung lớn nhất của $x$ và $y$.
3. Dùng @prop:pa-delta-zero-absolute để chỉ ra rằng $\mathsf{Q} \vdash \exists y < \bar{5} \; (y \cdot y = \bar{9})$.
:::

::: exercise exr:pa-periodic {level=1}
Tập con nào của $\mathbb{N}$ dưới đây tuần hoàn từ một điểm nào đó trở đi? Tập nào định nghĩa được trong $\mathfrak{N}_+$?

1. Các bội của $3$.
2. Các số có chữ số thập phân cuối cùng là $7$.
3. Các số nguyên tố.
4. $\{0, 1, 5\} \cup \{ n : n \geq 10 \}$.
5. Các lũy thừa của $2$.
:::

::: exercise exr:pa-successor {level=2}
1. Chứng minh $\mathsf{PA} \vdash S(x) \neq x$ bằng quy nạp theo $x$.
2. Chứng minh $\mathsf{PA} \vdash x + y = x \to y = 0$ và $\mathsf{PA} \vdash x + y = 0 \to (x = 0 \wedge y = 0)$.
3. Chỉ ra rằng $\mathsf{Q}$ không chứng minh được $x + y = x \to y = 0$.
:::

::: exercise exr:pa-q-model {level=2}
Cho $\mathfrak{M}$ là mô hình của $\mathsf{Q}$ trong @prop:pa-q-not-commutative.

1. Kiểm tra Q7 với $x = a$ và $y = 3$, và với $x = 2$ và $y = b$.
2. $\mathfrak{M}$ có thỏa $\forall x \, (0 + x = x)$ không? Nó có thỏa $\forall x \, \forall y \, (x \cdot y = y \cdot x)$ không?
3. Tìm một công thức $\varphi(x, y)$ sao cho $\mathfrak{M}$ không thỏa $\mathrm{I}_\varphi$.
:::

::: exercise exr:pa-sigma-one {level=2}
1. Cho $\sigma$ là câu $\Sigma_1$ $\exists x \, (x \cdot x = \bar{2} \cdot x + \bar{8})$. Chỉ ra rằng $\mathsf{Q} \vdash \sigma$, và cho phần tử chứng.
2. Câu $\exists x \, (S(x) = x)$ là $\Sigma_1$ và sai trong $\mathfrak{N}$. Chỉ ra rằng $\mathsf{Q}$ không chứng minh được phủ định của nó.
3. $\mathsf{PA}$ có chứng minh được phủ định đó không?
:::

::: exercise exr:pa-no-sup {level=2}
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$.

1. Chỉ ra rằng phần chuẩn không có cận trên nhỏ nhất trong $M$: mỗi cận trên không chuẩn $c$ có một cận trên nhỏ hơn.
2. Chỉ ra rằng tập các phần tử không chuẩn không có phần tử nhỏ nhất.
3. Tại sao phần 2 không mâu thuẫn với @prop:pa-least-number?
:::

::: exercise exr:pa-descending {level=2}
Cho $c$ là một phần tử không chuẩn của một mô hình của $\mathsf{PA}$.

1. Dựng một dãy $c = c_0 > c_1 > c_2 > \dots$ các phần tử không chuẩn, mỗi phần tử nằm trong một khối thấp hơn khối của phần tử trước.
2. Dựng một dãy $c < c_1' < c_2' < \dots$ các phần tử, mỗi phần tử nằm trong một khối cao hơn khối của phần tử trước.
3. Trong $\mathbb{N}$, mỗi dãy giảm ngặt đều hữu hạn. Phần nào của chứng minh sự kiện này không còn đúng trong $\mathfrak{M}$?
:::

::: exercise exr:pa-goodstein-hand {level=2}
1. Viết $35$ và $100$ theo cách viết cơ số $2$ di truyền.
2. Tính bốn số hạng đầu của dãy Goodstein bắt đầu từ $5$.
3. Chỉ ra rằng dãy bắt đầu từ $m$ thỏa $g_1 > g_0$ với mỗi $m \geq 4$.
:::

::: exercise exr:pa-compute {level=2 compute=true}
Dùng các hàm `Goodstein`, `Hereditary` và `Sat` của examples/F2/arith.

1. In ra các dãy bắt đầu từ $1$, $2$ và $3$ tới hết, và $20$ số hạng đầu của dãy bắt đầu từ $4$, mỗi số hạng kèm cách viết di truyền của nó trong cơ số hiện tại.
2. Từ bước nào trở đi dãy bắt đầu từ $4$ có một số hạng lớn hơn $10^4$? Lớn hơn $10^5$?
3. Dùng `Sat` để liệt kê các $x < 100$ thỏa $\forall y < x \; \forall z < x \; \neg (y \cdot z = x)$. Tại sao danh sách chứa $0$ và $1$?
:::

::: exercise exr:pa-arith-laws {level=3}
Chứng minh các phần còn lại của @prop:pa-add-commutative và @prop:pa-order trong $\mathsf{PA}$.

1. Luật giản ước: $x + z = y + z \to x = y$.
2. Các luật của phép nhân: $x \cdot (y + z) = x \cdot y + x \cdot z$, $0 \cdot x = 0$, $S(x) \cdot y = x \cdot y + y$, $x \cdot y = y \cdot x$ và $(x \cdot y) \cdot z = x \cdot (y \cdot z)$, theo một thứ tự trong đó mỗi bước dùng các bước trước.
3. Phần 5 của @prop:pa-order.
:::

::: exercise exr:pa-underspill {level=3}
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$, và cho $\varphi(x, \bar{b})$ là một công thức có tham số.

1. Chứng minh *nguyên lý tràn xuống*: nếu $\varphi$ đúng tại mỗi phần tử không chuẩn, thì có $n \in \mathbb{N}$ sao cho $\varphi$ đúng tại mỗi $a \geq \bar{n}$.
2. Chỉ ra rằng nếu $\varphi$ đúng tại những phần tử chuẩn lớn tùy ý, thì nó đúng tại một phần tử không chuẩn nào đó. Gợi ý: áp dụng nguyên lý tràn cho $\exists y \, (x \leq y \wedge \varphi(y, \bar{b}))$.
:::

::: exercise exr:pa-nonstandard-prime {level=3}
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$, và cho $\pi(x)$ là công thức bị chặn cho "$x$ là số nguyên tố" của @sec:pa-proves.

1. Chỉ ra rằng $\mathfrak{M} \models \exists p \, (\bar{n} < p \wedge \pi(p))$ với mỗi $n \in \mathbb{N}$.
2. Dùng @thm:pa-overspill để tìm một $p$ không chuẩn với $\mathfrak{M} \models \pi[p]$.
3. Chỉ ra rằng $p$ không có ước nào trong $\mathfrak{M}$ ngoài $1$ và $p$, và $p$ không chia hết cho bất kỳ $\bar{n}$ chuẩn nào với $n \geq 2$.
:::

::: exercise exr:pa-divisible-induction {level=3}
1. Chứng minh trong $\mathsf{PA}$, bằng quy nạp theo $x$, rằng $\forall x \, \exists y \, (y \neq 0 \wedge \forall z \, ((z \neq 0 \wedge z \leq x) \to \exists w \, (z \cdot w = y)))$.
2. Dùng phần 1 với một $x$ không chuẩn để cho một chứng minh thứ hai của @prop:pa-divisible-element, không dùng nguyên lý tràn.
3. Cho $d$ như trong @prop:pa-divisible-element. Chỉ ra rằng các phần tử $d + \bar{1}$, $2d + \bar{1}$, $3d + \bar{1}$ không có ước chuẩn nào ngoài $\bar{1}$.
:::

::: exercise exr:pa-order-only {level=3}
Thứ tự của một mô hình không chuẩn của $\operatorname{Th}(\mathbb{N}, <)$ không nhất thiết có kiểu của @thm:pa-order-type.

1. Dùng @exr:dfn-ehrenfeucht để chỉ ra rằng $\mathbb{N} + \mathbb{Z}$ là một mô hình của $\operatorname{Th}(\mathbb{N}, <)$ với đúng một khối không chuẩn.
2. Nêu các bước của chứng minh @thm:pa-order-type có dùng phép cộng, và cho biết bước nào trong số đó không đúng với $\mathbb{N} + \mathbb{Z}$.
3. $\mathbb{N} + \mathbb{Z} + \mathbb{Z}$ có cũng là một mô hình của $\operatorname{Th}(\mathbb{N}, <)$ không? Nêu lý do.
:::

::: exercise exr:pa-paris-harrington {level=4 source=paris1977}
[@paris1977] chứng minh rằng định lý Ramsey hữu hạn mạnh hơn của @sec:pa-independent không chứng minh được trong $\mathsf{PA}$. Hãy chứng minh nửa dễ: suy ra định lý mạnh hơn từ định lý Ramsey vô hạn bằng tính compact. Giả sử với một bộ $n$, $k$ và $m$ nào đó không có $N$ nào thỏa, và với mỗi $N$ lấy một cách tô màu xấu. Dùng @thm:lsk-compactness hoặc [[konig-lemma|bổ đề König]] để dựng một cách tô màu các tập con $n$ phần tử của $\mathbb{N}$ không có tập lớn nào cùng một màu.
:::

::: exercise exr:pa-kirby-paris {level=4 source=kirby1982}
[@kirby1982] chứng minh phần 2 của @thm:pa-goodstein. Hãy đọc chứng minh phần 1 với các số thứ tự nhỏ hơn $\varepsilon_0$, số thứ tự $\alpha$ nhỏ nhất với $\omega^{\alpha} = \alpha$. Viết ra số thứ tự cho mỗi số hạng trong năm số hạng đầu của dãy bắt đầu từ $4$, và chỉ ra rằng các số thứ tự giảm dần. Sau đó, theo bài báo, giải thích tại sao chứng minh không thể thực hiện trong $\mathsf{PA}$.
:::

::: exercise exr:pa-tennenbaum {level=4 source=kaye1991}
[@kaye1991] chứng minh @thm:pa-tennenbaum. Hãy theo chứng minh của nó cho phép cộng. Hai tập số tự nhiên $A$ và $B$ không có phần tử chung là *không tách được bằng tính toán* khi không có tập quyết định được nào chứa $A$ và rời $B$. Lấy hai tập như vậy, và dùng nguyên lý tràn để tìm một phần tử $c$ sao cho tập $C$ gồm các $n$ mà số nguyên tố thứ $n$ chia hết $c$ chứa $A$ và rời $B$. Chỉ ra rằng một chương trình cho $+^{\mathfrak{M}}$ sẽ quyết định được $C$.
:::
