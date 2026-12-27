---
title: "Tám quy tắc cho các tổng"
source: content/F13-proof-theory/01-hilberts-program/01-hilp-opening.md
source_hash: "bab60f21"
translator: agent
reviewed_by: ""
---

Cần những gì để chứng minh $2 + 2 = 4$? Ta lập một trò chơi với các xâu ký hiệu, trong đó đẳng thức này là một xâu mà ta có thể đi tới. Trò chơi nhỏ đến mức bạn nhìn thấy được toàn bộ. Nhưng nó cũng đủ lớn để đặt câu hỏi của chương này: trò chơi có thể đi tới một đẳng thức sai hay không?

## Các hạng thức và các quy tắc

Một *hạng thức đóng* được dựng từ ký hiệu $0$. Nếu $t$ là một hạng thức thì $S(t)$ là một hạng thức. Nếu $t$ và $u$ là các hạng thức thì $(t + u)$ là một hạng thức. Ta bỏ các dấu ngoặc ở những chỗ không thể hiểu lầm, và viết $SS0$ thay cho $S(S(0))$. Ký hiệu $S$ thay cho “số kế tiếp”, nên $SS0$ là một tên của số 2. Một đẳng thức là một xâu $t = u$ với hai hạng thức $t$ và $u$.

Có tám quy tắc. Ba quy tắc trong số đó không có đẳng thức nào phía trên vạch, nên chúng có thể mở đầu một phép suy dẫn. Các chữ $t$, $u$, $v$ thay cho các hạng thức tùy ý.

