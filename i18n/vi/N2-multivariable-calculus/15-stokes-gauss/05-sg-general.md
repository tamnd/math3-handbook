---
title: Các định lý tổng quát và giả thiết của chúng
source: content/N2-multivariable-calculus/15-stokes-gauss/05-sg-general.md
source_hash: "6f2eeb51"
translator: agent
reviewed_by: ""
---

Ta đã chứng minh định lý Gauss cho các khối sơ cấp. Hầu hết các khối mà ta gặp có thể được cắt thành hữu hạn khối sơ cấp, như trong Chương 13 ta đã cắt các miền phẳng thành các miền sơ cấp (@prop:green-pieces). Khi đó định lý đúng cho toàn bộ khối. Mỗi mặt bên trong thuộc về hai mảnh, và hai pháp tuyến hướng ra ngoài tại đó ngược nhau, nên các thông lượng qua các mặt bên trong triệt tiêu nhau. Phần còn lại là thông lượng qua biên của toàn bộ khối.

::: theorem thm:gauss-general (Định lý Gauss, hay định lý divergence) {lean="none: phát biểu dùng các mặt kín ghép từ nhiều mảnh với pháp tuyến hướng ra ngoài, mà thư viện này chưa định nghĩa"}
Cho $E \subseteq \mathbb{R}^3$ là một tập compact có biên $\partial E$ là hợp của hữu hạn mặt kín, mỗi mặt gồm hữu hạn mảnh mặt chính quy, và cho $\partial E$ có pháp tuyến hướng ra ngoài $\mathbf{n}$. Cho $\mathbf{F}$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở chứa $E$. Khi đó
$$ \iint_{\partial E} \mathbf{F} \cdot \mathbf{n} \, dS = \iiint_E \operatorname{div} \mathbf{F} \, dV . $$ {#eq:sg-gauss-general}
:::

Công thức @eq:sg-gauss-general là **định lý divergence**, còn gọi là định lý Gauss. Ta không chứng minh nó ở mức tổng quát như vậy. Nếu $E$ được cắt thành các khối sơ cấp gặp nhau dọc theo các mặt, chứng minh là tổng của @thm:gauss-elementary trên các mảnh. Một chứng minh cho mỗi $E$ của định lý cần hoặc một cách cắt như vậy, có thể khó tìm, hoặc các công cụ của tập G4 Đa tạp. Định lý cũng đúng trong $\mathbb{R}^n$, với một biên có số chiều $n - 1$.

## Các giả thiết

Mỗi giả thiết của định lý đều quan trọng. Ta xem điều gì sai khi thiếu nó.

Thứ nhất, trường phải thuộc lớp $C^1$ trên toàn bộ $E$. Trường nghịch đảo bình phương $\mathbf{E} = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ có độ phân kỳ 0 ở ngoài gốc tọa độ theo @ex:sg-radial. Thông lượng của nó ra khỏi hình cầu bán kính $a$ bằng $4\pi$ theo @ex:surf-inverse-square, không phải 0. Định lý không áp dụng được, vì $\mathbf{E}$ không xác định tại gốc tọa độ, là điểm nằm trong hình cầu. Điều tương tự xảy ra trong mặt phẳng với trường góc của @prop:green-angle-field.

Thứ hai, pháp tuyến phải hướng ra khỏi $E$. Trên một khối có lỗ, pháp tuyến hướng ra ngoài hướng vào trong lỗ ở biên trong. Với [vỏ cầu]{.idx} $E$ nằm giữa các mặt cầu bán kính $a < b$ quanh gốc tọa độ, pháp tuyến hướng ra ngoài là $\mathbf{x}/b$ trên mặt cầu ngoài và $-\mathbf{x}/a$ trên mặt cầu trong. Ở đây trường nghịch đảo bình phương thuộc lớp $C^1$ trên một tập mở chứa $E$, và
$$ \iint_{\partial E} \mathbf{E} \cdot \mathbf{n} \, dS = 4\pi - 4\pi = 0 = \iiint_E 0 \, dV . $$
Định lý đúng, và thông lượng qua mặt cầu ngoài bằng thông lượng qua mặt cầu trong.

Thứ ba, biên phải gồm các mảnh. Nó phải có pháp tuyến hầu khắp nơi, và nó phải định hướng được, để thông lượng được xác định. Biên của một khối luôn định hướng được nhờ pháp tuyến hướng ra ngoài. Các cạnh và các góc, như trên một hình hộp hay một khối trụ, được cho phép: chúng nằm trên các cạnh của các mảnh, và chúng có thể tích không.

::: example ex:sg-shell (Một vỏ cầu)
Cho $E$ là vỏ cầu $1 \le \lVert \mathbf{x} \rVert \le 2$, và cho $\mathbf{F} = \lVert \mathbf{x} \rVert^2 \mathbf{x}$. Khi đó $\operatorname{div} \mathbf{F} = 3\lVert \mathbf{x} \rVert^2 + \nabla(\lVert \mathbf{x} \rVert^2) \cdot \mathbf{x} = 5 \lVert \mathbf{x} \rVert^2$, theo quy tắc tích của @exr:sg-product-rules. Trong tọa độ cầu (@thm:spherical-integral),
$$ \iiint_E 5 \rho^2 \, dV = \int_0^{2\pi} \int_0^\pi \int_1^2 5 \rho^4 \sin\varphi \, d\rho \, d\varphi \, d\theta = 4\pi (2^5 - 1) = 124\pi . $$
Trên mặt cầu ngoài, $\mathbf{F} \cdot \mathbf{n} = 2^3 = 8$, và trên mặt cầu trong, $\mathbf{F} \cdot \mathbf{n} = -1$. Các thông lượng là $8 \cdot 16\pi = 128\pi$ và $-4\pi$, với tổng $124\pi$.
:::

## Định lý Stokes dưới cùng góc nhìn

@thm:stokes-surface có cùng cấu trúc: một mặt được cắt thành các mảnh, với các tích phân đường trên các cạnh bên trong triệt tiêu nhau. Các giả thiết của nó cũng cùng loại. Trường phải thuộc lớp $C^1$ trên mặt. Với trường góc $(-y, x, 0)/(x^2 + y^2)$ quanh trục $z$, hình tròn đơn vị có lưu số $2\pi$ quanh bờ của nó, nhưng rot bằng $\mathbf{0}$ ở ngoài trục. Định lý không áp dụng được, vì trường không xác định tại tâm của hình tròn. Mặt phải định hướng được, và bờ của nó phải mang định hướng cảm sinh.

Hai định lý này và định lý Green còn chung một dạng nữa. Mỗi định lý nói rằng tích phân của một đạo hàm trên một tập bằng một tích phân trên biên của nó, như định lý cơ bản của giải tích nói cho một khoảng:
$$ \int_a^b f'(t) \, dt = f(b) - f(a) . $$
Chương 16 viết tất cả chúng thành một công thức, $\int_M d\omega = \int_{\partial M} \omega$.

::: check chk:sg-general
1. Cho $E$ là khối nằm giữa các mặt cầu bán kính 1 và 3 quanh gốc tọa độ. Tính thông lượng của $\mathbf{F} = (x, y, z)$ ra khỏi $E$ theo hai cách.
2. Thông lượng của $\mathbf{E} = \mathbf{x}/\lVert \mathbf{x} \rVert^3$ ra khỏi hình hộp $[1, 2] \times [-1, 1] \times [-1, 1]$ có bằng 0 không? Vì sao?
:::
