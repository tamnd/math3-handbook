---
title: Quy nạp và đệ quy
source: content/F1-proofs/07-induction/index.md
source_hash: "5b5d2598"
translator: agent
reviewed_by: ""
---

Hãy dựng chín quân domino thành một hàng, đủ gần nhau để mỗi quân khi đổ sẽ xô ngã quân tiếp theo. Đẩy quân đầu tiên. Bạn không cần nhìn cả hàng mới biết điều gì xảy ra: quân đầu tiên đổ vì bạn đẩy nó, và mỗi quân đổ kéo theo quân đứng sau nó. Vậy mọi quân domino đều đổ. @fig:dominoes cho thấy hàng domino vào lúc quân thứ ba bắt đầu đổ.

::: figure fig:dominoes {fig=f1-dominoes width=0.8}
Một hàng domino. Cú đẩy làm đổ quân 0, và mỗi quân đang đổ làm đổ quân tiếp theo. Quân $n$ đại diện cho một mệnh đề $P(n)$: cú đẩy là chứng minh của $P(0)$, và quy tắc “nếu quân $k$ đổ thì quân $k + 1$ đổ” là chứng minh rằng $P(k)$ kéo theo $P(k + 1)$.
:::

Chương này biến các quân domino thành một phương pháp chứng minh. Một mệnh đề về mỗi số tự nhiên $n$, chẳng hạn “$1 + 2 + \dots + n = n(n + 1)/2$”, là một danh sách vô hạn các mệnh đề, mỗi mệnh đề cho một $n$. Bạn không thể kiểm tra từng mệnh đề một. Quy nạp chứng minh tất cả chúng bằng hai phần việc hữu hạn: một chứng minh cho mệnh đề đầu tiên, và một chứng minh rằng mỗi mệnh đề cho ta mệnh đề tiếp theo. Cùng ý tưởng đó cũng dùng để định nghĩa. Một định nghĩa đệ quy cho một giá trị đầu tiên và một quy tắc tính mỗi giá trị từ các giá trị đứng trước, như $0! = 1$ và $(n + 1)! = (n + 1) \cdot n!$. Quy nạp và đệ quy đi cùng nhau: ta định nghĩa bằng đệ quy, và ta chứng minh các sự kiện về điều đã định nghĩa bằng quy nạp. Mục cuối cùng cho thấy Lean làm cả hai việc này như thế nào, và vì sao các chứng minh bằng quy nạp của nó có đúng hai mục tiêu.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một chứng minh bằng quy nạp với bước cơ sở, giả thiết quy nạp và bước quy nạp rõ ràng, và tìm ra chỗ sai trong một chứng minh sai;
- chứng minh các công thức tính tổng, các bất đẳng thức và các sự kiện về tính chia hết bằng quy nạp;
- xác định khi nào một chứng minh cần quy nạp mạnh hoặc phần tử nhỏ nhất của một tập, và viết những chứng minh như vậy;
- định nghĩa dãy bằng đệ quy và tính toán với ký hiệu tổng và ký hiệu tích, giai thừa và số Fibonacci;
- tính hệ số nhị thức bằng quy tắc Pascal và khai triển $(a + b)^n$ bằng định lý nhị thức;
- đọc một chứng minh ngắn bằng quy nạp trong Lean và gọi tên hai mục tiêu của nó.

## Kiến thức cần có

Bạn cần phần logic ở Chương 1 đến Chương 3: phép kéo theo (@def:implication), “với mọi” và “tồn tại”, chứng minh trực tiếp và chứng minh bằng phản chứng. Từ Chương 4, bạn cần tập hợp và tập con (@def:subset), và từ Chương 5, bạn cần hàm (@def:function) và dãy (@def:sequence). Từ chương trình phổ thông, bạn cần các phép tính đại số với lũy thừa và phân số, và nghĩa của cách nói “$a$ chia hết $b$”: $b = ak$ với một số nguyên $k$ nào đó. Chương 8 trình bày chính xác về tính chia hết.
