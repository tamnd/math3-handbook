---
title: "Thứ tự từ điển"
source: content/D11-olympiad-combinatorics/03-monovariants/04-mono-lex.md
source_hash: "f97e7826"
translator: agent
reviewed_by: ""
---

Một số quá trình dừng vì một lý do mà không một số đơn lẻ nào nắm bắt được. Đây là một ví dụ. Một túi chứa các quả bóng, và mỗi quả bóng mang một nhãn từ 1 tới 3. Một nước đi lấy một quả bóng ra khỏi túi và bỏ vào một số hữu hạn bất kỳ quả bóng mới, mỗi quả có nhãn nhỏ hơn nhãn của quả bóng được lấy ra. Một quả bóng có nhãn 1 chỉ có thể được lấy ra, mà không bỏ gì vào. Quá trình có phải dừng không?

Số quả bóng không phải là một đơn biến, vì một quả bóng nhãn 3 có thể được thay bằng một triệu quả bóng nhãn 2. Tổng các nhãn thất bại vì cùng lý do. Dù vậy, quá trình dừng. Đếm các quả bóng nhãn 3. Không nước đi nào làm tăng số đếm này, và một nước đi lấy ra một quả bóng nhãn 3 làm giảm nó. Trong khi số đếm giữ nguyên, các nước đi lấy ra các quả bóng nhãn 2 và 1, và khi đó số quả bóng nhãn 2 không tăng. Đơn biến đúng là danh sách ba số đếm, đọc từ nhãn cao nhất xuống.

## So sánh các danh sách

::: definition def:mono-lex (Thứ tự từ điển)
Cho $a = (a_1, \dots, a_k)$ và $b = (b_1, \dots, b_k)$ là các danh sách gồm $k$ số tự nhiên, và cho $a \ne b$. Cho $i$ là vị trí đầu tiên mà chúng khác nhau. Khi đó $a < b$ theo thứ tự từ điển nếu $a_i < b_i$.
:::

::: lean def:mono-lex
:::

Đây là thứ tự của một cuốn từ điển, với các từ có cùng độ dài: chữ cái đầu tiên quyết định, và các chữ cái sau chỉ có ý nghĩa khi các chữ cái trước trùng nhau. Vậy $(2, 9, 9) < (3, 0, 0)$ và $(3, 0, 5) < (3, 1, 0)$. Hai danh sách khác nhau bất kỳ đều so sánh được, và thứ tự này là một [[total-order|thứ tự toàn phần]] trên $\mathbb{N}^k$.

Trong túi, viết $c_j$ cho số quả bóng có nhãn $j$, và lấy danh sách $(c_3, c_2, c_1)$. Một nước đi lấy ra một quả bóng nhãn $j$, nên $c_j$ giảm 1, và nó chỉ thay đổi các số đếm $c_i$ với $i < j$, là những số đứng sau trong danh sách. Vị trí đầu tiên mà các danh sách khác nhau là vị trí của $c_j$, và ở đó danh sách mới nhỏ hơn. Vậy danh sách giảm ngặt theo thứ tự từ điển ở mọi nước đi.

Một danh sách số tự nhiên giảm dần không giống một số tự nhiên giảm dần. Từ $(1, 0)$, một nước đi có thể đạt tới $(0, 1000)$, và từ đó có thể thực hiện thêm 1000 nước đi. Phần tử thứ hai có thể nhảy lên cao tùy ý khi phần tử thứ nhất giảm. @fig:mono-lex vẽ một chuỗi như vậy trong lưới các cặp. Mọi chuỗi giảm dần có còn dừng không?

::: figure fig:mono-lex {fig=d11-mono-lex}
Một chuỗi giảm dần các cặp theo thứ tự từ điển: $(3, 2)$, $(3, 0)$, $(2, 7)$, $(2, 1)$, $(1, 8)$, $(1, 3)$, $(0, 5)$, $(0, 0)$. Bên trong một cột, chuỗi đi xuống. Khi nó chuyển sang cột tiếp theo bên trái, nó có thể nhảy tới độ cao bất kỳ.
:::

## Không có chuỗi giảm vô hạn

::: theorem thm:mono-lex-wellfounded (Thứ tự từ điển không có chuỗi giảm vô hạn)
Với mọi $k \ge 1$, không có dãy vô hạn $t_1 > t_2 > t_3 > \cdots$ nào gồm các danh sách trong $\mathbb{N}^k$, theo thứ tự từ điển.
:::

::: proof
Ta dùng [[proof-by-induction|quy nạp]] theo $k$. Với $k = 1$, các danh sách là các số tự nhiên, và khẳng định là @thm:mono-stops, theo [[well-ordering-principle|nguyên lý sắp thứ tự tốt]].