$$ \frac{}{t = t} \qquad \frac{t = u}{u = t} \qquad \frac{t = u \quad u = v}{t = v} \qquad \frac{t = u}{St = Su} $$ {#eq:hilp-rules-equality}

$$ \frac{t = u}{t + v = u + v} \qquad \frac{t = u}{v + t = v + u} \qquad \frac{}{t + 0 = t} \qquad \frac{}{t + Su = S(t + u)} $$ {#eq:hilp-rules-sum}

Sáu quy tắc đầu nói đẳng thức hoạt động thế nào. Chỉ có hai quy tắc cuối biết điều gì đó về tổng, và chúng nói cách cộng với 0 và cách cộng với số kế tiếp. Một *phép suy dẫn* là một danh sách các đẳng thức, trong đó mỗi đẳng thức được suy ra bằng một quy tắc từ các đẳng thức đứng trước.

::: example ex:hilp-two-plus-two ($2 + 2 = 4$)
Danh sách này có bảy dòng. Cột bên phải nêu tên quy tắc và các dòng mà quy tắc sử dụng.

| Dòng | Đẳng thức | Lý do |
| --- | --- | --- |
| 1 | $SS0 + SS0 = S(SS0 + S0)$ | tổng với $S$ |
| 2 | $SS0 + S0 = S(SS0 + 0)$ | tổng với $S$ |
| 3 | $SS0 + 0 = SS0$ | tổng với $0$ |
| 4 | $S(SS0 + 0) = SSS0$ | $S$ ở hai vế của 3 |
| 5 | $SS0 + S0 = SSS0$ | bắc cầu từ 2 và 4 |
| 6 | $S(SS0 + S0) = SSSS0$ | $S$ ở hai vế của 5 |
| 7 | $SS0 + SS0 = SSSS0$ | bắc cầu từ 1 và 6 |
:::

Bạn không cần biết số là gì để kiểm tra danh sách này. Bạn chỉ so sánh các xâu. @fig:hilp-opening ở đầu chương vẽ cũng phép suy dẫn ấy dưới dạng cây. Ở đây mỗi dòng được dùng một lần. Một dòng được dùng hai lần sẽ xuất hiện hai lần trong cây.

## Trò chơi có đi tới $0 = S0$ được không?

Nếu ta suy dẫn được $0 = S0$ thì trò chơi sẽ vô giá trị. Ta có thể thử rất lâu mà không thành công, nhưng đó không phải là một chứng minh, vì có vô hạn phép suy dẫn. Ta cần một tính chất mà mọi đẳng thức suy dẫn được đều có, còn $0 = S0$ thì không có.

Hãy nhìn lại danh sách. Ở mỗi đẳng thức trong bảy đẳng thức đó, hai vế có cùng số ký hiệu $S$: bốn, ba, hai, ba, ba, bốn, bốn. Đó chính là tính chất cần tìm.

::: proposition prop:hilp-toy-consistent (Các quy tắc về tổng phi mâu thuẫn) {lean="none: chứng minh hình thức của phát biểu này trong Lean là một bài tập của chương, và thư viện chưa có phiên bản nào của nó"}
Nếu đẳng thức $t = u$ có một phép suy dẫn từ tám quy tắc thì $t$ và $u$ chứa cùng số ký hiệu $S$. Nói riêng, $0 = S0$ không có phép suy dẫn nào.
:::

::: proof
Gọi $|t|_S$ là số ký hiệu $S$ trong $t$. Ta đi qua phép suy dẫn từng dòng một và kiểm tra rằng mỗi quy tắc giữ nguyên tính chất này.

Đẳng thức $t = t$ có tính chất đó. Nếu $|t|_S = |u|_S$ thì $|u|_S = |t|_S$. Nếu ngoài ra $|u|_S = |v|_S$ thì $|t|_S = |v|_S$. Các quy tắc còn lại dùng $|St|_S = |t|_S + 1$ và $|t + v|_S = |t|_S + |v|_S$. Nếu $|t|_S = |u|_S$ thì $|St|_S = |Su|_S$, và một hạng thức $v$ được cộng vào cùng một phía của $t$ và $u$ thì thêm vào hai bên cùng một số lượng ký hiệu. Ký hiệu $0$ không chứa $S$, nên $|t + 0|_S = |t|_S$. Trong $t + Su$ và trong $S(t + u)$, các ký hiệu $S$ là những ký hiệu của $t$, những ký hiệu của $u$ và thêm một ký hiệu nữa.

Vậy mỗi dòng của một phép suy dẫn đều có tính chất này. Trong $0 = S0$, vế trái không có ký hiệu $S$ nào, còn vế phải có một.
:::

Hãy xem chứng minh này dùng những gì. Nó nói về các xâu ký hiệu, và mọi xâu đều hữu hạn. Nó đếm các ký hiệu. Nó dùng quy nạp dọc theo một danh sách các dòng, cho mệnh đề “hai số đếm bằng nhau”, một mệnh đề mà ta kiểm tra được trong mỗi trường hợp. Nó không hề nhắc tới tập tất cả các số, và không hề nói rằng các đẳng thức là đúng. Một người không tin vào các tập vô hạn vẫn có thể chấp nhận chứng minh này.

Tính chất trên còn mô tả đầy đủ các đẳng thức suy dẫn được. Gọi $\bar{n}$ là hạng thức $S \cdots S0$ với $n$ ký hiệu $S$, tức là *số hạng số* của $n$. Nếu $t$ có $n$ ký hiệu $S$ thì $t = \bar{n}$ có một phép suy dẫn, bằng quy nạp theo $t$. Với $0$, ta dùng quy tắc đầu tiên, và với $St$, ta đặt $S$ vào hai vế. Với $t + u$, trong đó $t = \bar{m}$ và $u = \bar{n}$, ta được $t + u = \bar{m} + \bar{n}$ từ hai quy tắc cho hai phía của một tổng, rồi $n$ bước như trong @ex:hilp-two-plus-two đi tới số hạng số của $m + n$. Vì vậy, nếu $t$ và $u$ đều có $n$ ký hiệu $S$ thì $t = \bar{n}$ và $\bar{n} = u$ có phép suy dẫn, và do đó $t = u$ cũng có.

## Mọi đẳng thức tới một kích thước

Có bao nhiêu đẳng thức suy dẫn được? Ta đo một hạng thức bằng số ký hiệu $0$, $S$ và $+$ của nó, không tính các dấu ngoặc. Có 1, 1, 2, 4 và 9 hạng thức đóng với 1, 2, 3, 4 và 5 ký hiệu, nên có 17 hạng thức với nhiều nhất năm ký hiệu. Chúng cho $17 \cdot 17 = 289$ đẳng thức. Theo những gì ta đã chứng minh, một đẳng thức suy dẫn được khi và chỉ khi hai vế có cùng số ký hiệu $S$, và phép đếm cho 83 đẳng thức như vậy. @fig:hilp-equations cho thấy tất cả.

::: figure fig:hilp-equations {fig=f13-hilp-equations width=0.8}
Có 17 hạng thức đóng với nhiều nhất năm ký hiệu, được xếp theo số ký hiệu $S$ của chúng, trên cả hai cạnh của một hình vuông. Một ô đậm là một đẳng thức có phép suy dẫn, và có 83 ô như vậy. Chúng tạo thành năm khối vuông, mỗi khối ứng với một số từ 0 đến 4. Các ô trống là 206 đẳng thức không có phép suy dẫn, và $0 = S0$ là một trong số đó.
:::

Ta cũng có thể hỏi một cái máy biết các quy tắc và không biết gì về việc đếm. Máy bắt đầu với các trường hợp riêng của ba quy tắc không có tiền đề và áp dụng năm quy tắc còn lại cho đến khi không có gì mới xuất hiện. Nếu mọi hạng thức trong mọi dòng có nhiều nhất năm ký hiệu thì máy dừng với 83 đẳng thức. @sec:hilp-computing có chương trình này.

Trò chơi nhỏ này là hình mẫu cho cả chương. Thay cho các tổng, ta muốn xử lý số học, giải tích hay lý thuyết tập hợp. Thay cho tám quy tắc sẽ là các quy tắc của logic và một danh sách tiên đề. Câu hỏi vẫn như cũ: ta có thể thấy bằng những phương tiện đơn giản như vậy rằng trò chơi không bao giờ đi tới $0 = 1$ hay không?

::: check chk:hilp-opening

1. Vì sao phép suy dẫn của $2 + 2 = 4$ kết thúc sau hữu hạn lần dùng quy tắc cuối cùng về tổng?
2. Đẳng thức $(S0 + 0) + S0 = SS0$ có phép suy dẫn hay không? Hãy trả lời mà không viết ra phép suy dẫn nào.
3. Phần nào trong chứng minh của @prop:hilp-toy-consistent sẽ hỏng nếu ta thêm quy tắc $t + u = t$?
:::
