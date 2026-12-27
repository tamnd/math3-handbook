---
title: "Bài tập"
source: content/F13-proof-theory/02-cuts-and-herbrand/exercises.md
source_hash: "338a7edd"
translator: agent
reviewed_by: ""
---

::: exercise exr:focl-normal-forms {level=1}
Viết các công thức sau ở dạng chuẩn phủ định và nêu hạng của chúng. Đọc $\to$ như trong @sec:focl-calculus.

1. Công thức $\neg (P(x) \wedge (Q(x) \to P(y)))$
2. Công thức $\neg \forall x \, \exists y \, (R(x, y) \to P(x))$
3. Công thức $\exists x \, P(x) \to \forall y \, P(y)$
:::

::: exercise exr:focl-excluded-middle {level=1}
Cho $A = \forall x \, (P(x) \wedge Q(x))$. Hãy suy dẫn $A \vee \neg A$ không dùng phép cắt. So sánh chiều cao với cận của @lem:focl-identity.
:::

::: exercise exr:focl-read-height {level=1}
Một phép suy dẫn của $\exists x \, \neg P(x), \ P(c) \wedge P(d)$ kết thúc bằng một phép cắt trên $\forall x \, P(x)$. Tiền đề có $\forall x \, P(x)$ được suy dẫn như trong @lem:focl-identity, với công thức kia được thêm vào nhờ phép làm yếu. Tiền đề có $\exists x \, \neg P(x)$ được suy dẫn từ các tiên đề $P(c), \neg P(c)$ và $P(d), \neg P(d)$ như trong @ex:focl-one-cut. Tìm chiều cao, hạng cắt và số dãy suy diễn của toàn bộ phép suy dẫn. Phép cắt có cần thiết không?
:::

::: exercise exr:focl-herbrand-form {level=1}
Nêu các dạng chuẩn Herbrand của $\exists x \, \forall y \, R(x, y)$ và của $\forall y \, \exists x \, R(x, y)$. Dùng @thm:focl-herbrand-general, chỉ ra rằng cả hai câu đều không hằng đúng logic.
:::

::: exercise exr:focl-invert-forall {level=2}
Viết đầy đủ chứng minh của phần 4 trong @lem:focl-inversion. Bạn dùng điều kiện biến riêng không tự do trong kết luận ở chỗ nào? Nêu lý do vì sao chiều cao không tăng trong trường hợp quy tắc cuối lập $\forall x \, A$.
:::

::: exercise exr:focl-drinker {level=2}
Hãy suy dẫn $\exists x \, \forall y \, (D(x) \to D(y))$ không dùng phép cắt, trong một ngôn ngữ có hằng $c$. Các bước cho $\exists$ dùng những hạng thức nào? Chiều cao là bao nhiêu?
:::

::: exercise exr:focl-two-needed {level=2}
Gọi $S$ là câu của @exr:focl-drinker. Chỉ ra rằng trong mỗi phép suy dẫn không có cắt của $S$, các bước cho $\exists$ dùng ít nhất hai hạng thức khác nhau. (Dùng @lem:focl-instances và điều kiện về biến riêng.)
:::

::: exercise exr:focl-no-herbrand {level=2}
Cho $A(x)$ là một công thức. Với $\exists x \, A(x)$ mà $A$ không có lượng từ, @thm:focl-herbrand cho một phép tuyển hằng đúng logic $A(t_1) \vee \dots \vee A(t_m)$ với các hạng thức đóng. Chỉ ra rằng điều này không còn đúng với $A(x) = \forall y \, (D(x) \to D(y))$: dù ngôn ngữ có những ký hiệu hàm nào, không có phép tuyển nào thuộc dạng này là hằng đúng logic. Vì sao điều này không mâu thuẫn với @thm:focl-herbrand-general?
:::

::: exercise exr:focl-dense-orders {level=2}
Gọi $T$ là lý thuyết có các tiên đề $\forall x \, \neg (x < x)$, $\forall x \, \forall y \, \forall z \, (x < y \wedge y < z \to x < z)$ và $\forall x \, \forall y \, \exists z \, (x < y \to x < z \wedge z < y)$.

