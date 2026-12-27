---
title: "Các công thức có nhiều lượng từ hơn"
source: content/F13-proof-theory/02-cuts-and-herbrand/05-focl-skolem.md
source_hash: "32fded72"
translator: agent
reviewed_by: ""
---

Trong một quán rượu có ít nhất một người, có một người sao cho nếu người này uống rượu thì mọi người đều uống rượu. F2 đã suy dẫn câu này (@prop:fnd-drinker). Ở dạng tiền tố, câu này là
$$ \exists x \, \forall y \, (D(x) \to D(y)), $$
và @thm:focl-herbrand không nói gì về nó, vì có một lượng từ phổ dụng đứng sau lượng từ thứ nhất. Liệu vẫn có một danh sách hữu hạn các ứng viên cho $x$ hay không?

## Một đối thủ có các hàm

Hãy đọc câu này như một trò chơi. Bạn nêu tên một người $x$. Sau đó một đối thủ nêu tên một người $y$, và đối thủ thắng nếu $x$ uống rượu còn $y$ thì không. Câu trả lời của đối thủ có thể phụ thuộc vào lựa chọn của bạn, nên nó là một hàm $f$ của $x$. Câu đã cho đúng nếu không có hàm $f$ nào thắng được mọi lựa chọn của bạn, nghĩa là nếu $\exists x \, (D(x) \to D(f(x)))$ đúng với mỗi $f$. Câu cuối cùng này chỉ có lượng từ tồn tại.

::: definition def:focl-herbrand-form (Dạng chuẩn Herbrand) {lean="none: Mathlib chưa có dạng chuẩn Herbrand"}
Cho $A$ là một câu dạng tiền tố $Q_1 x_1 \dots Q_n x_n \, M$ với ma trận $M$. Với mỗi $j$ mà $Q_j = \forall$, lấy một ký hiệu hàm mới $f_j$ có các đối số là các biến $x_i$ với $i < j$ và $Q_i = \exists$. Nếu không có biến nào như vậy thì $f_j$ là một hằng mới. Trong $M$, thay mỗi biến $x_j$ như vậy bằng $f_j$ với các đối số của nó, và gọi kết quả là $M^H$. **Dạng chuẩn Herbrand** $A^H$ của $A$ là câu $M^H$ với các lượng từ $\exists x_i$ của $A$ đứng ở phía trước. Với một tập $\Gamma$ gồm các câu dạng tiền tố, $\Gamma^H$ là tập các dạng chuẩn Herbrand của chúng, trong đó các câu khác nhau có các ký hiệu mới khác nhau.
:::

Chẳng hạn, $(\forall x \, \exists y \, \forall z \, R(x, y, z))^H$ là $\exists y \, R(a, y, f(y))$ với một hằng mới $a$ và một ký hiệu mới $f$. [[herbrand-normal-form|Dạng chuẩn Herbrand]] của câu về người uống rượu là $\exists x \, (D(x) \to D(f(x)))$. Đây là câu của @ex:focl-two-terms với $D$ thay cho $P$. Câu này hằng đúng logic, và nó cần hai hạng thức.

::: theorem thm:focl-herbrand-general (Định lý Herbrand cho mỗi câu) {lean="none: Mathlib chưa có định lý Herbrand"}
Cho $\Gamma$ là một tập hữu hạn các câu dạng tiền tố. Lấy ngôn ngữ của $\Gamma^H$, thêm một hằng nếu ngôn ngữ này không có hằng nào. Các điều sau tương đương:

1. Dãy suy diễn $\Gamma$ suy dẫn được.
2. Dãy suy diễn $\Gamma^H$ suy dẫn được.
3. Có hữu hạn trường hợp riêng đóng của các ma trận của $\Gamma^H$ cùng nhau hằng đúng.
:::

Mỗi công thức có một công thức dạng tiền tố tương đương (@thm:fol-prenex), nên định lý bao gồm mọi câu. Ta chỉ ra rằng 1 cho 2, rằng 2 cho 3 và rằng 3 cho 1.

