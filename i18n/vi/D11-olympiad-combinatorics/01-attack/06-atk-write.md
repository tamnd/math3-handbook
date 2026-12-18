---
title: "Viết lời giải"
source: content/D11-olympiad-combinatorics/01-attack/06-atk-write.md
source_hash: "6b53e86b"
translator: agent
reviewed_by: ""
---

Ở một kỳ thi, giám khảo cho điểm những gì được viết trên giấy của bạn, không phải những gì bạn biết. Giám khảo không thấy các bảng hay các bước đi sai của bạn, và một người bạn hay một nhóm học đọc lời giải của bạn cũng chỉ có trang giấy. Vậy một bài toán đã giải chưa xong cho tới khi một người khác có thể kiểm tra lời giải từng dòng một. Mục này nói một lời giải như vậy chứa những gì, và đưa ra một bản trình bày yếu và một bản trình bày tốt của cùng một bài toán.

## Một lời giải chứa những gì

Một bài toán hỏi “tìm mọi $n$ sao cho ...” hay “có bao nhiêu ...” có một đáp số, và một lời giải đầy đủ có ba phần.

1. **Đáp số.** Nêu ở đầu, theo một dạng không để lại nghi ngờ nào: “các số $n$ với $n \equiv 0$ hoặc $3 \pmod 4$”, chứ không phải “các bội của 4 và vài số khác”.
2. **Chứng minh rằng đáp số thỏa mãn.** Với mỗi giá trị được khẳng định, chỉ ra rằng nó có tính chất cần có, thường bằng một cách xây dựng mà người đọc có thể kiểm tra.
3. **Chứng minh rằng không có gì khác thỏa mãn.** Chỉ ra rằng mọi giá trị có tính chất đó đều nằm trong đáp số. Phần này thường khó hơn, và là phần mà các lời giải yếu bỏ qua.

Một bài toán hỏi “chứng minh rằng ...” không có đáp số để nêu, nhưng các quy tắc khác vẫn như vậy. Mỗi bước có một lý do, và lý do được viết ra. Mỗi chữ cái được định nghĩa trước khi được dùng. Một phép chia trường hợp nêu tên mọi trường hợp của nó và xử lý từng trường hợp. Một sự kiện quen thuộc (nguyên lý chuồng bồ câu, bổ đề bắt tay, một công thức của D1) có thể được dẫn ra bằng tên; một sự kiện mà bạn tự tìm ra thì phải được chứng minh.

## Một bài toán và hai bản trình bày

::: example ex:atk-equal-split-problem (Hai tập có tổng bằng nhau)
Tìm mọi số nguyên dương $n$ sao cho tập $\{1, 2, \dots, n\}$ có thể được chia thành hai tập có cùng tổng.
:::

Trước hết là các trường hợp nhỏ. Với $n = 1, 2$ thì không được. Với $n = 3$: $\{1, 2\}$ và $\{3\}$. Với $n = 4$: $\{1, 4\}$ và $\{2, 3\}$. Với $n = 5, 6$ thì không được, vì tổng $15$ hay $21$ là lẻ. Với $n = 7$: $\{1, 2, 4, 7\}$ và $\{3, 5, 6\}$, cả hai có tổng 14. Với $n = 8$: $\{1, 4, 5, 8\}$ và $\{2, 3, 6, 7\}$. Bảng gợi ý rằng $n$ thỏa mãn khi $n$ có số dư 0 hoặc 3 khi chia cho 4.

Đây là một bản trình bày yếu của lời giải này, loại mà giám khảo thường gặp.

::: example ex:atk-bad-solution (Một bản trình bày yếu)
“Tổng là $n(n+1)/2$, phải chẵn. Ta thử các trường hợp nhỏ: 3 được ($1 + 2 = 3$), 4 được ($1 + 4 = 2 + 3$), 7 và 8 được. 5 và 6 không được. Vậy đáp số là $n = 4k$ hoặc $4k + 3$. Với các số khác, tổng lẻ, nên không thể.”
:::

Nó có đáp số đúng, và mọi câu trong đó đều đúng. Dù vậy, một giám khảo vẫn sẽ cho nó ít điểm.

- Đáp số đến cuối cùng và được viết là “$n = 4k$ hoặc $4k + 3$” mà không có miền giá trị cho $k$. $n = 0$ có được tính không? $k = 0$ có được phép trong $4k + 3$ không?
- Chứng minh rằng các giá trị thỏa mãn chỉ gồm bốn ví dụ. Bốn ví dụ không chứng tỏ rằng $n = 100$ hay $n = 1003$ thỏa mãn. Đây lại là cái bẫy của Mục 2: một bảng không phải là một chứng minh.
- Chứng minh rằng không có gì khác thỏa mãn nói “tổng là lẻ” mà không chỉ ra vì sao $n(n + 1)/2$ lẻ khi và chỉ khi $n \equiv 1$ hoặc $2 \pmod 4$.
- Lý do “tổng phải chẵn” được nêu mà không có lý do của chính nó: tổng toàn bộ bằng hai lần tổng của một tập.

Đây là một bản trình bày đầy đủ. Nó giữ thứ tự của ba phần.

