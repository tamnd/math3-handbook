---
title: "Phi mâu thuẫn nếu lý thuyết kia phi mâu thuẫn"
source: content/F13-proof-theory/01-hilberts-program/06-hilp-relative.md
source_hash: "1060e4ac"
translator: agent
reviewed_by: ""
---

Lý thuyết $\mathsf{PRA}$ không thể chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn. Nó chứng minh được nhiều mệnh đề có dạng “nếu $T$ phi mâu thuẫn thì $S$ cũng vậy”. Một mệnh đề như thế chuyển mối nghi ngờ từ một lý thuyết sang một lý thuyết khác. Đây là một phần thực hiện được của chương trình Hilbert, và mục này chỉ ra khi nào điều đó xảy ra.

## Phép diễn giải giữa các lý thuyết

F2 đã định nghĩa một phép diễn giải của một cấu trúc trong một cấu trúc khác (@def:dfn-interpretation). Ta cần cùng ý tưởng đó cho các lý thuyết, trong đó các chứng minh thay cho tính đúng. Dạng dùng ở đây đơn giản hơn: đúng một đối tượng của $T$ đóng vai trò của một đối tượng của $S$.

::: definition def:hilp-theory-interpretation (Phép diễn giải của một lý thuyết) {lean="none: Mathlib có các ánh xạ giữa các ngôn ngữ, nhưng chưa có phép diễn giải của các lý thuyết"}
Cho $S$ và $T$ là các lý thuyết, và cho ngôn ngữ của $S$ có hữu hạn ký hiệu. Một *phép diễn giải* $\iota$ của $S$ trong $T$ gồm các công thức của $T$. Có một công thức $\delta(x)$ cho *miền*. Có một công thức $R^{\iota}(\vec{x})$ cho mỗi ký hiệu quan hệ $R$ của $S$, và một công thức $f^{\iota}(\vec{x}, y)$ cho mỗi ký hiệu hàm hoặc hằng $f$ của $S$. Bản dịch $A^{\iota}$ của một công thức $A$ thay các ký hiệu của $S$ bằng các công thức này và giới hạn mọi lượng từ vào $\delta$. Đẳng thức vẫn là đẳng thức. Lý thuyết $T$ phải chứng minh:

1. công thức $\exists x \, \delta(x)$;
2. với mỗi $f$: nếu $\delta$ đúng cho mọi thành phần của $\vec{x}$ thì đúng một $y$ thỏa mãn $\delta(y)$ và $f^{\iota}(\vec{x}, y)$;
3. công thức $A^{\iota}$ với mỗi tiên đề $A$ của $S$.
:::

Một công thức nguyên tử có một hạng thức nằm trong một hạng thức khác thì trước hết được viết với các biến mới cho các giá trị bên trong, như trong @def:hilp-contains-pra. Từ “giới hạn” có nghĩa là $\forall x \, A$ trở thành $\forall x \, (\delta(x) \rightarrow A^{\iota})$ và $\exists x \, A$ trở thành $\exists x \, (\delta(x) \wedge A^{\iota})$.

::: example ex:hilp-even-numbers (Số học trên các số chẵn)
Ta diễn giải $\mathsf{PA}$ trong $\mathsf{PA}$ với miền là các số chẵn. Số $2n$ đóng vai trò của $n$. Vì vậy, đặt
$$ \begin{aligned} & \delta(x) \colon \exists z \; x = z + z , & & S^{\iota}(x, y) \colon y = S(S(x)) , \\ & {+}^{\iota}(x, z, y) \colon y = x + z , & & {\cdot}^{\iota}(x, z, y) \colon y + y = x \cdot z . \end{aligned} $$
Hằng 0 và thứ tự được giữ nguyên. Phép nhân cần một sự điều chỉnh: đóng vai trò của $m \cdot n$ là $2mn$, tức là một nửa của $2m \cdot 2n$. Câu đúng $SS0 + SS0 = SSSS0$ trở thành mệnh đề $4 + 4 = 8$ về các số của $\mathsf{PA}$.

Lý thuyết $\mathsf{PA}$ chứng minh hai điều kiện đầu bằng các luật của nó về các số chẵn (@prop:pa-division). Nó chứng minh các bản dịch của tám tiên đề của $\mathsf{Q}$. Tiên đề quy nạp cho một công thức $A(x)$ trở thành
$$ A^{\iota}(0) \wedge \forall x \, \bigl( \delta(x) \rightarrow ( A^{\iota}(x) \rightarrow A^{\iota}(S(S(x))) ) \bigr) \rightarrow \forall x \, ( \delta(x) \rightarrow A^{\iota}(x) ) , $$
và $\mathsf{PA}$ chứng minh điều này bằng quy nạp của chính nó theo $z$ cho công thức $A^{\iota}(z + z)$. Có vô hạn tiên đề quy nạp, và một mẫu chứng minh chung dùng được cho tất cả. Một chương trình máy tính có thể viết ra chứng minh khi nhận được $A$.
:::

