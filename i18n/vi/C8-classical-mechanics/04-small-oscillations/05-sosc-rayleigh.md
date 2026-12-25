---
title: "Nguyên lý Rayleigh"
source: content/C8-classical-mechanics/04-small-oscillations/05-sosc-rayleigh.md
source_hash: "41557d65"
translator: agent
reviewed_by: ""
---

Các tần số của một cây cầu thay đổi thế nào khi một thanh dầm được làm cứng hơn, hoặc khi một điểm bị giữ cố định? Các tần số là các giá trị cực trị của một hàm, và điều này cho câu trả lời.

## Các tần số như các giá trị cực trị

Với một cột $x \ne 0$ đặt
$$ R(x) = \frac{U_2(x)}{T_2(x)} = \frac{x \cdot U_0x}{x \cdot T_0x} . $$ {#eq:sosc-quotient}
Với $T_0 = I$ đây là [[rayleigh-quotient|thương Rayleigh]] của A1. Nếu $s$ là hình dạng của một dao động chuẩn, thì $R(s) = \lambda = \nu^2$. Gradient là
$$ \nabla R(x) = \frac{2}{x \cdot T_0x}\bigl( U_0x - R(x)\,T_0x \bigr) . $$ {#eq:sosc-stationary}
Vậy $R$ dừng tại $x$ khi và chỉ khi $x$ thỏa mãn $U_0x = \lambda T_0x$ với $\lambda = R(x)$. Đây là nguyên lý Rayleigh: các hình dạng của các dao động chuẩn là các điểm dừng của $R$.

::: proposition prop:sosc-minmax (Các tần số bình phương như các giá trị min-max)
Cho $\lambda_1 \le \dots \le \lambda_n$ và $s_1, \dots, s_n$ như trong @thm:sosc-normal-modes. Với $k = 1, \dots, n$,
$$ \lambda_k = \min_{\dim S = k}\ \max_{x \in S, \, x \ne 0} R(x) = \max_{\dim S = n - k + 1}\ \min_{x \in S, \, x \ne 0} R(x) , $$ {#eq:sosc-minmax}
trong đó $S$ chạy qua các không gian con của $\mathbb{R}^n$ có số chiều đã cho. Nói riêng $\lambda_1 = \min R$ và $\lambda_n = \max R$.
:::

::: proof
Với $x = \sum_i y_is_i$ ta có $R(x) = \sum_i\lambda_iy_i^2 \big/ \sum_iy_i^2$ theo @eq:sosc-diagonal, một trung bình của các $\lambda_i$ với các trọng số $y_i^2$. Cho $S_k$ là bao tuyến tính của $s_1, \dots, s_k$, và cho $S_k'$ là bao tuyến tính của $s_k, \dots, s_n$. Trên $S_k$ giá trị lớn nhất của $R$ là $\lambda_k$, và trên $S_k'$ giá trị nhỏ nhất là $\lambda_k$.

Cho $\dim S = k$. Khi đó $\dim S + \dim S_k' = n + 1$, nên $S$ và $S_k'$ có một vectơ chung $x \ne 0$. Với nó $R(x) \ge \lambda_k$. Vậy giá trị lớn nhất của $R$ trên $S$ ít nhất bằng $\lambda_k$, với dấu bằng khi $S = S_k$. Với công thức thứ hai, cho $\dim S = n - k + 1$. Khi đó $S$ và $S_k$ có một vectơ chung $x \ne 0$, và $R(x) \le \lambda_k$. Vậy giá trị nhỏ nhất trên $S$ nhiều nhất bằng $\lambda_k$, với dấu bằng khi $S = S_k'$.
:::

::: lean prop:sosc-minmax
:::

Với $T_0 = I$ câu cuối là @thm:rayleigh, và @eq:sosc-minmax là dạng thực của định lý Courant và Fischer (@thm:man-courant-fischer).

Một hình dạng thử $x$ cho một cận: $\lambda_1 \le R(x)$. Cận này tốt ngay cả với một phỏng đoán thô: tại $x = s_1$ gradient bằng $0$, nên một sai số cỡ $\varepsilon$ trong hình dạng chỉ thay đổi $R$ một bội của $\varepsilon^2$.

::: example ex:sosc-trial (Tần số thấp nhất của chuỗi từ một phỏng đoán)
Với chuỗi năm khối lượng có $k = m = 1$, lấy parabol $x_i = i(6 - i)$, tức là $x = (5, 8, 9, 8, 5)$. Các hiệu của các phần tử kề nhau, với các bức tường tại $0$, là $5, 3, 1, -1, -3, -5$. Vậy $R(x) = \frac{70}{259}$, tổng các bình phương của các hiệu chia cho tổng các bình phương của các phần tử, và $\sqrt{R(x)} = 0.519875$. Giá trị đúng là $\nu_1 = 0.517638$, thấp hơn chưa đến nửa phần trăm.
:::

## Các hệ cứng hơn và nặng hơn

::: proposition prop:sosc-stiffer (Các hệ cứng hơn và nặng hơn)
Cho $\lambda_k$ là các nghiệm ứng với $(T_0, U_0)$.

1. Nếu $U_0' - U_0$ nửa xác định dương, thì các nghiệm $\lambda_k'$ ứng với $(T_0, U_0')$ thỏa mãn $\lambda_k' \ge \lambda_k$ với mọi $k$.
2. Nếu $T_0' - T_0$ và $U_0$ nửa xác định dương, thì các nghiệm $\lambda_k'$ ứng với $(T_0', U_0)$ thỏa mãn $\lambda_k' \le \lambda_k$ với mọi $k$.
:::

::: lean prop:sosc-stiffer
:::

Vậy thêm độ cứng không bao giờ hạ một tần số, và thêm khối lượng không bao giờ nâng một tần số. Chứng minh là @exr:sosc-stiffer. Trong phần 2 điều kiện về $U_0$ là cần thiết: nếu $U_0$ xác định âm, thì các $\lambda_k$ âm, và thêm khối lượng có thể đưa chúng lại gần $0$, tức là lên trên.

## Một ràng buộc

Bây giờ giữ một điểm của hệ, hoặc nối hai điểm bằng một thanh. Một ràng buộc holonom qua $p$ có phần bậc nhất $c \cdot q = 0$ với một cột $c \ne 0$. Hệ bị ràng buộc lại là một hệ tự nhiên, trên một đa tạp có số chiều nhỏ hơn một. Các phần bậc hai của nó tại $p$ là các dạng $T_2$ và $U_2$, hạn chế lên siêu phẳng $H = \{ q : c \cdot q = 0 \}$. Với $U$ điều này dùng việc $p$ là một điểm tới hạn: khi đó các số hạng bậc hai của ràng buộc không có vai trò gì.

::: proposition prop:sosc-interlace (Một ràng buộc)
Cho $n \ge 2$, và cho $\lambda_1' \le \dots \le \lambda_{n-1}'$ là các nghiệm ứng với các hạn chế của $T_2$ và $U_2$ lên một siêu phẳng $H$. Khi đó
$$ \lambda_1 \le \lambda_1' \le \lambda_2 \le \lambda_2' \le \dots \le \lambda_{n-1}' \le \lambda_n . $$ {#eq:sosc-interlace}
Mỗi hình dạng $s_k$ nằm trong $H$ cũng là hình dạng của một dao động chuẩn của hệ bị ràng buộc, với cùng $\lambda_k$.
:::

::: lean prop:sosc-interlace
:::

Bạn chứng minh điều này trong @exr:sosc-interlace bằng @prop:sosc-minmax. Các tần số mới nằm giữa các tần số cũ, nhưng không phải lúc nào cũng ngặt. Nếu $\lambda_k = \lambda_{k+1}$ là một nghiệm bội, thì $\lambda_k' = \lambda_k$ với mọi ràng buộc. Và nếu một dao động chuẩn đã thỏa mãn ràng buộc, thì ràng buộc không làm gì nó.

::: example ex:sosc-interlace (Giữ một khối lượng của một chuỗi)
Lấy chuỗi năm khối lượng với $k/m = 1$ và giữ khối lượng thứ nhất. Còn lại một chuỗi bốn khối lượng có hai đầu cố định, với các tần số $0.618034$, $1.175571$, $1.618034$ và $1.902113$. Chúng tách năm số của @ex:sosc-chain-five.

Bây giờ thay vào đó giữ khối lượng ở giữa. Còn lại hai chuỗi hai khối lượng, mỗi chuỗi có các tần số $1$ và $\sqrt3$. Vậy bốn tần số là $1, 1, \sqrt3, \sqrt3$. Các dao động chuẩn $2$ và $4$ của chuỗi đầy đủ có khối lượng ở giữa đứng yên, nên chúng thỏa mãn ràng buộc và ở lại. @fig:sosc-interlace cho thấy cả hai trường hợp.
:::

::: figure fig:sosc-interlace {fig=c8-sosc-interlace width=0.95}
Các tần số của chuỗi năm khối lượng (hàng giữa), khi giữ khối lượng đầu (hàng trên) và khi giữ khối lượng ở giữa (hàng dưới). Một chấm có vòng thay cho hai tần số bằng nhau. Các đường nét đứt đánh dấu các tần số của chuỗi đầy đủ.
:::

::: check chk:sosc-rayleigh
1. Dùng hình dạng thử $(1, 1)$ cho con lắc kép. Bạn được cận nào cho $\nu_1$?
2. Một chuỗi có hai đầu cố định được thêm một lò xo nữa giữa hai khối lượng của nó. Điều gì xảy ra với các tần số của nó?
3. Giữ khối lượng thứ nhất của phân tử trong @ex:sosc-co2. Những số nào trong các số $0, 1, \frac{11}{3}$ có thể còn lại?
:::
