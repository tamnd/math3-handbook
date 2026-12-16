---
title: Đạo hàm trong không gian định chuẩn và định lý hàm ngược
source: content/N3-real-analysis/11-banach-derivatives/index.md
source_hash: "7bfdc4ed"
translator: agent
reviewed_by: ""
---

Đạo hàm của một hàm tại một điểm là ánh xạ tuyến tính xấp xỉ hàm đó gần điểm đó. N1 dùng ý tưởng này cho các hàm một biến, và cùng những lời đó vẫn có nghĩa cho các ánh xạ giữa các không gian định chuẩn. @fig:bder-opening cho thấy phép bình phương phức $z \mapsto z^2$ như một ánh xạ của mặt phẳng. Nó biến một hình vuông nhỏ thành một hình cong, và đạo hàm của nó biến hình vuông thành một hình bình hành gần như phủ kín hình cong đó. Hai hình khác nhau một phần dư cỡ $|h|^2$, nhỏ so với cỡ $|h|$ của hình vuông.

::: figure fig:bder-opening {fig=n3-bder-opening width=0.8}
Ánh xạ $f(x, y) = (x^2 - y^2, 2xy)$ gần $a = (1, 0.5)$. (a) Một hình vuông cạnh $0.5$ quanh $a$, với một lưới. (b) Ảnh của nó qua $f$, và hình bình hành $f(a) + Df(a) h$, nét đứt, trong đó $Df(a)$ có ma trận $\begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$. Tại một góc của hình vuông, hai ảnh khác nhau $|h|^2 = 0.125$.
:::

Trong một không gian vô hạn chiều, một ánh xạ tuyến tính không nhất thiết liên tục, nên định nghĩa đòi hỏi một ánh xạ tuyến tính bị chặn. Với điều kiện này các quy tắc của phép tính vi phân vẫn đúng: quy tắc dây chuyền, quy tắc đạo hàm tích và một bất đẳng thức giá trị trung bình. Định lý giá trị trung bình dạng đẳng thức không đúng cho các ánh xạ vào $\mathbb{R}^2$, và bất đẳng thức thế chỗ nó trong mọi chứng minh.

Kết quả chính là định lý hàm ngược trong các không gian Banach. Một ánh xạ lớp $C^1$ có đạo hàm tại một điểm với nghịch đảo bị chặn là một song ánh gần điểm đó, và ánh xạ ngược của nó cũng thuộc lớp $C^1$. Chứng minh giải $f(x) = y$ bằng nguyên lý ánh xạ co của Chương 8. Định lý hàm ẩn suy ra từ đó, và cùng với nó là sự chuyển động trơn của một nghiệm đơn của đa thức khi các hệ số chuyển động. Chương kết thúc với phương pháp Newton, phương pháp này cũng hội tụ bậc hai trong các không gian Banach. Một chương trình giải bài toán biên $-u'' = e^u$, $u(0) = u(1) = 0$ trên một lưới, và tìm ra hai nghiệm của nó.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một ánh xạ giữa các không gian định chuẩn có khả vi hay không, và tính đạo hàm của nó từ phần dư;
- lấy đạo hàm các ánh xạ tuyến tính bị chặn và song tuyến tính bị chặn, các tích phân như $\int_0^1 f^2$, ánh xạ $f \mapsto g \circ f$ và phép nghịch đảo $A \mapsto A^{-1}$ của một toán tử;
- phân biệt đạo hàm Gâteaux với đạo hàm Fréchet, và đưa ra một ánh xạ có mọi đạo hàm theo hướng tại $0$ nhưng không liên tục tại đó;
- áp dụng quy tắc dây chuyền và bất đẳng thức giá trị trung bình, và chứng minh rằng một ánh xạ có đạo hàm bằng không trên một tập mở liên thông là hằng;
- chứng minh định lý hàm ngược và định lý hàm ẩn trong các không gian Banach bằng nguyên lý ánh xạ co;
- chứng minh sự hội tụ bậc hai của phương pháp Newton, và dùng nó để giải một bài toán biên trên một lưới.

## Kiến thức cần có

Từ Chương 7 và 8 bạn cần các không gian định chuẩn và không gian Banach, các ánh xạ tuyến tính bị chặn và chuẩn của chúng, không gian $C^1[a, b]$, nguyên lý ánh xạ co và chuỗi Neumann (@def:nsp-normed-space, @def:nsp-bounded-operator, @def:nsp-operator-norm, @thm:nsp-bounded-continuous, @prop:nsp-derivative-limit, @thm:cmap-banach, @prop:cmap-neumann). Từ Chương 5 và 6 bạn cần tính liên tục đều trên các tập compact và các tập liên thông (@thm:mcont-heine-cantor, @def:mcon-connected). Từ N1 bạn cần đạo hàm, o nhỏ, quy tắc dây chuyền, định lý giá trị trung bình và phương pháp Newton (@def:derivative, @def:little-o-at-point, @thm:chain-rule, @thm:mean-value, @thm:newton-quadratic).