::: proof
*Từ 1 tới 2.* Chỉ cần suy dẫn $\neg A, A^H$ với mỗi $A$ thuộc $\Gamma$. Khi đó các phép cắt trên các câu $A$ thay mỗi $A$ thuộc $\Gamma$ bằng $A^H$. Cho $A$ là $Q_1 x_1 \dots Q_n x_n \, M$. Lấy các biến mới $z_i$ cho các $i$ mà $Q_i = \exists$. Gọi $A_j$ là công thức $Q_{j+1} x_{j+1} \dots Q_n x_n \, M$ trong đó mỗi $x_i$ với $i \leq j$ được thay: bằng $z_i$ nếu $Q_i = \exists$, và bằng $f_i$ với các đối số $z_k$ của nó nếu $Q_i = \forall$. Gọi $A_j^H$ là ma trận $M^H$ với các lượng từ $\exists x_i$ cho $i > j$ đứng ở phía trước và với $z_i$ thay cho các biến $x_i$ còn lại. Ta suy dẫn $\neg A_j, A_j^H$ với $j = n, n-1, \dots, 0$.

Với $j = n$, dãy suy diễn có dạng $\neg B, B$, và @lem:focl-identity suy dẫn dãy này. Bây giờ giả sử $\neg A_j, A_j^H$ đã được suy dẫn với $j \geq 1$. Nếu $Q_j = \exists$, quy tắc cho $\exists$ với hạng thức $z_j$ suy ra $\neg A_j, A_{j-1}^H$. Khi đó $z_j$ không còn tự do trong công thức thứ hai, và quy tắc cho $\forall$ suy ra $\neg A_{j-1}, A_{j-1}^H$. Nếu $Q_j = \forall$ thì $A_j^H$ và $A_{j-1}^H$ là như nhau. Công thức $\neg A_{j-1}$ bắt đầu bằng $\exists x_j$, và quy tắc cho $\exists$ với hạng thức $f_j(\dots)$ suy ra nó từ $\neg A_j$. Với $j = 0$, ta có $\neg A, A^H$.

*Từ 2 tới 3.* Mọi công thức thuộc $\Gamma^H$ chỉ có lượng từ $\exists$. Theo @thm:focl-cut-elimination và @lem:focl-instances, một tập hữu hạn gồm các trường hợp riêng của các ma trận của chúng hằng đúng logic. Ta đặt một hằng vào chỗ của các biến tự do.

*Từ 3 tới 1.* Giả sử $\Gamma$ không suy dẫn được. Theo @cor:focl-complete, có một cấu trúc trong đó mọi $A$ thuộc $\Gamma$ đều sai. Khi đó $\neg A$ đúng, và $\neg A$ có $\forall x_i$ ở chỗ $A$ có $\exists x_i$, và có $\exists x_j$ ở chỗ $A$ có $\forall x_j$. Vậy ta có thể chọn cho các ký hiệu $f_j$ các hàm trả lời mỗi cách chọn các $x_i$ đứng trước: với các giá trị này, $\neg M^H$ đúng với mọi giá trị của các $x_i$. Trong cấu trúc có thêm các hàm này, mỗi trường hợp riêng của các ma trận của $\Gamma^H$ đều sai. Điều này mâu thuẫn với 3.
:::

Chứng minh từ 3 tới 1 đi qua một cấu trúc và chọn các hàm. Nó không cho một phép suy dẫn nào của $\Gamma$. Chứng minh sau đây cho một phép suy dẫn như vậy.

::: proposition prop:focl-herbrand-finite (Trở lại bằng các phương tiện hữu hạn) {lean="none: Mathlib chưa có định lý Herbrand"}
Cho $\Gamma$ là một tập hữu hạn các câu dạng tiền tố không có dấu $=$. Từ các trường hợp riêng đóng của các ma trận của $\Gamma^H$ cùng nhau hằng đúng, một chương trình tính ra một phép suy dẫn không có cắt của $\Gamma$.
:::

