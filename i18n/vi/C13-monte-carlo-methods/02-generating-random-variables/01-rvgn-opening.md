---
title: "Từ các bit đến một giá trị chuẩn"
source: content/C13-monte-carlo-methods/02-generating-random-variables/01-rvgn-opening.md
source_hash: "14297b55"
translator: agent
reviewed_by: ""
---

Mọi phương pháp của cuốn sách này lấy mẫu từ một phân phối $\pi$. Máy tính không thể lấy mẫu trực tiếp từ $\pi$. Nó có một bộ sinh trả về các từ 64 bit, và mọi mẫu phải đến từ các từ này. Chương này xây dựng chuỗi đi từ các từ đến các mẫu, và chứng minh rằng mỗi mắt xích của chuỗi cho đúng phân phối. Ta bắt đầu với một giá trị chuẩn và theo dõi nó từ các bit của nó.

## Bốn bước

Ta dùng bộ sinh SplitMix64 của @sec:rvgn-uniform với hạt giống $2026$. Ba từ đầu tiên của nó, trong cơ số 16, là

$$ B_1 = \mathtt{db9c559891948d23} , \qquad B_2 = \mathtt{78bc927ded35455d} , \qquad B_3 = \mathtt{aad71e75cde2b88e} . $$

Chuỗi có bốn bước.

1. Từ các bit đến một số đều. Bỏ 11 bit thấp nhất của $B_1$ và nhân với $2^{-53}$. Ta được $\lfloor B_1 / 2^{11} \rfloor = 7\,726\,863\,918\,183\,057$ và $U = 0.857854223011218$.
2. Từ một số đều đến một số mũ. Đặt $E = -\log(1 - U) = 1.950902149460213$. Hàm phân phối $1 - e^{-x}$ của $\operatorname{Exp}(1)$ có hàm ngược $-\log(1 - u)$, nên $E$ có phân phối $\operatorname{Exp}(1)$ khi $U$ đều (P1, @thm:inverse-transform).
3. Từ một số mũ đến một số nửa chuẩn, bằng phép loại bỏ. Phép kiểm tra dưới đây giữ $E$ lại hoặc bỏ nó đi.
4. Một dấu ngẫu nhiên. Bit đầu tiên của $B_3$ là $1$, nên ta lấy dấu trừ và trả về $Z = -1.950902149460213$.

Bước 3 cần mật độ chuẩn. Phân phối chuẩn tắc $\mathcal{N}(0, 1)$ có mật độ

