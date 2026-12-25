---
title: "Một băng hay hai băng"
source: content/D14-computational-complexity/01-time-hierarchy/01-tihi-opening.md
source_hash: "43291520"
translator: agent
reviewed_by: ""
---

F5 đã dựng hai máy cho tập các xâu đối xứng trên $\{0, 1\}$. Máy Pal có một băng. Nó xóa chữ cái đầu tiên, mang chữ cái này tới cuối từ, so sánh với chữ cái cuối cùng, rồi đi ngược lại. Sau đó nó làm như vậy với từ ngắn hơn còn lại. Trên một xâu đối xứng có độ dài $n$, Pal mất $\frac{(n+1)(n+2)}2 + 1$ bước (@prop:turm-palindromes). Máy Pal2 có hai băng. Nó sao chép từ sang băng thứ hai, đi ngược lại trên băng thứ nhất, rồi đọc hai băng theo hai chiều ngược nhau. Việc này mất $3n + 4$ bước (@sec:turm-variants).

::: example ex:tihi-palindromes (Hai máy và một nghìn chữ cái)
Lấy một xâu đối xứng có độ dài $n = 1000$. Máy Pal mất $\frac{1001 \cdot 1002}2 + 1 = 501\,502$ bước. Máy Pal2 mất $3 \cdot 1000 + 4 = 3004$ bước.
:::

Một máy một băng khéo hơn cũng không khắc phục được chuyện này. Trên mỗi máy như vậy và với mọi $n$ đủ lớn chia hết cho $4$, có những xâu đối xứng độ dài $n$ tốn ít nhất là một hằng số nhân với $n^2$ bước, theo @thm:kolm-palindromes. Vậy câu “các xâu đối xứng cần thời gian $n^2$” đúng với máy một băng và sai với máy hai băng. Một phát biểu về thời gian chỉ có nghĩa sau khi ta đã cố định loại máy.

*Một cận thời gian phụ thuộc vào những gì?* Số băng có ảnh hưởng, và có lẽ kích thước của bảng chữ cái hay sự khác nhau giữa $3n$ và $30n$ bước cũng có ảnh hưởng. @sec:tihi-machines cố định loại máy của cuốn sách này và chỉ ra rằng các hệ số hằng số không quan trọng. Theo @sec:tihi-universal, một trăm băng lợi hơn hai băng nhiều nhất là một thừa số lôgarit.

*Có thêm thời gian thì có quyết định được nhiều tập hơn không?* Một chứng minh phải tìm ra một tập mà không máy nào quyết định được trong thời gian nhỏ hơn. Với tập dừng, F5 đã dùng một đường chéo: một máy làm ngược lại mỗi máy một lần (@thm:halt-halting). Ở đây máy đường chéo còn phải dừng đúng hạn. Vì vậy nó phải chạy được một máy bất kỳ cho trước mà không chậm đi nhiều, và nó cần một đồng hồ.

::: check chk:tihi-opening
1. Pal và Pal2 mất bao nhiêu bước trên một xâu đối xứng có độ dài $100$?
2. Từ độ dài nào trở đi thì Pal2 nhanh hơn Pal trên các xâu đối xứng?
3. Vì sao chỉ biết rằng một máy cho một tập chạy chậm là chưa đủ?
:::
