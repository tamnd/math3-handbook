---
title: Viết một chứng minh như thế nào
source: content/F1-proofs/12-lean-proofs/02-writing-proofs.md
source_hash: "85fe2913"
translator: agent
reviewed_by: ""
---

Một chứng minh được viết cho một người đọc. Trong cuốn sách này, người đọc là một bạn cùng lớp biết các chương trước, sẵn lòng bỏ công sức, và không nhìn được vào đầu bạn. Chứng minh phải giúp người đọc này kiểm tra từng bước mà không cần hỏi bạn. Mục này đưa ra các quy tắc giúp làm được điều đó: thứ tự của một chứng minh, các từ mang logic của nó, cách dùng ký hiệu, và mức chi tiết.

## Nháp trước, rồi mới viết

Ít chứng minh được tìm ra theo đúng thứ tự cuối cùng của chúng. Bạn thử các ví dụ, bạn vẽ hình, bạn đi ngược từ mục tiêu, và bạn ghi các phương trình theo bất kỳ thứ tự nào. Đó là bản nháp, và chỗ của nó là trên giấy nháp. Khi đã thấy vì sao khẳng định đúng, bạn viết lại chứng minh, theo chiều xuôi, cho người đọc. @fig:draft-and-final cho thấy một bản nháp và bản cuối của chứng minh rằng hợp của các toàn ánh là toàn ánh (@prop:comp-surjective).

::: figure fig:draft-and-final {fig=f1-draft-and-final width=1.0}
Một bản nháp và chứng minh cuối cùng rằng $g \circ f$ là toàn ánh khi $f \colon A \to B$ và $g \colon B \to C$ là toàn ánh. Bản nháp bên trái đi ngược từ $z$, với các mũi tên và không có câu nào. Bản cuối bên phải bắt đầu bằng “Cho”, đặt tên cho mỗi đối tượng khi nó xuất hiện lần đầu, nêu lý do cho mỗi bước, và kết thúc bằng khẳng định.
:::

Bản nháp đi ngược: để đến được $z$ ta cần một $y$ với $g(y) = z$, và để đến được $y$ ta cần một $x$ với $f(x) = y$. Chứng minh cuối cùng đi xuôi:

*Chứng minh.* Cho $z \in C$. Vì $g$ là toàn ánh, có $y \in B$ với $g(y) = z$. Vì $f$ là toàn ánh, có $x \in A$ với $f(x) = y$. Khi đó $(g \circ f)(x) = g(f(x)) = g(y) = z$. Vậy mỗi phần tử của $C$ là một giá trị của $g \circ f$, và $g \circ f$ là toàn ánh.

Mỗi câu của bản cuối làm một việc, và những từ đầu tiên của câu cho biết đó là việc gì.

## Thứ tự của một chứng minh

Một chứng minh đi theo hình dạng của mệnh đề, như Chương 3 đã giải thích.

1. Giới thiệu các đối tượng. Với một mệnh đề “với mọi $x \in A$, ...”, hãy bắt đầu bằng “Cho $x \in A$.” Với một phép kéo theo, hãy bắt đầu bằng “Giả sử ...”. Khi đó người đọc biết cái gì được cố định và cái gì được giả thiết.
2. Báo trước kế hoạch khi chứng minh không phải là chứng minh trực tiếp: “Ta dùng quy nạp trên $n$”, “Giả sử, để đi đến mâu thuẫn, rằng ...”, “Ta chứng minh mệnh đề phản đảo”.
3. Đưa ra các bước, mỗi bước kèm lý do của nó.
4. Kết thúc bằng mệnh đề cần chứng minh, với lời của khẳng định. Với một khẳng định tồn tại, phần kết chỉ ra đối tượng và kiểm tra các tính chất của nó.

Một chứng minh có nhiều phần, như một chứng minh “khi và chỉ khi” hay một chứng minh chia trường hợp, cho biết mỗi phần bắt đầu ở đâu: “Trước hết, giả sử ...”, “Ngược lại, ...”, “Trường hợp 1: $n$ chẵn.”

## Các từ của một chứng minh

