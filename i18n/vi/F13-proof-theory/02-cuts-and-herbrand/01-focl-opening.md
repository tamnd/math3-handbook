---
title: "Hai câu trả lời cho một câu hỏi"
source: content/F13-proof-theory/02-cuts-and-herbrand/01-focl-opening.md
source_hash: "34871ebf"
translator: agent
reviewed_by: ""
---

Có hay không các số vô tỉ $a$ và $b$ sao cho $a^b$ hữu tỉ? Hãy thử trả lời trước khi đọc tiếp. Bạn có thể dùng việc $\sqrt 2$ là số vô tỉ.

Sau đây là một chứng minh rằng có những số như vậy. Xét $c = \sqrt 2^{\sqrt 2}$. Nếu $c$ hữu tỉ, ta lấy $a = b = \sqrt 2$. Nếu $c$ vô tỉ, ta lấy $a = c$ và $b = \sqrt 2$, vì khi đó
$$ a^b = \bigl(\sqrt 2^{\sqrt 2}\bigr)^{\sqrt 2} = \sqrt 2^{\sqrt 2 \cdot \sqrt 2} = \sqrt 2^{\,2} = 2. $$
Trong cả hai trường hợp, ta có hai số vô tỉ với một lũy thừa hữu tỉ.

Chứng minh này đúng, và nó không nói cặp nào là cặp đúng. Nhưng nó nêu ra hai cặp, $(\sqrt 2, \sqrt 2)$ và $(\sqrt 2^{\sqrt 2}, \sqrt 2)$, và chỉ ra rằng một trong hai cặp có tính chất cần tìm. @fig:focl-opening cho thấy hai trường hợp.

## Chứng minh dùng những gì

Hãy bỏ đi mọi thứ mà chứng minh không dùng. Cho $s$ là một hằng thay cho $\sqrt 2$, cho $p$ là một ký hiệu hàm với $p(x, y)$ thay cho $x^y$, và cho $Q(x)$ nói rằng $x$ hữu tỉ. Chứng minh dùng hai sự kiện về các ký hiệu này:
$$ \neg Q(s), \qquad Q(p(p(s, s), s)). $$
Nó chứng minh câu $\exists x \, \exists y \, E(x, y)$, trong đó $E(x, y)$ là công thức $\neg Q(x) \wedge \neg Q(y) \wedge Q(p(x, y))$. Hai cặp số là hai cặp hạng thức, $(s, s)$ và $(p(s, s), s)$. Với hai sự kiện đã nêu, $E(s, s)$ nói cùng một điều như $Q(p(s, s))$, và $E(p(s, s), s)$ nói cùng một điều như $\neg Q(p(s, s))$. Vì vậy công thức
$$ E(s, s) \vee E(p(s, s), s) $$ {#eq:focl-two-pairs}
suy ra được từ hai sự kiện ấy bằng một bảng chân trị với một ô tự do. Trong công thức này không còn lượng từ nào, và ta không cần tính chất nào của các số thực.

Không một cặp hạng thức nào thay được cả hai cặp trên. Để thấy điều này, ta dựng các cấu trúc từ các hạng thức: miền là tập mọi hạng thức lập từ $s$ và $p$, và mỗi hạng thức có giá trị là chính nó. Trong cấu trúc thứ nhất, $Q$ chỉ đúng với $p(p(s, s), s)$. Hai sự kiện đều đúng, và $E(t, u)$ chỉ đúng nếu $p(t, u)$ là hạng thức $p(p(s, s), s)$, tức là chỉ đúng với cặp $(p(s, s), s)$. Trong cấu trúc thứ hai, $Q$ đúng với mỗi hạng thức bắt đầu bằng $p$. Hai sự kiện lại đúng, và $E(t, u)$ cần $\neg Q(t)$ và $\neg Q(u)$, nên $t = u = s$. Không có cặp nào đúng trong cả hai cấu trúc. Chứng minh không thể đưa ra một câu trả lời duy nhất, vì hai sự kiện mà nó dùng không quyết định được câu trả lời nào đúng.

(Với các số thực, câu hỏi này đã được giải quyết. Theo một định lý của Gelfond và Schneider, $\sqrt 2^{\sqrt 2}$ là số vô tỉ [@gelfond1934]. Vậy cặp thứ hai đúng và cặp thứ nhất không đúng.)

## Câu hỏi của chương này

Mỗi chứng minh của một mệnh đề tồn tại có để lại một danh sách hữu hạn các ứng viên hay không? Chứng minh ở trên ngắn, và ta đọc được danh sách từ nó. Một chứng minh dài hơn có thể chứng minh $\forall x \, B(x)$ trước, rồi dùng $B(t)$ cho một hạng thức $t$ đến từ một phần khác của chứng minh. Khi đó ta không nhìn thấy danh sách.

Kế hoạch là bỏ các đường vòng như vậy. Trong @sec:focl-calculus ta chọn một phép tính trong đó mỗi đường vòng là một lần dùng một quy tắc, đó là quy tắc cắt. Trong @sec:focl-elimination ta khử các phép cắt, và cái giá phải trả là một phép suy dẫn lớn hơn. Sau đó mỗi hạng thức của danh sách đứng trong phép suy dẫn, và @sec:focl-herbrand đọc danh sách ra từ đó. Đây là định lý Herbrand.

Câu trả lời cần hai điều kiện. Các giả thiết của chứng minh phải là các mệnh đề phổ dụng, như hai sự kiện ở trên. Một giả thiết như $\exists x \, P(x)$ cho một đối tượng không có tên, và khi đó có thể không hạng thức nào đúng. Ngoài ra, mệnh đề mà ta chứng minh phải có dạng $\exists x \, A$, trong đó $A$ không có lượng từ. Với $\exists x \, \forall y \, A$, danh sách có một dạng khác, và @sec:focl-skolem tìm ra dạng đó.

::: check chk:focl-opening

1. Chứng minh cho câu hỏi mở đầu phân biệt hai trường hợp nào? Nó dùng công thức nào, không có lượng từ, để phân chia trường hợp?
2. Cho $c$ là một hằng và $f$ là một ký hiệu hàm. Tìm một danh sách hữu hạn các hạng thức $t$ sao cho trong mỗi cấu trúc, $P(t) \to P(f(t))$ đúng với một hạng thức trong danh sách. Một hạng thức có đủ không?
3. Trong mỗi cấu trúc mà $\exists x \, P(x)$ đúng, có một phần tử có tính chất $P$. Vì sao không có hạng thức đóng $t$ nào của ngôn ngữ $\{c, f, P\}$ thỏa mãn $P(t)$ trong tất cả các cấu trúc này?
:::