Trước hết ta xét câu về người uống rượu. Các trường hợp riêng cùng nhau hằng đúng là $D(c) \to D(f(c))$ và $D(f(c)) \to D(f(f(c)))$. Ký hiệu $f$ phải mất đi, vì nó không xuất hiện trong $\Gamma$. Ta viết biến $a$ thay cho hạng thức $f(c)$ và biến $b$ thay cho $f(f(c))$, rồi lần lượt khôi phục các lượng từ, đi từ trong ra ngoài. Gọi $S$ là câu về người uống rượu.

| Dãy suy diễn, từ trên xuống | Bước |
| --- | --- |
| $D(c) \to D(a), \ D(a) \to D(b)$ | hằng đúng logic, không có lượng từ |
| $D(c) \to D(a), \ \forall y \, (D(a) \to D(y))$ | với mọi, với biến riêng $b$ |
| $D(c) \to D(a), \ S$ | tồn tại, với hạng thức $a$ |
| $\forall y \, (D(c) \to D(y)), \ S$ | với mọi, với biến riêng $a$ |
| $S$ | tồn tại, với hạng thức $c$ |

Thứ tự là quan trọng. Biến $a$ xuất hiện trong công thức thứ hai, nên bước cho $a$ phải chờ. Biến $b$ thay cho hạng thức lớn hơn, và nó có thể đi trước.

::: proof
Gọi $I$ là tập các trường hợp riêng đã cho. Một *hạng thức Herbrand* là một hạng thức đóng bắt đầu bằng một trong các ký hiệu mới $f_j$. Chọn cho mỗi hạng thức Herbrand $s$ một biến $v_s$, các hạng thức khác nhau có các biến khác nhau. Với một hạng thức đóng $t$, gọi $t^\circ$ là $t$ trong đó mỗi hạng thức Herbrand lớn nhất $s$ được thay bằng $v_s$. Làm như vậy trong mọi công thức của $I$. Kết quả $I^\circ$ cũng hằng đúng logic: với các công thức không có dấu $=$, theo hệ quả (c) của @lem:focl-axioms, tính hằng đúng logic chỉ phụ thuộc vào việc những nguyên tử nào trùng nhau, và các nguyên tử trùng nhau thì vẫn trùng nhau.

Một trường hợp riêng thuộc $I$ ứng với một câu $A = Q_1 x_1 \dots Q_n x_n \, M$ thuộc $\Gamma$ và với các hạng thức đóng $t_i$ cho các $x_i$ mà $Q_i = \exists$. Với $Q_j = \forall$, ta viết $s_j$ cho hạng thức $f_j(\dots)$ có các đối số là các $t_i$ với $i < j$. Với $0 \leq k \leq n$, *trường hợp riêng từng phần* mức $k$ là $Q_{k+1} x_{k+1} \dots Q_n x_n \, M$ với $t_i^\circ$ hoặc $v_{s_i}$ thay cho mỗi $x_i$ mà $i \leq k$. Mức $n$ cho các công thức của $I^\circ$, và mức $0$ cho $A$.

Ta bắt đầu với dãy suy diễn hằng đúng logic $I^\circ$, dãy này có một phép suy dẫn theo @lem:focl-quantifier-free. Chừng nào còn một trường hợp riêng từng phần có mức $k \geq 1$, ta hạ một mức ở một trong số đó.

- Nếu có một trường hợp riêng từng phần với $Q_k = \exists$, ta lấy nó và dùng quy tắc cho $\exists$ với hạng thức $t_k^\circ$.
- Nếu không, ta có $Q_k = \forall$ đối với mọi trường hợp riêng từng phần còn lại có mức $k \geq 1$. Ta lấy một trường hợp riêng từng phần mà hạng thức $s_k$ của nó có số ký hiệu lớn nhất, và trong số đó lấy một cái có $k$ lớn nhất. Ta dùng quy tắc cho $\forall$ với biến riêng $v_{s_k}$.

