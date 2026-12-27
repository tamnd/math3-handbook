---
title: "Toàn phần chứng minh được"
source: content/F13-proof-theory/05-provably-total/02-ptot-definition.md
source_hash: "ab294502"
translator: agent
reviewed_by: ""
---

Một lý thuyết về số học không nói về các hàm. Nó nói về các số, và một số có thể là mã của một chương trình. Vậy câu “hàm $f$ là toàn phần” phải trở thành một câu về một chương trình của $f$. Mục này viết ra câu ấy, rồi cho thấy có bao nhiêu điều phụ thuộc vào việc chọn chương trình.

## Một câu về một chương trình

Cho $e$ là mã của một chương trình thanh ghi (@def:rgm-program) với một đầu vào. Vị từ T của Kleene trong F5 nói rằng một số $s$ mã hóa toàn bộ lần chạy của chương trình $e$ trên đầu vào $x$, từ lúc bắt đầu đến cấu hình dừng đầu tiên. Trong cuốn sách này, $T$ là chữ cái dành cho một lý thuyết, nên ta viết
$$ \mathrm{Run}(e, x, s) \quad \text{cho vị từ } T_1(e, x, s) \text{ của @def:murec-t-predicate.} $$
Hàm $U(s)$ là đầu ra có được khi lần chạy kết thúc. Cả hai đều đệ quy nguyên thủy (@thm:murec-normal-form). Vậy $\mathrm{Run}$ là một công thức không có lượng từ của $\mathsf{PRA}$, theo @lem:hilp-indicator, và $U$ là một ký hiệu hàm. Câu
$$ \mathrm{Tot}(e) \; = \; \forall x \, \exists s \; \mathrm{Run}(e, x, s) $$ {#eq:ptot-tot}
nói rằng chương trình $e$ dừng với mỗi đầu vào.

::: definition def:ptot-provably-total (Hàm toàn phần chứng minh được) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$ (@def:hilp-contains-pra). Một hàm $f \colon \mathbb{N} \to \mathbb{N}$ là một **hàm toàn phần chứng minh được** của $T$, hay *toàn phần chứng minh được* trong $T$, nếu có một chương trình $e$ sao cho

1. chương trình $e$ tính $f$: trên mỗi đầu vào $x$, nó dừng với đầu ra $f(x)$;
2. ta có $T \vdash \mathrm{Tot}(\bar{e})$, trong đó một công thức của $\mathsf{PRA}$ đại diện cho bản dịch của nó sang $T$.
:::

Hai phần này có bản chất khác nhau. Phần 1 nói về cái máy. Nó đúng hoặc không đúng, bất kể $T$ nói gì. Phần 2 nói về các chứng minh trong $T$. Một chương trình có cả hai tính chất này là một *chương trình toàn phần chứng minh được* của $f$. Với một hàm có $k$ đối số, hãy dùng $T_k$ theo cùng cách ấy, hoặc mã hóa các đối số thành một số.

::: pitfall pit:ptot-program (Hàm hay chương trình?)
Câu “$\mathsf{PA}$ không chứng minh rằng $f$ là toàn phần” có thể có hai nghĩa. Nó có thể có nghĩa là $\mathsf{PA}$ không có chứng minh nào của $\mathrm{Tot}(\bar{e})$ cho chương trình $e$ mà người nói đang nghĩ đến. Khi đó, vẫn có thể có một chứng minh cho một chương trình khác của cùng hàm $f$. Hoặc nó có thể có nghĩa là không chương trình nào của $f$ có chứng minh. Chỉ nghĩa thứ hai nói rằng $f$ không phải là hàm toàn phần chứng minh được. Ta sẽ chứng minh các mệnh đề thuộc cả hai loại, vì vậy mỗi lần hãy xem kỹ điều gì được khẳng định.
:::

## Các chương trình tìm kiếm

Phần lớn các chương trình của chương này làm cùng một việc. Chúng xét $y = 0, 1, 2, \dots$ cho đến khi một điều kiện $R(x, y)$ nào đó đúng, rồi chúng in ra một giá trị. Lý thuyết $\mathsf{PRA}$ biết gì về một chương trình như vậy?

::: lemma lem:ptot-search (Các chương trình tìm kiếm) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $R(x, y)$ là một công thức không có lượng từ của $\mathsf{PRA}$ và $u(x, y)$ là một ký hiệu hàm. Có một chương trình $e$ và một ký hiệu hàm $r$ sao cho $\mathsf{PRA}$ chứng minh

1. công thức $R(x, y) \rightarrow \mathrm{Run}(\bar{e}, x, r(x, y))$;
2. công thức $\mathrm{Run}(\bar{e}, x, s) \rightarrow \exists y \le s \, \bigl( R(x, y) \wedge U(s) = u(x, y) \bigr)$.

Vậy $\mathsf{PRA} \vdash \exists s \, \mathrm{Run}(\bar{e}, x, s) \leftrightarrow \exists y \, R(x, y)$.
:::

::: proof
*Một ký hiệu hàm.* Trước hết ta chỉ ra rằng mỗi ký hiệu hàm $f$ có một chương trình $P_f$ và một ký hiệu hàm $r_f$ sao cho $\mathsf{PRA}$ chứng minh
$$ \mathrm{Run}(\bar{P}_f, x, r_f(x)) \wedge U(r_f(x)) = f(x) . $$
Ta đi theo định nghĩa của $f$. Với một hàm ban đầu, chương trình có một số cố định các lệnh. Nó chỉ có những vòng lặp dùng để sao chép một thanh ghi. Với một phép hợp, hãy chạy lần lượt các chương trình của các phần. Mã của toàn bộ lần chạy được tính từ các mã của các phần. Với một phép đệ quy, chương trình có một vòng lặp, và ở lượt $y$ nó tính $h(x, y + 1)$ từ $h(x, y)$. Mã của lần chạy tính đến lượt $y$ được định nghĩa bằng đệ quy nguyên thủy theo $y$. Trong mỗi trường hợp, $\mathsf{PRA}$ phải kiểm tra rằng mỗi cấu hình có được từ cấu hình ngay trước nhờ đúng lệnh cần dùng. Đây là một phép quy nạp theo vị trí trong lần chạy, cho một công thức không có lượng từ.

*Phép tìm kiếm.* Chương trình $e$ có một biến đếm $y$. Nó bắt đầu với $y = 0$ và chạy chương trình của hàm $\chi_R$ trong @lem:hilp-indicator. Nếu đầu ra là 0 thì nó cộng 1 vào biến đếm và lặp lại việc này. Nếu đầu ra là 1 thì nó chạy chương trình của $u$ trên $x, y$ rồi dừng.

1. Giả sử $R(x, y)$. Số nhỏ nhất $y_0 \le y$ có $R(x, y_0)$ là một hàm đệ quy nguyên thủy của $x$ và $y$. Lần chạy của $e$ gồm $y_0 + 1$ phép thử và một lần chạy cho $u$, nên mã $r(x, y)$ của nó cũng đệ quy nguyên thủy.
2. Một chương trình chỉ có một lần chạy từ một đầu vào cho trước: nếu $s$ và $s'$ là mã của hai lần chạy thì các phần tử của chúng ở vị trí $i$ bằng nhau, bằng quy nạp theo $i$. Giả sử $\mathrm{Run}(\bar{e}, x, s)$. Lần chạy kết thúc, nên nó đã đến chương trình của $u$. Gọi $y$ là nội dung của biến đếm lúc ấy. Phép thử ngay trước đó có đầu ra 1. Theo phần đầu của chứng minh và tính duy nhất, ta được $R(x, y)$, và cũng theo cách ấy ta được $U(s) = u(x, y)$. Số $y$ xuất hiện trong một cấu hình mà $s$ mã hóa, nên $y \le s$.
:::

Lấy $R(x, y)$ là công thức $y = y$ và lấy $u$ là một ký hiệu hàm có $u(x, y) = f(x)$. Khi đó phép tìm kiếm dừng ở $y = 0$, và $\mathsf{PRA}$ chứng minh rằng $e$ là toàn phần. Vậy *mỗi hàm đệ quy nguyên thủy là toàn phần chứng minh được trong $\mathsf{PRA}$*, và trong mỗi lý thuyết chứa $\mathsf{PRA}$.

Bổ đề này còn một công dụng thứ hai. Giả sử $T$ chứng minh $\forall x \, \exists y \, R(x, y)$. Khi đó chương trình tìm số $y$ nhỏ nhất có $R(x, y)$ là toàn phần chứng minh được trong $T$. Vậy để chỉ ra rằng $f$ là toàn phần chứng minh được, ta có thể quên đi các máy. Ta cần một điều kiện $R(x, y)$ không có lượng từ sao cho có thể đọc ra $f(x)$ từ số $y$ đầu tiên có $R(x, y)$, và cần một chứng minh trong $T$ rằng một số $y$ như vậy tồn tại.

::: example ex:ptot-three-programs (Ba chương trình đi tìm một mâu thuẫn)
Gọi $\mathrm{Contr}(p)$ là công thức $\mathrm{Prf}_{\mathsf{PA}}(p, \ulcorner 0 = 1 \urcorner)$. Công thức này nói rằng $p$ là mã của một chứng minh của $0 = 1$ trong $\mathsf{PA}$, và một chương trình kiểm tra được nó.

- *Chương trình A* kiểm tra mọi $p \le x$ rồi in ra 0. Nó là toàn phần chứng minh được trong $\mathsf{PRA}$. Các phép kiểm tra tốn thời gian, và chúng không làm thay đổi đầu ra.
- *Chương trình B* chờ đợi. Nó kiểm tra $p = 0, 1, 2, \dots$, và khi tìm thấy một $p$ có $\mathrm{Contr}(p)$, nó in ra 0. Nếu $\mathsf{PA}$ phi mâu thuẫn thì chương trình này không dừng với đầu vào nào. Vậy nó không tính một hàm toàn phần nào.
- *Chương trình C* kiểm tra mọi $p \le x$. Nếu không tìm thấy $p$ nào có $\mathrm{Contr}(p)$, nó in ra 0. Nếu tìm thấy một số như vậy, nó chạy mãi mãi.

Nếu $\mathsf{PA}$ phi mâu thuẫn thì chương trình C tính hàm bằng 0 ở mọi nơi, giống như chương trình A. Lý thuyết $\mathsf{PA}$ có chứng minh rằng C dừng với mỗi đầu vào không? Để chắc chắn rằng C dừng với $x$, ta phải biết rằng không có $p \le x$ nào là một chứng minh của $0 = 1$. Với tất cả các $x$ cùng một lúc, đó là $\mathrm{Con}_{\mathsf{PA}}$.
:::

## Cùng một hàm, một chương trình khác

Cách làm của chương trình C dùng được cho mỗi hàm và cho mỗi lý thuyết.

::: proposition prop:ptot-other-program (Một chương trình mà lý thuyết không tin) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $T$ là một lý thuyết phi mâu thuẫn chứa $\mathsf{PRA}$, với một tập tiên đề c.e. Với mỗi hàm toàn phần tính được $f$, có một chương trình $e'$ tính $f$ sao cho $T$ không chứng minh $\mathrm{Tot}(\bar{e}')$.
:::

