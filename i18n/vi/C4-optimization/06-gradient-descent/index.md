---
title: "Phương pháp hạ gradient và tốc độ hội tụ"
source: content/C4-optimization/06-gradient-descent/index.md
source_hash: "dcecd2bc"
translator: agent
reviewed_by: ""
---

Năm 1847 A. Cauchy muốn tính quỹ đạo của các sao chổi, và việc đó dẫn tới những hệ phương trình lớn. Ông viết hệ thành bài toán làm cho một tổng các bình phương bằng không. Rồi ông đề nghị đi từ một giá trị đoán theo hướng mà tổng giảm nhanh nhất, tức là hướng ngược với gradient [@cauchy1847]. Đó là phương pháp hạ gradient. Mỗi bước có chi phí thấp, và câu hỏi của chương này là phương pháp cần bao nhiêu bước.

Một ví dụ nhỏ cho thấy chỗ khó. Lấy thung lũng
$$ f(x, y) = \frac12 \left( x^2 + \kappa y^2 \right) , \qquad \kappa \ge 1 , $$ {#eq:gdes-valley}
với giá trị nhỏ nhất $0$ tại gốc tọa độ. Với $\kappa = 10$ các đường mức của nó là những elip rộng gấp khoảng ba lần chiều cao. Bắt đầu tại $(10, 1)$, và ở mỗi bước đi theo hướng ngược gradient $-(x, 10 y)$ tới điểm thấp nhất trên đường thẳng đó. Bước đầu tiên có cỡ bước $\frac2{11}$ và kết thúc tại $\frac9{11}(10, -1)$. Mọi bước sau đều lặp lại như vậy, nên các điểm là $(\frac9{11})^k (10, (-1)^k)$ và giá trị giảm theo hệ số $\frac{81}{121}$ ở mỗi bước. @fig:gdes-opening vẽ đường zigzag. Phương pháp cần $28$ bước để đưa $f$ xuống dưới $10^{-3}$, mặc dù một bước theo đúng đường thẳng sẽ tới ngay điểm cực tiểu.

::: figure fig:gdes-opening {fig=c4-gdes-opening width=1}
Phương pháp hạ gradient với tìm kiếm theo đường chính xác trên thung lũng @eq:gdes-valley với $\kappa = 10$, từ $x_0 = (10, 1)$, vẽ đúng tỉ lệ. Các điểm lặp là $x_k = (\frac9{11})^k (10, (-1)^k)$, và mỗi điểm nằm trên đường mức nhỏ hơn kế tiếp. Mỗi bước vuông góc với bước trước nó. Giá trị $f(x_k) = 55 (\frac{81}{121})^k$ lần đầu xuống dưới $10^{-3}$ tại $k = 28$.
:::

Gradient chỉ ngang qua thung lũng, không chỉ dọc theo nó. Tỉ số $\kappa$ giữa độ cong lớn nhất và độ cong nhỏ nhất điều khiển tốc độ, và nó có mặt trong mọi tốc độ hội tụ của chương này. Với một hàm lồi có gradient Lipschitz, sai số giảm như $1/k$. Nếu hàm còn lồi mạnh thì sai số giảm theo một hệ số cố định gần $1 - 1/\kappa$ ở mỗi bước. Chương này chứng minh các tốc độ đó bằng các bất đẳng thức của Chương 2, và cho thấy rằng cách chọn cỡ bước chỉ thay đổi chúng không quá một hằng số nhân.

@sec:gdes-descent định nghĩa hướng giảm và cỡ bước, và chứng minh mức giảm của một bước. @sec:gdes-convex chứng minh tốc độ $1/k$ cho hàm lồi và một tốc độ cho gradient của hàm không lồi. @sec:gdes-strong chứng minh tốc độ tuyến tính khi hàm lồi mạnh và tìm cỡ bước cố định tốt nhất. @sec:gdes-least-squares áp dụng phương pháp cho bình phương tối thiểu, nơi nó là phép lặp Landweber và nơi việc dừng sớm chính quy hóa nghiệm. @sec:gdes-line-search chọn bước bằng tìm kiếm theo đường chính xác và bằng tìm kiếm quay lui với điều kiện Armijo. @sec:gdes-projected xử lý các ràng buộc bằng phương pháp gradient chiếu và phương pháp Frank-Wolfe. @sec:gdes-practice bàn về quy tắc dừng, phép co giãn, sai số làm tròn và phương pháp hạ theo tọa độ. @sec:gdes-link-c1 liên hệ phương pháp hạ gradient với phương pháp đường dốc nhất và phương pháp gradient liên hợp của C1 và C3.

Các chương trình nằm trong `examples/C4/gradient/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, và chương trình đó kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- viết phương pháp hạ gradient với bước cố định, với tìm kiếm theo đường chính xác và với tìm kiếm quay lui, và nói mỗi bước tốn bao nhiêu;
- chứng minh mức giảm của một bước từ bổ đề giảm, và cho khoảng các bước cố định làm giá trị giảm;
- chứng minh tốc độ $L \lVert x_0 - x^* \rVert^2 / (2k)$ cho hàm lồi $L$-trơn và tốc độ tuyến tính $(1 - \mu/L)^k$ khi hàm lồi mạnh;
- tìm cỡ bước cố định tốt nhất $2/(\mu + L)$ và ước lượng số bước từ số điều kiện;
- giải thích hiện tượng bán hội tụ của phương pháp hạ gradient trên một bài toán bình phương tối thiểu có điều kiện xấu, và dùng dừng sớm;
- phát biểu điều kiện Armijo và chứng minh rằng tìm kiếm quay lui giữ được các tốc độ hội tụ;
- chạy phương pháp gradient chiếu và phương pháp Frank-Wolfe trên các tập đơn giản, và phát biểu tốc độ hội tụ của chúng;
- chọn một quy tắc dừng, và chặn ảnh hưởng của sai số làm tròn lên một ánh xạ co;
- liên hệ phương pháp hạ gradient với phép lặp Richardson, phương pháp đường dốc nhất và phương pháp gradient liên hợp.

## Kiến thức cần có

Bạn cần Chương 2: hàm $L$-trơn (@def:cvxf-l-smooth), hàm lồi mạnh (@def:cvxf-strongly-convex), điều kiện bậc nhất (@thm:cvxf-first-order) và bổ đề giảm (@thm:cvxf-descent-lemma) cùng các hệ quả @eq:cvxf-sufficient-decrease và @eq:cvxf-pl của nó. Bạn cần phép chiếu lên một tập lồi đóng từ Chương 1 (@thm:cvxs-projection) và bất đẳng thức biến phân của Chương 3 (@thm:kkt-variational). Từ N2 bạn cần phương pháp hạ gradient (@alg:gradient-descent), và từ N3 định lý ánh xạ co (@thm:cmap-banach). Từ C1 bạn cần phân tích giá trị kỳ dị (@thm:svd) và phương pháp đường dốc nhất (@thm:itm-descent-rate).
