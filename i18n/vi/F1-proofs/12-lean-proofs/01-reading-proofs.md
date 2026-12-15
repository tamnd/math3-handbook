---
title: Đọc một chứng minh như thế nào
source: content/F1-proofs/12-lean-proofs/01-reading-proofs.md
source_hash: "2564dcc6"
translator: agent
reviewed_by: ""
---

Một chứng minh không được đọc như một câu chuyện. Một câu chuyện có thể đọc một lần, từ dòng đầu đến dòng cuối, với tốc độ của lời nói. Một chứng minh được đọc với cây bút chì trong tay, đọc nhiều lần, và thường không theo thứ tự in trên trang. Mục này đưa ra một phương pháp gồm bốn bước: tìm mục tiêu, tìm kế hoạch, kiểm tra từng bước, và thử các bước trên một ví dụ. Ta áp dụng nó cho chứng minh rằng có vô hạn số nguyên tố. Chương 9 đã chứng minh điều này trên giấy bằng một tích các số nguyên tố, và @exr:pc-lean-euclid đưa ra một chứng minh Lean dùng $n! + 1$ thay cho tích đó. Ở đây ta đọc chứng minh trên giấy mà chứng minh Lean đó đi theo.

Sau đây là chứng minh như một cuốn sách có thể in ra. Nhắc lại rằng một số tự nhiên $p \geq 2$ là số nguyên tố nếu các ước của nó trong $\mathbb{N}$ chỉ là 1 và $p$, và rằng $n! = 1 \cdot 2 \cdots n$.

::: example ex:lp-euclid (Một chứng minh để đọc)
*Khẳng định.* Với mỗi số tự nhiên $n$, có một số nguyên tố $p$ với $p > n$.

*Chứng minh.* Cho $n \in \mathbb{N}$, và đặt $m = n! + 1$. Khi đó $m \geq 2$, nên $m$ có một ước nguyên tố $p$. Giả sử $p \leq n$. Khi đó $p$ là một trong các thừa số của $n!$, nên $p \mid n!$. Vì ta cũng có $p \mid m$, ta được $p \mid m - n! = 1$, điều này không thể xảy ra với một số nguyên tố. Do đó $p > n$.
:::

Khẳng định này nói rằng có vô hạn số nguyên tố, và @thm:infinitely-many-primes chứng minh nó như một định lý của Euclid. Chứng minh có năm câu, và mỗi câu che giấu một phần công việc. Hãy đọc nó theo bốn bước.

## Bước 1: tìm mục tiêu

Trước khi đọc chứng minh, hãy viết mệnh đề bằng ngôn ngữ của Chương 2. Những đối tượng nào được cho, điều gì được giả thiết, và điều gì phải được chỉ ra? Ở đây mệnh đề là
$$ \forall n \in \mathbb{N} \; \exists p \; (p \text{ là số nguyên tố} \wedge p > n) . $$
Vậy chứng minh phải bắt đầu với một $n$ tùy ý, và phải đưa ra một $p$ phụ thuộc vào $n$, có hai tính chất. Mục tiêu là một mệnh đề tồn tại, nên chứng minh phải xây dựng hoặc tìm ra một thứ gì đó. Hãy tìm chỗ $p$ được chọn, và tìm hai tính chất của $p$ cần được kiểm tra.

Cũng hãy để ý điều mà mệnh đề không nói. Nó không nói rằng $n! + 1$ là số nguyên tố, và nó không nói $p$ lớn đến đâu. Một người đọc chờ đợi nhiều hơn điều mệnh đề nói sẽ tìm điều đó trong chứng minh mà không thấy.

## Bước 2: tìm kế hoạch

Kế hoạch là hình dạng của chứng minh: nó dùng phương pháp nào của Chương 3, và đối tượng hay ý tưởng nào làm nên công việc. Nhiều chứng minh báo trước kế hoạch ngay ở những từ đầu tiên. Câu “Cho $n \in \mathbb{N}$” báo trước một chứng minh trực tiếp cho một mệnh đề với mọi $n$. Câu “Giả sử $p \leq n$” báo trước một chứng minh bằng phản chứng cho khẳng định $p > n$, nằm bên trong chứng minh lớn hơn. Ý tưởng là số $m = n! + 1$: nó được chọn sao cho không số nào từ 2 đến $n$ chia hết nó.

