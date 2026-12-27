---
title: "Bao nhiêu phần của toán học là hữu hạn?"
source: content/F13-proof-theory/08-fragments/08-frag-outlook.md
source_hash: "72903397"
translator: agent
reviewed_by: ""
---

Hilbert muốn biện minh cho các phương pháp vô hạn bằng các phương pháp hữu hạn. Đối với toàn bộ $\mathsf{PA}$, điều này không thể làm được (@sec:hilp-second). Nhưng câu hỏi không nhất thiết phải có một câu trả lời chung cho mọi phương pháp. Với mỗi lý thuyết trên cái thang, ta có thể hỏi: những định lý nào của nó có một chứng minh hữu hạn?

## Rốt cuộc, thế nào là hữu hạn luận?

Luận đề Tait nói rằng các phương pháp hữu hạn luận là các phương pháp của $\mathsf{PRA}$ (@sec:hilp-pra). Đó không phải là một định lý. Nó so sánh một lý thuyết chính xác với một khái niệm không chính xác, giống như luận đề Church-Turing. Nếu ta chấp nhận nó thì @thm:frag-parsons có thêm một ý nghĩa thứ hai. Một người có thể dùng các lượng từ chạy qua mọi số, và phép quy nạp cho “có một số sao cho”. Khi kết quả có dạng $\forall x \, \exists y \, B(x, y)$ với $B$ không có lượng từ, ta loại bỏ được các phương pháp này. Chứng minh trở thành một chứng minh hữu hạn luận, và một chương trình tìm ra $y$.