Nếu $\iota$ là một phép diễn giải của $S$ trong $T$ và $T$ phi mâu thuẫn thì $S$ phi mâu thuẫn. Với các mô hình, điều này được chứng minh ngắn gọn. Lấy một mô hình của $T$. Các phần tử thỏa mãn $\delta$, với các quan hệ và các hàm cho bởi các công thức, tạo thành một mô hình của $S$, nên $S$ phi mâu thuẫn (@cor:fnd-consistent-if-model). Nhưng lập luận này là lý tưởng. Nó dùng định lý đầy đủ, và mô hình có thể vô hạn. Ta muốn có mệnh đề này trong $\mathsf{PRA}$, và ở đó ta phải làm việc với các chứng minh.

::: theorem thm:hilp-relative (Tính phi mâu thuẫn tương đối trong $\mathsf{PRA}$) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $S$ và $T$ là các lý thuyết có danh sách tiên đề đệ quy nguyên thủy, và cho $\iota$ là một phép diễn giải của $S$ trong $T$. Giả sử một trong các điều kiện sau đúng:

1. lý thuyết $S$ được cho bởi một danh sách hữu hạn các tiên đề;
2. có một hàm đệ quy nguyên thủy $g$ sao cho $\mathsf{PRA}$ chứng minh: với mỗi $n$, $g(n)$ là một chứng minh trong $T$ của bản dịch của tiên đề thứ $n$ của $S$.

Khi đó $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \mathrm{Con}_S$.
:::

Các lý thuyết $S$ và $T$ không cần chứa $\mathsf{PRA}$. Ở đây $\mathrm{Con}_T$ nói rằng không $p$ nào là một chứng minh của $\bot$ trong $T$, và $\mathsf{PRA}$ nói được điều này cho mỗi danh sách tiên đề đệ quy nguyên thủy.

::: proof
Kế hoạch là định nghĩa một hàm đệ quy nguyên thủy $r$ biến một chứng minh của $\bot$ trong $S$ thành một chứng minh của $\bot$ trong $T$. Sau đó ta kiểm tra trong $\mathsf{PRA}$ rằng $r$ làm được điều này.

*Điều kiện thứ nhất cho điều kiện thứ hai.* Nếu $A_1, \dots, A_j$ là các tiên đề của $S$ thì $T$ có các chứng minh cố định của $A_1^{\iota}, \dots, A_j^{\iota}$. Lấy $g$ là hàm chọn trong $j$ mã này. Theo @lem:hilp-computes, $\mathsf{PRA}$ chứng minh rằng mỗi mã trong đó qua được phép kiểm tra.

*Dịch một phép suy dẫn.* Cho $D$ là một phép suy dẫn trong ngôn ngữ của $S$, với các giả thiết mở $C_1, \dots, C_j$ và kết luận $B$. Bằng đệ quy theo $D$, ta dựng một phép suy dẫn $D^{\iota}$ trong ngôn ngữ của $T$. Kết luận của nó là $B^{\iota}$. Các giả thiết mở của nó nằm trong số $C_1^{\iota}, \dots, C_j^{\iota}$, các công thức $\delta(x)$ cho những biến $x$ tự do ở đâu đó trong $D$, và hữu hạn định lý của $T$ từ hai điều kiện đầu của @def:hilp-theory-interpretation.

- Các quy tắc cho các liên từ vẫn như cũ, vì phép dịch không thay đổi các liên từ.
- Với quy tắc ${\forall}\mathrm{I}$, ta có một phép suy dẫn của $B^{\iota}(y)$, trong đó $\delta(y)$ có thể là một giả thiết mở. Ta rút bỏ giả thiết này bằng ${\to}\mathrm{I}$ rồi dùng ${\forall}\mathrm{I}$. Như vậy ta được $\forall x \, (\delta(x) \rightarrow B^{\iota}(x))$. Điều kiện về $y$ vẫn đúng.
- Xét quy tắc ${\forall}\mathrm{E}$ với một hạng thức $t$. Bằng đệ quy theo $t$, điều kiện thứ hai cho một phép suy dẫn của mệnh đề “đúng một $y$ với $\delta(y)$ là giá trị của $t$”. Các giả thiết của phép suy dẫn này là $\delta(x)$ cho các biến $x$ của $t$. Công thức $B(t)^{\iota}$ tương đương với $B^{\iota}(y)$ cho $y$ này, bằng đệ quy theo $B$. Vậy $\forall x \, (\delta(x) \rightarrow B^{\iota}(x))$ cho $B(t)^{\iota}$.
- Quy tắc ${\exists}\mathrm{I}$ và các quy tắc cho đẳng thức cũng có các hạng thức, và $y$ thế chỗ $t$ theo cùng cách đó.
- Quy tắc ${\exists}\mathrm{E}$ rút bỏ một giả thiết $B(y)$. Sau khi dịch, giả thiết được rút bỏ là $\delta(y) \wedge B^{\iota}(y)$, và nó cho cả $\delta(y)$ lẫn $B^{\iota}(y)$.

