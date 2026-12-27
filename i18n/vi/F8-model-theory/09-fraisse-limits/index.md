---
title: "Giới hạn Fraïssé và đồ thị ngẫu nhiên"
source: content/F8-model-theory/09-fraisse-limits/index.md
source_hash: "8ed454f1"
translator: agent
reviewed_by: ""
---

Lấy các số tự nhiên $0, 1, 2, \dots$ làm các đỉnh. Với mỗi cặp số, bạn tung một đồng xu, và vẽ một cạnh nếu đồng xu hiện mặt ngửa. Một người bạn của bạn làm như vậy với đồng xu của mình. @fig:frai-opening cho thấy mười đỉnh đầu tiên của hai đồ thị như thế.

::: figure fig:frai-opening {fig=f8-frai-opening width=0.9}
Mười đỉnh đầu tiên của hai đồ thị được tạo bằng đồng xu. Trong mỗi đồ thị, hai đỉnh tô kín tạo thành tập $U$, và hai đỉnh có hình vòng tròn tạo thành tập $V$. Đỉnh hình vuông được nối với cả hai đỉnh của $U$ và không được nối với đỉnh nào của $V$. Hình vẽ bỏ qua vô hạn đỉnh còn lại và các cạnh của chúng.
:::

Hai hình này khác nhau, và chúng vẫn khác nhau trên mỗi phần hữu hạn. Nhưng hai đồ thị vô hạn thì đẳng cấu với nhau, và trong thực tế ta có thể coi đó là điều chắc chắn. Lý do nằm ở một tính chất. Với hai tập đỉnh hữu hạn rời nhau $U$ và $V$, có một đỉnh được nối với mỗi đỉnh của $U$ và không được nối với đỉnh nào của $V$. Một đồ thị tạo bằng đồng xu có tính chất này, và hai đồ thị đếm được có tính chất này thì đẳng cấu với nhau, nhờ phương pháp tiến lùi. Vậy có đúng một đồ thị như thế: đó là đồ thị ngẫu nhiên.

Chương này đặt đồ thị ngẫu nhiên vào một khuôn khổ tổng quát. Mỗi cấu trúc đếm được có các mảnh hữu hạn của nó, gọi là *tuổi* của cấu trúc ấy. Định lý Fraïssé cho biết những lớp mảnh hữu hạn nào đến từ một cấu trúc trong đó mỗi đẳng cấu giữa các mảnh mở rộng được thành một tự đẳng cấu, và nói rằng cấu trúc ấy là duy nhất. Tập sắp thứ tự các số hữu tỉ, đồ thị ngẫu nhiên, đại số Boole đếm được không có nguyên tử và không gian vectơ có số chiều đếm được trên một trường hữu hạn đều đến từ định lý này. Trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, cấu trúc ấy có một lý thuyết với các tiên đề tường minh và với tính chất khử lượng từ. Đối với đồ thị, lý thuyết này trả lời một câu hỏi về các đồ thị hữu hạn: mỗi câu bậc nhất đúng trong hầu hết mọi đồ thị hữu hạn, hoặc sai trong hầu hết mọi đồ thị hữu hạn.

Mục 9.1 xây dựng đồ thị ngẫu nhiên theo hai cách, từ các đồng xu và từ các chữ số nhị phân. Mục 9.2 định nghĩa tuổi và cho biết những lớp nào là tuổi của một cấu trúc. Mục 9.3 chứng minh định lý Fraïssé, còn Mục 9.4 đưa ra các ví dụ và một lớp không có tính chất hợp nhất. Mục 9.5 tìm lý thuyết của một giới hạn. Mục 9.6 xét đồ thị ngẫu nhiên một cách chi tiết, và Mục 9.7 chứng minh luật 0-1 cho các đồ thị hữu hạn. Mục 9.8 xét các tự đẳng cấu, và Mục 9.9 tính các nhân chứng và các đồ thị nhỏ có tính chất mở rộng.

## Mục tiêu

Sau chương này bạn có thể:

- tìm tuổi của một cấu trúc, và kiểm tra xem một lớp có tính chất di truyền, tính chất nhúng chung và tính chất hợp nhất hay không;
- xây dựng giới hạn của một lớp có ba tính chất ấy, và chứng minh rằng giới hạn là duy nhất;
- nhận ra rằng tập sắp thứ tự các số hữu tỉ, đồ thị ngẫu nhiên, các đồ thị Henson và đại số Boole không có nguyên tử là các giới hạn;
- viết các tiên đề cho lý thuyết của một giới hạn trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, và chứng minh rằng lý thuyết ấy khử được lượng từ;
- chứng minh rằng mỗi câu bậc nhất về đồ thị đúng trong hầu hết mọi đồ thị hữu hạn hoặc sai trong hầu hết mọi đồ thị hữu hạn;
- mở rộng một đẳng cấu giữa hai mảnh hữu hạn thành một tự đẳng cấu, và tính các nhân chứng của các tiên đề mở rộng.

## Kiến thức cần có

Từ F2, bạn cần [[first-order-substructure|cấu trúc con]] (@def:fol-substructure), [[back-and-forth|phương pháp tiến lùi]] cho các thứ tự trù mật (@lem:dfn-extension, @thm:dfn-cantor), [[compactness-theorem|định lý compact]] (@cor:lsk-compactness-consequence) và định lý Löwenheim-Skolem đi xuống (@thm:lsk-downward). Từ Chương 1, bạn cần các phép nhúng và các xích (@thm:mstr-elementary-chain), và từ Chương 3 là các cấu trúc giả hữu hạn (@def:ulpr-pseudofinite). Mục 9.5 dùng tiêu chuẩn [[quantifier-elimination|khử lượng từ]] của Chương 4 (@thm:qelm-test). Mục 9.4 dùng các đại số Boole hữu hạn từ F2 (@thm:bool-finite-representation). Các mô hình thuần nhất của Chương 7 và định lý Ryll-Nardzewski của Chương 8 xuất hiện trong các nhận xét, và không chứng minh nào cần đến chúng.
