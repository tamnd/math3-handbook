---
title: "Các lực lượng khác và các tiên đề mạnh hơn"
source: content/F9-forcing/09-martins-axiom/08-itma-characteristics.md
source_hash: "c6244da6"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi về các số thực hỏi lực lượng nhỏ nhất của một tập số thực có một tính chất nào đó. Câu trả lời là một bản số không đếm được không vượt quá $2^{\aleph_0}$. Ta xét bốn số như vậy, rồi xét hai tiên đề mạnh hơn $\mathrm{MA}(\aleph_1)$.

## Bốn bản số

Với $f, g \in \omega^\omega$, ta viết $f \le^* g$ nếu $f(n) \le g(n)$ với mọi $n$, trừ một số hữu hạn $n$. Với $A, B \subseteq \omega$, ta viết $A \subseteq^* B$ nếu $A \setminus B$ hữu hạn. Cả hai quan hệ đều bắc cầu.

::: definition def:itma-characteristics (Bốn đặc trưng)
1. Một tập $F \subseteq \omega^\omega$ là *bị chặn* nếu có một $g \in \omega^\omega$ với $f \le^* g$ với mọi $f \in F$. **Số chặn** (bounding number) $\mathfrak{b}$ là lực lượng nhỏ nhất của một tập $F \subseteq \omega^\omega$ không bị chặn.
2. Một tập $F \subseteq \omega^\omega$ là *tập trội* nếu với mỗi $g \in \omega^\omega$, có một $f \in F$ với $g \le^* f$. **Số trội** (dominating number) $\mathfrak{d}$ là lực lượng nhỏ nhất của một tập trội.
3. Một họ $\mathcal{F}$ các tập con của $\omega$ có *tính chất giao hữu hạn mạnh* nếu giao của hữu hạn phần tử bất kỳ của họ là vô hạn. Một *giả giao* của $\mathcal{F}$ là một tập vô hạn $A \subseteq \omega$ với $A \subseteq^* B$ với mỗi $B \in \mathcal{F}$. *Số giả giao* $\mathfrak{p}$ là lực lượng nhỏ nhất của một họ có tính chất giao hữu hạn mạnh mà không có giả giao.
4. Một *tháp* là một dãy $(A_\alpha)_{\alpha < \lambda}$ gồm các tập con vô hạn của $\omega$ với $A_\beta \subseteq^* A_\alpha$ với $\alpha < \beta < \lambda$, mà không có giả giao. *Số tháp* $\mathfrak{t}$ là độ dài nhỏ nhất $\lambda$ của một tháp. Đây là một bản số, vì một phần đồng cuối của một tháp cũng là một tháp.

Một bản số thuộc loại này được gọi là một **đặc trưng bản số của continuum**: đó là lực lượng nhỏ nhất của một họ các số thực, hoặc các tập số thực, có một tính chất nào đó mà không họ đếm được nào có.
:::

