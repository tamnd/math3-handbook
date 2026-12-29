---
title: "Diện tích từ các điểm ngẫu nhiên"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/01-mcin-opening.md
source_hash: "a959143a"
translator: agent
reviewed_by: ""
---

Hãy ném ngẫu nhiên các điểm vào hình vuông đơn vị và đếm các điểm rơi vào phần tư hình tròn $x^2 + y^2 \le 1$. Tỉ lệ các lần trúng ước lượng diện tích của phần tư hình tròn. Đây là phương pháp Monte Carlo cổ nhất, và nó đã cho thấy hai sự kiện chi phối cả cuốn sách này. Sai số giảm chậm, như $n^{-1/2}$. Sai số không phụ thuộc vào số chiều.

## Các điểm trong một hình vuông

Trong mục này, và chỉ ở đây, chữ $\pi$ là số $3.14159\ldots$, diện tích của hình tròn đơn vị. Ở mọi chỗ khác trong cuốn sách, $\pi$ là tên của phân phối mà ta lấy mẫu.

Cho $U = (U_1, U_2)$ có phân phối đều trên $[0, 1]^2$, và đặt $Y = 1$ nếu $U_1^2 + U_2^2 \le 1$ và $Y = 0$ trong trường hợp ngược lại. Khi đó $\mathbb{E} Y = \mathbb{P}(Y = 1)$ là diện tích của phần tư hình tròn, $p = \pi/4 = 0.785398$. Lấy $n$ bản sao độc lập $Y_1, \dots, Y_n$ và [[sample-mean|trung bình mẫu]] $\bar{Y}_n$ của chúng. Khi đó $4 \bar{Y}_n$ ước lượng $\pi$.

@fig:mcin-opening cho thấy 1000 điểm như vậy. Chương trình trong examples/C13/mcint chạy với hạt giống $(2026, 1)$ của bộ sinh PCG của Go, và cho bảng dưới đây. Cột cuối là $4\sigma/\sqrt{n}$, trong đó $\sigma^2 = p(1 - p) = 0.168548$ là [[variance|phương sai]] của một biến $Y_i$. Đó là căn sai số bình phương trung bình của $4\bar{Y}_n$.

| $n$ | $\bar{Y}_n$ | $4\bar{Y}_n$ | sai số $\lvert 4\bar{Y}_n - \pi \rvert$ | $4\sigma/\sqrt{n}$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $0.72$ | $2.88$ | $0.262$ | $0.164$ |
| $10^4$ | $0.7860$ | $3.1440$ | $0.0024$ | $0.0164$ |
| $10^6$ | $0.784976$ | $3.139904$ | $0.0017$ | $0.0016$ |

Có hai điều nổi bật. Thứ nhất, sai số là ngẫu nhiên. Ở $n = 10^4$ ta gặp may: sai số chỉ bằng khoảng $0.15$ lần cỡ điển hình $4\sigma/\sqrt{n}$ của nó, và gần nhỏ bằng sai số ở $n = 10^6$. Thứ hai, sai số điển hình giảm 10 lần khi $n$ tăng 100 lần. Thêm một chữ số đúng tốn gấp 100 lần số điểm. Với một triệu điểm ta được khoảng ba chữ số của $\pi$, còn một máy tính có thể tính được nhiều chữ số hơn nữa bằng những cách khác.

Vậy phương pháp này là một cách tồi để tính $\pi$. Sức mạnh của nó nằm ở chỗ khác.

## Nhiều chiều

Bây giờ cho $d \ge 1$ và lấy tích phân trên hình lập phương $[0, 1]^d$ của hàm

