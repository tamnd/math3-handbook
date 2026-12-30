---
title: "Mười lăm nữ sinh"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/01-vebl-opening.md
source_hash: "ff792719"
translator: agent
reviewed_by: ""
---

Năm 1850, một niên giám có câu đố ở Anh đặt câu hỏi sau. Ta phát biểu câu hỏi này bằng lời của ta, và phần ghi chú có nguyên văn.

Mười lăm nữ sinh của một trường đi dạo vào mỗi ngày trong bảy ngày của một tuần. Các nữ sinh đi thành năm hàng, mỗi hàng ba người. Bạn có thể sắp xếp họ sao cho không có hai nữ sinh nào đi trong cùng một hàng vào hai ngày không?

Mỗi ngày, một nữ sinh có hai bạn đi cùng. Trong bảy ngày, điều này cho mười bốn bạn đi cùng, và có đúng mười bốn nữ sinh khác. Vậy trong một lời giải, hai nữ sinh bất kỳ đi trong một hàng đúng một lần. Không còn chút tự do nào.

Hãy thử trong vài phút. Hai ngày đầu không khó. Sau đó, các cặp còn tự do không còn khớp với nhau. Bây giờ, đây là một lời giải. Các nữ sinh được đánh số từ $1$ đến $15$.

| Ngày | Hàng 1 | Hàng 2 | Hàng 3 | Hàng 4 | Hàng 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | $1, 2, 3$ | $4, 8, 12$ | $5, 10, 15$ | $6, 11, 13$ | $7, 9, 14$ |
| 2 | $1, 4, 5$ | $2, 8, 10$ | $3, 13, 14$ | $6, 9, 15$ | $7, 11, 12$ |
| 3 | $1, 6, 7$ | $2, 9, 11$ | $3, 12, 15$ | $4, 10, 14$ | $5, 8, 13$ |
| 4 | $1, 8, 9$ | $2, 12, 14$ | $3, 5, 6$ | $4, 11, 15$ | $7, 10, 13$ |
| 5 | $1, 10, 11$ | $2, 13, 15$ | $3, 4, 7$ | $5, 9, 12$ | $6, 8, 14$ |
| 6 | $1, 12, 13$ | $2, 4, 6$ | $3, 9, 10$ | $5, 11, 14$ | $7, 8, 15$ |
| 7 | $1, 14, 15$ | $2, 5, 7$ | $3, 8, 11$ | $4, 9, 13$ | $6, 10, 12$ |

Các hàng không phải là ngẫu nhiên. Viết các số với bốn chữ số nhị phân, và cộng hai số theo từng chữ số mà không có số nhớ, nên $1 + 1 = 0$. Ví dụ, $5 = 0101$ và $10 = 1010$ có tổng $1111 = 15$. Đây là số thứ ba của hàng. Trong mỗi hàng trong $35$ hàng, số thứ ba là tổng của hai số kia.

Vậy các nữ sinh là các vectơ khác không của $\mathbb{F}_2^4$. Trên $\mathbb{F}_2$, một điểm của không gian xạ ảnh $\mathbf{P}^3(\mathbb{F}_2)$ là một vectơ khác không, và đường thẳng qua $u$ và $v$ là $\{u, v, u + v\}$. Các hàng là các đường thẳng, và hai nữ sinh bất kỳ nằm trên đúng một đường thẳng. Không gian có $15 \cdot 14 / 6 = 35$ đường thẳng, và mọi đường thẳng đều được dùng. Điều này giải thích vì sao không cặp nào xuất hiện hai lần. Còn lại một sự kiện nữa: $35$ đường thẳng chia thành bảy tập, và mỗi tập có năm đường thẳng phủ mọi điểm.

::: example ex:vebl-one-girl (Các hàng của nữ sinh 9)
Nữ sinh $9 = 1001$ đi cùng $1$ và $8$ vào ngày 4, vì $0001 + 1000 = 1001$. Các hàng khác của nữ sinh này là $\{7, 14\}$ vào ngày 1, $\{6, 15\}$ vào ngày 2, $\{2, 11\}$ vào ngày 3, $\{5, 12\}$ vào ngày 5, $\{3, 10\}$ vào ngày 6 và $\{4, 13\}$ vào ngày 7. Đây là bảy cặp, và mỗi số khác $9$ xuất hiện một lần. Bảy đường thẳng qua một điểm của $\mathbf{P}^3(\mathbb{F}_2)$ tương ứng với bảy điểm của một mặt phẳng Fano.
:::

Ngày đầu tiên đến từ trường có bốn phần tử, và bạn sẽ thấy cách làm trong @sec:vebl-spreads. Các ngày khác được một chương trình tìm ra.

Câu đố chỉ nói về các cặp và các bộ ba. Không có vectơ nào trong lời của câu đố. Có thể có các hệ điểm và đường thẳng khác, với cùng các tính chất tốt, mà không đến từ các vectơ không? Với các mặt phẳng, câu trả lời là có, như Chương 1 và Chương 2 cho thấy. Với các không gian, câu trả lời là không. Để nói điều này một cách chính xác, ta cần các tiên đề cho một không gian, và đây là chủ đề của mục tiếp theo.

::: check chk:vebl-opening
1. Nữ sinh thứ ba nào đi cùng $6$ và $12$, và vào ngày nào?
2. Chín nữ sinh đi thành ba hàng, mỗi hàng ba người, vào bốn ngày, và không có hai nữ sinh nào đi trong cùng một hàng hai lần. Chứng minh rằng hai nữ sinh bất kỳ đi trong cùng một hàng đúng một lần. Những điểm và đường thẳng nào mà bạn biết cho một lời giải?
3. Mười hai nữ sinh đi thành bốn hàng, mỗi hàng ba người, vào một số ngày. Chứng minh rằng không thể có việc hai nữ sinh bất kỳ trong số đó đi trong cùng một hàng đúng một lần.
:::
