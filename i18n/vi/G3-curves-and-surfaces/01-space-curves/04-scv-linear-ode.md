---
title: Phương trình vi phân tuyến tính
source: content/G3-curves-and-surfaces/01-space-curves/04-scv-linear-ode.md
source_hash: "c52f3ff6"
translator: agent
reviewed_by: ""
---

Các phương trình Frenet cho biết hệ khung thay đổi thế nào khi $\kappa$ và $\tau$ đã biết. Để dựng một đường cong từ $\kappa$ và $\tau$ cho trước, ta phải giải chúng để tìm hệ khung. Chúng tạo thành một hệ tuyến tính gồm chín phương trình, mỗi phương trình cho một tọa độ của $\mathbf{T}$, $\mathbf{N}$ và $\mathbf{B}$. Cuốn N1 đã chứng minh sự tồn tại và duy nhất nghiệm cho một phương trình $y' = f(x, y)$ trên một khoảng ngắn (@thm:picard-lindelof). Với một hệ tuyến tính, cùng phương pháp đó cho nhiều hơn: một nghiệm trên toàn bộ khoảng mà trên đó các hệ số được xác định. Mục này chứng minh điều đó.

## Vectơ và ma trận của các hàm số

Một hàm số $X : [a, b] \to \mathbb{R}^n$ là liên tục, khả vi hay khả tích khi mỗi tọa độ của nó như vậy, và đạo hàm cùng tích phân của nó được lấy theo từng tọa độ. Ta cần hai sự kiện về độ dài. Thứ nhất, với một $\mathbf{f}$ liên tục trên $[a, b]$,
$$ \Big\lVert \int_a^b \mathbf{f}(u)\,du \Big\rVert \le \int_a^b \lVert \mathbf{f}(u) \rVert\,du . $$ {#eq:scv-integral-norm}
Để thấy điều này, cho $\mathbf{w}$ là tích phân ở vế trái. Khi đó $\lVert \mathbf{w} \rVert^2 = \int_a^b \mathbf{f}(u) \cdot \mathbf{w}\,du \le \lVert \mathbf{w} \rVert \int_a^b \lVert \mathbf{f}(u) \rVert\,du$ theo bất đẳng thức Cauchy-Schwarz, và ta chia cho $\lVert \mathbf{w} \rVert$ nếu nó khác $0$. Thứ hai, với một ma trận $A = (a_{ij})$, đặt $\lVert A \rVert = (\sum_{i,j} a_{ij}^2)^{1/2}$. Bất đẳng thức Cauchy-Schwarz, áp dụng cho từng hàng, cho $\lVert A\mathbf{x} \rVert \le \lVert A \rVert\,\lVert \mathbf{x} \rVert$.

## Tồn tại và duy nhất

::: theorem thm:scv-linear-ode (Hệ tuyến tính)
Cho $A : [a, b] \to \mathbb{R}^{n \times n}$ và $\mathbf{c} : [a, b] \to \mathbb{R}^n$ liên tục, cho $s_0 \in [a, b]$ và $X_0 \in \mathbb{R}^n$. Khi đó có đúng một hàm khả vi $X : [a, b] \to \mathbb{R}^n$ với
$$ X'(s) = A(s)X(s) + \mathbf{c}(s) \quad\text{với mọi } s \in [a, b] , \qquad X(s_0) = X_0 . $$ {#eq:scv-linear-system}
Nghiệm thuộc lớp $C^1$, và nếu $A$ và $\mathbf{c}$ thuộc lớp $C^k$ thì $X$ thuộc lớp $C^{k+1}$.
:::

::: proof
*Bước 1: dạng tích phân.* Một $X$ liên tục là nghiệm của @eq:scv-linear-system khi và chỉ khi
$$ X(s) = X_0 + \int_{s_0}^s \big(A(u)X(u) + \mathbf{c}(u)\big)\,du \quad\text{với mọi } s \in [a, b] . $$ {#eq:scv-integral-form}
Nếu $X$ là nghiệm của hệ thì $X'$ liên tục và ta lấy tích phân nó theo @thm:ftc-second. Nếu $X$ thỏa mãn @eq:scv-integral-form thì hàm dưới dấu tích phân liên tục, nên $X$ khả vi với $X' = AX + \mathbf{c}$ theo @thm:ftc-first, và $X(s_0) = X_0$.

*Bước 2: các phép lặp.* Đặt $X_0(s) = X_0$ với mọi $s$, và
$$ X_{k+1}(s) = X_0 + \int_{s_0}^s \big(A(u)X_k(u) + \mathbf{c}(u)\big)\,du . $$
Mỗi $X_k$ liên tục trên $[a, b]$, theo quy nạp. Cho $M$ là giá trị lớn nhất của $\lVert A(s) \rVert$ trên $[a, b]$ và $C$ là giá trị lớn nhất của $\lVert X_1(s) - X_0(s) \rVert$.

*Bước 3: các hiệu co lại.* Ta chứng minh bằng quy nạp theo $k$ rằng với mọi $s \in [a, b]$,
$$ \lVert X_{k+1}(s) - X_k(s) \rVert \le C\,\frac{M^k |s - s_0|^k}{k!} . $$ {#eq:scv-picard-bound}
Với $k = 0$ đây là định nghĩa của $C$. Nếu nó đúng với $k - 1$ thì $X_{k+1}(s) - X_k(s) = \int_{s_0}^s A(u)\big(X_k(u) - X_{k-1}(u)\big)\,du$, và theo @eq:scv-integral-norm, với $s \ge s_0$,
$$ \lVert X_{k+1}(s) - X_k(s) \rVert \le \int_{s_0}^s M \cdot C\,\frac{M^{k-1}(u - s_0)^{k-1}}{(k-1)!}\,du = C\,\frac{M^k (s - s_0)^k}{k!} . $$
Trường hợp $s < s_0$ cũng vậy, với các cận tích phân đổi chỗ cho nhau.

*Bước 4: các phép lặp hội tụ.* Theo @eq:scv-picard-bound, mỗi tọa độ của $X_{k+1} - X_k$ có độ lớn không quá $C(M(b - a))^k/k!$ trên $[a, b]$, và các số này tạo thành một chuỗi hội tụ, với tổng $Ce^{M(b - a)}$. Theo tiêu chuẩn M của Weierstrass (@thm:weierstrass-m-test), các tổng $X_k = X_0 + \sum_{j<k}(X_{j+1} - X_j)$ hội tụ đều trên $[a, b]$ đến một hàm liên tục $X$.

*Bước 5: giới hạn là một nghiệm.* Vì $\lVert A(X_k - X) \rVert \le M \lVert X_k - X \rVert$, các hàm dưới dấu tích phân $AX_k + \mathbf{c}$ hội tụ đều đến $AX + \mathbf{c}$. Theo @thm:uniform-limit-integral ta có thể chuyển qua giới hạn dưới dấu tích phân trong định nghĩa của $X_{k+1}$, và $X$ thỏa mãn @eq:scv-integral-form. Theo Bước 1, nó là nghiệm của hệ.

*Bước 6: tính duy nhất.* Cho $Y$ là một nghiệm thứ hai và $D$ là giá trị lớn nhất của $\lVert X(s) - Y(s) \rVert$. Cả hai thỏa mãn @eq:scv-integral-form, nên $X - Y = \int_{s_0}^s A(X - Y)$. Phép quy nạp của Bước 3 cho $\lVert X(s) - Y(s) \rVert \le D M^k|s - s_0|^k/k!$ với mọi $k$, và vế phải dần tới $0$. Vậy $X = Y$.

*Bước 7: độ trơn.* $X' = AX + \mathbf{c}$ liên tục. Nếu $A$ và $\mathbf{c}$ thuộc lớp $C^k$ và $X$ thuộc lớp $C^j$ với $j \le k$ thì $AX + \mathbf{c}$ thuộc lớp $C^j$, nên $X$ thuộc lớp $C^{j+1}$. Bắt đầu từ $j = 1$, ta đi tới $j = k + 1$.
:::

Cùng định lý đó đúng với một ẩn là ma trận, như trong $F' = K(s)F$ với $F(s) \in \mathbb{R}^{3 \times 3}$. Ta đọc $F$ như một vectơ gồm chín số, và các tích $K F$ tuyến tính theo nó. Đó là cách mục tiếp theo dùng định lý.

Hai đặc điểm phân biệt trường hợp tuyến tính với trường hợp tổng quát. Nghiệm tồn tại trên toàn bộ khoảng $[a, b]$, dù dài đến đâu, vì chặn @eq:scv-picard-bound không dùng hộp nào quanh $X_0$. Và hằng số $M$ chặn $A$, trong khi N1 cần một hằng số Lipschitz của vế phải; với một vế phải tuyến tính, hai thứ này là một.

::: example ex:scv-picard-exponential (Các phép lặp với một ma trận hằng)
Cho $A$ là một ma trận hằng, $\mathbf{c} = \mathbf{0}$ và $s_0 = 0$. Khi đó $X_1(s) = X_0 + sAX_0$, $X_2(s) = X_0 + sAX_0 + \frac{s^2}{2}A^2X_0$, và theo quy nạp
$$ X_k(s) = \Big(I + sA + \frac{s^2A^2}{2!} + \dots + \frac{s^kA^k}{k!}\Big)X_0 . $$
Đây là các tổng riêng của chuỗi của [[matrix-exponential|hàm mũ ma trận]] (@def:matrix-exponential), và nghiệm là $X(s) = e^{sA}X_0$. Với $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $X_0 = (1, 0)$, nghiệm là $(\cos s, \sin s)$, đường tròn đơn vị được chạy với tốc độ đơn vị.
:::

## Định lý tổng quát

Với một vế phải không tuyến tính, nghiệm có thể dừng lại trước khi đến cuối khoảng: nghiệm $y = 1/(1 - x)$ của $y' = y^2$, $y(0) = 1$, dần tới vô cực khi $x \to 1$. Định lý tổng quát mang tính địa phương.

::: theorem thm:scv-picard-lindelof (Định lý Picard và Lindelöf cho hệ)
Cho $U \subseteq \mathbb{R}^n$ mở, $J$ là một khoảng mở và $\mathbf{f} : J \times U \to \mathbb{R}^n$ liên tục, với $\lVert \mathbf{f}(s, \mathbf{x}) - \mathbf{f}(s, \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với mọi $s \in J$ và $\mathbf{x}, \mathbf{y} \in U$. Với mỗi $s_0 \in J$ và $X_0 \in U$, có một khoảng $[s_0 - h, s_0 + h]$ với $h > 0$ trên đó $X' = \mathbf{f}(s, X)$, $X(s_0) = X_0$ có đúng một nghiệm. Nếu $\mathbf{f}$ thuộc lớp $C^k$ với $k \ge 1$ thì nghiệm là một hàm lớp $C^k$ theo $s$, $s_0$ và $X_0$ cùng lúc.
:::

::: lean thm:scv-picard-lindelof
:::

Phần thứ nhất có chứng minh của @thm:picard-lindelof, với độ dài của vectơ thay cho giá trị tuyệt đối, và các chặn của Bước 3 ở trên. Phần thứ hai, sự phụ thuộc trơn vào các giá trị ban đầu, cần nhiều công sức hơn; cuốn N4 chứng minh nó. Cuốn sách này dùng định lý trong Chương 8, nơi các đường trắc địa là nghiệm của một hệ không tuyến tính, và sự phụ thuộc trơn làm cho ánh xạ mũ trơn. Trong Mathlib, giả thiết của định lý là cấu trúc `IsPicardLindelof`.

::: check chk:scv-linear-ode
1. Tính ba phép lặp Picard đầu tiên cho $y' = 2sy$, $y(0) = 1$, và đoán nghiệm.
2. Vì sao hệ $X' = A(s)X$, $X(s_0) = \mathbf{0}$ chỉ có nghiệm $X = \mathbf{0}$?
3. Cho $X$ và $Y$ là nghiệm của $X' = A(s)X$. Chứng tỏ rằng nếu $X(s_1) = Y(s_1)$ với một $s_1 \in [a, b]$ thì $X = Y$ trên $[a, b]$.
:::
