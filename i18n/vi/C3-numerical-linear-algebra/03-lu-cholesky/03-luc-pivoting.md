---
title: Chọn trụ một phần, kiểu quân xe và toàn phần
source: content/C3-numerical-linear-algebra/03-lu-cholesky/03-luc-pivoting.md
source_hash: "719eec7a"
translator: agent
reviewed_by: ""
---

C1 đã định nghĩa hai chiến lược chọn trụ (@sec:dls-pivoting). Chọn trụ một phần tìm trong một cột ở mỗi bước, tổng cộng khoảng $n^{2}/2$ phép so sánh, và hệ số tăng trưởng $\rho_n$ của nó có thể đạt $2^{n - 1}$ (@prop:dls-growth-bound). [[complete-pivoting|Chọn trụ toàn phần]] tìm trong toàn bộ khối đang xử lý, khoảng $n^{3}/3$ phép so sánh, và cận của Wilkinson
$$ \rho_n \le f(n) = n^{1/2} \bigl( 2 \cdot 3^{1/2} \cdot 4^{1/3} \cdots n^{1/(n - 1)} \bigr)^{1/2} $$ {#eq:luc-complete-bound}
chặn sự tăng trưởng của nó [@wilkinson1961]. Cận này cho $f(10) = 19.3$, $f(100) = 3570$ và $f(1000) = 8.65 \cdot 10^{6}$. Mục này thêm một chiến lược nằm giữa hai chiến lược trên và so sánh cả ba.

## Chọn trụ kiểu quân xe

::: definition def:luc-rook (Chọn trụ kiểu quân xe)
Ở bước $k$ của phép khử, **chọn trụ kiểu quân xe** lấy làm phần tử trụ một phần tử của khối đang xử lý có giá trị tuyệt đối lớn nhất trong hàng của nó và cũng trong cột của nó trong khối. Nó tìm một phần tử như vậy bằng một phép tìm luân phiên giữa các cột và các hàng. Bắt đầu với cột $k$ và phần tử lớn nhất của nó. Rồi lấy phần tử lớn nhất trong hàng của phần tử đó, rồi phần tử lớn nhất trong cột của phần tử mới. Tiếp tục như vậy cho tới khi một phần tử là lớn nhất trong cả hàng lẫn cột của nó. Các hàng và cột được đổi chỗ để đưa phần tử trụ tới vị trí $(k, k)$. Vậy kết quả là $PAQ = LU$ như với chọn trụ toàn phần.
:::

::: lean def:luc-rook
:::

Tên gọi này đến từ cờ vua: phép tìm di chuyển như một quân xe. Phần tử trụ không nhất thiết là phần tử lớn nhất của khối. Dù vậy, các hệ số nhân trong cột của nó thỏa $\lvert l_{ik} \rvert \le 1$, như với chọn trụ một phần, và các tỉ số $u_{kj}/u_{kk}$ trong hàng của nó cũng có độ lớn không quá 1.

Mỗi lần di chuyển đi tới một phần tử lớn hơn hẳn phần tử trước, nên phép tìm không bao giờ quay lại một hàng hay một cột mà nó đã quét. Ở bước $k$, nó quét nhiều nhất $n - k + 1$ hàng và $n - k + 1$ cột của khối, và trường hợp xấu nhất là tổng cộng khoảng $\frac{2}{3} n^{3}$ phép so sánh. Đây là cùng bậc với chọn trụ toàn phần. Trong thực tế, phép tìm dừng sau vài lần quét.

Phép kiểm thử `TestRandomGrowth` phân tích các ma trận ngẫu nhiên có các phần tử chuẩn tắc tiêu chuẩn độc lập. Trung bình, chọn trụ kiểu quân xe quét 2.53 hàng và cột mỗi bước với $n = 10$, 2.86 với $n = 50$, 3.02 với $n = 100$ và 3.14 với $n = 200$. Chọn trụ một phần quét một cột mỗi bước, còn chọn trụ kiểu quân xe luôn quét ít nhất cột đó và một hàng. Vậy chọn trụ kiểu quân xe tốn khoảng ba lần số phép so sánh của chọn trụ một phần.

Trên ma trận Wilkinson, chọn trụ kiểu quân xe chặn đứng sự tăng trưởng. Ở bước 1, mọi phần tử của cột 1 có độ lớn 1, và phép tìm theo hàng không thấy phần tử nào lớn hơn, nên phần tử trụ là $w_{11}$. Ở bước 2, cột cuối chứa các phần tử có độ lớn 2 mà bước 1 tạo ra, nên phép tìm theo hàng dời phần tử trụ tới đó. Từ đó trở đi sự nhân đôi dừng lại, và @fig:luc-growth-wilkinson cho thấy sự tăng trưởng 2 với mọi $n$, như với chọn trụ toàn phần.

Với chọn trụ kiểu quân xe, trường hợp xấu nhất nằm giữa hai chiến lược kia. Cận $\rho_n \le 1.5 \, n^{\frac{3}{4} \ln n}$ được chứng minh năm 1997 [@foster1997]. Số mũ của nó gấp ba lần số mũ trong cận của Wilkinson @eq:luc-complete-bound, $1.2 \cdot 10^{7}$ so với 3570 tại $n = 100$, nhưng nó tăng chậm hơn nhiều so với $2^{n - 1}$.

## Sự tăng trưởng trong thực tế

::: proposition prop:luc-growth-order (Sự tăng trưởng của ba chiến lược) {lean="none: các cận cho chọn trụ toàn phần và chọn trụ kiểu quân xe dựa trên những phân tích mà bài trích dẫn không chứng minh, và Mathlib không có phép khử với chọn trụ"}
Với mọi ma trận và mọi $k$, các hệ số nhân của cả ba chiến lược thỏa $\lvert l_{ik} \rvert \le 1$, nên khối đang xử lý nhiều nhất nhân đôi phần tử lớn nhất của nó ở mỗi bước và $\rho_n \le 2^{n - 1}$. Chọn trụ toàn phần thỏa @eq:luc-complete-bound, và chọn trụ kiểu quân xe thỏa $\rho_n \le 1.5 \, n^{\frac{3}{4} \ln n}$.
:::

::: proof
Khẳng định đầu tiên đúng vì mỗi phần tử trụ là lớn nhất trong cột của nó trong khối đang xử lý, và chứng minh của @prop:dls-growth-bound chỉ dùng điều này. Cận cho chọn trụ toàn phần là của Wilkinson [@wilkinson1961]: nó viết mỗi phần tử trụ thành một tỉ số của các định thức của các khối còn lại và chặn các định thức bằng bất đẳng thức Hadamard. C1 yêu cầu chứng minh này trong các bài tập của nó. Cận cho chọn trụ kiểu quân xe dùng cùng ý tưởng với tính chất yếu hơn của phần tử trụ kiểu quân xe, và ta dẫn tới bài báo [@foster1997].
:::

Các cận nói ít về các ma trận của thực tế. @fig:luc-growth-random cho thấy hệ số tăng trưởng trung bình của các ma trận ngẫu nhiên với ba chiến lược. Mọi chiến lược đều ở xa dưới cận của nó, và thứ tự giống nhau ở mọi $n$: chọn trụ một phần tăng nhiều nhất, chọn trụ toàn phần ít nhất, và chọn trụ kiểu quân xe nằm giữa.

::: figure fig:luc-growth-random {fig=c3-luc-growth-random width=0.9}
Hệ số tăng trưởng trung bình của phép khử trên các ma trận ngẫu nhiên có các phần tử chuẩn tắc tiêu chuẩn độc lập, với $n$ từ 10 tới 500, trên các thang lũy thừa của mười. Chọn trụ một phần (các chấm màu nhấn) tăng từ 1.49 tới 12.1, chọn trụ kiểu quân xe (các vòng tròn xám) từ 1.17 tới 6.88, và chọn trụ toàn phần (các chấm đen) từ 1.07 tới 4.84. Các đường khớp có hệ số góc 0.55, 0.46 và 0.39.
:::

Trên các thang lũy thừa của mười, các giá trị trung bình nằm gần các đường thẳng, nên sự tăng trưởng hành xử như một lũy thừa $n^{\alpha}$, với $\alpha \approx 0.55$ cho chọn trụ một phần, $0.46$ cho kiểu quân xe và $0.39$ cho toàn phần trong khoảng này. L. N. Trefethen và R. S. Schreiber đo các ma trận lớn hơn và thấy các tốc độ khoảng $n^{2/3}$ cho chọn trụ một phần và $n^{1/2}$ cho chọn trụ toàn phần [@trefethenschreiber1990]. Các tốc độ này là quan sát, không phải định lý. Phép kiểm thử `TestRandomGrowth` thấy cùng thứ tự của ba chiến lược với các ma trận ngẫu nhiên của riêng nó, chẳng hạn các giá trị trung bình 5.5, 3.25 và 2.29 tại $n = 100$.

Vì vậy, với một hệ dày đặc, lựa chọn là chọn trụ một phần. Chọn trụ kiểu quân xe cho một sự bảo đảm với chi phí nhỏ, và chọn trụ toàn phần còn làm lộ ra hạng, một công dụng mà Chương 4 tiếp tục với QR.

::: check chk:luc-pivoting
1. Tính các hệ số tăng trưởng của $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ với chọn trụ một phần và với chọn trụ toàn phần.
2. Trên ma trận $\begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix}$, chọn trụ kiểu quân xe lấy phần tử nào làm phần tử trụ đầu tiên, và sau bao nhiêu lần quét?
3. Tính $f(3)$ của @eq:luc-complete-bound.
:::