Mỗi trường hợp thêm một mảnh suy dẫn mà ta viết ra được từ $B$, $t$ và hữu hạn công thức của $\iota$. Vì vậy $D \mapsto D^{\iota}$ là đệ quy nguyên thủy trên các mã, theo phép đệ quy theo toàn bộ giá trị trước.

*Phần kết.* Cho $D$ là một chứng minh của $\bot$ trong $S$. Các giả thiết mở của nó là các tiên đề của $S$. Trong $D^{\iota}$, ta đặt chứng minh $g(n)$ lên trên bản dịch của tiên đề thứ $n$, và đặt các chứng minh cố định lên trên các định lý khác của $T$. Các giả thiết còn lại chỉ là các công thức $\delta(z)$ cho một số biến $z$. Vì $T$ chứng minh $\exists z \, \delta(z)$ và $\bot$ không có biến tự do, quy tắc ${\exists}\mathrm{E}$ bỏ đi từng giả thiết này một. Kết quả $r(D)$ là một chứng minh của $\bot$ trong $T$.

*Trong $\mathsf{PRA}$.* Mệnh đề “Nếu $D$ qua được phép kiểm tra các phép suy dẫn thì $D^{\iota}$ cũng qua được, với các giả thiết đã nêu” là một công thức không có lượng từ không bị chặn. Lý thuyết $\mathsf{PRA}$ chứng minh công thức này bằng quy nạp mạnh theo mã của $D$, với một trường hợp cho mỗi quy tắc. Điều kiện thứ hai nói rằng $\mathsf{PRA}$ cũng biết như vậy về các giá trị của $g$. Vậy $\mathsf{PRA}$ chứng minh: nếu $p$ là một chứng minh của $\bot$ trong $S$ thì $r(p)$ là một chứng minh của $\bot$ trong $T$. Từ đó ta được $\neg \mathrm{Con}_S \rightarrow \neg \mathrm{Con}_T$.
:::

Điều kiện 2 đúng cho @ex:hilp-even-numbers. Một lập luận hữu hạn luận không thể dùng vô hạn chứng minh riêng rẽ. Nó cần một quy tắc chung viết ra các chứng minh ấy, và một chứng minh hữu hạn luận rằng quy tắc này đúng. Nếu không điều kiện nào trong hai điều kiện đúng thì kết luận có thể sai. @exr:hilp-bare-interpretation có một lý thuyết $S$ với cùng các định lý như $\mathsf{PA}$, nên phép đồng nhất diễn giải $S$ trong $\mathsf{PA}$. Nhưng $\mathsf{PRA}$ không chứng minh rằng $S$ phi mâu thuẫn nếu $\mathsf{PA}$ phi mâu thuẫn.

F7 đã dùng tính phi mâu thuẫn tương đối để so sánh các lý thuyết theo độ mạnh (@sec:tstr-ways), với $\mathsf{PA}$ là lý thuyết chứng minh phép kéo theo. Lý thuyết tập hợp là một trường hợp điển hình. Nó diễn giải $\mathsf{PA}$ với các số thứ tự hữu hạn làm các số, và một mẫu chung chứng minh các bản dịch của mọi tiên đề quy nạp. Vì vậy $\mathsf{PRA}$ chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn nếu lý thuyết tập hợp phi mâu thuẫn. Nếu lý thuyết tập hợp phi mâu thuẫn thì không có phép diễn giải nào thuộc loại này đi theo chiều ngược lại. Thật vậy, nếu có thì $\mathsf{PRA}$ sẽ chứng minh rằng $\mathrm{Con}_{\mathsf{PA}}$ kéo theo tính phi mâu thuẫn của lý thuyết tập hợp. Nhưng lý thuyết tập hợp chứng minh $\mathrm{Con}_{\mathsf{PA}}$, nên nó sẽ chứng minh tính phi mâu thuẫn của chính nó, trái với @thm:hilp-second.

## Mở rộng bảo toàn

Tính phi mâu thuẫn chỉ liên quan tới một công thức, đó là $\bot$. Cùng câu hỏi đó có nghĩa cho các công thức khác: lý thuyết lớn hơn có chứng minh điều gì mới về các đối tượng của lý thuyết nhỏ hơn hay không?

