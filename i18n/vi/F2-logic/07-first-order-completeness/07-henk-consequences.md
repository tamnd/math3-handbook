---
title: Tính đầy đủ cho ta gì và không cho ta gì
source: content/F2-logic/07-first-order-completeness/07-henk-consequences.md
source_hash: "f4a07875"
translator: agent
reviewed_by: ""
---

Định lý đầy đủ nói rằng mỗi hệ quả đều có một phép suy dẫn. Mục này rút ra hai kết luận về chương trình, một khẳng định và một phủ định, rồi so sánh định lý với định lý bất toàn của Chương 11.

## Liệt kê các câu hằng đúng logic

Cho $\mathcal{L}$ là một ngôn ngữ hữu hạn. Một phép suy dẫn là một cây hữu hạn gồm các công thức, nên nó có thể được viết thành một xâu ký hiệu. Bộ kiểm tra của Chương 6 (@alg:fnd-eigenvariable) quyết định một cây cho trước có phải là một phép suy dẫn không, và nó trả về các giả thiết mở của cây.

::: proposition prop:henk-listable (Các câu hằng đúng logic có thể được liệt kê)
Cho $\mathcal{L}$ là một ngôn ngữ hữu hạn. Có một chương trình chạy mãi mãi và in ra các câu của $\mathcal{L}$, sao cho các câu nó in ra chính là các câu hằng đúng logic của $\mathcal{L}$.
:::

::: proof
Chương trình (@fig:henk-listing) đi qua mọi xâu trên các ký hiệu của $\mathcal{L}$, các ký hiệu logic và các ký hiệu dùng để viết cây, theo thứ tự độ dài, và các xâu cùng độ dài theo một thứ tự cố định. Các biến là $v_0, v_1, \dots$, và ta viết $v_i$ bằng các chữ số của $i$, để tập ký hiệu là hữu hạn. Với mỗi xâu, chương trình kiểm tra xem nó có viết ra một cây các công thức không, rồi chạy bộ kiểm tra trên cây đó. Khi cây là một phép suy dẫn không có giả thiết mở và kết luận của nó là một câu, chương trình in ra kết luận. Mỗi câu $\sigma$ được in ra có $\vdash \sigma$, nên nó hằng đúng logic theo tính đúng đắn. Ngược lại, cho $\sigma$ hằng đúng logic. Theo @cor:henk-strong-completeness, $\vdash \sigma$, nên có một phép suy dẫn $D$ của $\sigma$ không có giả thiết mở. Xâu của $D$ xuất hiện ở một chỗ nào đó trong thứ tự, và khi đó chương trình in ra $\sigma$.
:::

::: figure fig:henk-listing {fig=f2-henk-listing width=0.95}
Chương trình của @prop:henk-listable. Các xâu đi vào từ bên trái theo một thứ tự cố định. Bộ kiểm tra của Chương 6 loại bỏ mỗi xâu không phải là một phép suy dẫn không có giả thiết mở, và chương trình in ra kết luận của mỗi xâu là một phép suy dẫn như vậy. Một câu hằng đúng logic được in ra sau một thời gian hữu hạn, mà không cận nào ấn định trước. Với một câu không hằng đúng logic, chương trình không bao giờ nói ra điều đó.
:::

Cùng chứng minh đó dùng được cho một lý thuyết $T$ mà một chương trình có thể liệt kê các tiên đề: ở bước $n$, kiểm tra $n$ xâu đầu tiên, với $n$ tiên đề đầu tiên là các giả thiết mở được phép. Chương trình in ra chính các câu $\sigma$ với $T \models \sigma$. Theo cách nói của lý thuyết tính toán được, tập các hệ quả của $T$ là *liệt kê được bằng thuật toán*. F5 Tính toán được cho khái niệm này dạng chính xác của nó.

## Tính hằng đúng logic không quyết định được

Để quyết định tính hằng đúng logic, một chương trình phải dừng trên mỗi câu với câu trả lời có hoặc không. Chương trình của @prop:henk-listable dừng với câu trả lời có trên các câu hằng đúng logic, nhưng nó không trả lời gì với các câu khác. Một chương trình thứ hai có thể tìm một phản mô hình trong số các cấu trúc hữu hạn, vì chúng có thể được liệt kê và kiểm tra bằng @alg:fol-eval. Nhưng có những câu không hằng đúng logic mà lại đúng trong mỗi cấu trúc hữu hạn. Cho
$$ \sigma = \forall x \, \forall y \, (f(x) = f(y) \to x = y) \to \forall y \, \exists x \, (f(x) = y) . $$
Trong một cấu trúc hữu hạn, một hàm đơn ánh từ miền vào chính nó là toàn ánh, nên $\sigma$ đúng. Trong $\mathbb{N}$ với $f$ là ánh xạ $n \mapsto n + 1$, $\sigma$ sai, vì $0$ không phải là một giá trị. Vậy $\sigma$ không hằng đúng logic, nhưng không có phép suy dẫn nào của $\sigma$ và cũng không có phản mô hình hữu hạn nào. Cả hai cuộc tìm kiếm đều chạy mãi mãi trên $\sigma$.