$$ \varphi(x) = (2\pi)^{-1/2} e^{-x^2/2} , \qquad x \in \mathbb{R} . $$ {#eq:rvgn-normal-density}

Ở đây, và trong mọi mật độ chuẩn của cuốn sách này, $\pi$ là số $3.14159\ldots$; ở mọi chỗ khác, $\pi$ là tên của phân phối mà ta lấy mẫu. Mật độ nửa chuẩn là $f(x) = 2 \varphi(x)$ với $x \ge 0$, tức là mật độ của phân phối của $\lvert Z \rvert$. Ta so sánh nó với mật độ mũ $g(x) = e^{-x}$:

$$ \frac{f(x)}{g(x)} = 2 (2\pi)^{-1/2} e^{x - x^2/2} \le 2 (2\pi)^{-1/2} e^{1/2} = M = 1.3154892470 , $$

với dấu bằng tại $x = 1$, vì $x - x^2/2 = \frac12 - \frac12 (x - 1)^2$. Vậy $f \le M g$, và bộ lấy mẫu loại bỏ của P1 (@def:rejection-sampler) áp dụng được. Nó lấy một biến đều $V$ và chấp nhận $E$ khi $V M g(E) \le f(E)$, tức là khi

$$ V \le e^{-(E - 1)^2 / 2} . $$

Áp dụng bước 1 cho từ $B_2$, ta được $V = 0.471627383941457$, và cận là $e^{-(E-1)^2/2} = 0.636285797827559$. Vậy vòng này chấp nhận, và $\lvert Z \rvert = E$. Mật độ $\varphi$ là hàm chẵn, nên một dấu công bằng độc lập với $\lvert Z \rvert$ biến phân phối nửa chuẩn thành $\mathcal{N}(0, 1)$.

Với hạt giống $2027$, vòng đầu tiên cho $E = 0.428036614650994$ và $V = 0.880$, lớn hơn cận $0.849$. Vậy bộ lấy mẫu bỏ $E$ đi và bắt đầu lại với hai từ tiếp theo. Theo @thm:rejection-correct, số vòng có phân phối hình học với kỳ vọng $M$. Mỗi vòng dùng hai từ và dấu dùng một từ, nên trung bình một giá trị chuẩn tốn $2M + 1 = 3.63$ từ.

Mỗi bước là chính xác: nếu các từ độc lập và đều, thì $Z$ có đúng phân phối $\mathcal{N}(0, 1)$. Hai câu hỏi còn bỏ ngỏ. Các từ của một chương trình tất định độc lập và đều theo nghĩa nào? Và phân phối của $U$, với chỉ $2^{53}$ giá trị, cách phân phối đều bao xa? @sec:rvgn-uniform trả lời cả hai câu hỏi, trong phạm vi mà toán học trả lời được.

## Bốn phương pháp và chi phí của chúng

Có nhiều con đường đi từ các từ đến các giá trị chuẩn. Bảng dưới đây so sánh bốn con đường, mỗi con đường chạy cho $10^6$ giá trị từ SplitMix64 với hạt giống $2026$, bằng gói Go examples/C13/rng. Thời gian là thời gian tốt nhất của năm lần chạy trên máy thử nghiệm của chúng tôi. Máy này chịu tải nặng, nên các thời gian chỉ là ước chừng.

Cột cuối cùng kiểm định các giá trị. Chia đường thẳng thành 50 khoảng, mỗi khoảng có xác suất chuẩn $\frac{1}{50}$, đếm số giá trị trong mỗi khoảng, và tính thống kê khi bình phương $X^2$ của P1 (@def:sim-chi-squared). Với các giá trị chuẩn độc lập, $X^2$ có kỳ vọng $49$ (@prop:sim-chi-squared-mean), và một giá trị lớn hơn $124.86$ có xác suất $1.5 \cdot 10^{-8}$.

| phương pháp | ở đâu | thời gian mỗi giá trị | $X^2$ |
| --- | --- | --- | --- |
| phương pháp Box-Muller | P1, @thm:box-muller | $26.7$ ns | $45.66$ |
| tỉ số các biến đều | @sec:rvgn-ratio-uniforms | $44.7$ ns | $38.83$ |
| ziggurat với 128 lớp | @sec:rvgn-ziggurat | $25.3$ ns | $44.72$ |
| nghịch đảo bằng phương pháp chia đôi | @sec:rvgn-inverse | $1700.3$ ns | $46.72$ |

Cả bốn phương pháp đều qua phép kiểm định. Phương pháp chia đôi chậm hơn ziggurat khoảng 67 lần, vì nó tính hàm phân phối chuẩn 47 lần cho mỗi giá trị. Trong khoảng $97\%$ các trường hợp, ziggurat của chúng tôi dùng ba từ, một lần tra bảng và một phép so sánh (@sec:rvgn-ziggurat). @fig:rvgn-opening cho thấy chuỗi của mục này và các biểu đồ tần suất của ba trong bốn phương pháp.

## Kế hoạch của chương

Chương này đi theo chuỗi từ các bit đến các đối tượng. @sec:rvgn-uniform tạo các số đều và nghiên cứu các bộ sinh của chúng. Từ @sec:rvgn-inverse đến @sec:rvgn-ziggurat, ta lấy mẫu các phân phối trên đường thẳng bằng phương pháp nghịch đảo, phép loại bỏ, phương pháp tỉ số các biến đều và phương pháp ziggurat. @sec:rvgn-gamma-vectors và @sec:rvgn-combinatorial lấy mẫu các phân phối gamma, các vectơ, các mặt cầu, các hoán vị, các tập con và các quá trình Poisson. @sec:rvgn-next kiểm định các bộ sinh.

Mọi thuật toán của chương đều có trong examples/C13/rng, cùng với các bài kiểm thử dùng hạt giống cố định.

::: check chk:rvgn-opening

1. $U$ của bước 1 có thể nhận những giá trị nào? Nó có thể bằng $0$ không? Nó có thể bằng $1$ không?
2. Tại sao bước 2 dùng $-\log(1 - U)$ mà không dùng $-\log U$, là biến có cùng phân phối khi $U$ đều chính xác?
3. Xác suất để một vòng của bước 3 chấp nhận là bao nhiêu?
4. Tại sao dấu của bước 4 phải độc lập với $\lvert Z \rvert$?
:::