Ta phải chỉ ra rằng $v_{s}$ với $s = s_k$ không tự do sau bước này. Giả sử nó tự do trong một trường hợp riêng từng phần mức $k'$ của một câu $A'$, với các hạng thức $t'_i$ và $s'_i$. Đó hoặc là một trường hợp riêng từng phần khác, hoặc là trường hợp riêng từng phần mới có mức $k' = k - 1$. Biến $v_s$ có thể vào đó theo hai cách.

Thứ nhất, $s$ có thể là một phần của $t'_i$ với $i \leq k'$ và $Q'_i = \exists$. Đối với trường hợp riêng từng phần mới, $t_i$ là một đối số của $s$, nên $s$ không phải là một phần của nó. Đối với một trường hợp riêng từng phần khác, ta có $Q'_{k'} = \forall$, nên $i < k'$, và $t'_i$ là một đối số của $s'_{k'}$. Khi đó $s'_{k'}$ có nhiều ký hiệu hơn $s$, trái với cách chọn của ta.

Thứ hai, $s$ có thể bằng $s'_i$ với $i \leq k'$. Các vị trí khác nhau có các ký hiệu khác nhau, nên $A' = A$ và $i = k$, và các đối số cũng bằng nhau. Trường hợp riêng từng phần mới bị loại, vì ở đó $i \leq k - 1$. Đối với một trường hợp riêng từng phần khác, ta có $k \leq k'$. Mọi đối số của $s_k$ đều là đối số của $s'_{k'}$, nên $s'_{k'}$ có số ký hiệu không ít hơn $s$. Theo cách chọn của ta, $k' = k$. Nhưng khi đó hai trường hợp riêng từng phần có cùng các hạng thức ở mọi chỗ, và chúng là một.

Vậy mỗi bước đều đúng. Các mức giảm dần, và cuối cùng mọi công thức đều thuộc $\Gamma$. Phép làm yếu thêm các công thức còn thiếu của $\Gamma$.
:::

Khi có dấu $=$, việc thay các hạng thức bằng các biến có thể thất bại. Chẳng hạn, cho $f$ là một ký hiệu mới. Khi đó $c \neq d, f(c) = f(d)$ là một tiên đề, nhưng $c \neq d, a = b$ thì không. Vì vậy một chứng minh hữu hạn cần làm nhiều việc hơn. Về phép Skolem hóa trong các lý thuyết cổ điển, xem [@avigad2022, Mục 7.5].

## Phép tìm kiếm không có cận tính được

::: proposition prop:focl-no-bound (Không có cận tính được cho các hạng thức) {lean="none: Mathlib chưa có kết quả không quyết định được này"}
Cho $A$ là một công thức không có lượng từ. Một *cận độ sâu* cho câu $\exists \vec x \, A$ là một số $N$ có tính chất sau: nếu $\exists \vec x \, A$ hằng đúng logic thì có hữu hạn trường hợp riêng đóng của $A$, với các hạng thức có độ sâu nhiều nhất là $N$, cùng nhau hằng đúng. Không có chương trình nào tính được một cận độ sâu cho mỗi câu như vậy.
:::

::: proof
Giả sử có một chương trình như vậy. Cho $\varphi$ là một câu của ngôn ngữ hữu hạn trong @thm:henk-church. Tính một dạng tiền tố của $\varphi$ và dạng chuẩn Herbrand $\exists \vec x \, A$ của dạng tiền tố này, rồi để chương trình cho ra $N$. Có hữu hạn hạng thức đóng với độ sâu nhiều nhất là $N$. Theo @lem:focl-quantifier-free, hãy kiểm tra xem mọi trường hợp riêng của $A$ với các hạng thức này có cùng nhau hằng đúng hay không. Theo @thm:focl-herbrand-general, câu trả lời là “có” khi và chỉ khi $\varphi$ hằng đúng logic. Như vậy một chương trình sẽ quyết định được những câu nào của ngôn ngữ này hằng đúng logic, và @thm:henk-church loại trừ điều đó.
:::

## Các hàm Skolem

Dạng chuẩn Herbrand được đặt ra cho một câu mà ta muốn chứng minh. Đối với một tiên đề, cùng ý tưởng ấy có chiều ngược lại. Một tiên đề $\forall x \, \exists y \, R(x, y)$ hứa hẹn một đối tượng $y$ cho mỗi $x$. Ta có thể đặt tên cho đối tượng này là $f(x)$ và dùng $\forall x \, R(x, f(x))$ thay cho tiên đề cũ. Tiên đề mới là phổ dụng, nên @thm:focl-herbrand áp dụng được. Nhưng tiên đề mới nói nhiều hơn tiên đề cũ. Nó có chứng minh được nhiều điều hơn về $R$ hay không?

::: definition def:focl-skolemization (Phép Skolem hóa) {lean="none: Mathlib có các hàm Skolem cho mọi công thức của một ngôn ngữ cùng một lúc, nhưng chưa có cho riêng một công thức"}
Cho $\exists y \, \varphi$ là một công thức của một ngôn ngữ $\mathcal{L}$ với các biến tự do là $\vec x$. Một *ký hiệu hàm Skolem* cho công thức này là một ký hiệu hàm mới $f_\varphi$ với các đối số $\vec x$. *Tiên đề Skolem* của ký hiệu này là câu
$$ \forall \vec x \, \bigl( \exists y \, \varphi(\vec x, y) \to \varphi(\vec x, f_\varphi(\vec x)) \bigr). $$
Cho $T$ là một lý thuyết trong $\mathcal{L}$. Đặt $\mathcal{L}_0 = \mathcal{L}$, và đặt $\mathcal{L}_{i+1}$ là $\mathcal{L}_i$ cùng với một ký hiệu hàm Skolem cho mỗi công thức $\exists y \, \varphi$ của $\mathcal{L}_i$ chưa có ký hiệu nào như vậy. **Phép Skolem hóa** biến $T$ thành lý thuyết $T^S$, gồm $T$ cùng với các tiên đề Skolem của mọi ký hiệu này, trong hợp của các ngôn ngữ $\mathcal{L}_i$.
:::

Trong F2, một hàm Skolem là một hàm trên một cấu trúc (@def:lsk-skolem-function). Ở đây $f_\varphi$ là một ký hiệu, và một tiên đề nói ký hiệu này làm gì. Ta cần các ngôn ngữ $\mathcal{L}_i$ vì một công thức có $f_\varphi$ có thể có các lượng từ tồn tại của riêng nó. Trong $T^S$, mỗi công thức tương đương với một công thức không có lượng từ: công thức $\exists y \, \varphi$ tương đương với $\varphi(\vec x, f_\varphi(\vec x))$, và ta làm từ trong ra ngoài.

::: theorem thm:focl-skolem-conservative (Các hàm Skolem là bảo toàn) {lean="none: Mathlib có các hàm Skolem, nhưng chưa có mệnh đề này về các lý thuyết"}
Cho $T$ là một lý thuyết trong $\mathcal{L}$.

1. Lý thuyết $T$ cùng với một tiên đề Skolem là một mở rộng bảo toàn của $T$ (@def:hilp-conservative).
2. Lý thuyết $T^S$ là một mở rộng bảo toàn của $T$.

Vậy mỗi câu của $\mathcal{L}$ mà lý thuyết lớn hơn chứng minh được là một định lý của $T$.
:::

::: proof
Cho $\mathfrak{M}$ là một mô hình của $T$. Ta biến nó thành một mô hình của lý thuyết lớn hơn mà không thay đổi miền và cũng không thay đổi các ký hiệu của $\mathcal{L}$.

Với phần 1, cho $\exists y \, \varphi(\vec x, y)$ là công thức đang xét. Với mỗi bộ $\vec m$ gồm các phần tử, ta chọn cho $f_\varphi(\vec m)$ một phần tử $b$ sao cho $\varphi(\vec m, b)$ đúng, nếu có phần tử như vậy, và chọn một phần tử bất kỳ trong trường hợp còn lại. Ta làm được việc này vì miền không rỗng. Khi đó tiên đề Skolem đúng. Với phần 2, ta làm như vậy cho mọi ký hiệu mới của $\mathcal{L}_1$, rồi cho các ký hiệu mới của $\mathcal{L}_2$, và cứ thế tiếp tục. Tiên đề chọn thực hiện mọi lựa chọn này.

Bây giờ giả sử lý thuyết lớn hơn chứng minh một câu $\psi$ của $\mathcal{L}$. Theo tính đúng đắn (@thm:fnd-soundness), $\psi$ đúng trong cấu trúc có thêm các ký hiệu mới, và do đó $\psi$ đúng trong $\mathfrak{M}$, vì $\psi$ không có ký hiệu mới nào. Điều này đúng với mỗi mô hình $\mathfrak{M}$ của $T$. Theo tính đầy đủ (@prop:henk-any-language), $T$ chứng minh $\psi$.
:::

Chứng minh này đi qua các mô hình. Nó chỉ ra rằng có một chứng minh của $\psi$ trong $T$, và nó không biến đổi một chứng minh cho trước thành chứng minh ấy. Trong một trường hợp, ta cũng làm được việc này. Với một câu dạng tiền tố $A$, gọi *dạng Skolem* $A^S$ là $\neg ((\neg A)^H)$. Dạng này thay mỗi biến có lượng từ $\exists$ bằng một hàm của các biến có lượng từ $\forall$ đứng trước nó, và nó là một câu phổ dụng. Cho $T$ là một lý thuyết với các tiên đề dạng tiền tố và $\psi$ là một câu dạng tiền tố, và giả sử dấu $=$ không xuất hiện. Giả sử các dạng Skolem của các tiên đề chứng minh $\psi$. Khi đó một dãy suy diễn gồm các công thức $(\neg A)^H$ và $\psi$ suy dẫn được, và theo các bước từ 1 tới 3 trong @thm:focl-herbrand-general, có các trường hợp riêng cho các dạng chuẩn Herbrand của tất cả các công thức này. @prop:focl-herbrand-finite lập một phép suy dẫn của các công thức $\neg A$ và $\psi$, và đó là một chứng minh của $\psi$ từ $T$. Mọi bước đều là các phép toán hữu hạn trên các phép suy dẫn.

::: pitfall pit:focl-skolem-schema (Các lược đồ tiên đề không lớn lên)
Trong $T^S$, các tiên đề của $T$ giữ nguyên như cũ. Nếu $T$ có một lược đồ, với một tiên đề cho mỗi công thức của $\mathcal{L}$, thì các công thức có ký hiệu Skolem không nhận được tiên đề nào từ lược đồ. Điều này tạo ra sự khác biệt trong ZF, lý thuyết có lược đồ tiên đề thay thế. Giả sử lược đồ thay thế cũng đúng cho các công thức có ký hiệu Skolem. Với một tập $u$ gồm các tập không rỗng, ký hiệu $f$ cho $\exists y \, (y \in x)$ chọn ra một phần tử của mỗi $x \in u$, và lược đồ thay thế lập tập các cặp $(x, f(x))$. Đây là tiên đề chọn. Nhưng ZF không chứng minh tiên đề chọn, nếu ZF phi mâu thuẫn [@cohen1963]. Vậy lý thuyết lớn hơn này không bảo toàn trên ZF.
:::

::: check chk:focl-skolem

1. Nêu dạng chuẩn Herbrand của $\forall x \, \exists y \, \forall z \, \exists w \, R(x, y, z, w)$.
2. Trong bảng cho câu về người uống rượu, hãy đổi chỗ hai bước cho $\forall$. Khi đó bước nào sai?
3. Tiên đề Skolem cho $\exists y \, \varphi$ đúng trong một cấu trúc mà $\exists y \, \varphi$ sai với mọi $\vec x$. Vì sao?
4. Phần nào của @thm:focl-skolem-conservative có ở đây một chứng minh biến đổi các phép suy dẫn, và với những điều kiện nào?
:::