1. Thay tiên đề thứ ba bằng một tiên đề phổ dụng với một ký hiệu hàm mới $b$. Vì sao lý thuyết mới không chứng minh câu mới nào chỉ nói về $<$?
2. Thêm các hằng $c$ và $d$ và tiên đề $c < d$. Tìm các hạng thức đóng $t_1$ và $t_2$ cho $\exists x \, \exists y \, (c < x \wedge x < y \wedge y < d)$, và các trường hợp riêng của các tiên đề cần dùng.
:::

::: exercise exr:focl-interpolant {level=2}
Cho $A = \forall x \, (P(x) \wedge Q(x))$ và $B = \forall y \, (P(y) \vee U(y))$. Hãy suy dẫn $\neg A, B$ không dùng phép cắt, và tính công thức nội suy theo chứng minh của @lem:focl-maehara, từ tiên đề đi xuống.
:::

::: exercise exr:focl-interpolation-equality {level=2}
Cho $A$ và $B$ là các công thức của một ngôn ngữ có các ký hiệu quan hệ và đẳng thức, sao cho $A \to B$ hằng đúng logic. Với một công thức $A$, gọi $E_A$ là phép hội của các câu sau: câu nói rằng $=$ là một quan hệ tương đương, và câu $\forall \vec x \, \forall \vec y \, (x_1 = y_1 \wedge \dots \wedge x_n = y_n \wedge P(\vec x) \to P(\vec y))$ với mỗi ký hiệu quan hệ $P$ trong $A$.

1. Coi $=$ là một ký hiệu quan hệ thông thường. Chỉ ra rằng $E_A \wedge A \to (E_B \to B)$ vẫn hằng đúng logic.
2. Tìm một công thức $C$ có các ký hiệu quan hệ, trừ $=$, là chung của $A$ và $B$, sao cho $A \to C$ và $C \to B$ hằng đúng logic khi có đẳng thức.
:::

::: exercise exr:focl-short-three {level=2}
Viết lập luận của @ex:focl-short cho $k = 3$, với bổ đề $A_3(0)$. Sau đó tính các chiều cao $p_i$, $e_i$ và $d_i$ trong chứng minh của @thm:focl-lower-bound với $k = 3$, và kiểm tra rằng toàn bộ phép suy dẫn có chiều cao 33.
:::

::: exercise exr:focl-fewest {level=2 compute=true}
Với mỗi câu, tìm số nhỏ nhất các trường hợp riêng đóng của ma trận của câu đó sao cho chúng cùng nhau hằng đúng. Dùng hàm `Fewest` của `examples/F13/herbrand`, hoặc một chương trình của riêng bạn. Sau đó giải thích hai trong số các kết quả. Ngôn ngữ có các hằng và các ký hiệu hàm xuất hiện trong câu.

1. Câu $\exists x \, (P(x) \to P(a))$
2. Câu $\exists x \, (P(f(x)) \to P(x))$, với hằng $a$
3. Câu $\exists x \, (P(x) \to P(a) \wedge P(b) \wedge P(d))$
4. Câu $\exists x \, (\neg P(a) \vee (P(x) \wedge \neg P(f(x))) \vee P(f(f(f(f(a))))))$
5. Câu $\exists x \, (f(f(f(x))) \neq x \vee f(f(f(f(f(x))))) \neq x \vee f(x) = x)$, với hằng $a$
:::

::: exercise exr:focl-lean-reduction {level=2 lean=true}
Chứng minh @lem:focl-reduction trong Lean cho phép tính không có lượng từ. Định nghĩa các công thức từ các literal (một dấu và một số), phép hội và phép tuyển, với phủ định và hạng là các hàm. Lấy các tập công thức làm dãy suy diễn, và một vị từ quy nạp $D\ r\ h\ G$ để diễn đạt “$G$ có một phép suy dẫn với chiều cao nhiều nhất là $h$ và với các công thức cắt có hạng nhỏ hơn $r$”. Cho mỗi quy tắc giữ lại công thức chính của nó. Chứng minh phép làm yếu và phép nghịch đảo trước.
:::