::: proposition prop:atk-equal-split (Tổng bằng nhau)
Tập $\{1, 2, \dots, n\}$ có thể được chia thành hai tập có cùng tổng khi và chỉ khi $n \equiv 0 \pmod 4$ hoặc $n \equiv 3 \pmod 4$.
:::

::: proof
**Đáp số.** Các số nguyên $n \ge 1$ có số dư 0 hoặc 3 khi chia cho 4.

**Không có gì khác thỏa mãn.** Giả sử $\{1, \dots, n\} = A \cup B$ với $A \cap B = \emptyset$ và cùng một tổng $s$ trong $A$ và trong $B$. Khi đó $2s = 1 + 2 + \dots + n = n(n+1)/2$, nên $n(n+1)/2$ chẵn, tức là $4$ chia hết $n(n+1)$. Trong hai số liên tiếp $n$ và $n + 1$ có một số lẻ, nên 4 chia hết số kia. Nếu $4 \mid n$ thì $n \equiv 0 \pmod 4$. Nếu $4 \mid n + 1$ thì $n \equiv 3 \pmod 4$.

**Các giá trị này thỏa mãn.** Trước hết cho $n = 4q$ với $q \ge 1$. Cắt $\{1, \dots, n\}$ thành $q$ khối $\{a, a + 1, a + 2, a + 3\}$ với $a = 1, 5, 9, \dots, n - 3$. Trong mỗi khối, đặt $a$ và $a + 3$ vào $A$, và $a + 1$ và $a + 2$ vào $B$. Cả hai cặp có tổng $2a + 3$, nên mỗi khối thêm cùng một lượng vào $A$ và vào $B$, và tổng của $A$ và $B$ bằng nhau.

Bây giờ cho $n = 4q + 3$ với $q \ge 0$. Đặt 1 và 2 vào $A$ và 3 vào $B$; cả hai nhận tổng 3. Cắt phần còn lại, $\{4, \dots, n\}$, thành $q$ khối $\{a, \dots, a + 3\}$ với $a = 4, 8, \dots, n - 3$, và chia mỗi khối như trước. Một lần nữa, tổng của $A$ và $B$ bằng nhau.
:::

::: lean prop:atk-equal-split
:::

@fig:atk-split cho thấy cách xây dựng với $n = 8$ và $n = 11$.

::: figure fig:atk-split {fig=d11-atk-split}
Các cách chia trong chứng minh của @prop:atk-equal-split với $n = 8$ và $n = 11$. Các ô tô màu tạo thành một tập và các ô trắng tạo thành tập kia. Trong mỗi khối bốn số, hai số ngoài vào một tập và hai số trong vào tập kia. Với $n = 11$, ba số đầu tiên tạo thành phần mở đầu $1 + 2 = 3$.
:::

Bản trình bày tốt không dài hơn bản yếu bao nhiêu. Nó khác ở chỗ mỗi khẳng định đều có căn cứ: đáp số có một miền giá trị rõ ràng, mỗi trường hợp của cách xây dựng được mô tả cho mọi $n$, và lập luận về tính chẵn lẻ có lý do của nó.

## Những thói quen khi trình bày

- **Bản nháp và bản cuối là hai văn bản khác nhau.** Thứ tự bạn tìm ra lời giải hiếm khi là thứ tự tốt nhất để trình bày nó. Trong bản trình bày, cách xây dựng tổng quát đến trước, và các trường hợp nhỏ biến mất.
- **Đặt tên cho các trường hợp.** “Trường hợp 1: $n$ chẵn. Trường hợp 2: $n$ lẻ.” Người đọc không bao giờ phải đoán xem có thiếu một trường hợp hay không.
- **Kiểm tra các biên.** $n$ nhỏ, $n = 0$ nếu được phép, tập rỗng, dấu bằng trong một bất đẳng thức. Cách xây dựng cho $n = 4q + 3$ ở trên phải dùng được với $q = 0$, khi không có khối nào, và nó dùng được.
- **Đọc nó như người đọc.** Khi bạn viết xong, hãy đọc bản trình bày như thể bạn chưa bao giờ thấy bài toán, và đánh dấu mỗi chỗ mà bạn phải nghĩ lại về bản nháp. Mỗi dấu là một câu còn thiếu.

Thói quen cuối cùng là bước “nhìn lại” của @fig:atk-polya-loop. Pólya cũng hỏi, khi bạn nhìn lại, liệu bạn có thể thấy kết quả trong nháy mắt, dùng nó cho một bài toán khác, hay đạt được nó theo một cách khác không [@polya2014]. Với bài tổng bằng nhau, một cách khác là dựng các tập theo kiểu tham lam: đi xuống từ $n$ và đặt mỗi số vào tập có tổng nhỏ hơn. Các bài tập hỏi liệu cách này có luôn thành công không.

::: check chk:atk-write
1. Trong chứng minh của @prop:atk-equal-split, hãy cho các tập $A$ và $B$ với $n = 12$.
2. Một lời giải nói: “Với $n \ge 3$ bất đẳng thức đúng, vì nó đúng với $n = 3, 4, 5$, và vế trái tăng nhanh hơn vế phải.” Còn thiếu gì?
3. Viết đáp số cho @ex:atk-handshake theo dạng chứng minh của @prop:atk-equal-split: đáp số trước, rồi đến các lý do.
:::
