---
title: "Bốn ước lượng của một tích phân"
source: content/C13-monte-carlo-methods/03-variance-reduction/01-vred-opening.md
source_hash: "190407cf"
translator: agent
reviewed_by: ""
---

Chương 1 đã cho thấy rằng sai số của Monte Carlo là $\sigma/\sqrt{n}$, và rằng không quy tắc ngẫu nhiên tuyến tính nào vượt tốc độ $n^{-1/2}$ trên mọi hàm có phương sai 1. Tốc độ thì cố định, nhưng hằng số $\sigma$ thì không. Chương này làm $\sigma$ nhỏ đi với cùng một ngân sách giá trị của hàm. Ta bắt đầu với một tích phân và bốn cách ước lượng nó.

## Một tích phân, bốn ước lượng

Như trong phần còn lại của cuốn sách, $\pi$ là phân phối mục tiêu. Trong chương này, nó là phân phối đều trên $[0, 1]$ hoặc trên hình lập phương $[0, 1]^d$, và $\theta = \pi(f)$ là tích phân mà ta cần tìm. Cho $U, U_1, U_2, \dots$ độc lập và có phân phối đều trên $[0, 1]$, và lấy

$$ \theta = \int_0^1 e^x \, dx = e - 1 = 1.718282 , \qquad \sigma^2 = \operatorname{Var} e^U = \frac{e^2 - 1}{2} - (e - 1)^2 = 0.242036 . $$

Mỗi ước lượng dưới đây đều không chệch. Ta cho phương sai của nó bằng một công thức chính xác, và chương trình trong examples/C13/varred kiểm tra từng công thức bằng mô phỏng.

1. *Thô.* [[monte-carlo-estimator|Ước lượng Monte Carlo]] $\frac{1}{4} \sum_{i=1}^{4} e^{U_i}$ dùng bốn giá trị của $f$. [[variance|Phương sai]] của nó là $\sigma^2/4 = 0.060509$.
2. *Cặp đối nghịch.* Ước lượng $A = \frac{1}{2}(e^U + e^{1 - U})$ dùng hai giá trị của $f$. Vì $e^U e^{1 - U} = e$, [[covariance|hiệp phương sai]] của hai số hạng là $e - (e - 1)^2 = -0.234211$. Vậy $\operatorname{Var} A = \frac{1}{2}(\sigma^2 - 0.234211) = 0.003912$.
3. *Biến điều khiển.* Ước lượng $C = e^U - \beta (U - \frac{1}{2})$ dùng một giá trị của $f$ và giá trị $U$, mà ta biết kỳ vọng $\frac{1}{2}$ của nó. Phương sai của nó là $\sigma^2 - 2\beta c + \beta^2/12$ với $c = \operatorname{Cov}(e^U, U) = (3 - e)/2 = 0.140859$. Giá trị $\beta$ tốt nhất là $12c = 1.690309$, và khi đó $\operatorname{Var} C = \sigma^2 - 12c^2 = 0.003940$.
4. *Bốn tầng.* Ước lượng $S = \frac{1}{4} \sum_{k=1}^{4} e^{(k - 1 + U_k)/4}$ đặt một điểm vào mỗi phần tư của $[0, 1]$. Nó dùng bốn giá trị của $f$. Các số hạng độc lập, nên $\operatorname{Var} S = \frac{1}{16} \sum_k \sigma_k^2 = 0.004134$, trong đó $\sigma_k^2$ là phương sai của $e^X$ với $X$ có phân phối đều trên phần tư thứ $k$.

Với $X$ có phân phối đều trên $[a, b]$ và $w = b - a$, phương sai của $e^X$ là $(e^{2b} - e^{2a})/(2w) - ((e^b - e^a)/w)^2$. Công thức này cho bốn giá trị $\sigma_k^2$. Bảng sau so sánh các ước lượng với cùng chi phí là bốn giá trị của $f$.

| ước lượng | số giá trị của $f$ trong một giá trị ước lượng | phương sai của một giá trị ước lượng | phương sai với 4 giá trị của $f$ | hệ số lợi so với ước lượng thô |
| --- | --- | --- | --- | --- |
| thô | 1 | $0.242036$ | $0.060509$ | $1$ |
| cặp đối nghịch | 2 | $0.003912$ | $0.001956$ | $30.9$ |
| biến điều khiển với $\beta$ tốt nhất | 1 | $0.003940$ | $0.000985$ | $61.4$ |
| một điểm trong mỗi tầng của bốn tầng | 4 | $0.004134$ | $0.004134$ | $14.6$ |

Hệ số lợi là tỉ số của các phương sai nhân chi phí của @def:mcin-work-normalized-variance, với chi phí được đếm bằng số giá trị của $f$. Theo @prop:mcin-efficiency, hệ số lợi 61.4 có nghĩa là Monte Carlo thô cần số giá trị của $f$ nhiều gấp khoảng 61 lần để có cùng sai số.

Để kiểm tra các công thức, chương trình chạy mỗi ước lượng với bốn giá trị của $f$ $10^6$ lần, với các hạt giống từ $(3, 1)$ đến $(3, 4)$ của bộ sinh PCG của Go. Phương sai mẫu của $10^6$ giá trị ước lượng là $0.06038 \pm 0.00008$, $0.0019565 \pm 0.0000025$, $0.0009837 \pm 0.0000013$ và $0.0041345 \pm 0.0000053$. Ở đây và ở các phần sau, $\pm$ cho một sai số chuẩn. Cả bốn số đều khớp với bảng trong phạm vi hai sai số chuẩn. @fig:vred-opening cho thấy 300 giá trị ước lượng của mỗi loại.

## Điều gì làm chúng hiệu quả

Mỗi phương pháp dùng một tính chất của $e^x$.

1. Cặp đối nghịch hiệu quả vì $e^x$ tăng, nên các sai số của $e^U$ và $e^{1 - U}$ triệt tiêu nhau một phần (@sec:vred-antithetic).
2. Biến điều khiển hiệu quả vì $e^x$ gần với một đường thẳng trên $[0, 1]$. Nó loại bỏ phần $12c^2/\sigma^2 = 0.98372$ của phương sai, là bình phương hệ số tương quan của $e^U$ và $U$ (@sec:vred-control).
3. Các tầng hiệu quả vì $e^x$ thay đổi ít bên trong một khoảng ngắn (@sec:vred-stratified và @sec:vred-cube).

Mỗi phương pháp cần một điều mà ta phải biết trước: một hàm $f$ đơn điệu, một biến điều khiển có kỳ vọng đã biết, hoặc một cách rẻ để lấy mẫu bên trong một tầng. @sec:vred-compare so sánh chúng trên những hàm dưới dấu tích phân khó hơn.

::: check chk:vred-opening

1. Ước lượng thô cần bao nhiêu giá trị của $f$ để đạt phương sai $0.000985$ của bốn điểm với biến điều khiển?
2. Vì sao $\operatorname{Var} A = \frac{1}{2}(\sigma^2 + \operatorname{Cov}(e^U, e^{1 - U}))$? Công thức dùng tính chất nào của $U$ và $1 - U$?
3. Với $\beta = 1$ thay cho $12c$, phương sai của ước lượng điều khiển $C$ là bao nhiêu?
:::