Một nhóm nhỏ các từ mang logic của một chứng minh. Hãy dùng mỗi từ cho đúng việc của nó.

| Từ | Việc | Ví dụ |
| --- | --- | --- |
| cho, lấy, cố định | giới thiệu một đối tượng tùy ý | Cho $x \in A$. |
| giả thiết, giả sử | đưa vào một giả thiết | Giả sử $n$ lẻ. |
| khi đó, vậy, do đó, vì thế | nêu một hệ quả của những gì đứng trước | Do đó $p \mid 1$. |
| vì, bởi vì, theo | nêu lý do cho một bước | Theo @thm:strong-induction, ... |
| có, chọn | dùng một mệnh đề tồn tại | Chọn $k$ với $n = 2k + 1$. |
| chỉ cần chỉ ra | thay mục tiêu bằng một mục tiêu mạnh hơn | Chỉ cần chỉ ra rằng $f$ là đơn ánh. |
| điều này mâu thuẫn với | khép lại một chứng minh bằng phản chứng | Điều này mâu thuẫn với cách chọn $b$. |

Hãy tránh những từ nói với người đọc rằng một bước là dễ. Nếu một bước dễ, người đọc thấy nó mà không cần từ đó. Nếu bước đó khó, từ đó không giúp gì, và một người đọc thấy bước đó khó sẽ cảm thấy lạc lối. Hãy tránh mở đầu mỗi câu bằng “ta có”: cụm từ này che đi việc sự kiện được giả thiết, đã được chứng minh, hay sắp được chứng minh.

Hãy viết thành câu. Một chuỗi ký hiệu như “$x \in A \Rightarrow f(x) \in B \Rightarrow \ldots$” khó đọc, vì mũi tên có thể có nghĩa là “kéo theo”, “vậy”, hoặc “và sau đó”. Công thức là một phần của câu, và một câu kết thúc bằng dấu chấm, kể cả khi nó kết thúc bằng một công thức.

## Ký hiệu

- Hãy đặt tên cho mỗi đối tượng khi nó xuất hiện lần đầu, và nói nó là loại đối tượng gì: “cho $k$ là một số nguyên”, chứ không chỉ “cho $k$”.
- Đừng dùng một chữ cho hai đối tượng. Nếu có hai số lẻ, chúng cần hai chữ, $m = 2k + 1$ và $n = 2l + 1$.
- Hãy giữ ký hiệu của mệnh đề. Nếu mệnh đề viết $f \colon A \to B$, đừng chuyển sang $\varphi$ trong chứng minh.
- Chỉ đưa vào một ký hiệu mới nếu bạn dùng nó nhiều hơn một lần.

## Mức chi tiết phù hợp

Mỗi bước nên được bạn cùng lớp của bạn kiểm tra trong vài giây. Một bước chỉ dùng một định nghĩa và một dòng đại số thì không cần thêm lời. Một bước dùng một kết quả trước đó thì nêu tên kết quả đó. Một bước cần một lập luận riêng thì trở thành một bổ đề, hoặc một khẳng định bên trong chứng minh với chứng minh ngắn của riêng nó.

Quá ít chi tiết che giấu công việc, như câu “$m$ có một ước nguyên tố” đã làm trong @ex:lp-euclid. Quá nhiều chi tiết che giấu ý tưởng. Một chứng minh kiểm tra $2 + 3 = 5$ từ các tiên đề Peano ngay giữa một chứng minh về số nguyên tố là đúng, nhưng người đọc mất dấu kế hoạch. Hãy viết ở mức của chương bạn đang học. Trong chương này, các quy tắc số học của Chương 11 đã biết, và bạn có thể dùng chúng mà không cần nói gì.

::: check chk:lp-write
1. Hãy viết lại thành câu: “$n$ lẻ $\Rightarrow$ $n = 2k + 1$ $\Rightarrow$ $n^2 = 4k^2 + 4k + 1$ $\Rightarrow$ lẻ.”
2. Những từ nào trong bảng ở trên báo trước một chứng minh bằng phản chứng?
3. Trong chứng minh cuối cùng của @fig:draft-and-final, câu nào dùng giả thiết $f$ là toàn ánh?
:::
