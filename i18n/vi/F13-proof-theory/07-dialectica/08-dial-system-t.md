---
title: "Các hàm của Hệ T"
source: content/F13-proof-theory/07-dialectica/08-dial-system-t.md
source_hash: "b6a3c8a2"
translator: agent
reviewed_by: ""
---

Những hàm nào trên các số viết được trong Hệ T? Với $R_{\mathbb{N}}$, ta viết được mọi hàm đệ quy nguyên thủy theo nghĩa thông thường, và với $R_{\mathbb{N} \to \mathbb{N}}$, ta viết được hàm Ackermann. Các kiểu cao hơn cho ta nhiều hàm hơn nữa. @cor:dial-peano nói rằng Hệ T có một hạng thức cho mỗi hàm mà $\mathsf{PA}$ chứng minh là toàn phần. Trong mục này, ta chứng minh điều ngược lại, và ta giữ một lời hứa của F7.

## Mỗi hạng thức có một giá trị

Cho $t$ là một hạng thức đóng có kiểu $\mathbb{N}$. Trong mục này, một *bước* là một bước β hoặc một bước của hàm đệ quy nguyên thủy $R_\sigma$, tại một chỗ bất kỳ bên trong hạng thức. Theo @thm:indt-system-t-sn, mỗi dãy bước bắt đầu từ $t$ đều kết thúc.

Mỗi dãy như vậy kết thúc tại một số hạng số. Một bước giữ nguyên kiểu và không đưa thêm biến tự do mới, nên hạng thức cuối cùng cũng đóng và có kiểu $\mathbb{N}$. Vậy cho $t$ là một hạng thức đóng có kiểu $\mathbb{N}$ mà từ đó không thực hiện được bước nào. Ta quy nạp theo $t$. Hạng thức $0$ là một số hạng số, và nếu $t = S s$ thì $s$ là một số hạng số theo giả thiết quy nạp. Trong mọi trường hợp khác, $t$ bắt đầu bằng $\lambda y . \, s$ hoặc bằng $R_\tau \, a \, g \, s$, và theo sau có thể có các đối số. Một biến không thể đứng ở đầu, vì $t$ đóng. Sau $\lambda y . \, s$ có một đối số, vì $t$ có kiểu $\mathbb{N}$, và khi đó thực hiện được một bước β. Trong $R_\tau \, a \, g \, s$, hạng thức $s$ là một số hạng số theo giả thiết quy nạp, và khi đó thực hiện được một bước của $R_\tau$. Vậy các trường hợp này không xảy ra.

Để chứng minh với mọi $t$ rằng có một dãy bước dẫn đến một số hạng số, người ta dùng phương pháp của Tait. Với mỗi kiểu $\sigma$, ta định nghĩa thế nào là một hạng thức tính được có kiểu này. Định nghĩa cho $\sigma \to \tau$ có một lượng từ trên mọi hạng thức tính được có kiểu $\sigma$. Vậy công thức dài ra theo kiểu, và không có một công thức số học chung nào bao gồm mọi kiểu. Nhưng một hạng thức $t$ chỉ có hữu hạn phần, và các phần này có hữu hạn kiểu. Vậy với một hạng thức, phương pháp này là một chứng minh trong $\mathsf{PA}$.

::: lemma lem:dial-computable (Mỗi lần một hạng thức) {lean="none: Mathlib không có Hệ T"}
Cho $t$ là một hạng thức đóng có kiểu $\mathbb{N} \to \mathbb{N}$. Khi đó $\mathsf{PA}$ chứng minh câu “với mỗi $x$, có một dãy bước dẫn từ $t \, \underline{x}$ đến một số hạng số”.
:::

::: proof
Các hạng thức và các dãy bước hữu hạn có mã, và “dãy $y$ dẫn từ hạng thức $a$ đến hạng thức $b$” là một công thức không có lượng từ trong ngôn ngữ của $\mathsf{PRA}$. Với mỗi kiểu $\sigma$, ta định nghĩa một công thức $C_\sigma(a)$ về mã của các hạng thức đóng $a$ có kiểu $\sigma$:

- Công thức $C_{\mathbb{N}}(a)$ nói rằng có một dãy bước dẫn từ $a$ đến một số hạng số;
- Công thức $C_{\sigma \to \tau}(a)$ là $\forall b \, \bigl( C_\sigma(b) \rightarrow C_\tau(a b) \bigr)$, trong đó $b$ chạy trên các hạng thức đóng có kiểu $\sigma$.

