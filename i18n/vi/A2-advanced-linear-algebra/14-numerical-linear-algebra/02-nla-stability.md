---
title: Tính ổn định ngược
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/02-nla-stability.md
source_hash: "b09df988"
translator: agent
reviewed_by: ""
---

Một thuật toán tính một ánh xạ $f$ từ dữ liệu sang đáp số, chẳng hạn $(A, b) \mapsto A^{-1} b$, và nó trả về $\hat{y}$ thay cho $y = f(x)$. Khoảng cách từ $\hat{y}$ tới $y$ là sai số tiến. Sai số này thường khó chặn trực tiếp, và @fig:nla-backward-error cho thấy câu hỏi còn lại cần đặt ra: $\hat{y}$ là đáp số chính xác ứng với dữ liệu nào?

::: figure fig:nla-backward-error {fig=a2-nla-backward-error width=0.9}
Ánh xạ chính xác $f$ đưa $x$ tới $y$, còn thuật toán trả về $\hat{y}$. Nếu $\hat{y} = f(\hat{x})$ thì khoảng cách từ $x$ tới $\hat{x}$ là một sai số ngược, và khoảng cách từ $y$ tới $\hat{y}$ là sai số tiến.
:::

::: definition def:nla-backward-stable (Thuật toán ổn định ngược) {lean="none: mô hình làm tròn là một giả thiết về phần cứng; các chứng minh về tính ổn định ngược nằm trong C3"}
Một thuật toán cho $f$ là **ổn định ngược** nếu với mỗi đầu vào $x$, đầu ra $\hat{y}$ của nó theo @eq:nla-model bằng $f(\hat{x})$ với một $\hat{x}$ nào đó thỏa $\lVert \hat{x} - x \rVert \le c \, u \lVert x \rVert$. Ở đây $c$ phụ thuộc vào cỡ của bài toán nhưng không phụ thuộc vào $x$ hay $u$.
:::

