---
title: "Sự phụ thuộc vào dữ kiện ban đầu và bất đẳng thức Grönwall"
source: content/N4-ordinary-differential-equations/04-dependence/index.md
source_hash: "4009eb30"
translator: agent
reviewed_by: ""
---

Phép đo một trạng thái ban đầu không bao giờ chính xác. Trước khi tin một nghiệm, ta muốn biết điều gì xảy ra với nó khi giá trị ban đầu dịch đi một chút. @fig:dep-opening cho câu trả lời với các phương trình Lorenz, một hệ ba phương trình từ một mô hình đối lưu. Hai nghiệm xuất phát tại hai điểm cách nhau $10^{-8}$. Gần thời điểm $18$ các đồ thị của chúng tách nhau.

::: figure fig:dep-opening {fig=n4-dep-opening width=0.9}
Các tọa độ thứ nhất $x(t)$ của hai nghiệm của các phương trình Lorenz @eq:dep-lorenz, từ hai điểm xuất phát cách nhau $10^{-8}$, với $0 \le t \le 30$. Cho tới khoảng $t = 15$ hai đường cong nằm chồng lên nhau. Đường nét đứt đánh dấu thời điểm $18.2$, khi khoảng cách giữa hai nghiệm trong $\mathbb{R}^3$ lần đầu đạt $1$. Sau đó các đường cong chuyển động độc lập với nhau.
:::

Các định lý của chương này nói rằng hình vẽ không phải là một mâu thuẫn. Trên mỗi khoảng thời gian bị chặn, nghiệm phụ thuộc liên tục vào giá trị ban đầu của nó, và thậm chí phụ thuộc trơn khi vế phải trơn. Công cụ là bất đẳng thức Grönwall, mà N1 đã dùng cho tính duy nhất. Nó chặn tốc độ mà một hiệu nhỏ có thể tăng, bởi một thừa số $e^{L t}$, chứ không nói rằng hiệu đó còn nhỏ trong một thời gian dài.

Chương này chứng minh sự phụ thuộc liên tục, tìm đạo hàm của một nghiệm theo giá trị ban đầu của nó từ một hệ tuyến tính, phương trình biến phân, và chứng minh rằng dòng của một trường trơn là trơn. Công thức Liouville cho định thức của đạo hàm này, và do đó cho sự thay đổi thể tích dưới dòng. Cũng các ước lượng đó chặn sai số của một phương pháp số và dẫn tới một bộ giải tự chọn các bước của nó. Mục cuối quay lại các phương trình Lorenz và những gì một phép tính dài có thể cho ta.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu và chứng minh bất đẳng thức Grönwall với hệ số biến thiên, và dùng nó để chặn hiệu của hai nghiệm;
- chứng minh rằng miền xác định của dòng là mở và dòng là liên tục;
- viết phương trình biến phân dọc theo một nghiệm, và giải nó trong các ví dụ;
- chứng minh rằng dòng của một trường thuộc lớp $C^1$ là thuộc lớp $C^1$, và tìm đạo hàm theo một tham số;
- tính định thức của đạo hàm của một dòng bằng công thức Liouville, và quyết định xem một dòng có giữ diện tích không;
- chứng minh rằng một phương pháp một bước cấp $p$ có sai số toàn cục cấp $h^p$, và đo cấp bằng một chương trình;
- giải thích cách một bộ giải ước lượng sai số của nó và chọn các bước của nó, và chạy một bộ giải như vậy;
- giải thích sự phụ thuộc nhạy cảm vào điều kiện ban đầu, và ý nghĩa của nó đối với một phép tính dài.

## Kiến thức cần có

Từ N1, Chương 17, bạn cần bất đẳng thức Grönwall và các phương pháp Euler và Heun (@thm:gronwall, @alg:euler-method, @alg:heun-method). Từ N2, bạn cần ma trận Jacobi, quy tắc dây chuyền, bất đẳng thức giá trị trung bình, các đạo hàm riêng liên tục, độ phân kỳ và phép đổi biến trong tích phân (@def:jacobian-matrix, @thm:chain-rule-rn, @cor:chain-convex-lipschitz, @thm:c1-implies-differentiable, @def:divergence-plane, @thm:change-of-variables). Từ N3, bạn cần sự phụ thuộc liên tục vào dữ kiện ở dạng đầu tiên của nó (@thm:cmap-dependence) và đạo hàm của một ánh xạ giữa các không gian định chuẩn (@def:bder-frechet). Từ A1, bạn cần định thức và vết. Chương 1 đã cho phương pháp Runge-Kutta cổ điển (@alg:foe-rk4), Chương 2 cho hàm mũ ma trận, và Chương 3 cho nghiệm cực đại, dòng và định lý rằng một nghiệm cực đại rời khỏi mọi tập compact (@def:exu-flow, @thm:exu-blowup).