::: exercise exr:focl-beth {level=3}
Cho $A(P)$ là một câu có một ký hiệu quan hệ $P$ với $n$ ngôi và có các ký hiệu quan hệ khác, trong một ngôn ngữ không có ký hiệu hàm, không có hằng và không có đẳng thức. Cho $P'$ là một ký hiệu mới với $n$ ngôi. Giả sử
$$ A(P) \wedge A(P') \to \forall \vec x \, (P(\vec x) \leftrightarrow P'(\vec x)) $$
hằng đúng logic. Như vậy câu $A$ *xác định* $P$. Chỉ ra rằng có một công thức $C(\vec x)$ không có $P$ sao cho $A(P) \to \forall \vec x \, (P(\vec x) \leftrightarrow C(\vec x))$ hằng đúng logic. Đây là định lý Beth về các định nghĩa [@beth1953].
:::

::: exercise exr:focl-complete {level=3}
Cho $\Gamma$ là một dãy suy diễn không có dấu $=$. Chứng minh trực tiếp, không dùng khử cắt, rằng $\Gamma$ có một phép suy dẫn không có cắt nếu $\Gamma$ hằng đúng logic.

1. Mô tả một phép tìm kiếm dựng một cây từ $\Gamma$ đi lên. Mỗi quy tắc giữ lại công thức chính của nó. Mỗi công thức trên một nhánh được xử lý lặp đi lặp lại. Với $\vee$, cả hai thành phần được thêm vào, và với $\wedge$ thì có hai nhánh. Với $\forall$, ta dùng một biến mới, và với $\exists$, mỗi hạng thức đều đến lượt.
2. Nếu phép tìm kiếm không kết thúc, dùng @thm:psc-konig để tìm một nhánh vô hạn.
3. Dựng từ các hạng thức một cấu trúc trong đó mỗi công thức trên nhánh này đều sai.
:::

::: exercise exr:focl-permute {level=3}
Hai bước cho lượng từ đứng kế tiếp nhau trong một phép suy dẫn không có cắt.

1. Giả sử bước ở trên suy ra $\exists x \, A$ từ $A[t/x]$ và bước ở dưới suy ra $\exists y \, B$ từ $B[u/y]$, trong đó $\exists x \, A$ không phải là công thức $B[u/y]$. Chỉ ra rằng hai bước có thể đổi thứ tự.
2. Đưa ra một phép suy dẫn trong đó một bước cho $\exists$ đứng ở trên một bước cho $\forall$, công thức chính của bước này không phải là thành phần của công thức chính của bước kia, và hai bước không thể đổi thứ tự.
3. Phần 2 nói gì về thứ tự của các bước trong chứng minh của @thm:focl-midsequent?
:::

::: exercise exr:focl-monadic {level=4 source=lowenheim1915}
Một công thức là *đơn ngôi* nếu nó chỉ có các ký hiệu quan hệ một ngôi, không có ký hiệu hàm, không có hằng và không có đẳng thức. Löwenheim đã chứng minh năm 1915 rằng có thể quyết định được những câu đơn ngôi nào hằng đúng logic. Hãy chứng minh điều này bằng định lý Herbrand.

1. Chỉ ra rằng mỗi công thức đơn ngôi tương đương với một công thức được dựng bằng $\wedge$ và $\vee$ từ các công thức không có lượng từ và các câu $\forall x \, M$ và $\exists x \, M$. Ở đây $M$ không có lượng từ và chỉ có biến $x$.
2. Suy ra rằng mỗi câu đơn ngôi tương đương với một câu $\forall y_1 \dots \forall y_m \, \exists x_1 \dots \exists x_n \, M$ với $M$ không có lượng từ.
3. Dạng chuẩn Herbrand của câu này là gì? Có bao nhiêu hạng thức đóng?
4. Mô tả phương pháp quyết định.
:::