Ngay cả bước này cũng thực hiện được bằng các phương pháp hữu hạn luận. Chứng minh của @thm:frag-parsons là một quy tắc đệ quy nguyên thủy biến các phép suy dẫn thành các phép suy dẫn: trước hết các phép cắt tự do mất đi, sau đó bổ đề nhân chứng xây dựng một chứng minh trong $\mathsf{PRA}$ từ các tiên đề xuống đến cuối. Việc quy tắc này hoạt động đúng được chứng minh bằng một phép quy nạp theo các phép suy dẫn cho một mệnh đề quyết định được. Vậy đó là một chứng minh trong $\mathsf{PRA}$, và ta có
$$ \mathsf{PRA} \vdash \mathrm{Con}_{\mathsf{PRA}} \rightarrow \mathrm{Con}_{\mathsf{I}\Sigma_1} . $$ {#eq:frag-finitary-reduction}
Đây là điều mà Hilbert đòi hỏi, cho một phần nhỏ của toán học: lý thuyết lớn hơn là an toàn nếu lý thuyết hữu hạn luận là an toàn. Công thức này không nói rằng $\mathsf{PRA}$ chứng minh $\mathsf{I}\Sigma_1$ phi mâu thuẫn. Đối với $\mathsf{I}\Sigma_2$ thì không có kết quả nào như vậy, vì $\mathsf{I}\Sigma_2$ chứng minh $\mathrm{Con}_{\mathsf{I}\Sigma_1}$.

## Thêm một nguyên lý mà không mất gì

Ta có thể cho phép nhiều hơn $\mathsf{I}\Sigma_1$ mà vẫn ở trong hữu hạn luận không? Lý thuyết kế tiếp trên cái thang là $\mathsf{B}\Sigma_2$. Các hàm của nó có thể đã lớn hơn các hàm của $\mathsf{I}\Sigma_1$, nhưng thực ra không phải vậy.

::: theorem thm:frag-paris-friedman (Đối với các câu đơn giản, phép thu thập không mất gì) {lean="none: Mathlib không có các mảnh của số học"}
Cho $n \ge 0$. Mỗi câu $\Pi_{n + 2}$ mà $\mathsf{B}\Sigma_{n + 1}$ chứng minh là một định lý của $\mathsf{I}\Sigma_n$.
:::

Ta không chứng minh định lý này. Nó thường được gọi là định lý Paris và Friedman, và phần ghi chú của chương này nói thêm về lịch sử của nó. Có các chứng minh bằng mô hình [@pariskirby1978], và một chứng minh lấy một chứng minh không có phép cắt tự do rồi tìm các cận thay cho các nhân chứng [@buss1998fragments].

Với $n = 1$, định lý nói về các câu $\Pi_3$. Nó bao gồm mọi câu $\forall x \, \exists y \, B$. Vậy $\mathsf{B}\Sigma_2$ có cùng các hàm toàn phần chứng minh được như $\mathsf{I}\Sigma_1$, và đối với các câu này, nó cũng là hữu hạn luận. Điều này có ích, vì $\mathsf{B}\Sigma_2$ là thứ mà ta cần cho nhiều lập luận với hữu hạn trường hợp, chẳng hạn nguyên lý Dirichlet cho vô hạn vật trong hữu hạn hộp.

Định lý cũng thực hiện một lời hứa của @sec:frag-principles.

::: proof {of=thm:frag-strict}
*Nửa thứ hai, từ @thm:frag-paris-friedman.* Ta chỉ ra rằng $\mathsf{B}\Sigma_{n + 1}$ không chứng minh toàn bộ $\mathsf{I}\Sigma_{n + 1}$. Trước hết cho $n \ge 1$. Câu $\mathrm{Con}_{\mathsf{I}\Sigma_n}$ là $\Pi_1$, và $\mathsf{I}\Sigma_{n + 1}$ chứng minh nó (@thm:frag-consistency). Giả sử $\mathsf{B}\Sigma_{n + 1}$ cũng chứng minh nó. Vì nó cũng là một câu $\Pi_{n + 2}$, $\mathsf{I}\Sigma_n$ chứng minh nó. Điều này mâu thuẫn với phần 2 của @thm:frag-consistency.

Bây giờ cho $n = 0$. Câu nói rằng $2^x$ tồn tại với mọi $x$ là $\Pi_2$. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh nó (@ex:frag-power-formula). Nếu $\mathsf{B}\Sigma_1$ chứng minh nó thì $\mathsf{I}\Sigma_0$ cũng sẽ chứng minh nó. Chương 9 chỉ ra rằng không phải như vậy.
:::

## Bản đồ

@fig:frag-map có các lý thuyết số học của các Chương 1, 4 và 8.

::: figure fig:frag-map {fig=f13-frag-map width=1.0}
Các lý thuyết số học, lý thuyết mạnh nhất ở trên cùng. Với mỗi lý thuyết, hình cho biết lý thuyết ấy chứng minh những hàm nào là toàn phần. Trong dải tô đậm, các hàm này là như nhau. Mỗi mũi tên ở bên phải dẫn từ một lý thuyết đến một lý thuyết mà nó chứng minh là phi mâu thuẫn.
:::

Có ba điều trên bản đồ này đáng nhớ. Con đường từ $\mathsf{PRA}$ đến $\mathsf{B}\Sigma_2$ không mất gì đối với các câu $\forall x \, \exists y \, B$. Mỗi bậc từ $\mathsf{I}\Sigma_n$ lên $\mathsf{I}\Sigma_{n + 1}$ tốn một phép lấy lũy thừa của các số thứ tự và cho ta một chứng minh của tính phi mâu thuẫn. Và $\mathsf{PA}$ không phải là bậc cuối cùng mà là hợp của mọi bậc.

Toán học mà ta dùng hằng ngày nằm ở đâu? Các lý thuyết của chương này nói về các số và, qua các mã, về các đối tượng hữu hạn. Để đặt một định lý về giới hạn hoặc về cây vô hạn vào chỗ của nó, ta cần các tập hợp số. Chương 10 thêm chúng vào. Ở đó lý thuyết nền $\mathsf{RCA}_0$ có sức mạnh về số của $\mathsf{I}\Sigma_1$, và một phần của giải tích đi xa hơn $\mathsf{RCA}_0$ rất nhiều vẫn không chứng minh câu mới nào có dạng $\forall x \, \exists y \, B$. Vậy câu trả lời cho câu hỏi trong tiêu đề là “nhiều hơn người ta tưởng”, và với các kết quả của chương này, ta có thể phát biểu nó một cách chính xác.

::: check chk:frag-outlook

1. Mệnh đề nào trong mục này là một luận đề, và vì sao không ai chứng minh được nó như một định lý?
2. Một người nói: “Theo @eq:frag-finitary-reduction, $\mathsf{PRA}$ chứng minh tính phi mâu thuẫn của $\mathsf{I}\Sigma_1$.” Điều gì sai ở đây?
3. Lý thuyết $\mathsf{B}\Sigma_2$ có chứng minh rằng hàm Ackermann toàn phần không?
:::