*Bước 1.* Với mỗi $\sigma$, $\mathsf{PA}$ chứng minh: nếu $a$ đi đến $a'$ trong một bước và có $C_\sigma(a')$ thì có $C_\sigma(a)$. Với $\mathbb{N}$, hãy đặt bước này vào đầu dãy. Với $\sigma \to \tau$, giả sử có $C_\sigma(b)$. Khi đó có $C_\tau(a' b)$, và $a b$ đi đến $a' b$ trong một bước, nên có $C_\tau(a b)$ theo khẳng định cho $\tau$. Bằng một phép quy nạp trong $\mathsf{PA}$ theo số bước, khẳng định cũng đúng cho các dãy bước.

*Bước 2.* Cho $s$ là một hạng thức có các biến tự do $x_1, \dots, x_k$ với các kiểu $\sigma_1, \dots, \sigma_k$. Ta chỉ ra rằng $\mathsf{PA}$ chứng minh: nếu $C_{\sigma_i}(b_i)$ với $i = 1, \dots, k$ thì $C_\sigma(s')$, trong đó $s'$ là $s$ với $b_i$ ở chỗ của $x_i$. Ta đi qua các phần của $s$ từ trong ra ngoài.

- Với một biến, đây là giả thiết. Với một phép áp dụng, đây là định nghĩa của $C_{\sigma \to \tau}$.
- Với $\lambda y . \, s$, giả sử có $C(c)$. Hạng thức $(\lambda y . \, s') c$ đi trong một bước đến $s'$ với $c$ ở chỗ của $y$. Hạng thức này thỏa mãn $C$ theo khẳng định cho $s$, và bước 1 cho ta khẳng định cần tìm.
- Hạng thức $0$ là một số hạng số. Nếu có một dãy dẫn từ $s'$ đến một số hạng số thì có một dãy dẫn từ $S s'$ đến số hạng số tiếp theo.
- Với $R_\tau \, a \, g \, s$, giả sử $C(a')$ và $C(g')$ đúng. Ta chỉ ra $C_\tau(R_\tau \, a' \, g' \, \underline{n})$ với mọi $n$ bằng một phép quy nạp trong $\mathsf{PA}$. Với $n = 0$, hạng thức này đi đến $a'$. Với $n + 1$, hạng thức đi đến $g' \, \underline{n} \, (R_\tau \, a' \, g' \, \underline{n})$, và hạng thức mới này thỏa mãn $C_\tau$ theo giả thiết quy nạp, vì các số hạng số thỏa mãn $C_{\mathbb{N}}$. Trong cả hai trường hợp, hãy dùng bước 1. Bây giờ có một dãy nào đó dẫn từ $s'$ đến một số hạng số $\underline{n}$. Cũng các bước ấy dẫn từ $R_\tau \, a' \, g' \, s'$ đến $R_\tau \, a' \, g' \, \underline{n}$, và bước 1 cho ta khẳng định cần tìm.

Với hạng thức $t$, bước 2 cho ta $C_{\mathbb{N} \to \mathbb{N}}(t)$. Vì các số hạng số thỏa mãn $C_{\mathbb{N}}$, $\mathsf{PA}$ chứng minh $C_{\mathbb{N}}(t \, \underline{x})$ với mọi $x$.
:::

Chứng minh này có hai loại quy nạp. Các phép quy nạp theo $n$ và theo số bước diễn ra bên trong $\mathsf{PA}$. Nhưng “với mỗi $\sigma$” và “đi qua các phần của $s$” là các phép quy nạp ở bên ngoài. Chúng cho ta biết cách viết một chứng minh trong $\mathsf{PA}$ cho hạng thức $t$ đã cho, với những công thức $C_\sigma$ phụ thuộc vào $t$.

## Định lý

::: theorem thm:dial-system-t (Các hàm của Hệ T) {lean="none: Mathlib không có Hệ T"}
Với một hàm $f \colon \mathbb{N}^k \to \mathbb{N}$, các điều sau tương đương với nhau.

1. Hàm $f$ toàn phần chứng minh được trong $\mathsf{PA}$.
2. Hàm $f$ toàn phần chứng minh được trong $\mathsf{HA}$.
3. Hàm $f$ được cho bởi một hạng thức đóng $t$ của Hệ T: với mọi $\vec{n}$, hạng thức $t \, \underline{n_1} \cdots \underline{n_k}$ có giá trị $f(\vec{n})$.
:::

::: proof
Ta viết cho trường hợp $k = 1$. Có nhiều đối số hơn cũng không thay đổi gì.

*Từ 1 đến 2 và ngược lại.* “Chương trình $\bar{e}$ dừng với mỗi đầu vào” là câu $\forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. Vậy sự tương đương này chính là @thm:dial-pi2-conservation.

*Từ 1 đến 3.* Cho $e$ là một chương trình cho $f$ với $\mathsf{PA} \vdash \forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. Theo phần 2 của @cor:dial-peano, có một hạng thức đóng $r$ với $\mathsf{T} \vdash \mathrm{Run}(\bar{e}, x, r x)$. Các định lý của $\mathsf{T}$ đúng trong mô hình chuẩn, nên với mỗi $n$, giá trị của $r \, \underline{n}$ là mã của một lần chạy có dừng trên đầu vào $n$. Đầu ra là $U(r n)$ với hàm đệ quy nguyên thủy $U$ của Mục 5.2. Hệ T có một hạng thức cho $U$. Vậy $t = \lambda x . \, U(r x)$ là một hạng thức cho $f$.

*Từ 3 đến 1.* Cho $t$ là một hạng thức cho $f$. Gọi $Q(x, y)$ là công thức “$y$ là mã của một dãy bước từ $t \, \underline{x}$ đến một số hạng số”, và gọi $u(y)$ là số ở cuối dãy. Theo @lem:ptot-search, có một chương trình $e$ sao cho $\mathsf{PRA}$ chứng minh $\exists s \, \mathrm{Run}(\bar{e}, x, s) \leftrightarrow \exists y \, Q(x, y)$, và mỗi đầu ra của $e$ trên $x$ là một $u(y)$ nào đó với $Q(x, y)$. Theo @lem:dial-computable, $\mathsf{PA} \vdash \forall x \, \exists y \, Q(x, y)$, và do đó $\mathsf{PA}$ chứng minh rằng $e$ dừng với mỗi đầu vào. Các bước không thay đổi giá trị của một hạng thức trong mô hình chuẩn. Vậy số hạng số ở cuối mỗi dãy bắt đầu từ $t \, \underline{n}$ là $f(n)$, và $e$ tính $f$.
:::

Kết quả này chứng minh @thm:indt-system-t-pa, điều mà F7 đã phát biểu nhưng không chứng minh. Ở F7, “toàn phần chứng minh được” được phát biểu bằng một công thức $\varphi(\vec{x}, y)$ có dạng $\Sigma_1$ định nghĩa đồ thị của $f$. Đây là cùng một khái niệm. Nếu $\mathsf{PA}$ chứng minh rằng một chương trình $e$ dừng với mỗi đầu vào thì $\exists s \, (\mathrm{Run}(\bar{e}, x, s) \wedge U(s) = y)$ là một công thức như vậy. Ngược lại, cho $\varphi(x, y)$ là $\exists z \, \theta(x, y, z)$. Một chương trình tìm một cặp $\langle y, z \rangle$ thỏa mãn $\theta$ rồi đưa ra $y$ sẽ tính $f$, và @lem:ptot-search cho thấy rằng $\mathsf{PA}$ chứng minh tính toàn phần của chương trình này.

Kết hợp với @thm:ptot-classification, bây giờ ta có bốn cách mô tả cùng một lớp hàm (@fig:dial-system-t). Theo @cor:ptot-epsilon, hàm $F_{\varepsilon_0}$ không có hạng thức nào trong Hệ T.

::: figure fig:dial-system-t {fig=f13-dial-system-t width=0.95}
Bốn cách mô tả cùng các hàm ấy. Chúng toàn phần nhờ một chứng minh trong $\mathsf{PA}$, hoặc nhờ một chứng minh trong $\mathsf{HA}$. Chúng có một hạng thức đóng của Hệ T. Chúng tính được trong một thời gian bị chặn bởi một hàm $F_\alpha$ với $\alpha < \varepsilon_0$. Mỗi mũi tên cho biết bước ấy được chứng minh ở đâu.
:::

## Mọi hạng thức cùng một lúc

::: corollary cor:dial-termination (Tính dừng của Hệ T) {lean="none: Mathlib không có Hệ T"}
Với từng hạng thức đóng $a$ có kiểu $\mathbb{N}$, $\mathsf{PA}$ chứng minh rằng có một dãy bước dẫn từ $a$ đến một số hạng số. Nhưng $\mathsf{PA}$ không chứng minh câu “với mỗi hạng thức đóng $a$ có kiểu $\mathbb{N}$, có một dãy bước dẫn từ $a$ đến một số hạng số”.
:::

::: proof
Theo @thm:indt-system-t-sn và lập luận ở đầu mục này, có một dãy bước dẫn từ $a$ đến một số hạng số. Một chương trình kiểm tra được dãy duy nhất này, nên ngay $\mathsf{PRA}$ đã chứng minh mệnh đề thứ nhất bằng một phép tính.

Với mệnh đề thứ hai, giả sử $\mathsf{PA}$ chứng minh câu ấy. Xét hàm $h$ với $h(n) = v + 1$ nếu $n$ là mã của một hạng thức đóng $t$ có kiểu $\mathbb{N} \to \mathbb{N}$ và $v$ là giá trị của $t \, \underline{n}$, còn $h(n) = 0$ nếu $n$ không phải là một mã như vậy. Chương trình cho $h$ tìm một dãy bước từ $t \, \underline{n}$ đến một số hạng số. Theo giả thiết của ta và @lem:ptot-search, $\mathsf{PA}$ chứng minh rằng chương trình này dừng với mỗi đầu vào. Theo @thm:dial-system-t, có một hạng thức đóng $t$ cho $h$. Gọi $m$ là mã của $t$. Khi đó $t \, \underline{m}$ có giá trị $h(m)$, và theo định nghĩa của $h$, giá trị này cộng 1 bằng $h(m)$. Đây là một mâu thuẫn.
:::

Vậy đây là thêm một câu đúng có dạng $\forall \exists$ mà $\mathsf{PA}$ không chứng minh. Chứng minh rằng mọi hạng thức đều có giá trị cần mọi công thức $C_\sigma$ cùng một lúc, hoặc cần một số thứ tự như $\varepsilon_0$.

## Vượt ra ngoài số học

Phương pháp này có dừng lại ở $\mathsf{PA}$ không? Lý thuyết có tên là *giải tích* nói về các số và về các tập số, và nó có tiên đề nội hàm (comprehension) cho mỗi công thức. Một cách viết lý thuyết này là $\mathsf{PA}^\omega$, tức là $\mathsf{HA}^\omega$ với logic cổ điển, cùng với tiên đề chọn cho các số $\forall x^{\mathbb{N}} \, \exists y^\sigma \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x)$. Trong logic cổ điển, tiên đề này cho ta tiên đề nội hàm: lấy $A(x, y)$ là công thức “$y = 0$ khi và chỉ khi $B(x)$”. Sau phép dịch âm, ta không còn có được tiên đề chọn mà không mất gì nữa, vì bên trong nó có các phủ định kép. C. Spector tìm ra một phép đệ quy mới diễn giải được tiên đề ấy. *Đệ quy thanh* (bar recursion) định nghĩa một phiếm hàm trên các dãy hữu hạn. Phép đệ quy này kéo dài một dãy chừng nào một phiếm hàm $Y$ cho trước chưa đạt đến điều kiện dừng của nó, và nó giả định rằng mỗi dãy vô hạn đều đạt đến điều kiện ấy.

::: theorem thm:dial-spector (Spector) {lean="none: phát biểu không chứng minh"}
Cho $A$ là một câu mà $\mathsf{PA}^\omega$ chứng minh cùng với tiên đề chọn cho các số. Khi đó có các hạng thức đóng $t$ của Hệ T với đệ quy thanh trong mọi kiểu sao cho $(A^N)_D(t, x)$ chứng minh được trong $\mathsf{T}$ với các đẳng thức cho đệ quy thanh và một quy tắc ngoại diên yếu.
:::

Ta phát biểu định lý này mà không chứng minh và không dùng nó ở đâu cả [@spector1962; @kohlenbach2008, Chương 11]. Đệ quy thanh không đúng trong mô hình gồm mọi hàm, vì một $Y$ không liên tục không nhất thiết đạt đến điều kiện của nó. Đệ quy thanh đúng trong các mô hình gồm các phiếm hàm liên tục. Vậy các hạng thức của Spector tính được, nhưng khó chỉ ra hơn rằng chúng dừng. Nói bằng ngôn ngữ của các số thứ tự, giải tích nằm xa hơn $\varepsilon_0$ và xa hơn cả số thứ tự $\Gamma_0$ của Chương 11.

::: check chk:dial-system-t

1. Câu nào nói rằng $t = \lambda x . \, R_{\mathbb{N}} \, 0 \, (\lambda k . \lambda r . \, S (S r)) \, x$ có một giá trị với mỗi $x$? Những công thức $C_\sigma$ nào xuất hiện trong chứng minh ấy?
2. Chứng minh của @lem:dial-computable không còn dùng được ở chỗ nào nếu ta cố chứng minh câu ấy cho mọi hạng thức cùng một lúc?
3. Có hạng thức nào của Hệ T cho hàm đưa mã của một hạng thức đóng có kiểu $\mathbb{N}$ đến giá trị của nó không? Hãy nêu lý do.
:::
