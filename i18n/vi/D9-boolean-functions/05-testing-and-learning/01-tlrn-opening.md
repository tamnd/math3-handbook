---
title: "Ba câu hỏi tới một bảng"
source: content/D9-boolean-functions/05-testing-and-learning/01-tlrn-opening.md
source_hash: "91e57db3"
translator: agent
reviewed_by: ""
---

Có người đưa cho bạn một bảng có $2^{100}$ ô, mỗi ô là $1$ hoặc $-1$, và nói rằng đó là bảng của một hàm chẵn lẻ $\chi_S$ trên $100$ bit. Bảng có khoảng $1.27 \cdot 10^{30}$ ô, nên bạn không thể đọc hết. Bạn được đọc ba ô. Bạn đọc ba ô nào, và bạn có thể kết luận gì?

Một hàm chẵn lẻ có một tính chất dễ kiểm tra. Với mọi điểm $x$ và $y$ của hình lập phương, $\chi_S(xy) = \chi_S(x) \chi_S(y)$, trong đó $xy$ là tích theo từng tọa độ, $(xy)_i = x_i y_i$. Vậy một hàm chẵn lẻ thỏa

$$ \chi_S(x) \, \chi_S(y) \, \chi_S(xy) = \chi_S(x)^2 \, \chi_S(y)^2 = 1 . $$

Đây là một phép thử. Chọn ngẫu nhiên $x$ và $y$, đọc $f(x)$, $f(y)$ và $f(xy)$, và chấp nhận khi tích của chúng bằng $1$. @fig:tlrn-three-points vẽ ba điểm như vậy trên hình lập phương có số chiều $3$. Một hàm chẵn lẻ qua phép thử này với mọi cách chọn $x$ và $y$. Ngược lại, @prop:wcub-homomorphisms nói rằng một hàm thỏa đẳng thức này với mọi cặp là một hàm chẵn lẻ.

Phép thử đọc ba ô, không phải cả $2^{100}$ ô, nên nó không thể chứng minh rằng bảng là một hàm chẵn lẻ. Một bảng trùng với một hàm chẵn lẻ, trừ tại một ô $e$, chỉ trượt khi một trong ba điểm $x$, $y$, $xy$ là $e$. Vậy nó qua phép thử với xác suất ít nhất là $1 - 3 \cdot 2^{-100}$. Câu hỏi đúng thì yếu hơn: nếu phép thử chấp nhận với xác suất $0.99$, thì $f$ có gần một hàm chẵn lẻ không? @sec:tlrn-blr trả lời là có, với khoảng cách nhiều nhất là $0.01$, bằng một lập luận Fourier ngắn. Câu trả lời không phụ thuộc vào số bit.

Đây là một câu hỏi thứ hai cùng loại. Một hàm $f$ trên $10$ bit là hàm tăng: khi một tọa độ đổi từ $1$ sang $-1$, giá trị không bao giờ đổi từ $-1$ sang $1$. Bạn không thấy bảng. Bạn thấy $200$ điểm ngẫu nhiên $x$, chọn độc lập và theo phân phối đều, mỗi điểm cùng với giá trị $f(x)$. Sau đó bạn nhận một điểm ngẫu nhiên mới, và bạn phải đoán giá trị tại đó. Có $1024$ điểm, nên $200$ ví dụ cho thấy nhiều nhất là một phần năm của bảng.

Với một hàm chọn theo phân phối đều trong tất cả các hàm, không có gì giúp được: tại một điểm không nằm trong các ví dụ, giá trị độc lập với các ví dụ, và mỗi lần đoán đều sai với xác suất $\frac{1}{2}$. Với một hàm tăng, các ví dụ mang thông tin. Phần lớn trọng lượng Fourier của nó nằm trên các tập nhỏ (@sec:tlrn-classes), và các ví dụ ước lượng các hệ số của các tập này. Trong @sec:tlrn-low-degree, ta ước lượng $11$ hệ số có bậc nhiều nhất là $1$ từ $200$ ví dụ. Dấu của khai triển đã ước lượng là sai tại $68$ trong $1024$ điểm trong ví dụ của ta, tức là sai số khoảng $6.6$ phần trăm.

Hai câu hỏi có một chủ đề chung. Một phép thử tính một trung bình của các tích của các giá trị, và trung bình đó là một tổng theo các hệ số Fourier. Một thuật toán học tính các trung bình của $f(x) \chi_S(x)$ trên các ví dụ, và các trung bình này ước lượng các hệ số. Để học, ta còn cần một cận cho sai số của một trung bình các dấu ngẫu nhiên, và bất đẳng thức Hoeffding (@thm:hoeffding) cho cận đó.

Chương có ba phần. Từ @sec:tlrn-blr đến @sec:tlrn-dictators, chương bàn về các phép thử: phép thử cho hàm chẵn lẻ, phép tự sửa và các phép thử cho hàm độc tài. Từ @sec:tlrn-concentration đến @sec:tlrn-classes, chương bàn về việc học từ các ví dụ ngẫu nhiên khi trọng lượng nằm ở các bậc thấp. @sec:tlrn-goldreich-levin và @sec:tlrn-one-norm cho phép dùng các câu hỏi: thuật toán học có thể hỏi giá trị của $f$ tại các điểm do nó chọn. Với các câu hỏi, ta có thể tìm các hệ số lớn ở bậc bất kỳ, và ta có thể học các cây quyết định.

::: check chk:tlrn-opening

1. Cho $x = (1, -1, -1)$ và $y = (-1, -1, 1)$. Tính $xy$, và kiểm tra rằng $\chi_{\{1, 2\}}$ qua phép thử tại cặp này.
2. Chỉ ra rằng $f = -\chi_S$ trượt phép thử với mọi cặp $x, y$.
3. Bảng của một hàm trên $100$ bit có bao nhiêu ô, làm tròn đến hai chữ số? Phép thử đọc bao nhiêu ô?
:::