Cho $k \ge 1$, giả sử khẳng định đúng cho các danh sách độ dài $k$, và giả sử $t_1 > t_2 > \cdots$ là một dãy giảm vô hạn trong $\mathbb{N}^{k+1}$. Viết $a_n$ cho phần tử đầu tiên của $t_n$. Nếu $a_{n+1} > a_n$ với một $n$ nào đó, thì $t_{n+1} > t_n$, vì phần tử đầu tiên quyết định. Vậy $a_1 \ge a_2 \ge a_3 \ge \cdots$. Một dãy số tự nhiên không bao giờ tăng chỉ có thể giảm hữu hạn lần, mỗi lần ít nhất 1, nên sau một chỉ số $N$ nào đó mọi $a_n$ đều bằng nhau.

Từ $N$ trở đi, các danh sách $t_N > t_{N+1} > \cdots$ trùng nhau ở phần tử đầu tiên. Hai danh sách như vậy so sánh với nhau như $k$ phần tử cuối của chúng so sánh với nhau. Vậy $k$ phần tử cuối tạo thành một dãy giảm vô hạn trong $\mathbb{N}^k$. Điều này mâu thuẫn với khẳng định cho $k$, và do đó khẳng định đúng cho $k + 1$.
:::

::: lean thm:mono-lex-wellfounded
:::

Với định lý này, nửa đầu của chứng minh của @thm:mono-stops dùng được cho các danh sách. Nếu một nước đi luôn làm giảm một danh sách số tự nhiên theo thứ tự từ điển, mọi dãy nước đi đều dừng. Cái túi trở nên rỗng, bất kể các nước đi.

Nửa sau của @thm:mono-stops, cận cho số nước đi, không chuyển sang được. Từ cái túi có một quả bóng nhãn 2, nước đi đầu tiên quyết định độ dài của lần chạy: bỏ vào $m$ quả bóng nhãn 1, và lần chạy có $m + 1$ nước đi. Mọi lần chạy đều dừng, nhưng không có cận nào cho độ dài đúng với mọi lần chạy từ điểm xuất phát này.

## Hai lời cảnh báo

Định lý cần các danh sách có độ dài cố định $k$. Trong một cuốn từ điển, các từ có độ dài khác nhau cũng được so sánh từng chữ cái một, với một từ đứng trước mọi từ dài hơn bắt đầu bằng nó. Theo thứ tự đó, các từ
$$ \mathrm{b} , \ \mathrm{ab} , \ \mathrm{aab} , \ \mathrm{aaab} , \ \dots $$
giảm mãi mãi: mỗi từ đứng trước từ được liệt kê ngay trước nó. Ví dụ, aab đứng trước ab, vì hai từ khác nhau lần đầu ở chữ cái thứ hai, nơi aab có một chữ a và ab có một chữ b. Để dùng các từ có độ dài bất kỳ làm đơn biến, hãy so sánh chúng theo độ dài trước, và chỉ dùng thứ tự từ điển cho các từ có cùng độ dài.

Định lý cũng cần các số tự nhiên, hoặc một tập bất kỳ không có chuỗi giảm vô hạn, ở mỗi vị trí. Với các danh sách số nguyên, khẳng định đã sai ngay với $k = 1$.

## Danh sách trong các bài toán khác

Một danh sách là đơn biến đúng khi một nước đi tạo ra tiến triển ở một phần của trạng thái và có thể làm rối các phần ít quan trọng hơn. Hãy đọc các phần theo thứ tự quan trọng của chúng, và kiểm tra rằng mỗi nước đi làm giảm phần đầu tiên mà nó thay đổi. Hai danh sách thường gặp là số đếm các đối tượng của mỗi loại, từ loại lớn nhất xuống, như trong cái túi, và một trạng thái được viết thành một từ, so sánh từng chữ cái một. @exr:mono-lex-words dùng các từ.

::: check chk:mono-lex
1. Xếp các danh sách $(1, 5, 2)$, $(1, 4, 9)$, $(0, 9, 9)$ và $(1, 5, 0)$ theo thứ tự từ điển.
2. Bắt đầu với một quả bóng nhãn 3 trong túi. Đưa ra một lần chạy của quá trình với đúng 5 nước đi, và một lần chạy với hơn 100 nước đi.
3. Một nước đi trên một cặp số tự nhiên $(a, b)$ hoặc giảm $b$ đi 1, hoặc giảm $a$ đi 1 và thay $b$ bằng một số tự nhiên bất kỳ. Chứng minh rằng mọi lần chạy đều dừng. Có cận nào cho số nước đi từ $(1, 0)$ không?
:::