Vẽ kế hoạch thành một cây mục tiêu sẽ có ích, như ở @fig:proof-outline. Gốc là mệnh đề. Mỗi bước của chứng minh thay một mục tiêu bằng các mục tiêu nhỏ hơn, cho đến khi mỗi lá là một sự kiện mà bạn đã biết. Cây cho thấy phần nào của chứng minh chứng minh khẳng định nào, và chứng minh dùng những sự kiện nào đã có từ trước.

::: figure fig:proof-outline {fig=f1-proof-outline width=1.0}
Chứng minh của @ex:lp-euclid dưới dạng một cây mục tiêu. Gốc là mệnh đề. Mỗi mũi tên là một bước của chứng minh, và hai mũi tên ghi kèm những lời của chứng minh thực hiện bước đó. Các lá tô bóng là các sự kiện mà chứng minh dùng, và ô có dấu chéo là mâu thuẫn.
:::

## Bước 3: kiểm tra từng bước

Bây giờ hãy đọc từng câu, và với mỗi câu hãy hỏi: vì sao điều này đúng? Câu trả lời là một định nghĩa, một kết quả trước đó, hoặc một dòng trước đó của cùng chứng minh. Hãy ghi lý do ra lề. Với chứng minh ở trên:

1. “$m \geq 2$”: vì $n! \geq 1$, theo quy nạp trên $n$.
2. “$m$ có một ước nguyên tố $p$”: đây là một kết quả về mọi số $m \geq 2$. Nó được chứng minh bằng quy nạp mạnh (@thm:strong-induction): hoặc $m$ là số nguyên tố, hoặc $m = ab$ với $2 \leq a < m$, và $a$ có một ước nguyên tố, ước này khi đó chia hết $m$.
3. “$p$ là một trong các thừa số của $n!$”: vì $2 \leq p \leq n$.
4. “$p \mid m - n!$”: nếu $p \mid a$ và $p \mid b$ thì $p \mid a - b$, vì $a = pk$ và $b = pl$ cho $a - b = p(k - l)$.
5. “không thể xảy ra với một số nguyên tố”: một ước của 1 là 1, và một số nguyên tố ít nhất bằng 2.

Bước 2 là bước mà một người đọc cẩn thận sẽ dừng lại. Chứng minh dùng nó như một điều đã biết, và một người đọc chưa biết nó phải tra cứu hoặc tự chứng minh. Trong một cuốn sách giáo khoa, một bước như vậy nên nêu nguồn của nó, ở đây là Chương 9 với @def:prime. Trong các chứng minh của chính bạn, mỗi bước mà một bạn cùng lớp sẽ dừng lại đều cần một lý do.

## Bước 4: thử trên một ví dụ

Hãy chạy chứng minh với những số nhỏ. Với $n = 3$: $m = 3! + 1 = 7$, là số nguyên tố, nên $p = 7 > 3$. Với $n = 4$: $m = 25$, và ước nguyên tố duy nhất của nó là $p = 5 > 4$. Với $n = 5$: $m = 121 = 11^2$, và $p = 11 > 5$.

Ví dụ $n = 4$ cho thấy vì sao chứng minh lấy một ước nguyên tố của $m$, chứ không lấy chính $m$: $n! + 1$ không nhất thiết là số nguyên tố. Một người đọc bỏ qua phép thử này có thể nhớ chứng minh thành “$n! + 1$ là một số nguyên tố mới”, điều này sai. Thử một chứng minh cũng là cách tốt nhất để tìm ra lỗi trong nó. Nếu một bước sai với một ví dụ, thì bước đó sai, kể cả khi khẳng định là đúng.

::: check chk:lp-read
1. Hãy viết mục tiêu của @prop:comp-surjective bằng các lượng từ, như ở bước 1.
2. Trong chứng minh của @ex:lp-euclid, câu nào mở đầu phần chứng minh bằng phản chứng, và câu nào kết thúc nó?
3. Hãy chạy chứng minh với $n = 6$. Nó cho số nguyên tố $p$ nào?
:::
