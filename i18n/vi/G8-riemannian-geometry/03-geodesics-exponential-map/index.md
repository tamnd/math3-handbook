---
title: "Đường trắc địa và ánh xạ mũ"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/index.md
source_hash: "fa21ff54"
translator: agent
reviewed_by: ""
---

Một hạt cườm trượt trên một mặt nhẵn. Không có gì đẩy nó đi dọc theo mặt, và cũng không có ma sát. Mặt giữ hạt cườm lại, nhưng chỉ bằng một lực vuông góc với mặt. Vì thế hạt cườm giữ tốc độ không đổi, và không bao giờ rẽ sang trái hay sang phải. @fig:rgeo-opening cho thấy một đường đi như vậy trên một ellipsoid, và bên cạnh là một đường cong có rẽ.

::: figure fig:rgeo-opening {fig=g8-rgeo-opening width=1.0}
Hai đường cong có tốc độ không đổi trên ellipsoid với các bán trục $2$, $1.5$ và $1$, cùng với gia tốc $\gamma''$ trong $\mathbb{R}^3$ tại một số điểm. (a) Đường đi của một hạt cườm mà không lực nào đẩy dọc theo mặt. Mỗi mũi tên vuông góc với mặt. (b) Một đường cong mà trên đó tọa độ thứ ba không đổi. Các mũi tên nằm trong mặt phẳng nằm ngang. Chúng có phần tiếp xúc, nên cần một lực dọc theo mặt.
:::

Đường đi này là một đường trắc địa. Phương trình của nó chỉ dùng mêtric, nên nó có nghĩa trên mỗi đa tạp Riemann. Trong chương này ta hỏi các đường trắc địa biết gì về mêtric, và chúng có phải là các đường cong ngắn nhất không.

Mục 3.1 và 3.2 định nghĩa đường trắc địa và ghép tất cả chúng thành một dòng trên phân thớ tiếp xúc. Các đường trắc địa xuất phát từ một điểm $p$ cho ánh xạ mũ, và cùng với nó là các tọa độ gần $p$ khớp với mêtric tốt nhất (Mục 3.3). Bổ đề Gauss cho thấy các đường trắc địa ngắn là các đường cong ngắn nhất (Mục 3.4). Biến phân bậc nhất cho một lý do khác, và nó xét được cả các đường cong có đầu mút tự do (Mục 3.5).

Các hình cầu nhỏ là lồi, và điều này cho mỗi đa tạp một phủ tốt (Mục 3.6). Tính đối xứng tìm ra các đường trắc địa mà không cần giải phương trình: từ các trường Killing, từ các mêtric song bất biến và từ các phép ngập (Mục 3.7 và 3.8). Khi không có công thức nào, một chương trình tính các đường trắc địa (Mục 3.9).

## Mục tiêu

Sau chương này, bạn có thể:

- viết phương trình đường trắc địa trong một bản đồ, và nói khi nào một đường cong là một đường trắc địa;
- mô tả các đường trắc địa của $\mathbb{R}^n$, $S^n$, $\mathbb{H}^n$, các xuyến phẳng, các nhóm compact và $\mathbb{CP}^n$;
- dùng ánh xạ mũ và tọa độ chuẩn tắc;
- chứng minh rằng hai phép đẳng cự trùng nhau đến cấp một tại một điểm thì bằng nhau;
- chứng minh bổ đề Gauss, và suy ra rằng các đường trắc địa ngắn là các đường cong ngắn nhất;
- tính biến phân bậc nhất của năng lượng và độ dài;
- chứng minh rằng các hình cầu nhỏ là lồi mạnh, và dựng một phủ tốt;
- tìm các đại lượng bảo toàn của đường trắc địa từ các trường Killing;
- tính một đường trắc địa từ điểm đầu và vận tốc đầu, hoặc giữa hai điểm bằng phương pháp bắn.

## Kiến thức cần có

Từ Chương 2 của cuốn sách này bạn cần liên thông Levi-Civita, đạo hàm $D_t$ dọc theo một đường cong, và các trường Killing. Từ Chương 1, bạn cần các không gian mô hình, các thương và các phép ngập Riemann. Từ G4, bạn cần [[flow-of-vector-field|dòng]] của một trường vectơ, [[tangent-bundle|phân thớ tiếp xúc]] xét như một đa tạp, và định lý hàm ngược. Từ G3, với trường hợp các mặt, bạn cần các đường trắc địa, hệ thức Clairaut và biến phân bậc nhất.