::: theorem thm:itma-inequalities (Thứ tự của bốn bản số)
$$ \aleph_1 \le \mathfrak{p} \le \mathfrak{t} \le \mathfrak{b} \le \mathfrak{d} \le 2^{\aleph_0} . $$ {#eq:itma-inequalities}
:::

::: proof
*$\aleph_1 \le \mathfrak{p}$.* Cho $B_0, B_1, \dots$ là một dãy các tập có tính chất giao hữu hạn mạnh. Chọn $k_0 < k_1 < \dots$ với $k_n \in B_0 \cap \dots \cap B_n$. Khi đó $\{k_n : n \in \omega\}$ là một giả giao, vì $k_n \in B_m$ với mọi $n \ge m$.

*$\mathfrak{p} \le \mathfrak{t}$.* Cho $(A_\alpha)_{\alpha < \mathfrak{t}}$ là một tháp. Cho $\alpha_1 < \dots < \alpha_m$. Khi đó $A_{\alpha_m}$ vô hạn, và tập này nằm trong mỗi $A_{\alpha_i}$ nếu bỏ đi một tập hữu hạn. Vậy giao của các $A_{\alpha_i}$ là vô hạn. Họ $\{A_\alpha : \alpha < \mathfrak{t}\}$ có tính chất giao hữu hạn mạnh và không có giả giao. Vậy họ này có ít nhất $\mathfrak{p}$ phần tử.

*$\mathfrak{t} \le \mathfrak{b}$.* Phần này cũng chỉ ra rằng có một tháp. Cho $\{f_\alpha : \alpha < \mathfrak{b}\}$ là một tập không bị chặn. Ta có thể thay mỗi $f_\alpha$ bằng một hàm lớn hơn, nên có thể giả sử rằng mỗi $f_\alpha$ tăng ngặt. Bằng đệ quy, ta thử chọn các tập vô hạn $A_\alpha \subseteq \omega$ với $\alpha \le \mathfrak{b}$, sao cho $A_\beta \subseteq^* A_\alpha$ với $\alpha < \beta$. Đặt $A_0 = \omega$. Với $A_\alpha$ cho trước, chọn một tập vô hạn $A_{\alpha + 1} \subseteq A_\alpha$ với
$$ f_\alpha(a) < a' \quad \text{với mọi phần tử liên tiếp } a < a' \text{ của } A_{\alpha + 1} . $$ {#eq:itma-gaps}
Ta làm được như vậy: sau $a$, lấy một phần tử của $A_\alpha$ lớn hơn $a$ và $f_\alpha(a)$. Với một số thứ tự giới hạn $\alpha$, cho $A_\alpha$ là một giả giao của $\{A_\beta : \beta < \alpha\}$, nếu có. Nếu không có, thì $(A_\beta)_{\beta < \alpha}$ là một tháp có độ dài $\alpha \le \mathfrak{b}$, và ta đã xong.

Giả sử phép đệ quy không bao giờ dừng. Đặt $A = A_{\mathfrak{b}}$, và cho $g(n)$ là phần tử thứ hai của $A$ trong số các phần tử lớn hơn $n$. Cho $\alpha < \mathfrak{b}$. Vì $A \subseteq^* A_{\alpha + 1}$, với mọi $n$ đủ lớn, các phần tử của $A$ lớn hơn $n$ đều thuộc $A_{\alpha + 1}$. Cho $a < g(n)$ là hai phần tử đầu tiên trong số đó, và cho $a'$ là phần tử của $A_{\alpha + 1}$ đứng ngay sau $a$. Khi đó
$$ f_\alpha(n) \le f_\alpha(a) < a' \le g(n) . $$
Vậy $f_\alpha \le^* g$ với mọi $\alpha < \mathfrak{b}$. Nhưng tập các $f_\alpha$ không bị chặn. Đây là một mâu thuẫn.

*$\mathfrak{b} \le \mathfrak{d}$.* Một tập trội $F$ không bị chặn. Thật vậy, giả sử $f \le^* g$ với mọi $f \in F$. Có một $f \in F$ với $g + 1 \le^* f$. Vậy $g(n) + 1 \le f(n) \le g(n)$ với một $n$ nào đó, và điều đó sai.

*$\mathfrak{d} \le 2^{\aleph_0}$.* Tập $\omega^\omega$ là một tập trội.
:::

@fig:itma-inequalities cho thấy thứ tự này. Khi có CH, cả năm dấu $\le$ đều là dấu bằng. Khi có MA, bốn dấu cuối là dấu bằng.

::: proposition prop:itma-ma-characteristics (Bốn bản số khi có MA)
Từ $\mathrm{MA}(\kappa)$ suy ra $\kappa < \mathfrak{p}$. Vậy khi có $\mathrm{MA}$, ta có $\mathfrak{p} = \mathfrak{t} = \mathfrak{b} = \mathfrak{d} = 2^{\aleph_0}$.
:::

::: proof
Cho $\mathcal{F}$ là một họ gồm không quá $\kappa$ tập và có tính chất giao hữu hạn mạnh. Một điều kiện là một cặp $(s, E)$ gồm một tập hữu hạn $s \subseteq \omega$ và một tập hữu hạn $E \subseteq \mathcal{F}$. Đặt $(s', E') \le (s, E)$ nếu $s \subseteq s'$, $E \subseteq E'$, và $s' \setminus s \subseteq B$ với mỗi $B \in E$. Các điều kiện có cùng $s$ thì tương thích, nên poset có ccc. Với $B \in \mathcal{F}$, tập các điều kiện với $B \in E$ là trù mật. Với $n \in \omega$, tập các điều kiện mà $s$ có ít nhất $n$ phần tử là trù mật, vì giao của các phần tử của $E$ là vô hạn. Một bộ lọc gặp các tập này cho một tập vô hạn $A$, là hợp của mọi $s$. Nếu $(s, E)$ thuộc bộ lọc và $B \in E$, thì $A \setminus s \subseteq B$. Vậy $A$ là một giả giao của $\mathcal{F}$.
:::

::: figure fig:itma-inequalities {fig=f9-itma-inequalities width=0.95}
Thứ tự của các bản số. Một mũi tên có nghĩa là $\le$. Dấu giữa $\mathfrak{p}$ và $\mathfrak{t}$ thay cho một định lý của Malliaris và Shelah: hai số này bằng nhau.
:::

## Ba mô hình

Với mô hình Cohen, ta cần thêm một kết quả.

::: proposition prop:itma-suslin-stays (Một cây Suslin vẫn còn là cây Suslin)
Cho $T \in M$ là một cây Suslin chuẩn tắc trong $M$, và cho $\mathbb{P} \in M$ có tính chất Knaster trong $M$. Nếu $G$ generic trên $\mathbb{P}$ đối với $M$, thì $T$ là một cây Suslin trong $M[G]$.
:::

::: proof
Poset này có ccc, nên $\omega_1$ là như nhau trong cả hai mô hình, và $T$ vẫn có chiều cao $\omega_1$. Theo @lem:gchl-chain-antichain, chỉ cần chỉ ra rằng $T$ không có phản xích không đếm được trong $M[G]$. Giả sử có một phản xích như vậy. Khi đó có một tên $\tau$ và một $p \in G$ cưỡng bức rằng $\tau$ là một hàm đơn ánh từ $\omega_1$ lên một phản xích của $T$. Trong $M$, với mỗi $\alpha < \omega_1$, chọn một điều kiện $p_\alpha \le p$ và một đỉnh $t_\alpha$ với $p_\alpha \Vdash \tau(\check{\alpha}) = \check{t}_\alpha$. Theo tính chất Knaster, có một tập không đếm được $K \subseteq \omega_1$ trong $M$ sao cho các $p_\alpha$ với $\alpha \in K$ đôi một tương thích. Với $\alpha \ne \beta$ trong $K$, một mở rộng chung của $p_\alpha$ và $p_\beta$ cưỡng bức rằng $t_\alpha$ và $t_\beta$ là hai đỉnh khác nhau của một phản xích. Vậy hai đỉnh này không so sánh được. Do đó $\{t_\alpha : \alpha \in K\}$ là một phản xích không đếm được trong $M$. Điều đó trái với cách chọn $T$.
:::

::: example ex:itma-models (Một bảng các mô hình)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC và $\mathbf{V} = \mathbf{L}$. Hàng thứ nhất của bảng nói về $M$. Hàng thứ hai nói về $M[G]$ với một $G$ generic trên $\operatorname{Fn}(\omega_2 \times \omega, 2)^M$. Hàng thứ ba nói về mô hình của @thm:itma-solovay-tennenbaum với $\kappa = \omega_2^M$.

| Mô hình | $2^{\aleph_0}$ | CH | ◊ | SH | $2^{\aleph_1}$ | $\mathfrak{b}$ |
|---|---|---|---|---|---|---|
| $\mathbf{V} = \mathbf{L}$ | $\aleph_1$ | đúng | đúng | sai | $\aleph_2$ | $\aleph_1$ |
| Mô hình Cohen | $\aleph_2$ | sai | sai | sai | $\aleph_2$ | $\aleph_1$ |
| $\mathrm{MA}$ và $2^{\aleph_0} = \aleph_2$ | $\aleph_2$ | sai | sai | đúng | $\aleph_2$ | $\aleph_2$ |

*Hàng thứ nhất.* GCH và ◊ đúng (@thm:gchl-gch, @thm:gchl-diamond), và có một đường thẳng Suslin (@cor:gchl-suslin-in-l). Khi có CH, ta có $\mathfrak{b} = \aleph_1$.

*Hàng thứ hai.* Ta có $2^{\aleph_0} = \aleph_2$ theo @thm:cnch-continuum. Vì từ ◊ suy ra CH (@prop:gchl-diamond-ch), ◊ sai. Poset này có tính chất Knaster (@prop:pcar-knaster), và $M$ có một cây Suslin chuẩn tắc. Vậy SH sai theo @prop:itma-suslin-stays. Theo @prop:pcar-power-bound, $2^{\aleph_1}$ không vượt quá $\aleph_2^{\aleph_1}$ của $M$, tức là $\aleph_2$. Với $\mathfrak{b}$, xét $\omega_1$ hàng đầu tiên $g_\alpha$ của hàm generic (@lem:cnch-rows), và cho $f_\alpha(n)$ là vị trí của số một thứ $n$ trong hàng $g_\alpha$. Ta khẳng định rằng tập các $f_\alpha$ này không bị chặn.

Cho $h \in \omega^\omega$ thuộc $M[G]$. Một tên đẹp của $h$, xem như một tập con của $\omega \times \omega$, dùng đếm được điều kiện. Vậy tên này nói về đếm được hàng, và có một $\alpha < \omega_1$ không thuộc số đó. Cho $G'$ là phần của $G$ trên các hàng khác. Theo @thm:pcar-product, $h$ thuộc $M[G']$, và $g_\alpha$ được cho bởi một bộ lọc generic trên $\operatorname{Fn}(\omega, 2)$ đối với mô hình này. Với mỗi $m$, tập các điều kiện bảo đảm có một $n \ge m$ với $f_\alpha(n) > h(n)$ là trù mật. Thật vậy, mở rộng một điều kiện thành một dãy hữu hạn có ít nhất $m$ số một. Cho số một tiếp theo là số một thứ $n$, và viết nhiều hơn $h(n)$ số không trước nó. Vậy $f_\alpha \le^* h$ là sai.

*Hàng thứ ba.* SH đúng theo @thm:itma-suslin, $2^{\aleph_1} = 2^{\aleph_0}$ theo @thm:itma-almost-disjoint, và $\mathfrak{b} = 2^{\aleph_0}$ theo @prop:itma-ma-characteristics.
:::

## Các định lý mà ta chỉ phát biểu

Số $\mathfrak{p}$ gần với tiên đề Martin đến mức nào? Một poset là *$\sigma$-có tâm* nếu nó là hợp của đếm được tập $S_n$ sao cho hữu hạn điều kiện bất kỳ của cùng một $S_n$ có một mở rộng chung. Các poset của @thm:itma-almost-disjoint và của @prop:itma-ma-characteristics thuộc loại này. Bell chứng minh rằng với mỗi bản số vô hạn $\kappa$, bất đẳng thức $\kappa < \mathfrak{p}$ tương đương với $\mathrm{MA}(\kappa)$ cho các poset $\sigma$-có tâm [@bell1981].

Trong hơn sáu mươi năm, người ta không biết liệu có thể có $\mathfrak{p} < \mathfrak{t}$ hay không. Malliaris và Shelah chứng minh trong ZFC rằng $\mathfrak{p} = \mathfrak{t}$ [@malliarisshelah2016]. Bài tổng quan [@blass2010] trình bày nhiều đặc trưng khác.

## Hai tiên đề quyết định continuum

Tiên đề $\mathrm{MA}$ không quyết định $2^{\aleph_0}$. Điều đó thay đổi nếu ta đòi hỏi các bộ lọc cho nhiều poset hơn, nhưng chỉ cho $\aleph_1$ tập trù mật. Các poset thích đáng đã được định nghĩa trong @def:pcar-proper. Một poset *bảo toàn các tập con dừng của $\omega_1$* nếu với mỗi tập con dừng của $\omega_1$, poset cưỡng bức rằng tập đó vẫn dừng. Mỗi poset có ccc đều thích đáng, và các poset thích đáng bảo toàn các tập con dừng của $\omega_1$ (@thm:pcar-proper).

::: definition def:itma-pfa (Hai tiên đề forcing)
**Tiên đề forcing thích đáng** (PFA) nói rằng: cho $\mathbb{P}$ là một poset thích đáng, và cho $\mathcal{D}$ là một tập gồm không quá $\aleph_1$ tập con trù mật của $\mathbb{P}$. Khi đó có một bộ lọc trên $\mathbb{P}$ gặp mỗi $D \in \mathcal{D}$.

**Cực đại Martin** (Martin's maximum, MM) nói điều tương tự cho mọi poset bảo toàn các tập con dừng của $\omega_1$.
:::

Vậy từ MM suy ra PFA, và từ PFA suy ra $\mathrm{MA}(\aleph_1)$. Ta phát biểu mà không chứng minh:

- Nếu ZFC với “có một bản số siêu compact” phi mâu thuẫn, thì ZFC với PFA cũng phi mâu thuẫn (Baumgartner, dùng lý thuyết forcing thích đáng của Shelah [@moore2010]), và ZFC với MM cũng vậy [@foremanmagidorshelah1988]. Một bản số siêu compact lớn hơn nhiều so với các bản số đo được của Chương 10.
- Từ MM suy ra $2^{\aleph_0} = \aleph_2$ [@foremanmagidorshelah1988]. Todorčević và Veličković chỉ ra rằng chỉ cần PFA là đủ cho kết luận này; xem bài tổng quan [@moore2010].

Vậy cả hai tiên đề đều bác bỏ CH. Asperó và Schindler chứng minh rằng từ một dạng mạnh hơn của MM, gọi là $\mathrm{MM}^{++}$, suy ra tiên đề $(*)$ của Woodin [@asperoschindler2021]. Kết quả này trả lời một câu hỏi của những năm 1990 về hai tiên đề đều cho $2^{\aleph_0} = \aleph_2$.

::: check chk:itma-characteristics
1. Tìm một giả giao của họ các tập $B_m = \{k : 2^m \text{ là ước của } k\}$, với $m \in \omega$.
2. Trong bước $\mathfrak{t} \le \mathfrak{b}$, vì sao ta lấy phần tử thứ hai của $A$ lớn hơn $n$, chứ không lấy phần tử thứ nhất?
3. CH có thể đúng trong một mô hình với $\mathfrak{b} = \aleph_2$ không? Trong mô hình Cohen của bảng, $\mathfrak{p}$ và $\mathfrak{t}$ bằng bao nhiêu?
4. Trong các tiên đề $\mathrm{MA}$, PFA và MM, những tiên đề nào phi mâu thuẫn với CH, nếu ZFC phi mâu thuẫn?
:::