Dữ liệu của một phép tính hiếm khi chính xác. Chúng đến từ các phép đo hoặc từ một phép tính trước đó với các sai số riêng của nó. Một thuật toán ổn định ngược cho đáp số chính xác của một bài toán nằm trong phạm vi bất định của dữ liệu, và không thể đòi hỏi thuật toán nào hơn thế. Tích vô hướng là ổn định ngược theo @prop:nla-dot, với $c = \gamma_n / u \approx n$, nếu ta chỉ cho $y$ thay đổi. Khi đó sai số tiến suy ra từ số điều kiện của bài toán: miễn là $\kappa \, c \, u$ nhỏ,
$$ \text{sai số tiến tương đối} \lesssim \kappa \times \text{sai số ngược tương đối} . $$ {#eq:nla-rule}
Với một hệ tuyến tính, đây là @thm:man-perturbation với $E = \hat{A} - A$ và $e = 0$. Vậy một bộ giải ổn định ngược mất khoảng $\log_{10} \kappa(A)$ trong 16 chữ số thập phân của `float64`, như @fig:man-error-bound đã cho thấy, và sự mất mát này đến từ bài toán, không phải từ bộ giải.

Không phải thuật toán chính xác nào cũng ổn định ngược. Tích ngoài $x y^{\mathsf T}$ được tính với sai số tương đối không quá $u$ ở mỗi phần tử, nhưng ma trận tính được thường có hạng 2 (@exr:nla-outer-product), nên nó không có dạng $\hat{x} \hat{y}^{\mathsf T}$ với bất kỳ cặp vectơ nào.

## QR Householder và phép khử

Hai phép phân tích của A1 hành xử khác nhau. QR Householder (@alg:householder-qr) nhân với các phép phản xạ, vốn trực giao, và một ánh xạ trực giao không khuếch đại sai số theo chuẩn 2.

::: proposition prop:nla-householder-stable (QR Householder là ổn định ngược) {lean="none: mô hình làm tròn là một giả thiết về phần cứng; các chứng minh về tính ổn định ngược nằm trong C3"}
Cho $\hat{R}$ là nhân tử tam giác mà @alg:householder-qr tính được cho một ma trận $A$ cỡ $m \times n$ theo @eq:nla-model. Tồn tại một ma trận trực giao $Q$ với $A + \Delta A = Q \hat{R}$, và mỗi cột thỏa $\lVert \Delta a_j \rVert_2 \le c_{mn} u \lVert a_j \rVert_2$ với $c_{mn}$ là một bội vừa phải của $mn$.
:::

Ta không chứng minh điều này; [@higham2002], Chapter 19, chứng minh nó. Phép khử thì khác, vì các nhân tử của nó có thể lớn. Với chọn trụ một phần, mỗi nhân tử có độ lớn không quá 1, nhưng các phần tử của $U$ vẫn có thể tăng lên. [Hệ số tăng trưởng]{.idx} của phép khử trên $A$ là
$$ \rho_n = \frac{\max_{i, j} \lvert u_{ij} \rvert}{\max_{i, j} \lvert a_{ij} \rvert} , $$
trong đó giá trị lớn nhất ở tử số được lấy trên mọi ma trận trung gian của phép khử. Phân tích sai số của Wilkinson [@wilkinson1961], dưới dạng trong [@higham2002], Chapter 9, cho thấy các nhân tử tính được $\hat{L}$ và $\hat{U}$ thỏa $\hat{L} \hat{U} = PA + \Delta A$ với $\lvert \Delta A \rvert \le \gamma_n \lvert \hat{L} \rvert \lvert \hat{U} \rvert$ theo từng phần tử. Cùng với $\lvert \hat{l}_{ij} \rvert \le 1$, điều này cho $\lvert \Delta a_{ij} \rvert \le \gamma_n \, n \rho_n \max \lvert a_{ij} \rvert$. Vậy phép khử với chọn trụ một phần là ổn định ngược khi $\rho_n$ nhỏ.

::: proposition prop:nla-growth (Hệ số tăng trưởng) {lean="none: chứng minh theo dõi các phần tử qua mỗi bước khử với phép chọn trụ một phần, và nó dài"}
Phép khử với chọn trụ một phần trên một ma trận khả nghịch cỡ $n \times n$ có $\rho_n \le 2^{n - 1}$. Cận này đạt được tại ma trận $W_n$ có 1 trên đường chéo và ở cột cuối, $-1$ dưới đường chéo và 0 ở những chỗ còn lại.
:::

::: proof
Một bước thay $a_{ij}$ bởi $a_{ij} - l_{ik} a_{kj}$ với $\lvert l_{ik} \rvert \le 1$, nên phần tử lớn nhất tăng nhiều nhất gấp đôi. Có $n - 1$ bước. Với $W_n$ không có hàng nào bị đổi chỗ, vì mọi ứng viên cho phần tử trụ đều có độ lớn 1, và bước $k$ nhân đôi phần cột cuối nằm dưới hàng $k$. Vậy cột cuối của $U$ là $(1, 2, 4, \dots, 2^{n - 1})$. @fig:nla-growth-factor so sánh cận này với mức tăng trưởng của các ma trận ngẫu nhiên.
:::

::: figure fig:nla-growth-factor {fig=a2-nla-growth-factor width=0.95}
Hệ số tăng trưởng của phép khử với chọn trụ một phần với $n = 2, \dots, 40$. Ma trận Wilkinson $W_n$ (chấm) đạt $2^{n - 1}$. Với các ma trận ngẫu nhiên có các phần tử độc lập có phân phối chuẩn (vòng tròn, trung bình của 25 ma trận cho mỗi $n$), mức tăng trưởng luôn dưới 10.
:::

Với $n = 60$, cận $2^{59}$ nhân với $u$ lớn hơn 1, nên cận này không hứa hẹn gì cả. @fig:nla-growth-factor cho thấy các ma trận gặp trong thực tế hành xử tốt hơn nhiều. Vì sao tăng trưởng lớn lại hiếm như vậy vẫn chưa được hiểu đầy đủ; [@trefethenbau1997], Lecture 22, bàn về vấn đề này. Các thư viện dùng chọn trụ một phần vì nó rẻ và, trong thực tế, ổn định.

::: check chk:nla-stability
1. Một bộ giải cho $Ax = b$ với $\kappa(A) = 10^{8}$ là ổn định ngược với $c = 10$. Bạn có thể kỳ vọng bao nhiêu chữ số đúng trong `float64`?
2. Thực hiện phép khử với chọn trụ một phần trên $W_3$ và tìm $\rho_3$.
3. Vì sao một ma trận trực giao $Q$ cho $\lVert Q (v + e) - Qv \rVert_2 = \lVert e \rVert_2$?
:::
