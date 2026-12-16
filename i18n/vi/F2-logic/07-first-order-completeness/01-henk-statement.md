---
title: Phát biểu
source: content/F2-logic/07-first-order-completeness/01-henk-statement.md
source_hash: "8c7839e4"
translator: agent
reviewed_by: ""
---

Mục này phát biểu định lý dưới hai dạng, chứng minh rằng hai dạng tương đương, và nêu kế hoạch chứng minh. Cho tới hết @sec:henk-completeness, ngôn ngữ $\mathcal{L}$ là đếm được: tập các ký hiệu hằng, ký hiệu hàm và ký hiệu quan hệ của nó là đếm được. @sec:henk-uncountable bỏ điều kiện này.

## Hai dạng của định lý

Cho $T$ là một lý thuyết trong $\mathcal{L}$ (@def:fnd-consistent-theory) và $\sigma$ là một câu của $\mathcal{L}$. Nhắc lại rằng $T \models \sigma$ nghĩa là mỗi mô hình của $T$ là một mô hình của $\sigma$ (@def:fol-consequence), và $T \vdash \sigma$ nghĩa là có một phép suy dẫn bậc nhất của $\sigma$ có mọi giả thiết mở nằm trong $T$ (@def:fnd-derivable). Tính đúng đắn (@thm:fnd-soundness) nói rằng $T \vdash \sigma$ kéo theo $T \models \sigma$. Định lý của chương này là chiều ngược lại, dưới một trong hai dạng:

- (A) với mỗi lý thuyết $T$ và mỗi câu $\sigma$: nếu $T \models \sigma$, thì $T \vdash \sigma$;
- (B) mỗi lý thuyết phi mâu thuẫn đều có một mô hình.

Hai dạng nói cùng một điều. Giả sử có (B), và cho $T \models \sigma$. Nếu $T \nvdash \sigma$, thì $T \cup \{\neg \sigma\}$ phi mâu thuẫn, theo các sự kiện của @prop:psc-consistent-iff cho lý thuyết mà @sec:fnd-theories đã chuyển sang. Theo (B), nó có một mô hình $\mathfrak{A}$. Khi đó $\mathfrak{A} \models T$ và $\mathfrak{A} \models \neg \sigma$, trái với $T \models \sigma$. Vậy $T \vdash \sigma$. Ngược lại, giả sử có (A), và cho $T$ không có mô hình nào. Khi đó mỗi mô hình của $T$ là một mô hình của $\bot$, vì không có mô hình nào cả, nên $T \models \bot$. Theo (A), $T \vdash \bot$, và $T$ mâu thuẫn. Đây là (B) dưới dạng phản đảo của nó.

Dạng (A) cũng bao gồm các công thức có biến tự do. Nếu $\varphi$ có các biến tự do $x_1, \dots, x_n$, thì $T \models \varphi$ đúng khi và chỉ khi $T \models \forall x_1 \cdots \forall x_n \, \varphi$, vì các tiên đề là câu và mệnh đề cho $\forall$ chạy qua mọi giá trị. Và $T \vdash \varphi$ đúng khi và chỉ khi $T \vdash \forall x_1 \cdots \forall x_n \, \varphi$, theo $n$ lần dùng @prop:fnd-closure. Vậy (A) cho câu cho ta (A) cho công thức.

Dạng (A) là định lý đầy đủ của Gödel như ông phát biểu năm 1930, cho một hệ tiên đề và quy tắc của thời ông [@godel1930]. Dạng (B) là định lý tồn tại mô hình, và đó là dạng mà ta chứng minh. Cùng với tính đúng đắn, hai chiều nói rằng $\vdash$ và $\models$ là cùng một quan hệ, như @fig:henk-two-directions cho thấy.

::: figure fig:henk-two-directions {fig=f2-henk-two-directions width=0.85}
Các quan hệ $T \vdash \sigma$ (phép suy dẫn, cây hữu hạn) và $T \models \sigma$ (đúng trong mọi mô hình). Tính đúng đắn đi từ trái sang phải (Chương 6), và tính đầy đủ đi từ phải sang trái (chương này). Hàng dưới là dạng (B) và chiều ngược lại của nó: một lý thuyết phi mâu thuẫn khi và chỉ khi nó có một mô hình. Ở hàng đó tính đầy đủ đi từ trái sang phải và tính đúng đắn đi từ phải sang trái.
:::

