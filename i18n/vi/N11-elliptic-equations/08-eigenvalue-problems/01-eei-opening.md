---
title: "Một cái trống không đều"
source: content/N11-elliptic-equations/08-eigenvalue-problems/01-eei-opening.md
source_hash: "0aa3c20a"
translator: agent
reviewed_by: ""
---

## Khối lượng và sức căng

Một màng trên $U$ có mật độ khối lượng $\rho(x)$ và sức căng $A(x)$ tại điểm $x$. Nó dao động với một tần số duy nhất nếu độ cao của nó là $u(x) \cos \omega t$. Khi đó phương trình chuyển động cho ta
$$ -\operatorname{div}(A \nabla u) = \lambda \rho u \ \text{ trong } U , \qquad u = 0 \ \text{ trên } \partial U , \qquad \lambda = \omega^2 . $$ {#eq:eei-drum}
Nếu ta dán hai vật liệu lại với nhau, $A$ và $\rho$ có bước nhảy. Ta giả sử chúng bị chặn và đo được, như trong Chương 3.

Với $A = I$ và $\rho = 1$, đây là bài toán của N9, Chương 7. Ở đó các trị riêng lập thành một dãy tiến tới $\infty$, các hàm riêng đầy đủ, và một miền lớn hơn có các âm trầm hơn. Những điều nào trong số này cần đến toán tử Laplace?

::: example ex:eei-string (Một sợi dây có một nửa nặng)
Lấy $U = (0, 1)$, $A = 1$, và lấy $\rho = 1$ trên $(0, \frac12)$, $\rho = 4$ trên $(\frac12, 1)$. Với $\lambda = \omega^2$, một nghiệm là một bội của $\sin \omega x$ ở bên trái và của $\sin 2\omega(1 - x)$ ở bên phải. Tại $x = \frac12$, hàm và đạo hàm của nó liên tục. Đặt $s = \frac\omega2$. Ta chia điều kiện về độ dốc cho điều kiện về giá trị:
$$ \cot s = -2 \cot 2s = -\frac{\cot^2 s - 1}{\cot s} , \qquad \text{nên} \quad \tan^2 s = 2 . $$ {#eq:eei-string}
Nếu cả hai hàm sin đều bằng $0$ tại điểm giữa thì $s$ là một bội của $\pi$, và trường hợp này cũng cho ta một nghiệm. Vậy $\omega = 2s$ với $s = 0.9553$, $\pi - 0.9553$, $\pi$ và cứ thế tiếp tục. Khi đó
$$ \lambda_1 = 3.6505 , \qquad \lambda_2 = 19.119 , \qquad \lambda_3 = 39.478 . $$
Các sợi dây đều với mật độ $1$ và $4$ có $\lambda_1 = \pi^2 = 9.870$ và $\frac{\pi^2}{4} = 2.467$. Giá trị của sợi dây được dán nằm giữa hai số này. Nó thấp hơn $\frac{\pi^2}{2.5} = 3.948$, giá trị của một sợi dây có cùng khối lượng nhưng được trải đều.
:::

Vậy danh sách vẫn có, các con số nằm trong khoảng ta chờ đợi, nhưng vị trí của khối lượng cũng quan trọng. Khối lượng ở gần một đầu mút chuyển động ít và ảnh hưởng ít. @fig:eei-opening cho thấy cùng hiệu ứng đó ở một cái trống hình vuông, với $\lambda_1 = 6.888$.

@sec:eei-symmetric cho thấy tính đối xứng và tính compact là đủ để có danh sách. @sec:eei-principal giữ lại trị riêng thứ nhất khi không có tính đối xứng, và @sec:eei-ground-state tìm cái thay thế thương Rayleigh khi phương trình không tuyến tính.

::: check chk:eei-opening
1. Trong @ex:eei-string, lấy $\rho = 4$ ở bên trái và $\rho = 1$ ở bên phải. Các trị riêng thay đổi thế nào?
2. Một khối lượng $M$ đặt trên một khoảng nhỏ của sợi dây ở gần $x = \frac12$, hoặc ở gần $x = 0$. Trường hợp nào làm $\lambda_1$ giảm nhiều hơn?
3. Hãy chứng tỏ rằng $\lambda > 0$ với mỗi trị riêng của @eq:eei-drum.
:::
