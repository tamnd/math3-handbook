---
title: Vì sao phải chứng minh?
source: content/S16-euclidean-geometry/01-what-is-a-proof/01-prf-why.md
source_hash: "e15b79fd"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đưa ra một quy luật: 1, 2, 4, 8, 16. Mỗi số gấp đôi số đứng trước, và việc đoán 32 miền cho 6 điểm trông có vẻ chắc chắn. @fig:prf-six-points cho thấy hai hình vẽ với 6 điểm.

::: figure fig:prf-six-points {fig=s16-prf-six-points width=0.68}
Sáu điểm trên một đường tròn. (a) Các điểm ở vị trí tổng quát cho 31 miền. (b) Tại các đỉnh của một lục giác đều, ba đường thẳng gặp nhau tại tâm, và chỉ có 30 miền.
:::

Ở hình (a), không có ba đường thẳng nào đi qua một điểm bên trong đường tròn, và có 31 miền. Ở hình (b), ba đường thẳng dài đi qua tâm, và một miền nhỏ ở giữa biến mất: còn 30 miền. Không hình nào cho 32. Với 7 điểm ở vị trí tổng quát, có 57 miền, khác xa 64. @exr:prf-regions-formula tìm ra quy luật đúng.

Ví dụ này dạy ta hai điều. Thứ nhất, một quy luật đúng với năm trường hợp có thể sai ở trường hợp thứ sáu. Thứ hai, một hình vẽ có thể cho thấy một trường hợp đặc biệt mà ta không hay biết. Lục giác ở hình (b) trông như một lựa chọn đẹp, nhưng đó là một lựa chọn đặc biệt: ba đường thẳng của nó gặp nhau tại một điểm bên trong đường tròn, và điều này làm thay đổi đáp số.

::: example ex:prf-euler-primes (Một quy luật đúng 40 lần rồi sai)
Tính $n^2 + n + 41$ với $n = 0, 1, 2, 3, \dots$ Các giá trị là 41, 43, 47, 53, 61, 71, và cứ thế. Mỗi giá trị đều là số nguyên tố, và điều này kéo dài đến $n = 39$, khi giá trị là 1601, lại là số nguyên tố. Bốn mươi trường hợp liên tiếp đều khớp. Nhưng với $n = 40$,
$$ 40^2 + 40 + 41 = 40 \cdot 40 + 40 + 41 = 40 \cdot 41 + 41 = 41 \cdot 41, $$
không phải là số nguyên tố. Chỉ một trường hợp là đủ để mệnh đề “$n^2 + n + 41$ luôn là số nguyên tố” sai. Như ở S11, Chương 4, một trường hợp như vậy gọi là phản ví dụ.
:::

## Đo không phải là chứng minh

Ở S7, bạn đã đo các góc của những tam giác bằng giấy và thấy tổng của chúng vào khoảng $180^\circ$. Thước đo góc đọc chính xác đến khoảng nửa độ, nên tổng $179^\circ$ hay $181^\circ$ vẫn nằm trong sai số. Phép đo không phân biệt được $180^\circ$ với $180.01^\circ$. Và nó không nói gì về những tam giác ta chưa vẽ: tam giác rộng một ki-lô-mét, tam giác có một góc $0.001^\circ$. Có vô số tam giác, và ta chỉ đo được một vài cái.

Theo chiều ngược lại, một phép đo có thể gợi ý một điều sai. Trong @exr:prf-pattern-fails, một phỏng đoán nổi tiếng được kiểm tra đúng với bốn trường hợp rồi sai. Trong hình học cũng vậy: một hình vẽ cẩn thận gợi ý rằng vài điểm nằm trên một đường thẳng, và một hình vẽ tốt hơn cho thấy chúng chỉ gần như vậy.

## Chứng minh là gì

Trong sách này, một *chứng minh* của một mệnh đề là một danh sách các mệnh đề. Mệnh đề cuối cùng là mệnh đề ta muốn có. Mỗi mệnh đề trong danh sách có một lý do, và một lý do là một trong những điều sau:

- giả thiết của bài toán, mà mệnh đề giả định;
- một tiên đề: một mệnh đề mà ta thừa nhận không chứng minh;
- một định nghĩa;
- một định lý mà ta đã chứng minh;
- các mệnh đề đứng trước trong danh sách, cùng với một quy tắc của lôgic hay của đại số.

Một *định lý* là một mệnh đề có chứng minh. Một số định lý có tên khác. Bổ đề là một định lý mà ta chứng minh chủ yếu để dùng trong chứng minh của một định lý khác. Hệ quả là một định lý suy ra trong vài dòng từ định lý đứng trước nó.

Các tiên đề là điểm khởi đầu của mọi chuỗi lý lẽ. Không có chúng, ta phải chứng minh mỗi mệnh đề từ những mệnh đề trước, rồi những mệnh đề này từ những mệnh đề trước nữa, không bao giờ dừng. Vì vậy ta chọn một vài mệnh đề, gọi chúng là tiên đề, và thừa nhận chúng. Đó là ý tưởng của Euclid, khoảng 2300 năm trước, trong cuốn sách *Cơ sở* của ông [@heath1908]. Sách này dùng tám tiên đề. Bốn tiên đề đầu tiên có trong chương này, các tiên đề còn lại ở Chương 2, 3, 10 và 11.

Một chứng minh không phụ thuộc vào hình vẽ. Ta vẽ hình để tìm ra chứng minh và để theo dõi nó. Nhưng mỗi bước phải đến từ danh sách lý do ở trên, và “nhìn hình là thấy” không có trong danh sách đó. Khi đó chứng minh đúng với mọi hình khớp với giả thiết: với một tam giác dài và hẹp cũng như với tam giác trên trang giấy.

::: remark rem:prf-why-bother (Vì sao phải chứng minh điều ai cũng tin?)
Bạn đã tin một số định lý của sách này, chẳng hạn định lý tổng các góc của tam giác. Các chứng minh vẫn quan trọng, vì ba lý do. Một chứng minh cho bạn biết mệnh đề đúng với mọi hình, không chỉ với những hình bạn đã vẽ. Một chứng minh cho thấy vì sao mệnh đề đúng, và cùng một ý tưởng thường chứng minh được những mệnh đề khác. Và một chứng minh cho thấy mệnh đề cần những tiên đề nào. Ở Chương 3, ta sẽ thấy định lý tổng các góc cần đúng một tiên đề về đường thẳng song song, và có những môn hình học không có tiên đề đó, trong đó tổng các góc nhỏ hơn $180^\circ$.
:::

::: check chk:prf-why
1. Vẽ 5 điểm trên một đường tròn, sao cho không có ba đường thẳng nào đi qua một điểm bên trong đường tròn, rồi đếm số miền. Bạn có được 16 không?
2. Tính $n^2 + n + 41$ với $n = 41$. Đó có phải là số nguyên tố không?
3. “Tôi đã đo” có phải là một lý do trong chứng minh không? Còn “đó là định nghĩa của trung điểm” thì sao?
:::
