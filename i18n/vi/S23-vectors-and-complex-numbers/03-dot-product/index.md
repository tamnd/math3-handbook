---
title: Tích vô hướng và góc giữa hai vectơ
source: content/S23-vectors-and-complex-numbers/03-dot-product/index.md
source_hash: "d451748a"
translator: agent
reviewed_by: ""
---

Một em bé kéo chiếc xe trượt trên mặt tuyết phẳng. Sợi dây chếch lên theo một góc, nên lực kéo lên xe hướng hơi lên trên (@fig:dot-opening). Chỉ một phần của lực kéo làm xe tiến về phía trước. Phần hướng lên trên nhấc xe lên một chút, nhưng xe không nâng lên, nên phần đó không sinh công. Vậy phần nào của lực kéo được tính?

::: figure fig:dot-opening {fig=s23-dot-opening width=0.7}
Lực kéo $\mathbf{F}$ dọc theo sợi dây và độ dời $\mathbf{d}$ của xe trượt. Chỉ phần của $\mathbf{F}$ dọc theo $\mathbf{d}$ làm xe tiến về phía trước.
:::

Để trả lời, ta cần một cách đo xem một vectơ hướng theo một vectơ khác đến mức nào. Chương này xây dựng cách đo đó: một phép nhân hai vectơ mà kết quả là một số. Phép nhân này gọi là tích vô hướng. Với nó, ta tính được góc giữa hai vectơ từ các thành phần của chúng, kiểm tra góc vuông, và tách một vectơ thành một phần dọc theo một đường thẳng và một phần vuông góc với đường thẳng đó.

## Mục tiêu

Học xong chương này, bạn có thể:

1. tính tích vô hướng của hai vectơ từ các thành phần của chúng, và dùng các quy tắc của nó;
2. tìm góc giữa hai vectơ, và kiểm tra xem hai vectơ có vuông góc hay không;
3. tính hình chiếu của một vectơ lên một vectơ khác, và tách một vectơ thành một phần dọc theo một hướng và một phần vuông góc với hướng đó;
4. chứng minh các tính chất hình học bằng tích vô hướng, chẳng hạn góc nội tiếp chắn nửa đường tròn;
5. nhận biết biểu thức nào chứa tích vô hướng là một số, biểu thức nào là một vectơ, và biểu thức nào vô nghĩa.

## Kiến thức cần có

Bạn cần Chương 1 và Chương 2: vectơ theo thành phần, độ dài, và các quy tắc của tổng và bội. Từ các tập trước, bạn cần côsin của một góc đến $180^\circ$ và định lý côsin $c^2 = a^2 + b^2 - 2ab\cos\gamma$ trong tam giác.

::: note {for=teachers}
Tích vô hướng được định nghĩa theo thành phần ở Mục 1, với công cơ học làm động lực, và ý nghĩa hình học của nó được chứng minh ở Mục 3 từ định lý côsin. Một số sách đi theo chiều ngược lại. Khó khăn thường gặp là học sinh coi tích vô hướng là một vectơ, hoặc thành danh sách $(u_1 v_1, u_2 v_2)$, hoặc trong các biểu thức như $\mathbf{u} \cdot \mathbf{v} \cdot \mathbf{w}$. @pit:dot-is-a-number và @exr:dot-number-or-vector xử lý khó khăn này, và cả lớp nên nói to “một số” mỗi khi gặp một tích vô hướng. Khó khăn thứ hai là góc trong tam giác: cả hai mũi tên phải bắt đầu tại đỉnh (@pit:dot-tails). Mục 4 chuẩn bị cho khoảng cách từ một điểm đến một đường thẳng ở Chương 4.
:::