::: proof
Cho $e$ là một chương trình của $f$, và gọi $\mathrm{Contr}_T(p)$ là công thức của $\mathsf{PRA}$ nói rằng “$p$ là mã của một chứng minh của một mâu thuẫn trong $T$”. Công thức này được lập từ một danh sách đệ quy nguyên thủy các tiên đề, như trong @thm:hilp-second. Đặt
$$ R(x, s) \; = \; \mathrm{Run}(\bar{e}, x, s) \wedge \neg \exists p \le x \; \mathrm{Contr}_T(p) . $$
Một lượng từ bị chặn đặt trước một điều kiện đệ quy nguyên thủy cho ta một điều kiện đệ quy nguyên thủy, nên đối với $\mathsf{PRA}$ đây là một công thức không có lượng từ. Gọi $e'$ là chương trình của @lem:ptot-search cho $R$ và $u(x, s) = U(s)$.

Lý thuyết $T$ phi mâu thuẫn, nên $\mathrm{Contr}_T(p)$ sai với mỗi $p$. Do đó $R(x, s)$ đúng khi và chỉ khi $\mathrm{Run}(e, x, s)$ đúng, và $e'$ tính $f$.

Giả sử $T$ chứng minh $\mathrm{Tot}(\bar{e}')$. Theo phần 2 của bổ đề, $T$ chứng minh $\forall x \, \exists s \, R(x, s)$. Vậy $T$ chứng minh $\forall x \, \neg \exists p \le x \, \mathrm{Contr}_T(p)$, và với $x = p$, ta được $\forall p \, \neg \mathrm{Contr}_T(p)$. Đó là $\mathrm{Con}_T$, và theo @thm:hilp-second, $T$ không chứng minh câu này.
:::

Vậy “toàn phần chứng minh được” là một tính chất mà một hàm có nhờ chương trình tốt nhất của nó. Chỉ xét một chương trình và thấy rằng $T$ thất bại với chương trình ấy thì chưa đủ.

## Một hàm mà không chương trình nào cứu được

Có hàm toàn phần tính được nào mà $T$ thất bại với mọi chương trình của nó không? Nếu lý thuyết nói đúng về các chương trình thì có một hàm như vậy, và ta tìm thấy hàm ấy trên một đường chéo.

::: theorem thm:ptot-diagonal (Một hàm toàn phần không phải là toàn phần chứng minh được) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$, với một tập tiên đề c.e. Giả sử với mỗi chương trình $e$ có $T \vdash \mathrm{Tot}(\bar{e})$, câu $\mathrm{Tot}(\bar{e})$ đúng. Khi đó có một hàm toàn phần tính được mà không phải là hàm toàn phần chứng minh được trong $T$.
:::

::: proof
Các định lý của $T$ lập thành một tập c.e., vì các tiên đề của $T$ cũng vậy. Do đó tập mọi $e$ có $T \vdash \mathrm{Tot}(\bar{e})$ là c.e., và tập này khác rỗng, vì nó chứa một chương trình của hàm 0. Vậy có một danh sách tính được $e_0, e_1, e_2, \dots$ gồm đúng các chương trình này. Đặt
$$ d(n) \; = \; \text{đầu ra của } e_n \text{ trên đầu vào } n , \text{ cộng } 1 . $$ {#eq:ptot-diagonal}
Hàm $d$ tính được: tính $e_n$, chạy nó trên $n$ rồi cộng 1. Hàm này toàn phần, vì theo giả thiết, mỗi $e_n$ dừng với mỗi đầu vào.

Giả sử $d$ là toàn phần chứng minh được trong $T$. Khi đó nó có một chương trình $e$ với $T \vdash \mathrm{Tot}(\bar{e})$. Chương trình này nằm trong danh sách, tức là $e = e_n$ với một $n$ nào đó. Trên đầu vào $n$, nó có đầu ra $d(n)$, nhưng theo @eq:ptot-diagonal, nó có đầu ra $d(n) - 1$. Đây là một mâu thuẫn.
:::

@fig:ptot-diagonal cho thấy lập luận này.

::: figure fig:ptot-diagonal {fig=f13-ptot-diagonal width=0.9}
Một bảng có một hàng cho mỗi chương trình mà $T$ chứng minh là toàn phần; ở đây các hàng đầu là các chương trình của $0$, $n + 1$, $2n$, $n^2$ và $2^n$. Hàm $d$ lấy các số trên đường chéo rồi cộng 1. Vậy nó khác hàng số $n$ tại đối số $n$.
:::

Với $T = \mathsf{PA}$, giả thiết được thỏa mãn, vì mọi tiên đề của $\mathsf{PA}$ đều đúng trong $\mathbb{N}$, và mọi định lý cũng vậy. Ta đã dùng ít hơn thế: chỉ các định lý có dạng $\mathrm{Tot}(\bar{e})$ là phải đúng. Nhưng chừng ấy thì cần thiết.

::: example ex:ptot-unsound (Một lý thuyết chứng minh quá nhiều)
Cho $T$ là $\mathsf{PA}$ với tiên đề $\neg \mathrm{Con}_{\mathsf{PA}}$. Theo @thm:hilp-second, lý thuyết này phi mâu thuẫn nếu $\mathsf{PA}$ phi mâu thuẫn. Tiên đề mới của nó sai. Lý thuyết $T$ chứng minh rằng chương trình B của @ex:ptot-three-programs dừng với mỗi đầu vào, và điều này cũng sai.

Bây giờ cho $f$ là một hàm toàn phần tính được *bất kỳ*, với một chương trình $e$. Chương trình sau làm hai việc cùng một lúc: nó chạy $e$ trên $x$, và nó tìm một $p$ có $\mathrm{Contr}(p)$. Ngay khi lần chạy kết thúc, nó in ra đầu ra của $e$. Ngay khi tìm thấy một $p$, nó in ra 0. Không có $p$ nào như vậy, nên chương trình này tính $f$. Nhưng $T$ tin rằng có một $p$, và vì thế $T$ chứng minh rằng chương trình này dừng với mỗi đầu vào. Do đó mọi hàm toàn phần tính được đều là toàn phần chứng minh được trong $T$. Kết luận của @thm:ptot-diagonal sai với lý thuyết này, mặc dù lý thuyết này phi mâu thuẫn và có một tập tiên đề c.e.
:::

Hàm đường chéo $d$ của định lý phụ thuộc vào thứ tự liệt kê các chứng minh của $T$. Nó không cho ta biết gì về ranh giới giữa điều mà $\mathsf{PA}$ chứng minh được và điều mà $\mathsf{PA}$ không chứng minh được. Phần còn lại của chương vạch ra ranh giới này bằng những hàm có một định nghĩa ngắn.

::: check chk:ptot-definition

1. Với $T = \mathsf{PA}$, phần nào của @def:ptot-provably-total không đúng cho chương trình B, và phần nào không đúng cho chương trình C của @ex:ptot-three-programs?
2. Cho $e$ là một chương trình dừng với mỗi đầu vào. Vì sao $\mathsf{PRA}$ chứng minh $\exists s \, \mathrm{Run}(\bar{e}, \bar{n}, s)$ với mỗi số $n$? Vì sao điều này không cho ta $\mathrm{Tot}(\bar{e})$?
3. Chứng minh của @thm:ptot-diagonal dùng giả thiết rằng tập tiên đề của $T$ là c.e. ở chỗ nào?
4. Hàm $d$ của @eq:ptot-diagonal toàn phần và tính được, và “tính $e_n$, chạy nó trên $n$, cộng 1” là một chương trình của hàm này. Vì sao chương trình ấy không có trong danh sách?
:::
