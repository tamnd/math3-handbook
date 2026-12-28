---
title: "Định lý Parsons, Mints và Takeuti"
source: content/F13-proof-theory/08-fragments/05-frag-parsons.md
source_hash: "1e629cbb"
translator: agent
reviewed_by: ""
---

Một chứng minh trong $\mathsf{I}\Sigma_1$ cho thấy rằng với mỗi $x$ có một $y$ có một tính chất nào đó mà máy có thể kiểm tra. Làm thế nào để tìm được $y$? Trong mục này, ta đọc một hàm ra từ chứng minh. Hóa ra hàm ấy đệ quy nguyên thủy, dù chứng minh làm gì đi nữa. Đó là lời hứa của Chương 5 cho mức đầu tiên, và nó khép lại câu chuyện về hàm Ackermann.

## Đọc một chứng minh như một chương trình

Ta bắt đầu với một chứng minh. Trong ngôn ngữ có thêm các ký hiệu, ta cần một công thức ngắn cho $y = 2^x$. Hãy lấy số $y$ và chia đôi nó $x$ lần, trong đó một nửa của một số lẻ được coi là 0. Cho $P(x, y)$ nói rằng kết quả là 1. Đây là một đẳng thức của $\mathsf{PRA}$. Chẳng hạn, $P(5, 32)$ đúng, vì ta được 32, 16, 8, 4, 2, 1. Lý thuyết $\mathsf{PRA}$ chứng minh hai điều là $P(0, 1)$ và $P(x, y) \rightarrow P(S(x), y + y)$.

::: example ex:frag-witness-power (Hàm nhân chứng cho $2^x$)
Đây là chứng minh rằng $2^x$ tồn tại, dưới dạng một phép suy dẫn trong phép tính của $\mathsf{I}\Sigma_1$.

| | Dãy suy diễn | Quy tắc | Hàm cho $\exists w$ |
| --- | --- | --- | --- |
| 1 | $\neg P(y, v), \; P(S(y), v + v)$ | chứng minh được trong $\mathsf{PRA}$ | |
| 2 | $\neg P(y, v), \; \exists w \, P(S(y), w)$ | $\exists$ từ 1 | $v + v$ |
| 3 | $\forall v \, \neg P(y, v), \; \exists w \, P(S(y), w)$ | $\forall$ từ 2 | $g(y, v) = v + v$ |
| 4 | $\forall v \, \neg P(0, v), \; \exists w \, P(x, w)$ | quy nạp từ 3 | $h(x, v)$ |
| 5 | $P(0, 1)$ | chứng minh được trong $\mathsf{PRA}$ | |
| 6 | $\exists w \, P(0, w)$ | $\exists$ từ 5 | 1 |
| 7 | $\exists w \, P(x, w)$ | phép cắt của 6 và 4 | $h(x, 1)$ |

