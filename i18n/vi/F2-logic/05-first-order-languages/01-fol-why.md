---
title: Vượt ra ngoài logic mệnh đề
source: content/F2-logic/05-first-order-languages/01-fol-why.md
source_hash: "8e0d122a"
translator: agent
reviewed_by: ""
---

Chương 1 tới Chương 4 đã dựng logic mệnh đề một cách đầy đủ: công thức, phép gán chân trị, một hệ chứng minh, và định lý nói rằng hệ chứng minh suy dẫn được đúng các hệ quả hằng đúng. Mục này chỉ ra những gì logic mệnh đề không diễn đạt được, và liệt kê các phần mới mà một logic cho toán học cần có.

## Một lập luận mà logic mệnh đề bỏ sót

Lấy lập luận cổ “Mọi người đều phải chết. Socrates là người. Vậy Socrates phải chết.” Mỗi mệnh đề trong ba mệnh đề không có phép nối nào, nên trong logic mệnh đề mỗi mệnh đề là một biến: $p$, $q$ và $r$. Hệ quả $\{p, q\} \models r$ là sai, vì phép gán với $v(p) = v(q) = 1$ và $v(r) = 0$ là một phản mô hình. Thế nhưng lập luận là đúng, và tính đúng của nó phụ thuộc vào dạng bên trong của các mệnh đề. Mệnh đề thứ nhất nói điều gì đó về mọi đối tượng, còn hai mệnh đề kia nói về một đối tượng, Socrates, và hai tính chất của các đối tượng.

Với các vị từ $H(x)$ cho “$x$ là người” và $M(x)$ cho “$x$ phải chết” và một tên $s$ cho Socrates, lập luận là

$$
\forall x \, (H(x) \to M(x)), \quad H(s) \quad \text{nên} \quad M(s).
$$

Kết luận suy ra được vì mệnh đề thứ nhất đúng với mỗi đối tượng, nói riêng với $s$. Để thấy điều này, logic phải nhìn vào bên trong một mệnh đề. Nó phải có tên cho các đối tượng như $s$, các biến như $x$ chạy trên các đối tượng, các ký hiệu cho tính chất như $H$ và $M$, và hai lượng từ $\forall$ và $\exists$.

## Toán học cần gì

Một mệnh đề của đại số hay giải tích dùng nhiều hơn các tính chất. Nó dùng các phép toán, dựng các đối tượng mới từ các đối tượng cũ, và các quan hệ giữa hai hay nhiều đối tượng. Đây là ba mệnh đề, được viết bằng lượng từ.

1. Mỗi số nguyên $x$ có một phần tử đối: $\forall x \, \exists y \, (x + y = 0)$.
2. Thứ tự của các số hữu tỉ là trù mật: $\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y))$.
3. Mỗi phần tử khác không của $\mathbb{Z}_5$ có một phần tử nghịch đảo theo phép nhân: $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$.

Mỗi mệnh đề dùng một tên của một đối tượng ($0$ hoặc $1$), các ký hiệu cho phép toán ($+$ và $\cdot$), một ký hiệu cho quan hệ ($<$), ký hiệu bằng, các phép nối, các lượng từ và các biến. Mệnh đề thứ nhất đúng với các số nguyên và sai với các số tự nhiên. Mệnh đề thứ hai đúng với các số hữu tỉ và sai với các số nguyên. Mệnh đề thứ ba đúng trong $\mathbb{Z}_5$ và sai trong $\mathbb{Z}_6$, nơi $2 \cdot y$ không bao giờ bằng $1$. Vậy một mệnh đề không tự có chân trị. Nó nhận một chân trị khi ta cố định tập đối tượng và nghĩa của các ký hiệu $0$, $1$, $+$, $\cdot$ và $<$ trong tập đó.

Vì vậy chương này định nghĩa các xâu trước và nghĩa của chúng sau, như Chương 1 đã làm. Định nghĩa của chân lý là một phép đệ quy theo công thức, như sự mở rộng $\overline{v}$ của một phép gán chân trị trong @thm:plf-valuation-extension. Trường hợp mới là lượng từ, và nó cần một công cụ mới: một phép gán các đối tượng cho các biến.

## Chữ “bậc nhất”

Trong logic này các biến chạy trên các đối tượng của cấu trúc, và chỉ trên chúng. Một công thức có thể nói “với mỗi phần tử $x$”, nhưng không thể nói “với mỗi tập con $X$ của miền” hay “với mỗi hàm trên miền”. Đó là nghĩa của chữ “bậc nhất”. Một logic có biến cho các tập phần tử là logic bậc hai. Nguyên lý quy nạp của các số tự nhiên nói về mọi tập số: mỗi tập chứa $0$, và chứa $n + 1$ mỗi khi nó chứa $n$, thì chứa mọi số. Vậy nó không phải là một câu bậc nhất. Chương 10 thay nó bằng một danh sách vô hạn các câu bậc nhất, mỗi câu cho một công thức.

Sự hạn chế này có một cái giá và một cái lợi. Cái giá là sức diễn đạt. Chương 8 chỉ ra rằng không tập câu bậc nhất nào nói được “miền là hữu hạn”, và không tập như vậy nào có các số tự nhiên là mô hình duy nhất sai khác một đẳng cấu. Cái lợi là một hệ chứng minh đầy đủ. Chương 6 cho các quy tắc chứng minh cho lượng từ, và Chương 7 chứng minh rằng các quy tắc suy dẫn được mỗi hệ quả. Logic bậc hai, được đọc với mọi tập con của miền, không có hệ chứng minh nào có tính chất này.

## Cùng một câu trong nhiều cấu trúc

Trong @fig:fol-opening ký hiệu $<$ có nghĩa là thứ tự thông thường của mỗi tập, nhưng các nghĩa khác cũng được phép. Nếu $<$ có nghĩa là “chia hết” trên tập $\{1, 2, 3, 4, 5, 6\}$, thì câu đúng, vì mỗi $x$ chia hết chính nó. Nếu $<$ có nghĩa là quan hệ $x = y + 1$ trên $\mathbb{N}$, thì câu sai tại $x = 0$. Một công thức chỉ cố định dạng của một mệnh đề. Cấu trúc cố định nghĩa.

Cách nhìn này thay đổi các câu hỏi mà ta đặt ra. Với một câu $\sigma$ ta hỏi: $\sigma$ đúng trong những cấu trúc nào? $\sigma$ có đúng trong mọi cấu trúc không? $\sigma$ có suy ra từ một tập tiên đề không, tức là nó có đúng trong mỗi cấu trúc mà ở đó các tiên đề đúng không? @sec:fol-models làm cho các câu hỏi này chính xác, với các tiên đề của thứ tự, quan hệ tương đương và nhóm làm ví dụ.
