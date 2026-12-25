---
title: "Khi giá trị lớn nhất nằm trên biên"
source: content/N11-elliptic-equations/05-maximum-principles/01-emx-opening.md
source_hash: "6ff8bb7b"
translator: agent
reviewed_by: ""
---

## Đạo hàm cấp hai tại một điểm cực đại

Cho $u$ thuộc lớp $C^2$ trên một tập mở, và giả sử nó có một cực đại địa phương tại điểm $x_0$. Khi đó $\nabla u(x_0) = 0$, và mỗi đạo hàm cấp hai $\partial_{ii} u(x_0)$ không vượt quá $0$. Vậy $-\Delta u(x_0) \ge 0$. Nếu $-\Delta u < 0$ trong toàn bộ $U$, thì không có điểm nào như vậy. Đó là toàn bộ ý tưởng của chương này. Số hạng trôi không làm hỏng ý tưởng đó, vì $b \cdot \nabla u = 0$ tại $x_0$. Số hạng $cu$ thì có.

Tại một điểm cực đại bên trong với giá trị $u(x_0) = M$ ta có
$$ -\Delta u(x_0) + b \cdot \nabla u(x_0) + c \, u(x_0) \ge c M . $$ {#eq:emx-at-maximum}
Nếu $c \ge 0$ và $M \ge 0$, thì vế phải không âm. Vậy một toán tử với $c \ge 0$ không thể có cực đại dương ở bên trong tại nơi $Lu < 0$. Nếu $c < 0$, ta không biết thêm gì.

::: example ex:emx-sine (Nhiệt sinh ra nhiệt)
Trên $U = (0, \pi)$ xét phương trình $-u'' - u = 0$. Hàm $u = \sin x$ là một nghiệm, với $u = 0$ tại hai đầu và giá trị lớn nhất $1$ ở chính giữa. Vậy với $c = -1$, các giá trị biên không chặn được nghiệm. Chúng thậm chí không xác định nghiệm: $s \sin x$ là một nghiệm với mỗi $s \in \mathbb{R}$.

Với $c = +1$, các nghiệm của $-u'' + u = 0$ là các tổ hợp tuyến tính của $e^x$ và $e^{-x}$. Một hàm như vậy với $u'(x_0) = 0$ và $u(x_0) = M > 0$ là $M \cosh(x - x_0)$, và $x_0$ là điểm cực tiểu của nó.
:::

Các dấu có ý nghĩa gì? Nhiệt độ ở trạng thái dừng thỏa mãn $-\Delta u + cu = f$. Với $c > 0$, vật thể mất nhiệt ra bên ngoài theo tỉ lệ với $u$: một tấm mỏng trong không khí lạnh. Với $c < 0$, nó sinh nhiệt theo tỉ lệ với $u$: một đống phân ủ, hay một phản ứng hóa học diễn ra nhanh hơn khi ấm. Khi đó sự khuếch tán tới các bức tường phải mang nhiệt đi. Trong một vật thể mỏng, nó làm được, còn trong một vật thể dày thì không. Với $-u'' - \mu u$ trên $(0, 1)$, ngưỡng là $\mu = \pi^2$ (@ex:emx-threshold), và điều này giải thích @fig:emx-opening.

## Kế hoạch

N9 đã dùng trung bình trên các mặt cầu, và một toán tử tổng quát không có các trung bình như vậy. Ta cần các hàm so sánh. Trong N9, phương pháp Perron cho sự tồn tại của các hàm điều hòa. @sec:emx-iteration cho sự tồn tại nghiệm của các phương trình phi tuyến, và @sec:emx-computing tính các nghiệm đó trên máy tính.

::: check chk:emx-opening
1. Cho $u$ thuộc lớp $C^2$ với một cực tiểu địa phương tại $x_0 \in U$. Khi đó @eq:emx-at-maximum trở thành gì?
2. Cho $-u'' + 5u' = -1$ trên $(0, 1)$. Hàm $u$ có thể có cực đại ở bên trong không?
3. Hãy tìm một nghiệm của $-\Delta u - 2u = 0$ trong hình vuông $(0, \pi)^2$ bằng $0$ trên biên và dương ở bên trong.
:::