$$ f(x) = \prod_{j=1}^{d} \frac{e^{x_j}}{e - 1} , \qquad \theta = \int_{[0,1]^d} f(x) \, dx = 1 . $$ {#eq:mcin-exp-product}

Tích phân bằng 1 vì mỗi thừa số có tích phân $\int_0^1 e^{t} \, dt / (e - 1) = 1$. Ta cho mỗi phương pháp một ngân sách gồm $n$ giá trị của $f$. Công thức trung điểm dùng $k^d \le n$ giá trị trong số đó, với $k$ lớn nhất như vậy.

- Monte Carlo lấy $n$ điểm đều độc lập $U_1, \dots, U_n$ trong hình lập phương và trả về $\frac{1}{n} \sum_i f(U_i)$.
- [[midpoint-rule|Công thức trung điểm]] dạng tích cắt hình lập phương thành $k^d$ hình lập phương nhỏ có cạnh $1/k$, với $k$ là số nguyên lớn nhất sao cho $k^d \le n$. Nó trả về trung bình của $f$ tại $k^d$ tâm.

Với công thức trung điểm, ta biết chính xác sai số. Trong một biến, trung bình của $e^t$ tại các điểm $(2i - 1)h$ với $h = 1/(2k)$ là một tổng cấp số nhân, và nó bằng $(e - 1) h / \sinh h$. Công thức trong $d$ biến là tích của các công thức này, nên sai số của nó là $1 - (h/\sinh h)^d$. Với Monte Carlo, bảng cho sai số của một lần chạy, với hạt giống $(11, 10d + i)$ cho cột thứ $i$, $i = 0, 1, 2$. Căn sai số bình phương trung bình $\sigma_d/\sqrt{n}$ nằm trong ngoặc đơn; ở đây $\sigma_d^2 = 1.081977^d - 1$ là phương sai của $f(U)$.

| $d$ | phương pháp | $n = 10^2$ | $n = 10^4$ | $n = 10^6$ |
| --- | --- | --- | --- | --- |
| 1 | Monte Carlo | $2.1 \cdot 10^{-2}$ $(2.9 \cdot 10^{-2})$ | $2.0 \cdot 10^{-4}$ $(2.9 \cdot 10^{-3})$ | $3.1 \cdot 10^{-4}$ $(2.9 \cdot 10^{-4})$ |
| 1 | trung điểm | $4.2 \cdot 10^{-6}$ | $4.2 \cdot 10^{-10}$ | $4.2 \cdot 10^{-14}$ |
| 2 | Monte Carlo | $1.2 \cdot 10^{-3}$ $(4.1 \cdot 10^{-2})$ | $1.1 \cdot 10^{-3}$ $(4.1 \cdot 10^{-3})$ | $1.3 \cdot 10^{-4}$ $(4.1 \cdot 10^{-4})$ |
| 2 | trung điểm | $8.3 \cdot 10^{-4}$ | $8.3 \cdot 10^{-6}$ | $8.3 \cdot 10^{-8}$ |
| 5 | Monte Carlo | $4.0 \cdot 10^{-2}$ $(6.9 \cdot 10^{-2})$ | $1.5 \cdot 10^{-2}$ $(6.9 \cdot 10^{-3})$ | $1.5 \cdot 10^{-4}$ $(6.9 \cdot 10^{-4})$ |
| 5 | trung điểm | $5.1 \cdot 10^{-2}$ ($k = 2$) | $5.8 \cdot 10^{-3}$ ($k = 6$) | $9.3 \cdot 10^{-4}$ ($k = 15$) |
| 10 | Monte Carlo | $1.4 \cdot 10^{-2}$ $(1.1 \cdot 10^{-1})$ | $4.7 \cdot 10^{-3}$ $(1.1 \cdot 10^{-2})$ | $4.2 \cdot 10^{-4}$ $(1.1 \cdot 10^{-3})$ |
| 10 | trung điểm | $3.4 \cdot 10^{-1}$ ($k = 1$) | $9.9 \cdot 10^{-2}$ ($k = 2$) | $4.5 \cdot 10^{-2}$ ($k = 3$) |

Trong một biến, công thức trung điểm thắng với cách biệt nhiều chữ số. Sai số của nó có bậc $k^{-2} = n^{-2}$. Trong $d$ biến, sai số vẫn có bậc $k^{-2}$, nhưng bây giờ $k = n^{1/d}$, nên sai số có bậc $n^{-2/d}$. Trong mười biến, một triệu giá trị chỉ cho ba điểm trên mỗi trục, và sai số là $4.5 \cdot 10^{-2}$. Sai số Monte Carlo có bậc $n^{-1/2}$ trong mọi số chiều, và chỉ hằng số $\sigma_d$ tăng lên. @fig:mcin-error-decay cho thấy hai bậc này trên thang lôgarit.

::: figure fig:mcin-error-decay {fig=c13-mcin-error-decay width=0.9}
Sai số theo số $n$ các giá trị của $f$, với hàm dưới dấu tích phân @eq:mcin-exp-product, trên thang lôgarit. Các đường thẳng là căn sai số bình phương trung bình $\sigma_d/\sqrt{n}$ của Monte Carlo với $d = 1$, $2$ và $10$; chúng đều có hệ số góc $-1/2$. Các điểm được đánh dấu là sai số chính xác của công thức trung điểm dạng tích tại $n = k^d$. Chúng giảm với hệ số góc $-2$ khi $d = 1$, $-1$ khi $d = 2$, và $-1/5$ khi $d = 10$.
:::

Ta chọn hàm dưới dấu tích phân này một cách cẩn thận. Hàm dưới dấu tích phân $\prod_j (1 + (x_j - 1/2)/j)$ của kho ví dụ (xem Cách dùng cuốn sách này) là một đa thức bậc 1 theo mỗi biến. Mọi công thức trung điểm dạng tích đều tính đúng tích phân của nó, nên nó không thể cho thấy sai số của công thức.

## Câu hỏi của cuốn sách

Bảng đặt ra hai câu hỏi, và cuốn sách này trả lời chúng.

1. Vì sao sai số Monte Carlo giảm như $n^{-1/2}$ trong mọi số chiều? @sec:mcin-crude và @sec:mcin-clt cho câu trả lời: sai số là trung bình của $n$ số hạng độc lập, và cỡ của nó là $\sigma/\sqrt{n}$ theo công thức phương sai của một tổng. @sec:mcin-dimension chứng minh rằng không quy tắc tất định nào vượt được bậc $n^{-1/d}$ trên mọi hàm có hằng số Lipschitz 1.
2. Làm sao để sai số nhỏ hơn? Tốc độ $n^{-1/2}$ là tốt nhất mà một quy tắc ngẫu nhiên tuyến tính có thể đạt trên các hàm có phương sai không quá 1 (@sec:mcin-randomized). Vì vậy các chương sau tấn công hằng số $\sigma$, và chúng dùng thêm cấu trúc của $f$.

Phần còn lại của chương này làm cho câu trả lời thứ nhất trở nên chính xác. Nó đưa ra các khoảng có độ phủ đã biết, các cận cho một $n$ cố định, và một quy tắc cho biết khi nào thì dừng.

::: check chk:mcin-opening

1. Với $n = 10^4$ điểm, sai số điển hình của $4\bar{Y}_n$ khi ước lượng $\pi$ là bao nhiêu? Bao nhiêu điểm cho sai số điển hình $10^{-4}$?
2. Công thức trung điểm dạng tích trong $d = 6$ chiều dùng $10^6$ điểm. Có bao nhiêu điểm nằm trên mỗi trục?
3. Vì sao công thức trung điểm tính đúng tích phân của $\prod_j (1 + (x_j - 1/2)/j)$?
:::