Đây không phải là khuyết điểm của hai cuộc tìm kiếm. Alonzo Church đã chứng minh rằng không chương trình nào quyết định được tính hằng đúng logic của các câu bậc nhất [@church1936], và Alan Turing chứng minh điều đó một cách độc lập bằng các máy của ông [@turing1937]. Kết quả đúng cho những ngôn ngữ hữu hạn thích hợp, và ở đây ta phát biểu nó mà không chứng minh.

::: theorem thm:henk-church (Định lý Church, chỉ phát biểu)
Có một ngôn ngữ hữu hạn $\mathcal{L}$ sao cho không chương trình nào quyết định được, với mỗi câu $\sigma$ của $\mathcal{L}$, $\sigma$ có hằng đúng logic hay không.
:::

Chứng minh cần một định nghĩa chính xác của chương trình, và F5 Tính toán được đưa ra định nghĩa đó cùng với chứng minh. Cùng với @prop:henk-listable, định lý chỉ ra rằng các câu *không* hằng đúng logic không thể được một chương trình liệt kê. Nếu chúng có thể, ta sẽ chạy hai danh sách song song cho tới khi $\sigma$ xuất hiện trong một trong hai, và điều này sẽ quyết định được tính hằng đúng logic. Vậy định lý đầy đủ cho một chứng minh cho mỗi câu hằng đúng logic, nhưng nó không cho thủ tục nào để chỉ ra rằng một câu không hằng đúng logic. Logic mệnh đề thì khác. Ở đó một bảng chân trị quyết định mỗi công thức, và việc tìm một phép suy dẫn luôn có thể dừng.

## Tính đầy đủ và tính bất toàn

Chương 11 chứng minh định lý bất toàn của Gödel: với mỗi lý thuyết phi mâu thuẫn $T$ mà một chương trình có thể liệt kê và chứa một phần nhỏ của số học, có một câu $\sigma$ với $T \nvdash \sigma$ và $T \nvdash \neg \sigma$. Hai định lý có cùng tác giả và tên gần giống nhau, và chúng không mâu thuẫn với nhau.

Định lý đầy đủ nói về logic. Nó nói rằng $\vdash$ và $\models$ là cùng một quan hệ, với mỗi lý thuyết. Định lý bất toàn nói về một số lý thuyết nhất định. Nó nói rằng một lý thuyết như vậy không quyết định mỗi câu. Với tính đầy đủ, $T \nvdash \sigma$ nghĩa là $T \cup \{\neg \sigma\}$ có một mô hình, và $T \nvdash \neg \sigma$ nghĩa là $T \cup \{\sigma\}$ có một mô hình. Vậy $\sigma$ đúng trong một số mô hình của $T$ và sai trong những mô hình khác. Cấu trúc $\mathbb{N}$ là một trong các mô hình, và nó làm $\sigma$ hoặc $\neg \sigma$ đúng. Vậy một trong hai câu là một câu đúng trong $\mathbb{N}$ mà không suy dẫn được từ $T$. Các mô hình còn lại là các mô hình không chuẩn của Chương 10, và chính tính đầy đủ buộc chúng phải tồn tại.

Tính compact là hệ quả chính còn lại của định lý đầy đủ. Một phép suy dẫn có hữu hạn giả thiết mở. Vậy nếu một lý thuyết mâu thuẫn, thì một phần hữu hạn nào đó của nó mâu thuẫn. Theo @cor:henk-strong-completeness, nếu mỗi phần hữu hạn của một lý thuyết có một mô hình, thì lý thuyết đó có một mô hình. Chương 8 chứng minh định lý compact này và rút ra các hệ quả của nó cho kích thước của các mô hình.

::: check chk:henk-consequences
1. Vì sao chương trình của @prop:henk-listable cần thứ tự “theo độ dài, rồi theo một thứ tự cố định”, mà không dùng thứ tự “mọi xâu bắt đầu bằng $\forall$ trước”?
2. Câu $\forall x \, \forall y \, (f(x) = f(y) \to x = y) \to \exists x \, (x = x)$ có hằng đúng logic không? Chương trình của @prop:henk-listable có in nó ra không?
3. Một lý thuyết $T$ mà một chương trình có thể liệt kê quyết định mỗi câu: với mỗi $\sigma$, $T \vdash \sigma$ hoặc $T \vdash \neg \sigma$. Hãy mô tả một chương trình quyết định được, với mỗi câu $\sigma$, có $T \vdash \sigma$ hay không, khi $T$ phi mâu thuẫn.
:::
