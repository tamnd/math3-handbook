---
title: "Quy hoạch tuyến tính và phương pháp đơn hình"
source: content/C4-optimization/05-linear-programming/index.md
source_hash: "abcd6098"
translator: agent
reviewed_by: ""
---

Bài toán khẩu phần của Chương 1 tìm hỗn hợp rẻ nhất của hai loại thức ăn cung cấp ít nhất $4$, $3$ và $6$ đơn vị của ba chất dinh dưỡng. Với $x$ kilôgam thức ăn thứ nhất giá $3$ và $y$ kilôgam thức ăn thứ hai giá $2$, bài toán là
$$ \text{cực tiểu hóa } 3x + 2y \quad \text{với ràng buộc} \quad 2x + y \ge 4 , \quad x + y \ge 3 , \quad x + 3y \ge 6 , \quad x, y \ge 0 . $$ {#eq:lpsx-diet}
Trong mặt phẳng ta có thể giải nó bằng hình vẽ. Các đường $3x + 2y = c$ có cùng chi phí song song với nhau, và khi $c$ giảm chúng trượt về phía gốc tọa độ. Đường cuối cùng còn gặp miền các khẩu phần chạm miền đó tại góc $(1, 2)$, với chi phí $7$. @fig:lpsx-opening vẽ các đường này.

::: figure fig:lpsx-opening {fig=c4-lpsx-opening width=0.75}
Bài toán khẩu phần @eq:lpsx-diet. Miền tô màu chứa các khẩu phần đáp ứng ba yêu cầu. Các góc của nó là $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ và $(6, 0)$, với các chi phí $8$, $7$, $\frac{15}2$ và $18$. Các đường có chi phí $5$, $7$, $10$, $13$ và $16$ được vẽ. Đường chi phí $5$ không gặp miền, và đường nhấn màu chi phí $7$ chỉ chạm miền tại $(1, 2)$.
:::

Một khẩu phần thực tế có hàng trăm loại thức ăn và hàng chục chất dinh dưỡng, và một kế hoạch vận chuyển có hàng nghìn tuyến đường. Khi đó không có hình vẽ, nhưng hai sự kiện của hình vẽ vẫn còn. Điểm tốt nhất là một góc của miền, và một góc có thể tìm bằng cách giải một hệ phương trình tuyến tính. Số góc có thể rất lớn, nên thử hết tất cả là không thực tế. Phương pháp đơn hình của G. Dantzig bắt đầu tại một góc và đi dọc một cạnh tới một góc kề có chi phí thấp hơn, cho tới khi không góc kề nào rẻ hơn. Trên bài toán khẩu phần nó đi từ $(6, 0)$ tới $(\frac32, \frac32)$ rồi tới $(1, 2)$, trong hai bước. Mỗi bước là một bước khử trên một bảng số.

Chứng minh rằng $(1, 2)$ tối ưu giống như trong Chương 1: tổng của hai yêu cầu đầu là $3x + 2y \ge 7$. Các nhân tử $(1, 1, 0)$ của tổng này là nghiệm của một bài toán quy hoạch tuyến tính thứ hai, bài toán đối ngẫu, và phương pháp đơn hình tính chúng trong bảng cuối cùng. Chúng là giá của các chất dinh dưỡng. Chương này chứng minh rằng bài toán đối ngẫu luôn cho một chứng chỉ như vậy khi bài toán có nghiệm, không cần điều kiện Slater.

@sec:lpsx-programs đưa ra các ví dụ về bài toán quy hoạch tuyến tính và viết tất cả chúng dưới một dạng chuẩn. @sec:lpsx-geometry liên hệ các góc với nghiệm của các hệ tuyến tính và chứng minh rằng có một góc tối ưu. @sec:lpsx-simplex xây dựng phương pháp đơn hình và bảng của nó. @sec:lpsx-degeneracy xét các góc mà tại đó phương pháp có thể dừng tại chỗ hoặc xoay vòng, và chứng minh rằng quy tắc của R. Bland ngăn hiện tượng xoay vòng. @sec:lpsx-start tìm một góc đầu tiên. @sec:lpsx-duality chứng minh định lý đối ngẫu của quy hoạch tuyến tính theo hai cách và đọc nghiệm đối ngẫu như các giá. @sec:lpsx-applications giải các trò chơi ma trận và các bài toán vận tải, và hỏi phương pháp cần bao nhiêu bước. @sec:lpsx-link-c3 cho thấy các chương trình thực hiện phần đại số tuyến tính của một bước bằng phân tích LU như thế nào.

Các chương trình nằm trong `examples/C4/simplex/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài toán có ràng buộc tuyến tính dưới dạng chuẩn, với các biến bù và các biến tách;
- tìm các nghiệm cơ sở chấp nhận được của một hệ $Ax = b$, $x \ge 0$, và liên hệ chúng với các góc của tập chấp nhận được;
- chạy phương pháp đơn hình bằng tay trên một bảng, với phép kiểm tra tối ưu, phép thử tỉ số và phép xoay;
- nhận ra các phép xoay suy biến và hiện tượng xoay vòng, và ngăn xoay vòng bằng quy tắc Bland;
- tìm một nghiệm cơ sở chấp nhận được đầu tiên bằng pha một, hoặc một chứng chỉ rằng không có nghiệm nào;
- viết bài toán đối ngẫu của một bài toán quy hoạch tuyến tính, chứng minh định lý đối ngẫu, và dùng điều kiện bù để kiểm tra một nghiệm;
- đọc các giá ẩn của các ràng buộc từ bảng đơn hình cuối cùng;
- giải một trò chơi ma trận và một bài toán vận tải bằng quy hoạch tuyến tính.

## Kiến thức cần có

Bạn cần Chương 1: tập đa diện và các điểm cực biên của chúng (@prop:cvxs-extreme-active, @prop:cvxs-pointed), định lý Minkowski cho tập đa diện bị chặn (@prop:cvxs-minkowski-weyl-bounded) và bổ đề Farkas (@thm:cvxs-farkas). Bạn cần đối ngẫu yếu và bài toán đối ngẫu của một bài toán quy hoạch tuyến tính từ Chương 4 (@eq:ldual-lp-dual), và các trò chơi ma trận của @sec:ldual-saddle. Từ A1 bạn cần phép khử Gauss-Jordan và hạng của ma trận.
