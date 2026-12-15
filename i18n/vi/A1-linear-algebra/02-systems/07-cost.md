---
title: Chi phí và độ chính xác
source: content/A1-linear-algebra/02-systems/07-cost.md
source_hash: "fbbfea64"
translator: agent
reviewed_by: ""
---

Với bút chì, ta giải ba phương trình trong vài phút. Một mô hình thời tiết, một bài toán phân tích cầu hay việc huấn luyện một mô hình thống kê phải giải những hệ có hàng nghìn hay hàng triệu ẩn, và nảy sinh hai câu hỏi mà bút chì không bao giờ gặp. Việc giải mất bao lâu? Và đáp số sai đến mức nào, khi mọi con số đều bị làm tròn còn khoảng 16 chữ số mà máy tính lưu giữ? Mục này trả lời câu hỏi thứ nhất cho phép khử và đưa ra những ví dụ đầu tiên cho câu hỏi thứ hai.

## Đếm số phép tính

Ta đo khối lượng công việc của một thuật toán bằng số phép tính số học nó thực hiện: các phép cộng, trừ, nhân và chia các số. Trên máy tính, đó là các phép tính trên số dấu phẩy động, và mỗi phép tính như vậy gọi là một **flop**. Đếm flop bỏ qua thời gian di chuyển các con số trong bộ nhớ, điều rất quan trọng trên máy thật, nhưng nó dự đoán được thời gian tăng thế nào theo cỡ của bài toán.

::: proposition prop:elimination-count (Chi phí của phép khử)
Phép khử xuôi trên một hệ cỡ $n \times n$, kể cả vế phải, dùng $(n - 1)n(4n + 7)/6$ phép tính số học khi không có phần tử trụ nào bằng không, và thế ngược dùng $n^2$ phép tính.
:::

::: proof
Đếm công việc cho một phần tử trụ. Khi phần tử trụ có $j$ hàng bên dưới, nó nằm trong một cột mà bên phải còn $j$ cột nữa của ma trận, cộng thêm một cột cho vế phải. Với mỗi hàng trong $j$ hàng bên dưới, phép khử tính hệ số nhân (một phép chia). Sau đó nó trừ tích của hệ số nhân với hàng trụ khỏi $j$ phần tử bên phải phần tử trụ (mỗi phần tử một phép nhân và một phép trừ, tức $2j$ phép tính) và khỏi vế phải (2 phép tính). Phần tử nằm dưới phần tử trụ trở thành 0 theo cách thiết kế nên không tốn gì. Vậy mỗi hàng tốn $2j + 3$ phép tính, và phần tử trụ tốn $j(2j + 3)$. Các phần tử trụ có lần lượt $j = n - 1, n - 2, \dots, 1, 0$ hàng bên dưới, và

$$ \sum_{j=1}^{n-1} j(2j + 3) = 2 \cdot \frac{(n - 1)n(2n - 1)}{6} + 3 \cdot \frac{(n - 1)n}{2} = \frac{(n - 1)n\,(4n + 7)}{6}, $$

theo công thức tính tổng bình phương của $n - 1$ số tự nhiên đầu tiên và tổng của $n - 1$ số tự nhiên đầu tiên. Trong thế ngược, bước 2 của @alg:back-substitution cho hàng $i$ dùng $n - i$ phép nhân và $n - i$ phép trừ, còn bước 3 dùng một phép chia, tổng cộng $2(n - i) + 1$. Tổng theo $i = 1, \dots, n$ là $2(0 + 1 + \dots + (n - 1)) + n = (n - 1)n + n = n^2$.
:::

Lean định nghĩa hai số đếm bằng các tổng trong chứng minh và kiểm tra hai công thức:

::: lean prop:elimination-count
:::

