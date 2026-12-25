---
title: "Cấu xạ tách và cấu xạ riêng, các tiêu chuẩn định giá"
source: content/G13-schemes/06-separated-and-proper/index.md
source_hash: "a59fddf6"
translator: agent
reviewed_by: ""
---

Một điểm chuyển động trên một đường thẳng. Tại mỗi thời điểm $t \ne 0$ nó ở vị trí $t$. Tại thời điểm $t = 0$ nó ở đâu? Trên đường thẳng afin, nó ở gốc tọa độ. Bây giờ ta thay đổi đường thẳng một chút, và chỉ ở chỗ mà điểm đi đến (@fig:vlc-opening). Nếu đường thẳng có hai gốc thì có hai câu trả lời. Nếu gốc tọa độ bị bỏ đi thì không có câu trả lời nào. Trên đường thẳng xạ ảnh có một câu trả lời. Điều này không thay đổi khi chuyển động là $1/t$ và điểm chạy ra vô cực.

::: figure fig:vlc-opening {fig=g13-vlc-opening width=0.95}
Cùng một điểm chuyển động trong ba lược đồ. Trái: trên đường thẳng có hai gốc, nó có hai giới hạn. Giữa: trên đường thẳng bỏ đi gốc tọa độ, nó không có giới hạn. Phải: trên đường thẳng xạ ảnh, được vẽ thành một đường tròn, nó có một giới hạn.
:::

Trong tôpô, bạn đã biết hai tính chất đứng sau điều này. Trong một [[hausdorff-space|không gian Hausdorff]], một dãy có nhiều nhất một giới hạn, và trong một không gian mêtric [[top-compact-space|compact]], mỗi dãy có một dãy con có giới hạn. Với các lược đồ, những từ này không giúp được gì. Tôpô Zariski của một đường thẳng không phải là Hausdorff, và mỗi lược đồ afin đều tựa compact. Vì vậy ta cần các định nghĩa khác. Một cấu xạ là *tách* nếu một đường chéo nào đó là đóng. Nó là *riêng* nếu nó tách, có kiểu hữu hạn, và biến các tập đóng thành các tập đóng sau mỗi phép đổi cơ sở.

Các định nghĩa này dễ dùng trong chứng minh và khó kiểm tra. Các kết quả chính của chương cho một phép thử bằng các điểm chuyển động. Một cấu xạ là tách khi mỗi điểm chuyển động có nhiều nhất một giới hạn, và là riêng khi mỗi điểm chuyển động có đúng một giới hạn. Vai trò của thời gian $t$ do các vành định giá của A7 đảm nhận. Bạn học cả hai tiêu chuẩn với chứng minh đầy đủ, và dùng chúng cho các đường cong, cho không gian xạ ảnh và cho các điểm với tọa độ hữu tỉ.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định từ các mảnh afin của một lược đồ xem nó có tách không;
- dùng tính tách cho giao của các tập mở afin, cho các đồ thị và cho sự bằng nhau của hai cấu xạ;
- kiểm tra xem ảnh của một cấu xạ tựa compact có đóng không;
- tìm một vành định giá cho một phép đặc biệt hóa các điểm cho trước;
- phát biểu và chứng minh hai tiêu chuẩn định giá, và nói mỗi giả thiết được dùng ở đâu;
- chứng minh rằng các cấu xạ hữu hạn là riêng, và rằng một lược đồ riêng trên một trường có ít hàm chính quy;
- thác triển một ánh xạ hữu tỉ từ một đường cong chuẩn tắc đến một lược đồ riêng;
- tính giới hạn của một điểm của $\mathbb{P}^n$ trên $k((t))$, và phép rút gọn của nó modulo một số nguyên tố.

## Kiến thức cần có

Bạn cần các Chương 3, 4 và 5 của cuốn sách này. Từ đó ta dùng các điểm của không gian xạ ảnh trên một vành địa phương (@thm:schm-local-points), tích thớ, phép đổi cơ sở và các lược đồ con đóng. Chương 5 cho các cấu xạ kiểu hữu hạn và các cấu xạ hữu hạn. Từ A7 bạn cần các [[valuation-ring|vành định giá]] và các vành định giá rời rạc (Chương 10), trước hết là @thm:dede-existence. Các đa tạp của G7 (Chương 3 và 12) cho các ví dụ cổ điển.