## Kế hoạch chứng minh

Chứng minh của định lý mệnh đề trong Chương 4 có ba bước. Một tập phi mâu thuẫn được mở rộng thành một tập phi mâu thuẫn tối đại, một phép gán được đọc ra từ các biến trong tập đó, và bổ đề chân trị chỉ ra rằng phép gán làm cả tập đúng. Trong logic bậc nhất, bước thứ ba gặp một vấn đề mới: một cấu trúc phải cho mỗi câu $\exists$ của lý thuyết một phần tử làm nó đúng. Chứng minh dưới đây có bốn bước, được vẽ trong @fig:henk-plan.

::: figure fig:henk-plan {fig=f2-henk-plan width=0.95}
Bốn bước của chứng minh. Một lý thuyết phi mâu thuẫn $T$ trong $\mathcal{L}$ nhận các tiên đề nhân chứng $W$ trong một ngôn ngữ lớn hơn $\mathcal{L}^{+}$ (@sec:henk-witnesses). Lý thuyết $T \cup W$ được mở rộng thành một lý thuyết phi mâu thuẫn tối đại $T^{*}$ (@sec:henk-maximal). Mô hình hạng thức của $T^{*}$ được dựng từ các hạng thức đóng của $\mathcal{L}^{+}$ (@sec:henk-term-model). Bổ đề chân trị chỉ ra rằng cấu trúc này là một mô hình của $T^{*}$, và do đó của $T$ (@sec:henk-completeness).
:::

1. Nhân chứng. Với mỗi câu $\exists x \, \varphi$, thêm một hằng mới $c$ và tiên đề $\exists x \, \varphi \to \varphi[c/x]$. Lý thuyết mới vẫn phi mâu thuẫn.
2. Lý thuyết tối đại. Mở rộng lý thuyết thành một lý thuyết phi mâu thuẫn chứa $\sigma$ hoặc $\neg \sigma$ với mỗi câu $\sigma$ của ngôn ngữ lớn hơn, bằng chứng minh của bổ đề Lindenbaum.
3. Mô hình hạng thức. Lấy miền là tập các hạng thức đóng, trong đó hai hạng thức được đồng nhất khi lý thuyết chứa đẳng thức giữa chúng. Diễn giải mỗi ký hiệu theo lý thuyết.
4. Bổ đề chân trị. Chứng minh rằng mô hình hạng thức thỏa đúng các câu của lý thuyết tối đại, không hơn không kém, bằng quy nạp theo câu. Các nhân chứng cho ta trường hợp $\exists$.

Bước 2 và bước 4 lặp lại Chương 4. Bước 1 và bước 3 là mới, và chính ở đó các quy tắc cho $\exists$ và cho $=$ của Chương 6 tham gia. Bước 1 dùng ${\exists}\mathrm{E}$ và điều kiện biến riêng, còn bước 3 dùng các quy tắc cho đẳng thức để làm cho phép lấy thương xác định tốt.

Chứng minh không cho ta biết cách tìm một phép suy dẫn cho một hệ quả cho trước. Nó chỉ ra rằng nếu không có phép suy dẫn nào, thì có một phản mô hình, như chứng minh của Chương 4 đã làm. @sec:henk-consequences quay lại điểm này: định lý cho một cách tìm kiếm phép suy dẫn, thành công khi có một phép suy dẫn, và không cách tìm kiếm nào có thể đồng thời phát hiện mọi trường hợp không có phép suy dẫn.

::: check chk:henk-statement
1. Dùng dạng (B) để chỉ ra rằng lý thuyết $\{\forall x \, P(x), \exists x \, \neg P(x)\}$ mâu thuẫn, mà không cần phép suy dẫn.
2. Một lý thuyết $T$ có một mô hình hai phần tử và một mô hình ba phần tử. $T$ có thể suy dẫn ra $\forall x \, \forall y \, (x = y)$ không? $T$ có thể suy dẫn ra phủ định của nó không?
3. Bước nào của kế hoạch sẽ thất bại với lý thuyết $\{\exists x \, P(x)\} \cup \{\neg P(t) : t \text{ là một hạng thức đóng}\}$ trong ngôn ngữ có một hằng $c$, một ký hiệu hàm một ngôi $f$ và một ký hiệu quan hệ một ngôi $P$, nếu ta bỏ qua bước 1?
:::
