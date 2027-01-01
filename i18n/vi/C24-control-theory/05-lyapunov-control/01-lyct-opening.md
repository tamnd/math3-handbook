---
title: Một động cơ quá yếu
source: content/C24-control-theory/05-lyapunov-control/01-lyct-opening.md
source_hash: "9e7adfe5"
translator: agent
reviewed_by: ""
---

Một thanh treo trên một khớp quay gắn với một chiếc xe, như cây chổi của Mục 4.1, và điều khiển là gia tốc $u$ của chiếc xe. Trong hệ đơn vị với $g / \ell = 1$, góc $\theta$ của thanh so với vị trí thẳng đứng hướng lên thỏa mãn
$$ \theta'' = \sin \theta - u \cos \theta . $$ {#eq:lyct-pendulum}
Thanh treo đứng yên ở đáy, tại $\theta = \pi$. Động cơ của chiếc xe yếu: nó chỉ cho $|u| \le 0.2$. Động cơ có thể nâng thanh lên tới đỉnh và giữ thanh ở đó không? Mục 4.7 đã cho luật điều khiển $u = 2 \theta + 2 \theta'$, luật này giữ thanh gần đỉnh. Ở đáy luật điều khiển này đòi $u = 2\pi$, lớn hơn nhiều so với những gì động cơ cho được.

## Một lực đẩy hằng

Ý tưởng đầu tiên là đẩy mạnh theo một hướng. Ý tưởng này thất bại với mọi hằng số, không chỉ với các hằng số nhỏ.

::: proposition prop:lyct-constant (Một lực đẩy hằng không nâng được thanh) {lean="none: một phép tính một dòng với một đạo hàm; chưa có kế hoạch gắn với Lean"}
Cho $u$ là một hằng số thực, và cho $\theta$ là một nghiệm của @eq:lyct-pendulum trên một khoảng $J \ni 0$ với $\theta(0) = \pi$ và $\theta'(0) = 0$. Khi đó $\cos \theta(t) \ne 1$ với mọi $t \in J$. Vậy thanh không bao giờ tới vị trí thẳng đứng hướng lên, kể cả với một tốc độ khác $0$.
:::

::: proof
Đặt $H = \frac12 \theta'^2 + \cos \theta + u \sin \theta$. Dọc theo nghiệm, theo @eq:lyct-pendulum,
$$ H' = \theta' \theta'' - \theta' \sin \theta + u \theta' \cos \theta = \theta' (\sin \theta - u \cos \theta) - \theta' \sin \theta + u \theta' \cos \theta = 0 . $$
Vậy $H$ là hằng, và giá trị của nó tại $t = 0$ là $0 + \cos \pi + u \sin \pi = -1$. Tại một thời điểm có $\cos \theta = 1$ ta có $\sin \theta = 0$, nên $H = \frac12 \theta'^2 + 1 \ge 1$. Giá trị này không phải là $-1$.
:::

Một lực đẩy hằng chỉ dời điểm cân bằng của thanh. Thanh đu quanh điểm mới và trở lại điểm xuất phát.

## Năng lượng

Đặt
$$ E = \tfrac12 \theta'^2 + \cos \theta - 1 . $$ {#eq:lyct-energy}
Đây là năng lượng của thanh tự do ($u = 0$), được dịch đi sao cho $E = -2$ ở trạng thái đứng yên ở đáy và $E = 0$ ở trạng thái đứng yên ở đỉnh. Dọc theo một nghiệm của @eq:lyct-pendulum,
$$ E' = \theta' \theta'' - \theta' \sin \theta = -u \, \theta' \cos \theta . $$ {#eq:lyct-energy-rate}
Một đứa trẻ trên xích đu biết phải làm gì với công thức này: đẩy theo đúng hướng ở mỗi lần đi qua. Nếu $E < 0$ và ta chọn $u$ cùng dấu với $-\theta' \cos \theta$, thì $E$ tăng. Luật điều khiển
$$ u = k E \theta' \cos \theta \qquad (k > 0) $$ {#eq:lyct-swing-law}
cho $E' = -k E (\theta' \cos \theta)^2$. Đại lượng này $\ge 0$ khi $E < 0$, và bằng $0$ khi $E = 0$. Thừa số $E$ dừng việc bơm năng lượng ở đúng mức.

::: example ex:lyct-swings
Động cơ yếu cần bao nhiêu lần đu? Theo @eq:lyct-energy-rate và $|u| \le 0.2$,
$$ |E(t_1) - E(t_0)| \le \int_{t_0}^{t_1} 0.2 \, |\theta'(t)| \, dt . $$
Tích phân của $|\theta'|$ là tổng góc mà thanh quay qua. Năng lượng phải tăng từ $-2$ lên $0$, nên thanh phải quay qua ít nhất $2 / 0.2 = 10$ radian. Khi $E < 0$ ta có $\cos \theta < 1$ theo @eq:lyct-energy, nên thanh không thể đi qua đỉnh, và $\theta$ nằm trong khoảng $(0, 2\pi)$. Một lần đu từ bên này sang bên kia quay qua ít hơn $2\pi \approx 6.28$ radian. Vậy thanh phải đu ít nhất hai lần trước khi $E$ tới $0$.
:::

## Một luật điều khiển đẩy quá lâu

Bỏ thừa số $E$ và lấy $u = -k \theta' \cos \theta$ với $k > 0$. Khi đó $E' = k (\theta' \cos \theta)^2 \ge 0$, nên năng lượng không bao giờ giảm. Giả sử $E(t_0) = 0$ tại một thời điểm $t_0$ nào đó với $\theta'(t_0) \cos \theta(t_0) \ne 0$. Khi đó $E'(t_0) > 0$, nên $E(t) > 0$ với mọi $t > t_0$, vì $E$ không giảm. Trạng thái đứng yên ở đỉnh có $E = 0$. Vậy sau $t_0$ nghiệm không bao giờ tới trạng thái đứng yên ở đỉnh. Nghiệm cũng không hội tụ về trạng thái đó: một giới hạn sẽ có $E = 0$, nhưng $E(t) \ge E(t_0 + 1) > 0$ với $t \ge t_0 + 1$. Thanh quay vòng hết lần này đến lần khác. Luật điều khiển phải dừng việc bơm năng lượng ở đúng mức.

## Các câu hỏi của chương này

Luật điều khiển @eq:lyct-swing-law là một hàm duy nhất của trạng thái, và nó đến từ một hàm duy nhất $E$ mà ta muốn đưa về một giá trị. Một hàm của trạng thái có luôn cho động cơ biết phải làm gì không? Mục 5.2 hỏi khi nào một hàm Lyapunov của N4 chứng minh được sự hội tụ từ mọi điểm xuất phát, không chỉ từ các điểm xuất phát gần điểm cân bằng. Mục 5.3 chỉ ra rằng một hàm Lyapunov tồn tại khi phần tuyến tính ổn định, và hàm đó đo được vòng kín chịu được bao nhiêu sai số của mô hình. Mục 5.4 cho một đầu vào tác động lên hệ. Mục 5.5 dựng một luật điều khiển từ một hàm $V$ đòi hỏi một điều khiển, và Mục 5.6 dựng các hàm như vậy từng bước một, với quá trình đưa con lắc lên làm ví dụ. Mục 5.7 chỉ ra rằng có những hệ hoàn toàn không có luật điều khiển liên tục nào làm ổn định. Mục 5.8 đòi hỏi một tập mà trạng thái không bao giờ được rời khỏi.

::: check chk:lyct-opening
1. Kiểm tra @eq:lyct-energy-rate từ @eq:lyct-pendulum và @eq:lyct-energy.
2. Tìm $E$ ở trạng thái đứng yên ở đáy, ở trạng thái đứng yên ở đỉnh, và ở đáy với tốc độ $\theta' = 2$. Trạng thái cuối cùng có gì đặc biệt?
3. Cho $u = 0.2$ là hằng và xuất phát từ trạng thái đứng yên ở đáy. Tìm góc $\theta_* \in (0, 2\pi)$ của điểm cân bằng mới, tại đó $\sin \theta = 0.2 \cos \theta$ và thanh treo dưới khớp quay.
:::