::: definition def:hilp-conservative (Mở rộng bảo toàn) {lean="none: Mathlib không có phép suy dẫn cho logic bậc nhất"}
Cho ngôn ngữ của $S$ là một phần của ngôn ngữ của $T$, và cho $T$ chứng minh mọi định lý của $S$. Cho $\Phi$ là một tập các câu của $S$. Lý thuyết $T$ là *bảo toàn trên $S$ đối với $\Phi$* nếu $S$ chứng minh mỗi câu của $\Phi$ mà $T$ chứng minh. Nếu $\Phi$ là tập tất cả các câu của $S$ thì $T$ là một **mở rộng bảo toàn** của $S$.
:::

Nếu $T$ chứa $\mathsf{PRA}$ qua một phép dịch, ta nói $T$ bảo toàn trên $\mathsf{PRA}$ đối với $\Phi$ nếu $T \vdash A^{\circ}$ kéo theo $\mathsf{PRA} \vdash A$ với mỗi $A$ trong $\Phi$.

::: example ex:hilp-conservative (Ký hiệu mới và tiên đề mới)
Thêm vào $\mathsf{PA}$ một ký hiệu hàm $q$ và một tiên đề, $\forall x \, (q(x) \cdot q(x) \le x \wedge x < S(q(x)) \cdot S(q(x)))$, nên $q(x)$ là phần nguyên của $\sqrt{x}$. Mỗi mô hình của $\mathsf{PA}$ có đúng một hàm như vậy, vì $\mathsf{PA}$ chứng minh rằng đúng một $y$ có tính chất này. Do đó mỗi mô hình của $\mathsf{PA}$ trở thành một mô hình của lý thuyết mới. Nếu lý thuyết mới chứng minh một câu $A$ của $\mathsf{PA}$ thì $A$ đúng trong mỗi mô hình của $\mathsf{PA}$, và $\mathsf{PA}$ chứng minh $A$ theo tính đầy đủ (@thm:henk-completeness). Mở rộng này là bảo toàn.

Lý thuyết $\mathsf{PA}$ với tiên đề $\mathrm{Con}_{\mathsf{PA}}$ không phải là một mở rộng bảo toàn của $\mathsf{PA}$. Nó chứng minh $\mathrm{Con}_{\mathsf{PA}}$, một câu của $\mathsf{PA}$, và $\mathsf{PA}$ không chứng minh câu này.
:::

Bây giờ ta có thể nói theo một cách khác điều Hilbert mong muốn. Nếu $\mathsf{PRA}$ chứng minh $\mathrm{Con}_T$, như ông hy vọng, thì $T$ sẽ bảo toàn trên $\mathsf{PRA}$ đối với các mệnh đề thực, theo @exr:hilp-pi-one-reflection. Ngược lại, nếu $T$ bảo toàn trên $\mathsf{PRA}$ đối với các câu $\Pi_1$ thì $T$ phi mâu thuẫn, vì $\mathsf{PRA}$ không chứng minh $0 = 1$. Vậy tính bảo toàn đối với các mệnh đề thực cho điều mà Hilbert mong muốn từ một chứng minh của tính phi mâu thuẫn. Định lý Gödel cho thấy mọi lý thuyết $T$ chứng minh $\mathrm{Con}_{\mathsf{PRA}}$ đều không có tính chất này. Nhưng các lý thuyết yếu hơn có thể có nó, và một số trong đó chứa các tập vô hạn. Khi đó câu hỏi còn lại của chương trình Hilbert là:

$$ \begin{gathered} \text{Những phương pháp lý tưởng nào bảo toàn trên những phương pháp hữu hạn nào,} \\ \text{và đối với những mệnh đề thực nào?} \end{gathered} $$ {#eq:hilp-remaining-question}

Cuốn sách này có nhiều câu trả lời. Lý thuyết $\mathsf{PA}$ và phiên bản trực giác của nó chứng minh cùng các câu có dạng $\forall x \, \exists y \, \theta$ với $\theta$ bị chặn (Mục 7.4). Số học với quy nạp cho các công thức $\Sigma_1$ không chứng minh câu nào có dạng ấy mà $\mathsf{PRA}$ không chứng minh (Mục 8.5). Điều tương tự đúng cho một lý thuyết về các tập vô hạn trong đó ta phát triển được một phần lớn của giải tích (Mục 10.8).

::: check chk:hilp-relative

1. Phép diễn giải của @ex:hilp-even-numbers biến câu $\exists x \, (S0 + x = SS0)$ thành gì, và kết quả có đúng không?
2. Vì sao chứng minh bằng các mô hình không cho $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \mathrm{Con}_S$?
3. Cho $T$ bảo toàn trên $S$ đối với một câu duy nhất là $\bot$. Điều này nói gì?
:::