Với ví dụ xuyên suốt, $n = 3$, phép khử dùng $2 \cdot 3 \cdot 19/6 = 19$ phép tính và thế ngược dùng 9; bạn có thể đếm chúng trong @ex:elimination-three. Khi $n$ lớn, số phép tính của phép khử xấp xỉ số hạng chính $\frac{4}{6}n^3 = \frac{2}{3}n^3$, còn thế ngược, $n^2$, nhỏ không đáng kể bên cạnh. Chi phí giải tăng theo lập phương của cỡ hệ: số ẩn gấp đôi thì chi phí gấp khoảng tám lần. Một hệ có 1000 ẩn cần khoảng 670 triệu phép tính, và một hệ có một triệu ẩn cần khoảng $7 \times 10^{17}$. Các hệ lớn trong thực tế có ma trận phần lớn là số không, và các phương pháp bỏ qua các số không là chủ đề của tập C3 Đại số tuyến tính số.

@fig:elimination-cost đặt số đếm bên cạnh một phép đo. Khung bên phải cho thấy thời gian hàm Go `Solve` trong phần ví dụ cần để giải các hệ ngẫu nhiên cỡ $n \times n$, đo trên một nhân của một máy chủ mà các tác vụ khác cũng đang dùng. Từ $n = 400$ đến $n = 800$, thời gian tăng từ 0.12 lên 1.07 giây, gấp khoảng 9 lần. Tại $n = 800$, số đếm là $3.4 \times 10^8$ phép tính, nên máy thực hiện khoảng $3 \times 10^8$ phép tính mỗi giây. Các thủ tục thư viện sắp xếp công việc theo cấu trúc bộ nhớ của máy thực hiện cùng số phép tính đó nhanh hơn nhiều lần; chúng không thay đổi được bậc ba.

::: figure fig:elimination-cost {fig=a1-elimination-cost width=0.8}
Chi phí giải $n$ phương trình bằng phép khử và thế ngược, trên thang lôgarit. (a) Số phép tính chính xác, $(n - 1)n(4n + 7)/6 + n^2$, là các chấm, và $\frac{2}{3}n^3$ là đường thẳng. (b) Thời gian đo được của hàm Go `Solve` trên một máy chủ dùng chung, so với một đường thẳng có hệ số góc 3: tăng $n$ gấp đôi thì thời gian tăng khoảng 8 lần.
:::

## Số học chính xác

Mọi hệ trong chương này đều có hệ số nguyên, và ta đã tính với phân số mà không có sai số nào. Máy tính cũng có thể làm như vậy. Hàm Go `RREFRat` là @alg:gauss-jordan với các số của gói `math/big`, những phân số chính xác có tử số và mẫu số lớn dần khi cần. Vì không phần tử nào bị làm tròn, hàm so sánh các phần tử với số không một cách chính xác và bất kỳ phần tử khác không nào cũng có thể làm phần tử trụ; ngoài điểm đó, mã của nó trong `rref_rat.go` giống hệt mã của `RREF` từng dòng một.

Số học chính xác có cái giá của nó. Một phân số là hai số nguyên, và trong phép khử, số chữ số của chúng có thể tăng sau mỗi bước, nên mỗi phép tính chậm dần khi quá trình tính tiếp diễn. Với ma trận Hilbert, một trường hợp kiểm thử ở dưới đây, phép khử chính xác trên một hệ cỡ $13 \times 13$ đi qua những phân số có tử số hoặc mẫu số dài 16 chữ số, trong khi các phần tử của ma trận là những phân số như $1/25$. Phép khử chính xác là công cụ phù hợp cho các hệ nhỏ của đại số và để kiểm tra đáp số, và đó là cách các phần kiểm thử của chương này kiểm tra mã dấu phẩy động. Với các hệ lớn có dữ liệu đo đạc, mà các phần tử ngay từ đầu đã không chính xác, dấu phẩy động mới là công cụ phù hợp.

## Sai số làm tròn

Một số `float64` lưu khoảng 16 chữ số thập phân có nghĩa. Kết quả của mỗi phép tính được làm tròn đến số như vậy gần nhất, và phần chênh lệch là một **sai số làm tròn**. Một lần làm tròn thì vô hại: sai ở chữ số thứ mười sáu. Mối nguy là phép khử có thể làm các sai số lớn dần lên.

