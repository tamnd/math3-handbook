---
title: "Các tính chất của lược đồ và của cấu xạ"
source: content/G13-schemes/05-properties-of-morphisms/index.md
source_hash: "54a499da"
translator: agent
reviewed_by: ""
---

Lấy mặt phẳng và gửi điểm $(x, y)$ đến $(x, xy)$. Bạn đi đến những điểm nào của mặt phẳng? Ảnh là mặt phẳng bỏ đi đường thẳng $x = 0$, cùng với gốc tọa độ (@fig:mph-opening). Tập này không mở, và nó cũng không đóng. Ảnh của một ánh xạ đa thức có thể là gì?

::: figure fig:mph-opening {fig=g13-mph-opening width=0.95}
Ánh xạ $(x, y) \mapsto (x, xy)$. Trái: các đường thẳng nằm ngang và đường thẳng $x = 0$ trong nguồn. Phải: các ảnh của chúng. Các đường thẳng nằm ngang trở thành các đường thẳng đi qua gốc tọa độ, và đường thẳng $x = 0$ trở thành một điểm. Các vòng tròn rỗng cho thấy rằng trục thẳng đứng bỏ đi gốc tọa độ không nằm trong ảnh.
:::

Câu trả lời ngắn gọn: ảnh là một hợp hữu hạn của các tập có dạng giao của một tập mở và một tập đóng. Đây là một định lý của Chevalley. Định lý cần một điều kiện đối với ánh xạ, đó là ánh xạ được mô tả bằng hữu hạn tọa độ. Ánh xạ $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ không thỏa mãn điều kiện này, và ảnh của nó không có dạng nói trên.

Chương này đặt tên cho các điều kiện như vậy. Phần lớn chúng là điều kiện về một cấu xạ chứ không phải về một lược đồ, vì một cấu xạ là một họ các lược đồ. Với mỗi điều kiện ta hỏi cùng những câu hỏi. Ta có thể kiểm tra nó trên các mảnh afin không? Nó có còn đúng cho một hợp thành và sau một phép đổi cơ sở không? Nó nói gì về các thớ và về ảnh? Trong nửa sau của chương, ta đếm các điểm đóng và đo số chiều của các thớ. Ta cũng chuyển các kết quả từ các số hữu tỉ sang hầu hết các số nguyên tố, và làm cho một lược đồ trở thành chuẩn tắc.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra trên một phủ afin xem một cấu xạ có là tựa compact, afin, kiểu hữu hạn hay hữu hạn không;
- tìm ảnh của một cấu xạ kiểu hữu hạn, bằng tay và bằng phép khử;
- phân biệt các cấu xạ hữu hạn, nguyên và tựa hữu hạn, với một ví dụ cho mỗi chỗ khác nhau;
- đếm các điểm đóng theo từng bậc của một lược đồ trên một trường hữu hạn;
- tính số chiều của một lược đồ kiểu hữu hạn trên một trường, và cho biết số chiều của một thớ nhảy lên ở đâu;
- trải rộng một tính chất của thớ tổng quát ra một tập mở của cơ sở;
- tìm phép chuẩn hóa của một đường cong và của một vành các số đại số, và nói khi nào nó hữu hạn.

## Kiến thức cần có

Bạn cần các Chương 3 và 4 của cuốn sách này. Từ đó ta dùng sự liên lạc afin (@lem:schm-communication), tiêu chuẩn cho các lược đồ afin (@thm:schm-affine-criterion), các thớ, phép đổi cơ sở và các lược đồ con đóng. Từ A7 bạn cần các mở rộng nguyên (Chương 5), chuẩn hóa Noether và số chiều của các miền afin (Chương 6) và công thức số chiều cho các thớ (Chương 7). Mục cuối dùng các cơ sở Gröbner của Chương 13 trong cuốn ấy. Từ G7, ta nhắc lại các [[constructible-set|tập xây dựng được]] của Chương 4.
