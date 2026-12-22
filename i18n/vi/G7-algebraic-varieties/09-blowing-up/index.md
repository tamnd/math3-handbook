---
title: "Phép nổ"
source: content/G7-algebraic-varieties/09-blowing-up/index.md
source_hash: "72e3e4d6"
translator: agent
reviewed_by: ""
---

Đường cong $y^2 = x^3 + x^2$ tự cắt tại gốc tọa độ. Hai nhánh gặp nhau ở đó, mặc dù chúng đi theo hai hướng khác nhau. Làm thế nào để tách chỗ giao nhau ấy ra, sao cho hai nhánh đi qua hai điểm khác nhau (@fig:blw-opening)? Ở mọi nơi khác, đường cong không được thay đổi.

::: figure fig:blw-opening {fig=g7-blw-opening width=0.95}
Điểm nút $y^2 = x^3 + x^2$, và đường cong gồm các điểm $(x, y_1)$ với $y_1 = y/x$ là hệ số góc của đường thẳng đi qua $(0, 0)$ và $(x, y)$. Hai điểm nằm trên gốc tọa độ của đường cong thứ nhất, với các hệ số góc $1$ và $-1$.
:::

Câu trả lời là ghi lại một hướng cùng với mỗi điểm. Một điểm khác gốc tọa độ nằm trên đúng một đường thẳng đi qua gốc, và ở đó không có gì thay đổi. Gốc tọa độ nằm trên tất cả các đường thẳng này, nên ta thay nó bằng tập hợp gồm tất cả chúng, tức là một đường thẳng xạ ảnh. Đó là phép nổ mặt phẳng tại gốc tọa độ.

Một bước không phải lúc nào cũng đủ. Nhưng ta chứng minh rằng mọi đường cong phẳng không có thành phần bội đều trở thành trơn sau hữu hạn phép nổ. Bội của các điểm gặp trên đường đi cho số giao của hai đường cong tại một điểm. Chúng cũng hiệu chỉnh công thức giống của Chương 8 cho các đường cong có điểm kỳ dị.

Phép biến đổi Cremona của Chương 3 trở thành một cấu xạ sau ba phép nổ. Trên một mặt phẳng được nổ tại $r$ điểm, mỗi đường cong có một lớp, tức là một hàng gồm $r + 1$ số nguyên, và hai hàng như vậy cho số điểm chung.

## Mục tiêu

Sau chương này, bạn có thể:

- viết phép nổ tại một điểm trong các bản đồ, và tìm biến đổi ngặt của một đường cong trong mỗi bản đồ;
- tính nón tiếp xúc của một đa tạp tại một điểm, và nhận ra nó trên đường cong ngoại lệ;
- giải kỳ dị của một đường cong phẳng theo từng bước, và nói vì sao quá trình này dừng lại;
- tìm một số giao và giống của một đường cong kỳ dị từ các bội tại các điểm vô cùng gần;
- mô tả phép biến đổi Cremona và phép chiếu một mặt bậc hai bằng các phép nổ;
- tính lớp của một đường cong trên một mặt phẳng được nổ và số tự giao của nó.

## Kiến thức cần có

Từ cuốn sách này bạn cần tích, ánh xạ hữu tỉ và đa tạp đầy đủ (Chương 3), số chiều (Chương 4) và các tham số địa phương (Chương 5). Bạn cũng cần bội và các kiểu $A_n$ của điểm kỳ dị (Chương 6). Mục 9.5 dùng số giao, và Mục 9.8 dùng định lý Bézout (Chương 7). Mục 9.6 dùng giống và các vi phân của một đường cong (Chương 8).

Từ A7 bạn cần [[integral-closure|bao đóng nguyên]] của một miền nguyên và tính hữu hạn của nó (Chương 5), [[artinian-ring|các vành Artin]] (Chương 3), và [[discrete-valuation-ring|các vành định giá rời rạc]] (Chương 10).
