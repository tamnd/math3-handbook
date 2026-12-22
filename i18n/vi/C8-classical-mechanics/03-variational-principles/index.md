---
title: "Các nguyên lý biến phân"
source: content/C8-classical-mechanics/03-variational-principles/index.md
source_hash: "3b675ec1"
translator: agent
reviewed_by: ""
---

Một hạt cườm trượt không ma sát trên một sợi dây thép, từ trạng thái nghỉ tại gốc tọa độ đến một điểm thấp hơn và lệch sang bên. Hình dạng nào của sợi dây cho thời gian ngắn nhất? @fig:varp-opening cho thấy ba sợi dây từ $(0, 0)$ đến $(\pi, 2)$, với $y$ đo hướng xuống. Sợi dây thẳng là ngắn nhất, nhưng hạt cườm cần $1.18904$ s trên nó. Trên một cung của một đường xicloit nó cần $1.00303$ s. Chương này chứng minh rằng không đồ thị nào khác nhanh bằng.

::: figure fig:varp-opening {fig=c8-varp-opening width=0.75}
Ba sợi dây từ gốc tọa độ đến $(\pi, 2)$, tính bằng mét, với $g = 9.81$ m/s$^2$: đường thẳng, cung của một đường tròn xuất phát theo phương thẳng đứng, và đường xicloit $x = \theta - \sin\theta$, $y = 1 - \cos\theta$. Các chấm cho thấy hạt cườm trên mỗi sợi dây sau $0.4$ s và $0.8$ s.
:::

Một thời gian, một độ dài hay một diện tích phụ thuộc vào cả một đường cong là một phiếm hàm. Để tìm giá trị nhỏ nhất của nó, ta làm điều mà giải tích làm với một hàm: ta dịch đường cong một chút, và đòi hỏi độ thay đổi bậc nhất bằng không. Điều kiện này là một phương trình vi phân cho đường cong. Với tích phân của Lagrangian, nó là phương trình Lagrange của Chương 2. Vậy các chuyển động của cơ học là nghiệm của một bài toán loại này, và không bản đồ nào có mặt trong phát biểu của nó. Cùng ý tưởng ấy cho thấy các chuyển động không có thế năng là các đường trắc địa, và các chuyển động có cùng một năng lượng là các đường trắc địa của một mêtric khác.

## Mục tiêu

Sau chương này, bạn có thể:

- tính biến phân thứ nhất của một phiếm hàm, và nói những đường cong nào là dừng đối với nó;
- rút ra phương trình Euler-Lagrange và dùng tích phân đầu của nó;
- giải bài toán đường đoản thời và bài toán về đường dây xích giữa hai vòng;
- phát biểu và chứng minh nguyên lý Hamilton, và quyết định khi nào một chuyển động của dao động tử làm cho tác dụng nhỏ nhất;
- tìm các đường cong dừng của một phiếm hàm dưới một ràng buộc tích phân bằng một nhân tử;
- mô tả chuyển động tự do như chuyển động trắc địa, và các chuyển động có cùng một năng lượng như các đường trắc địa của mêtric Jacobi;
- so sánh nguyên lý Hamilton với các nguyên lý Maupertuis và Fermat;
- tính một đường cong dừng của một tác dụng rời rạc bằng phương pháp Newton.

## Kiến thức cần có

Từ Chương 2 bạn cần các Lagrangian trên [[tangent-bundle|phân thớ tiếp xúc]], các phương trình Lagrange, các hệ tự nhiên và năng lượng. Từ Chương 1 bạn cần sự bảo toàn năng lượng (@thm:nwtn-energy) và các quỹ đạo Kepler (@thm:nwtn-kepler-orbit). Từ N2 bạn cần phép lấy đạo hàm dưới dấu tích phân (@lem:li-differentiate-under) và định lý hàm ẩn (@thm:implicit-function-two-variables). Từ N4 bạn cần định lý Picard-Lindelöf (@thm:exu-picard-lindelof). Từ G4 bạn cần [[riemannian-metric|mêtric Riemann]] và độ dài của một đường cong (@def:tlie-riemannian-metric, @def:tlie-length).
