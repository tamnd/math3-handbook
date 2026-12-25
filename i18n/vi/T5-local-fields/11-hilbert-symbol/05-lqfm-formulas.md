---
title: "Các công thức"
source: content/T5-local-fields/11-hilbert-symbol/05-lqfm-formulas.md
source_hash: "b3aa1780"
translator: agent
reviewed_by: ""
---

Cho $q$ lẻ. Với một phần tử khả nghịch $u \in U_K$, ta cho $\left(\frac u\pi\right)$ bằng $1$ nếu lớp của $u$ trong $k$ là một bình phương, và bằng $-1$ nếu không. Với $K = \mathbb{Q}_p$ và một số nguyên $u$, đây là [[legendre-symbol|ký hiệu Legendre]] $\left(\frac up\right)$. Vì $k^{\times 2}$ có chỉ số $2$ trong $k^\times$ nên ký hiệu này có tính nhân theo $u$. Ngoài ra, $\left(\frac{-1}\pi\right) = (-1)^{(q - 1)/2}$, vì $k^\times$ là nhóm cyclic cấp $q - 1$.

Với một phần tử khả nghịch $u$ của $\mathbb{Z}_2$, ta gọi $e(u)$ và $o(u)$ là các lớp modulo $2$ của các số nguyên $2$-adic
$$ e(u) = \frac{u - 1}2 , \qquad o(u) = \frac{u^2 - 1}8 . $$ {#eq:lqfm-eo}
Chúng chỉ phụ thuộc vào $u$ modulo $8$:

| Lớp của $u$ modulo $8$ | $1$ | $3$ | $5$ | $7$ |
| --- | --- | --- | --- | --- |
| giá trị của $e(u)$ | $0$ | $1$ | $0$ | $1$ |
| giá trị của $o(u)$ | $0$ | $1$ | $1$ | $0$ |

Giá trị của $e$ bằng $0$ trên nhóm con $\{1, 5\}$ và bằng $1$ ở ngoài nhóm con đó. Giá trị của $o$ bằng $0$ trên nhóm con $\{1, 7\}$ và bằng $1$ ở ngoài nhóm con đó. Cả hai nhóm con đều có chỉ số $2$. Vậy modulo $2$, ta có $e(uw) = e(u) + e(w)$ và $o(uw) = o(u) + o(w)$.

::: theorem thm:lqfm-formulas (Các công thức cho ký hiệu Hilbert) {lean="none: chứng minh cần các lớp bình phương của một trường địa phương, mà thư viện này chưa phát biểu"}
1. Cho $K$ là một trường địa phương mà trường thặng dư có số phần tử $q$ lẻ. Cho $a = \pi^\alpha u$ và $b = \pi^\beta w$ với $\alpha, \beta \in \mathbb{Z}$ và các phần tử khả nghịch $u, w$. Khi đó
$$ (a, b) = (-1)^{\alpha\beta\frac{q - 1}2} \left( \frac u\pi \right)^\beta \left( \frac w\pi \right)^\alpha . $$ {#eq:lqfm-odd}
2. Cho $K = \mathbb{Q}_2$, và cho $a = 2^\alpha u$ và $b = 2^\beta w$ với các phần tử khả nghịch $u, w \in \mathbb{Z}_2^\times$. Khi đó
$$ (a, b) = (-1)^{e(u)e(w) + \alpha\,o(w) + \beta\,o(u)} . $$ {#eq:lqfm-two}
:::

::: proof
Theo @thm:lqfm-symbol, chỉ cần biết ký hiệu trên các phần tử sinh của $K^\times/K^{\times 2}$.

*Khi $q$ lẻ.* Ta cần ba giá trị.

- Ta có $(u, w) = 1$, vì $\langle u, w, -1 \rangle$ là một dạng khả nghịch hạng $3$, và nó đẳng hướng theo @prop:lqfm-unimodular.
- Ta có $(\pi, w) = \left(\frac w\pi\right)$. Nếu $w$ là một bình phương thì cả hai đều bằng $1$. Nếu không, giả sử $\pi x^2 + wy^2 = z^2$ với một bộ nguyên thủy $(x, y, z)$. Khi đó $z^2 \equiv wy^2 \pmod \pi$ kéo theo $\pi \mid y$ và $\pi \mid z$. Do đó $\pi^2 \mid \pi x^2$ và $\pi \mid x$, mâu thuẫn. Vậy $(\pi, w) = -1$.
- Ta có $(\pi, \pi) = (\pi, -1) = \left(\frac{-1}\pi\right) = (-1)^{(q - 1)/2}$ theo @eq:lqfm-rules.

Bây giờ $(\pi^\alpha u, \pi^\beta w) = (\pi, \pi)^{\alpha\beta}(u, \pi)^\beta(\pi, w)^\alpha(u, w)$. Đây chính là @eq:lqfm-odd.

*Số nguyên tố $2$.* Các phần tử khả nghịch modulo bình phương được sinh bởi $-1$ và $5$. Trường $\mathbb{Q}_2(\sqrt5)$ không phân nhánh, nên theo @prop:lunr-norm-units ta có $(5, w) = 1$ với mỗi phần tử khả nghịch $w$, và $(5, 2) = -1$. Tiếp theo, $(-1, -1) = -1$, vì $x^2 + y^2 + z^2$ không đẳng hướng trên $\mathbb{Q}_2$ (@sec:lqfm-opening). Hơn nữa $(2, -1) = 1$, vì $2 \cdot 1^2 - 1 \cdot 1^2 = 1^2$. Vậy $(2, 2) = (2, -1) = 1$.

Mỗi phần tử khả nghịch $u$ bằng $(-1)^{e(u)}5^j$ nhân với một bình phương, với một $j$ nào đó. Vậy $(u, w) = (-1, -1)^{e(u)e(w)} = (-1)^{e(u)e(w)}$. Các ánh xạ $w \mapsto (2, w)$ và $w \mapsto (-1)^{o(w)}$ là các đồng cấu. Cả hai đều có giá trị $1$ tại $-1$ và giá trị $-1$ tại $5$, nên chúng bằng nhau. Bây giờ $(2^\alpha u, 2^\beta w) = (2, 2)^{\alpha\beta}(2, w)^\alpha(u, 2)^\beta(u, w)$ chính là @eq:lqfm-two.
:::

::: example ex:lqfm-three-minus-one (Các ký hiệu $(3, -1)_v$)
Đây là các dấu trong @sec:lqfm-opening.

- Với $v = 2$: cả hai số đều khả nghịch và $e(3) = e(-1) = 1$. Vậy $(3, -1)_2 = -1$.
- Với $v = 3$: ở đây $3 = 3^1 \cdot 1$ và $-1$ khả nghịch. Vậy $(3, -1)_3 = \left(\frac{-1}3\right) = -1$.
- Với $v = \infty$: số $3$ dương. Vậy $(3, -1)_\infty = 1$.
- Với $v = p > 3$: cả hai số đều khả nghịch. Vậy $(3, -1)_p = 1$.
:::

::: example ex:lqfm-ternary-signs (Một đường cônic với các số lớn hơn)
Phương trình $3x^2 + 5y^2 = 7z^2$ có nghiệm ở đâu? Theo @eq:lqfm-ternary với $c = -7$, dấu tại $v$ là $(21, 35)_v$. Chỉ có $2, 3, 5, 7$ và $\infty$ có thể là chỗ xấu.

- Với $v = \infty$: cả hai số đều dương, nên dấu là $1$.
- Với $v = 2$: ta có $e(21) = 0$, và cả hai số đều khả nghịch, nên dấu là $1$.
- Với $v = 3$: ta có $21 = 3 \cdot 7$, và $35 \equiv 2$ không phải là một bình phương modulo $3$. Dấu là $-1$.
- Với $v = 5$: ta có $35 = 5 \cdot 7$, và $21 \equiv 1$ là một bình phương modulo $5$. Dấu là $1$.
- Với $v = 7$: ta có $21 = 7 \cdot 3$ và $35 = 7 \cdot 5$. Công thức cho $(-1)^{3}\left(\frac37\right)\left(\frac57\right) = -(-1)(-1) = -1$.

Vậy các chỗ xấu là $3$ và $7$. Trong T2, thuật toán của Legendre đã cho cùng danh sách này (@alg:padl-legendre).
:::

## Các bảng

Với mỗi $p$, ký hiệu là một bảng hữu hạn trên các lớp bình phương. @fig:lqfm-table cho bảng này với $p = 2$, $3$ và $5$.

::: figure fig:lqfm-table {fig=t5-lqfm-table width=1.0}
Ký hiệu Hilbert trên các lớp bình phương của $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$. Một ô được tô đậm là giá trị $-1$, và một ô trống là giá trị $1$. Các bảng đều đối xứng. Hàng đầu tiên để trống, còn trong mỗi hàng khác có đúng một nửa số ô được tô đậm.
:::

::: example ex:lqfm-table (Cách đọc bảng cho $\mathbb{Q}_2$)
Bốn hàng và bốn cột đầu tiên là các lớp $1, 3, 5, 7$ của các phần tử khả nghịch. Trong khối này chỉ có $e$ đóng vai trò, nên $(u, w) = -1$ khi và chỉ khi $u$ và $w$ đều bằng $3$ modulo $4$. Hàng của lớp $5$ có $-1$ đúng ở các cột có định giá lẻ. Trong hàng của $2$, các ô được tô đậm nằm ở $3$, $5$, $6 = 2 \cdot 3$ và $10 = 2 \cdot 5$.

Đường chéo không để trống. Ta có $(a, a) = (a, -1)$, và giá trị này là $-1$ với $a = 3, 7, 6, 14$. Với $p = 3$, các lớp là $1$, $-1$, $3$ và $-3$, và $(3, 3) = (3, -1) = -1$. Với $p = 5$, số $-1$ là một bình phương, và đường chéo để trống.
:::

::: pitfall pit:lqfm-diagonal (Ký hiệu của một số với chính nó)
Ký hiệu $(a, a)$ không nhất thiết bằng $1$. Các quy tắc đúng là $(a, -a) = 1$ và $(a, a) = (a, -1)$. Phương trình $z^2 = ax^2 + ay^2$ có nghiệm khi và chỉ khi $a$ là một chuẩn từ $K(\sqrt{-1})$, tức là khi $a$ là tổng của hai bình phương trong $K$.
:::

## Một chứng minh chỉ dùng các bình phương

Đối với $\mathbb{Q}_p$, ta không cần định lý của Chương 7. Có thể tìm ra các công thức từ các bình phương, và chúng cho thấy rằng ký hiệu có tính nhân.

::: proposition prop:lqfm-direct (Một chứng minh trực tiếp cho $\mathbb{Q}_p$) {lean="none: chứng minh cần các dạng đơn vị và các bình phương của số p-adic, mà thư viện này chưa phát biểu"}
Xét công thức @eq:lqfm-odd cho một trường địa phương với $q$ lẻ và công thức @eq:lqfm-two cho $\mathbb{Q}_2$. Chúng suy ra từ @prop:lqfm-norm, @prop:lqfm-unimodular và mô tả các bình phương. Đối với $\mathbb{Q}_p$, mô tả này là @prop:padl-squares. Từ các công thức đó suy ra phát biểu của @thm:lqfm-symbol cho các trường này.
:::

::: proof
*Kế hoạch.* Bây giờ ta không dùng tính nhân của ký hiệu. Ta chỉ dùng việc $N_a$ là một nhóm, điều này đúng trên mọi trường, và các quy tắc @eq:lqfm-rules, là hệ quả của điều đó. Cả hai vế của các công thức chỉ phụ thuộc vào $\alpha$ và $\beta$ modulo $2$, nên ta lấy $\alpha, \beta \in \{0, 1\}$.

*Khi $q$ lẻ.* Trường hợp $\alpha = \beta = 0$ là dạng khả nghịch $\langle u, w, -1 \rangle$. Lập luận cho $(\pi, w)$ trong chứng minh trước dùng được với mọi phần tử đơn trị hóa, kể cả $\pi u$. Vậy $(\pi u, w) = \left(\frac w\pi\right)$, và đây là trường hợp $\alpha = 1$, $\beta = 0$. Với $\alpha = \beta = 1$, quy tắc $(a, b) = (a, -ab)$ cho $(\pi u, \pi w) = (\pi u, -\pi^2uw) = (\pi u, -uw) = \left( \frac{-uw}\pi \right)$, và đây là vế phải của @eq:lqfm-odd.

*Số nguyên tố $2$, hai phần tử khả nghịch.* Nếu $u \equiv 1 \pmod 8$ thì $u$ là một bình phương và $(u, w) = 1$. Nếu $u \equiv 5 \pmod 8$ thì $u + 4w \equiv 1 \pmod 8$ là một bình phương. Vậy $z^2 = ux^2 + wy^2$ có một nghiệm với $x = 1$, $y = 2$, và $(u, w) = 1$. Do tính đối xứng, ta có $(u, w) = 1$ nếu một trong hai phần tử bằng $1$ modulo $4$. Nếu cả hai bằng $3$ modulo $4$ thì một nghiệm nguyên thủy thỏa mãn $x^2 + y^2 + z^2 \equiv 0 \pmod 4$, và điều này không thể xảy ra. Vậy $(u, w) = (-1)^{e(u)e(w)}$.

*Số nguyên tố $2$, ký hiệu $(2, w)$.* Giả sử $z^2 = 2x^2 + wy^2$ với một bộ nguyên thủy $(x, y, z)$. Nếu $y$ hoặc $z$ chẵn thì số kia cũng chẵn, $2x^2$ chia hết cho $4$, và $x$ chẵn. Vậy $y$ và $z$ lẻ, và $1 \equiv 2x^2 + w \pmod 8$. Vì $2x^2$ bằng $0$ hoặc $2$ modulo $8$ nên ta được $w \equiv \pm1 \pmod 8$. Ngược lại, giả sử $w \equiv \pm1 \pmod 8$. Khi đó $w$ hoặc $2 + w$ bằng $1$ modulo $8$, nên nó là một bình phương, và có một nghiệm. Vậy $(2, w) = (-1)^{o(w)}$.

*Số nguyên tố $2$, ký hiệu $(2u, w)$.* Nếu $(u, w) = 1$ hoặc $(2, w) = 1$ thì một trong hai số $u$ và $2$ thuộc nhóm $N_w$. Vậy $2u \in N_w$ khi và chỉ khi số kia thuộc $N_w$, và $(2u, w) = (2, w)(u, w)$. Trường hợp cuối cùng là $(u, w) = (2, w) = -1$. Khi đó $w \equiv 3 \pmod 4$ và $w \not\equiv \pm1 \pmod 8$, nên $w \equiv 3 \pmod 8$. Ngoài ra, $u$ bằng $3$ hoặc $7$ modulo $8$. Ta có thể lấy $w = 3$, và $u = 3$ hoặc $u = -1$. Các đẳng thức $6 + 3 = 3^2$ và $-2 + 3 = 1^2$ chứng tỏ rằng $(2u, w) = 1$. Vậy trong mọi trường hợp, ta có $(2u, w) = (-1)^{e(u)e(w) + o(w)}$.

*Số nguyên tố $2$, ký hiệu $(2u, 2w)$.* Như ở trên, ta có $(2u, 2w) = (2u, -4uw) = (2u, -uw)$. Số mũ là $e(u)e(-uw) + o(-uw)$. Ở đây $e(-uw) = 1 + e(u) + e(w)$, và $e(u)^2 = e(u)$. Vậy modulo $2$, số hạng thứ nhất là $e(u)e(w)$. Số hạng thứ hai là $o(u) + o(w)$, vì $o(-1) = 0$. Đây chính là @eq:lqfm-two.

*Định lý.* Ký hiệu Legendre có tính nhân, còn $e$ và $o$ có tính cộng. Vậy cả hai công thức đều có tính nhân theo $a$ và theo $b$. Giả sử $a$ không phải là một bình phương, với $\alpha \in \{0, 1\}$. Với $q$ lẻ, ta lấy một phần tử khả nghịch $\eta$ có lớp trong $k$ không phải là một bình phương. Khi đó $(\pi u, \eta) = -1$, và $(u, \pi) = -1$ nếu $u$ không phải là một bình phương. Với $\mathbb{Q}_2$, ta có $(2u, 5) = -1$, $(5, 2) = -1$, và $(u, -1) = -1$ với $u \equiv 3 \pmod 4$.
:::

Vậy đối với $\mathbb{Q}_p$, các Mục 6 và 7 chỉ cần Chương 3 và các bình phương. Đối với một mở rộng hữu hạn của $\mathbb{Q}_2$, không có công thức nào ngắn gọn như vậy. Ở đó, ta tính ký hiệu từ các quy tắc của nó, như trong @exr:lqfm-gaussian cho trường $\mathbb{Q}_2(i)$.

::: check chk:lqfm-formulas
1. Tính $(2, 5)$, $(6, 10)$ và $(-1, 15)$ trên $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$.
2. Với những số nguyên tố lẻ $p$ nào thì $(p, p)_p = 1$? Với các số nguyên tố này, $(p, p)_2$ bằng bao nhiêu?
3. Tìm mọi chỗ xấu của $x^2 + 2y^2 = 5z^2$.
:::
