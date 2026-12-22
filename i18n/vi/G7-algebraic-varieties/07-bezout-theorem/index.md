---
title: "Định lý Bézout"
source: content/G7-algebraic-varieties/07-bezout-theorem/index.md
source_hash: "449a2523"
translator: agent
reviewed_by: ""
---


Một parabol và một đường tròn được vẽ năm lần trong @fig:bzt-opening. Chúng có bốn điểm chung, hoặc ba, hoặc hai, hoặc chỉ một. Nhưng có một cách đếm cho $4$ trong mọi hình. Ta phải đếm các điểm chung như thế nào, để các đường cong bậc $d$ và $e$ luôn có $de$ điểm chung?

::: figure fig:bzt-opening {fig=g7-bzt-opening width=0.98}
Parabol $y = x^2$ và năm đường tròn. Số ghi tại một điểm chung là cấp của không điểm $t$ sau khi thay $(t, t^2)$ vào phương trình của đường tròn. Trong mỗi hình các số có tổng bằng $4$.
:::

Các điểm của parabol là $(t, t^2)$. Nếu thay chúng vào phương trình của một đường tròn, ta được một đa thức bậc $4$ theo $t$. Nó có bốn nghiệm, nếu ta đếm cả nghiệm bội và cho phép nghiệm phức. Trong hình cuối cùng đa thức là $t^4$.

Hầu hết các đường cong không có một tham số hóa như thế. Vì vậy trước hết ta định nghĩa một số cho mỗi điểm chung, là số chiều của một vành nhỏ. Bảy quy tắc tính được số này. Sau đó ta chứng minh rằng các số có tổng bằng $de$, với mọi cặp đường cong không có thành phần chung.

Định lý này chặn số điểm kỳ dị của một đường cong và đếm các điểm uốn của nó. Một dạng chính xác hơn cho ta biết những đường cong nào đi qua mọi điểm chung của hai đường cong khác, và định lý Pascal về lục giác là một trường hợp riêng. Cuối chương ta định nghĩa bậc của một đa tạp xạ ảnh có số chiều bất kỳ và mở rộng phép đếm cho nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính số giao của hai đường cong tại một điểm, bằng các quy tắc hoặc với một cơ sở gồm các đơn thức;
- phát biểu và chứng minh định lý Bézout, và tìm mọi điểm chung bằng một kết thức;
- chặn số điểm kỳ dị và đếm các điểm uốn của một đường cong;
- quyết định bằng định lý Noether khi nào một dạng là $AF + BG$;
- tìm số chiều và bậc của một đa tạp xạ ảnh từ đa thức Hilbert của nó;
- đếm giao của một đa tạp với một siêu mặt, kể cả bội.

## Kiến thức cần có

Từ cuốn sách này bạn cần Nullstellensatz xạ ảnh (Chương 2), vành địa phương của các điểm cùng với các phép nhúng Segre và Veronese (Chương 3), số chiều của các thiết diện với siêu mặt (Chương 4), và các không gian tiếp xúc (Chương 5). Bạn cũng cần bội, cấp và Hesse (Chương 6).

Từ đại số bạn cần [[resultant|kết thức]] và dạng chuẩn Smith, và từ A7 bạn cần [[local-ring|các vành địa phương]], [[artinian-ring|các vành Artin]] và [[hilbert-polynomial|đa thức Hilbert]] của một môđun phân bậc (Chương 9).