Đây là ví dụ nhỏ nhất. Giải

$$ \begin{aligned} 10^{-20}\,x_1 + x_2 &= 1 \\ x_1 + x_2 &= 2 \end{aligned} $$

Nghiệm chính xác gần với $(1, 1)$: $x_1 = 1/(1 - 10^{-20})$ và $x_2 = (1 - 2 \cdot 10^{-20})/(1 - 10^{-20})$. Phép khử với phần tử trụ rất nhỏ $10^{-20}$ dùng hệ số nhân $10^{20}$ và cho hàng thứ hai $(0,\; 1 - 10^{20} \mid 2 - 10^{20})$. Trong `float64`, cả $1 - 10^{20}$ và $2 - 10^{20}$ đều được làm tròn thành $-10^{20}$, nên thế ngược cho $x_2 = 1$, rồi $10^{-20}x_1 = 1 - x_2 = 0$, nên $x_1 = 0$. Đáp số $(0, 1)$ sai ở thành phần thứ nhất, sai mọi chữ số. Số 1 và số 2 của phương trình thứ hai đã bị mất khi chúng được cộng vào một số lớn hơn $10^{20}$ lần.

Bây giờ hãy đổi chỗ hai hàng trước, để phần tử trụ là 1. Hệ số nhân là $10^{-20}$, hàng thứ hai trở thành $(0,\; 1 - 10^{-20} \mid 1 - 2 \cdot 10^{-20})$, được làm tròn thành $(0, 1 \mid 1)$, và thế ngược cho $x_2 = 1$ và $x_1 = 2 - 1 = 1$, đúng cả 16 chữ số. Quy tắc đằng sau phép đổi chỗ này là **chọn trụ một phần**: ở mỗi cột, lấy làm phần tử trụ phần tử có giá trị tuyệt đối lớn nhất nằm ở hàng hiện thời hoặc bên dưới, và đổi hàng của nó lên. Khi đó mọi hệ số nhân đều có giá trị tuyệt đối không quá 1, và không hàng nào bị cộng vào hàng khác với một bội số khổng lồ. Đây là lựa chọn mà đoạn mã `pivot` của `RREF` thực hiện, và `Solve` thực hiện khi đối số `pivoting` của nó là true. Phần kiểm thử của gói chạy ví dụ này theo cả hai cách và thu được $(0, 1)$ và $(1, 1)$. Chọn trụ một phần không phải là một bảo đảm, nhưng nó ổn định với các ma trận gặp trong thực tế, và các thủ tục thư viện chuẩn đều dùng nó [@trefethenbau1997, Lectures 20 to 22].

Chọn trụ không cứu được một bài toán tự bản thân đã nhạy cảm. Hai đường thẳng gần song song cắt nhau tại một điểm dịch chuyển rất xa khi một đường thẳng dịch chuyển một chút. Các đường thẳng $x + y = 2$ và $x + 1.2y = 2.2$ cắt nhau tại $(1, 1)$. Đổi vế phải thứ hai thành $2.25$, một sai số 2 phần trăm, thì chúng cắt nhau tại $(0.75, 1.25)$, một sai số 25 phần trăm. @fig:roundoff cho thấy vì sao. Nếu mỗi vế phải chỉ được biết với sai số trong phạm vi $0.1$, các điểm thỏa mãn cả hai phương trình với độ chính xác đó lấp đầy một miền dài và hẹp, từ khoảng $(-0.1, 2)$ đến $(2.1, 0)$. Mọi điểm của miền đó đều là đáp số tốt ngang với $(1, 1)$, và không phương pháp nào, chính xác hay không, phân biệt được chúng.