Cột cuối cho mỗi dãy suy diễn một hàm tìm ra một nhân chứng. Ở dòng 3, công thức $\forall v \, \neg P(y, v)$ nhận vào một số $v$: nếu $P(y, v)$ đúng với số $v$ này thì $g(y, v)$ là một nhân chứng cho $S(y)$. Phép quy nạp lặp lại bước này. Vậy hàm của nó được tạo ra bằng một phép đệ quy:
$$ h(0, v) = v , \qquad h(S(y), v) = g(y, h(y, v)) = h(y, v) + h(y, v) . $$ {#eq:frag-witness-power}
Trong phép cắt, dòng 6 đưa ra số 1, và dòng 4 nhận số ấy vào. Với $x = 5$, các giá trị của $h(0, 1), \dots, h(5, 1)$ là 1, 2, 4, 8, 16, 32. Vậy $h(x, 1) = 2^x$.
:::

Hãy nhìn ba quy tắc cuối. Một phép cắt trở thành một phép hợp các hàm, và một phép quy nạp trở thành một phép đệ quy nguyên thủy. Đó chính là hai cách tạo ra các hàm đệ quy nguyên thủy mới. Đây là ý tưởng của **phương pháp nhân chứng** (witnessing method): đi theo một phép suy dẫn từ trên xuống dưới, và mang theo một hàm tìm ra các nhân chứng của mỗi dãy suy diễn. @fig:frag-witness cho thấy các số chảy qua ví dụ của ta.

::: figure fig:frag-witness {fig=f13-frag-witness width=1.0}
Phép suy dẫn của @ex:frag-witness-power dưới dạng một dòng chảy của các số. Mỗi hộp là một dãy suy diễn. Các số đi vào hộp ở bên trái, cho công thức với $\forall$ của nó, và ra khỏi hộp ở bên phải dưới dạng các nhân chứng. Hộp của phép quy nạp chứa hộp của bước quy nạp và dùng hộp ấy nhiều lần liên tiếp.
:::

## Bổ đề nhân chứng

Ta cần các công thức mà mỗi công thức chỉ có một lượng từ. Theo @prop:frag-signs, một danh sách các lượng từ cùng loại gộp được thành một. Vậy ta có thể lấy $\mathsf{I}\Sigma_1$ với phép quy nạp chỉ cho các công thức $\exists v \, B$ và $B$, trong đó $B$ không có lượng từ. Gọi $\Phi$ là tập mọi công thức
$$ B , \qquad \exists v \, B , \qquad \forall u \, B \qquad (B \text{ không có lượng từ, ở dạng chuẩn phủ định}). $$ {#eq:frag-simple-class}
Tập này phù hợp với @def:frag-free-cut. Nếu dãy suy diễn cuối của một phép suy dẫn thuộc $\Phi$ thì theo @thm:frag-free-cut, ta có thể giả sử rằng mọi công thức đều thuộc $\Phi$. Do đó mỗi dãy suy diễn có dạng
$$ \forall u \, A_1(u), \dots, \forall u \, A_p(u), \; \exists v \, B_1(v), \dots, \exists v \, B_q(v), \; D $$ {#eq:frag-witness-sequent}
trong đó $D$ đại diện cho các công thức không có lượng từ. Tất cả các công thức này có thể chứa biến tự do. Gọi $\vec{z}$ là một danh sách các biến ấy.

Tìm nhân chứng cho dãy suy diễn này nghĩa là gì? Các công thức với $\forall$ nhận vào mỗi công thức một số, chẳng hạn $u_1, \dots, u_p$. Nếu mọi công thức $A_i(u_i)$ đều sai và $D$ sai thì một trong các công thức với $\exists$ phải đúng, và ta muốn biết một nhân chứng.

::: lemma lem:frag-witnessing (Các nhân chứng) {lean="none: Mathlib không có các mảnh của số học và không có lý thuyết PRA"}
Với mỗi phép suy dẫn trong phép tính của $\mathsf{I}\Sigma_1$ mà mọi công thức đều thuộc $\Phi$, có các ký hiệu hàm $f_1, \dots, f_q$ của $\mathsf{PRA}$ sao cho, với dãy suy diễn cuối được viết như trong @eq:frag-witness-sequent,
$$ \mathsf{PRA} \; \vdash \; \bigvee_i A_i(u_i) \; \vee \; \bigvee_j B_j\bigl(f_j(\vec{z}, \vec{u})\bigr) \; \vee \; D . $$ {#eq:frag-witness-disjunction}
:::

Chứng minh đi từ đỉnh của phép suy dẫn xuống đến cuối, với một trường hợp cho mỗi quy tắc. Trước khi đọc, bạn hãy thử với phép cắt và phép quy nạp, trong khi nghĩ đến @ex:frag-witness-power.

::: proof
Ta quy nạp theo chiều cao của phép suy dẫn. Phép quy nạp này ở bên ngoài $\mathsf{PRA}$: với mỗi phép suy dẫn, ta xây dựng các ký hiệu và một chứng minh trong $\mathsf{PRA}$. Có vài điều chung cho mọi trường hợp.

- *Kiểm thử.* Theo @lem:hilp-indicator, mỗi công thức không có lượng từ có một ký hiệu hàm cho biết công thức ấy có đúng hay không. Vậy “lấy $a$ nếu $B(a)$ đúng, và lấy $b$ nếu $B(a)$ sai” là đệ quy nguyên thủy.
- *Hai bản sao.* Một dãy suy diễn là một tập hợp, nên một quy tắc có thể tạo ra một công thức đã có sẵn ở đó. Nếu ta có hai hàm $f$ và $f'$ cho cùng một công thức $\exists v \, B$, hãy lấy $f$ nếu $B(f)$ đúng, và lấy $f'$ nếu $B(f)$ sai. Với hai bản sao của $\forall u \, A$, hãy dùng cùng một số $u$.
- *Các biến bị mất.* Nếu một biến tự do của một tiền đề không xuất hiện trong kết luận, hãy đặt 0 vào chỗ của nó.

Trong mỗi trường hợp, ta giả sử rằng phép tuyển cho kết luận sai với một số giá trị nào đó, và tìm một mâu thuẫn. Lập luận chỉ dùng các phép tuyển cho các tiền đề, logic và, trong trường hợp cuối cùng, một phép quy nạp không có lượng từ. Vậy đó là một chứng minh trong $\mathsf{PRA}$.

*Tiên đề.* Các literal của một tiên đề nằm trong $D$, và $\mathsf{PRA}$ chứng minh $D$. Đặt mọi $f_j$ bằng 0.

*Các quy tắc cho $\vee$ và $\wedge$.* Công thức chính không có lượng từ, vì nó thuộc $\Phi$. Với $\vee$, hãy giữ nguyên các hàm của tiền đề. Với $\wedge$, gọi $g_j$ và $g_j'$ là các hàm của hai tiền đề với $D_1$ và $D_2$. Lấy $g_j$ nếu $B_j(g_j)$ đúng, và lấy $g_j'$ nếu $B_j(g_j)$ sai. Nếu kết luận sai thì không $g_j$ nào và không $g_j'$ nào là nhân chứng. Vậy tiền đề thứ nhất cho ta $D_1$ và tiền đề thứ hai cho ta $D_2$. Khi đó $D_1 \wedge D_2$ đúng, mâu thuẫn.

*Quy tắc cho $\forall$.* Tiền đề có $A(y)$ với một biến riêng $y$, và kết luận có $\forall u \, A(u)$. Số mới $u$ được đặt vào chỗ của $y$ trong các hàm của tiền đề.

*Quy tắc cho $\exists$.* Tiền đề có $B(t)$, và kết luận có $\exists v \, B(v)$. Hàm cho công thức này là $t$, còn các hàm khác giữ nguyên.

*Phép cắt.* Nếu công thức cắt không có lượng từ, hãy làm như đối với $\wedge$. Trong trường hợp còn lại, các tiền đề là $\Gamma, \exists v \, B(v)$ và $\Gamma, \forall v \, \neg B(v)$. Gọi $g_j$ và $g$ là các hàm của tiền đề thứ nhất, trong đó $g$ là hàm cho công thức cắt. Gọi $h_j(\dots, v)$ là các hàm của tiền đề thứ hai, trong đó $v$ là số cho công thức cắt. Lấy
$$ f_j = \begin{cases} g_j & \text{nếu } B_j(g_j) \text{ đúng,} \\ h_j(\dots, g) & \text{nếu sai.} \end{cases} $$ {#eq:frag-witness-cut}
Giả sử kết luận sai. Khi đó không $g_j$ nào là nhân chứng, nên tiền đề thứ nhất cho ta $B(g)$. Bây giờ dùng tiền đề thứ hai với $v = g$. Công thức $\neg B(g)$ sai, nên một $h_j(\dots, g)$ nào đó là nhân chứng. Nhưng đó là $f_j$, mâu thuẫn.

*Quy tắc quy nạp.* Cho công thức quy nạp là $\exists v \, B(y, v)$. Tiền đề là $\Gamma, \; \forall v \, \neg B(y, v), \; \exists v \, B(S(y), v)$. Các hàm của nó là $g(y, v)$ cho công thức cuối và $g_j(y, v)$ cho các công thức ngữ cảnh, trong đó $v$ là số cho công thức thứ hai. Ta không viết các đối số khác là $\vec{z}$ và $\vec{u}$. Kết luận là $\Gamma, \; \forall v \, \neg B(0, v), \; \exists v \, B(t, v)$. Đặt
$$ h(0, v) = v , \qquad h(S(y), v) = g(y, h(y, v)) . $$ {#eq:frag-witness-recursion}
Hàm cho $\exists v \, B(t, v)$ là $h(t, v)$. Với một công thức ngữ cảnh $\exists v \, B_j$, ta tìm một bước mà tại đó một công thức ngữ cảnh nhận được nhân chứng của nó. Gọi $m$ là số $y < t$ nhỏ nhất sao cho $g_i(y, h(y, v))$ là nhân chứng cho một công thức ngữ cảnh $\exists v \, B_i$ nào đó, và đặt $m = 0$ nếu không có số nào như vậy. Lấy $f_j = g_j(m, h(m, v))$.

Giả sử kết luận sai. Khi đó $\neg B(0, v)$ sai, nên $B(0, v)$ đúng. Không công thức ngữ cảnh nào có nhân chứng tại $m$, và do đó, theo cách chọn $m$, không công thức nào có nhân chứng tại bất kỳ $y < t$ nào. Vậy với mỗi $y < t$, tiền đề, với $h(y, v)$ làm số $v$ của nó, cho ta
$$ B\bigl(y, h(y, v)\bigr) \rightarrow B\bigl(S(y), h(S(y), v)\bigr) . $$
Bằng quy nạp theo $y$ cho công thức $y \le t \rightarrow B(y, h(y, v))$, là công thức không có lượng từ, ta được $B(t, h(t, v))$. Đó là một mâu thuẫn. Nếu công thức quy nạp không có lượng từ, hãy bỏ $h$ và các số $v$, rồi lập luận theo cùng cách ấy.
:::

Điều gì xảy ra nếu một công thức ngữ cảnh nhận được nhân chứng ở giữa một phép quy nạp? Khi đó phép quy nạp bị đứt: bước quy nạp không còn phải cho ta $B(S(y), \dots)$ nữa. Chứng minh không cố sửa chỗ đứt ấy. Nó trả về nhân chứng của công thức ngữ cảnh từ chỗ đầu tiên mà điều này xảy ra. Muốn vậy, mọi công thức phải kiểm thử được, và vì thế việc $B$ không có lượng từ là quan trọng. Đây là chỗ mà phương pháp, ở dạng này, dừng lại đối với $\mathsf{I}\Sigma_2$.

## Định lý

::: theorem thm:frag-parsons (Parsons, Mints, Takeuti) {lean="none: Mathlib không có các mảnh của số học và không có lý thuyết PRA"}
Cho $\theta(\vec{x}, \vec{y})$ là một công thức không có lượng từ trong ngôn ngữ của $\mathsf{PRA}$. Nếu $\mathsf{I}\Sigma_1 \vdash \forall \vec{x} \, \exists \vec{y} \, \theta(\vec{x}, \vec{y})$ thì có các ký hiệu hàm $\vec{f}$ với
$$ \mathsf{PRA} \vdash \theta\bigl(\vec{x}, \vec{f}(\vec{x})\bigr) . $$
Vậy $\mathsf{I}\Sigma_1$ và $\mathsf{PRA}$ chứng minh cùng các câu $\Pi_2$.
:::

::: proof
Lý thuyết $\mathsf{I}\Sigma_1$ cũng chứng minh $\exists \vec{y} \, \theta(\vec{x}, \vec{y})$ với các biến tự do $\vec{x}$. Hãy gộp danh sách $\vec{y}$ thành một biến. Khi đó dãy suy diễn cuối thuộc $\Phi$, và theo phần 1 của @thm:frag-free-cut, có một phép suy dẫn mà mọi công thức đều thuộc $\Phi$. Áp dụng @lem:frag-witnessing cho phép suy dẫn ấy. Dãy suy diễn cuối không có công thức nào với $\forall$ và không có $D$. Vậy phép tuyển là $\theta(\vec{x}, f(\vec{x}))$, trong đó các thành phần của số $f(\vec{x})$ là các giá trị cho $\vec{y}$.

Đối với khẳng định cuối, giả sử $\mathsf{I}\Sigma_1$ chứng minh một câu $\Pi_2$. Theo phần đầu và quy tắc cho $\exists$, $\mathsf{PRA}$ chứng minh câu ấy. Chiều ngược lại đúng vì $\mathsf{I}\Sigma_1$ chứa $\mathsf{PRA}$.
:::

Việc $\mathsf{PRA}$ chứng minh một câu $\Pi_2$ có nghĩa là gì? Trong cuốn sách này, $\mathsf{PRA}$ có toàn bộ logic bậc nhất, nên câu ấy là một trong các công thức của nó (@def:hilp-pra). Trong một phiên bản của $\mathsf{PRA}$ không có lượng từ, ta không viết được câu ấy. Nhưng khi đó định lý vẫn nói lên điều gì đó: công thức $\theta(\vec{x}, \vec{f}(\vec{x}))$ không có lượng từ.

Định lý nói về các câu $\Pi_2$, chứ không phải về mọi câu. Lý thuyết $\mathsf{PRA}$ không chứng minh được tất cả các tiên đề của $\mathsf{I}\Sigma_1$. @exr:frag-pra-no-induction dẫn bạn đến một chứng minh của điều này.

Định lý cũng áp dụng được cho một câu của $\mathcal{L}_A$ có các lượng từ bị chặn ở bên trong. Theo @prop:frag-signs, ta viết được phần bị chặn của câu ấy mà không có lượng từ.

## Những gì $\mathsf{I}\Sigma_1$ không tính được

::: corollary cor:frag-primitive-recursive (Các hàm toàn phần chứng minh được của $\mathsf{I}\Sigma_1$) {lean="none: Mathlib không có các mảnh của số học và không có lý thuyết PRA"}
Đối với một hàm $f \colon \mathbb{N} \to \mathbb{N}$, các điều sau tương đương.

1. Hàm $f$ là đệ quy nguyên thủy.
2. Hàm $f$ là toàn phần chứng minh được trong $\mathsf{PRA}$.
3. Hàm $f$ là toàn phần chứng minh được trong $\mathsf{I}\Sigma_1$.

Điều tương tự đúng với các hàm có nhiều đối số hơn.
:::

::: proof
*Từ 1 đến 2.* Ta cần một chương trình cho $f$ mà $\mathsf{PRA}$ tin. Lấy chương trình tìm kiếm của @lem:ptot-search cho công thức $y = f(x)$ và đầu ra $u(x, y) = y$. Lý thuyết $\mathsf{PRA}$ chứng minh $\exists y \; y = f(x)$, và do đó theo bổ đề, nó chứng minh $\mathrm{Tot}(\bar{e})$. Theo phần 2 của bổ đề, đầu ra là $f(x)$.

*Từ 2 đến 3.* Lý thuyết $\mathsf{I}\Sigma_1$ chứa $\mathsf{PRA}$.

*Từ 3 đến 1.* Giả sử $e$ tính $f$, và giả sử $\mathsf{I}\Sigma_1$ chứng minh $\forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. Theo @thm:frag-parsons, có một hàm đệ quy nguyên thủy $g$ sao cho $\mathsf{PRA}$ chứng minh $\mathrm{Run}(\bar{e}, x, g(x))$. Các định lý của $\mathsf{PRA}$ đều đúng. Vậy $f(x) = U(g(x))$, và $f$ là đệ quy nguyên thủy.
:::

::: example ex:frag-ackermann (Hàm Ackermann trong $\mathsf{I}\Sigma_2$)
*Một công thức cho đồ thị.* Ta gọi một danh sách hữu hạn $w$ gồm các bộ ba $(a, b, c)$ là *tốt* nếu mỗi bộ ba trong đó thuộc một trong các loại sau.

- Ta có $a = 0$ và $c = S(b)$.
- Ta có $a = S(a')$ và $b = 0$, và $(a', 1, c)$ đứng trước nó trong danh sách.
- Ta có $a = S(a')$ và $b = S(b')$, và với một $d$ nào đó, các bộ ba $(a, b', d)$ và $(a', d, c)$ đứng trước nó.

Một danh sách mã hóa được bằng một số, và “$w$ là tốt” là một điều kiện đệ quy nguyên thủy. Cho $G(x, y, z)$ là công thức $\Sigma_1$ “có một danh sách tốt chứa $(x, y, z)$”. Nếu hai danh sách là tốt thì danh sách gồm danh sách thứ nhất rồi đến danh sách thứ hai cũng tốt. Vậy $\mathsf{PRA}$ chứng minh
$$ G(0, y, S(y)) , \quad G(x, 1, z) \rightarrow G(S(x), 0, z) , \quad G(S(x), y, d) \wedge G(x, d, z) \rightarrow G(S(x), S(y), z) . $$

*Hai phép quy nạp.* Ta lập luận trong $\mathsf{I}\Sigma_2$ như trong @ex:frag-four-proofs. Phép quy nạp ngoài là theo $x$, cho công thức $\forall y \, \exists z \, G(x, y, z)$. Công thức này là $\Pi_2$, và theo @thm:frag-induction-least, $\mathsf{I}\Sigma_2$ có phép quy nạp cho nó. Phép quy nạp trong là theo $y$, cho công thức $\Sigma_1$ là $\exists z \, G(S(x), y, z)$. Vậy $\mathsf{I}\Sigma_2$ chứng minh $\forall x \, \forall y \, \exists z \, G(x, y, z)$. Theo @lem:ptot-search, chương trình tìm một danh sách tốt là toàn phần chứng minh được.

*Chỗ mà $\mathsf{I}\Sigma_1$ không đủ.* Phép quy nạp trong là một phép quy nạp của $\mathsf{I}\Sigma_1$, và mọi thứ trước nó cũng thuộc $\mathsf{I}\Sigma_1$. Chỉ phép quy nạp ngoài thì không. Với một số $m$ cố định, $\mathsf{I}\Sigma_1$ chứng minh $\forall y \, \exists z \, G(\bar{m}, y, z)$ bằng $m$ phép quy nạp trong, hết phép này đến phép khác. Nó không chứng minh câu nói điều này cho mọi $x$, và đây không phải là do thiếu khéo léo. Hàm Ackermann không đệ quy nguyên thủy (@thm:prec-ackermann-not-pr). Vậy theo @cor:frag-primitive-recursive, không chương trình nào cho hàm ấy là toàn phần chứng minh được trong $\mathsf{I}\Sigma_1$.
:::

Đây là khẳng định của @sec:frag-opening về mọi chứng minh: mỗi chứng minh rằng $A(x, y)$ luôn có một giá trị, bằng bất kỳ chương trình nào, đều dùng phép quy nạp cho một công thức không phải là $\Sigma_1$.

::: check chk:frag-parsons

1. Trong @ex:frag-witness-power, công thức $P(0, 5)$ sai. Hãy tính $h(3, 5)$. Vì sao điều này không mâu thuẫn với bổ đề?
2. Trong trường hợp của phép cắt, vì sao ta kiểm thử $B_j(g_j)$ trước? Ta có thể luôn lấy $h_j(\dots, g)$ được không?
3. Chứng minh của bổ đề dùng phép quy nạp trong $\mathsf{PRA}$ ở một trường hợp. Phép quy nạp ấy cho công thức nào?
4. Chứng minh của @lem:frag-witnessing thất bại ở đâu đối với một công thức quy nạp $\exists v \, \forall w \, B(y, v, w)$?
:::