::: figure fig:roundoff {fig=a1-roundoff width=0.8}
Các điểm thỏa mãn hai phương trình với sai số đến $0.1$ ở mỗi vế phải. (a) Với hai đường thẳng cắt nhau dưới một góc rộng, miền này nhỏ và nghiệm $(1, 1)$ được xác định tốt. (b) Với hai đường thẳng gần song song $x + y = 2$ và $x + 1.2y = 2.2$, miền này trải dài từ khoảng $(-0.1, 2)$ đến $(2.1, 0)$.
:::

Trong các hệ lớn hơn, điều tương tự xảy ra mà không có hình vẽ nào cảnh báo. Hilbert nghiên cứu ma trận $H$ với các phần tử $h_{ij} = 1/(i + j - 1)$ vào năm 1894, trong một bài báo về đa thức Legendre [@hilbert1894], và từ đó nó được dùng làm phép thử cho các phương pháp số [@higham2002, Chapter 28]. Các cột của nó gần như là tổ hợp của nhau, giống như hai đường thẳng ở khung (b) của @fig:roundoff gần như song song. @fig:hilbert-digits giải $H\mathbf{x} = \mathbf{b}$, với $\mathbf{b}$ được chọn sao cho nghiệm chính xác là $(1, 1, \dots, 1)$, bằng phép khử có chọn trụ một phần trong `float64`, và đếm số chữ số đúng của đáp số. Với $n = 2$, khoảng 15 chữ số là đúng; mỗi lần tăng $n$ lên một thì mất hơn một chữ số; tại $n = 10$ còn ba chữ số, và tại $n = 13$ không còn chữ số nào. Số học chính xác cho mọi chữ số ở mọi cỡ. Chương 13 đo độ nhạy của một hệ bằng một con số gọi là số điều kiện, và tập C3 đi xa hơn.

::: figure fig:hilbert-digits {fig=a1-hilbert-digits width=0.55}
Số chữ số thập phân đúng trong nghiệm của $H\mathbf{x} = \mathbf{b}$ với ma trận Hilbert cỡ $n \times n$, tính trong `float64` có chọn trụ một phần. Nghiệm chính xác là $(1, \dots, 1)$. Số học chính xác cho mọi chữ số; dấu phẩy động mất khoảng một chữ số mỗi khi $n$ tăng thêm một và không còn chữ số nào tại $n = 13$.
:::

::: pitfall pit:tolerance
Trong dấu phẩy động, một phần tử lẽ ra bằng không thường là một số rất nhỏ như $10^{-17}$. Coi nó là phần tử trụ sẽ cho các hệ số nhân gần $10^{17}$ và kết quả vô nghĩa. Đây là lý do `RREF` nhận một ngưỡng sai số và coi các phần tử nhỏ là số không, và vì sao hạng tính bằng dấu phẩy động phụ thuộc vào ngưỡng đó.
:::

::: pitfall pit:exact-is-not-true
Số học chính xác cho nghiệm chính xác của hệ mà bạn đã nhập vào. Nếu các hệ số đến từ phép đo, nghiệm đó có thể cách xa nghiệm bạn muốn, như khung (b) của @fig:roundoff cho thấy. Không phương pháp nào khôi phục được những chữ số mà dữ liệu chưa bao giờ có.
:::

::: check chk:cost
1. Phép khử xuôi dùng bao nhiêu phép tính khi $n = 2$? Hãy đếm chúng trên $ax + by = e$, $cx + dy = f$.
2. Giải một hệ 500 phương trình mất 0.1 giây. Với cùng phương pháp, một hệ 2000 phương trình mất khoảng bao lâu?
3. Chọn trụ một phần chọn phần tử nào làm phần tử trụ đầu tiên của $\left[\begin{smallmatrix} 1 & 2 \\ -3 & 1 \end{smallmatrix}\right]$?
4. Các đường thẳng $x + y = 2$ và $x + 1.01y = 2.01$ cắt nhau tại $(1, 1)$. Chúng cắt nhau ở đâu nếu vế phải thứ hai là $2.02$?
:::
