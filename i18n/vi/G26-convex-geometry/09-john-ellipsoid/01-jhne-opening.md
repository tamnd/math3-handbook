---
title: "Một hình elip trong một tam giác"
source: content/G26-convex-geometry/09-john-ellipsoid/01-jhne-opening.md
source_hash: "b4a64064"
translator: agent
reviewed_by: ""
---

Trong chương này $B$ là hình cầu đơn vị đóng của $\mathbb{R}^n$, $S^{n-1}$ là mặt cầu đơn vị, $\kappa_n = \operatorname{vol}(B)$ (@thm:volume-ball) và $h_K$ là hàm tựa của một vật thể lồi $K$ (@def:cbod-support-function). Với một vectơ $u$, ma trận $u u^T$ là ma trận của ánh xạ $x \mapsto \langle x, u \rangle u$. Một ellipsoid là một ảnh $\mathcal{E} = AB + b$ của hình cầu qua một ánh xạ afin khả nghịch.

Hình elip nào có diện tích lớn nhất nằm vừa trong tam giác $\Delta$ có các đỉnh $(0, 0)$, $(4, 0)$ và $(0, 3)$? Ta dùng hai sự kiện mà Mục 9.2 chứng minh. Thứ nhất, có đúng một hình elip như vậy. Thứ hai, một ánh xạ afin khả nghịch $T$ nhân mọi diện tích với cùng một số $|\det T|$ (@thm:det-volume), và nó mang các hình elip thành các hình elip. Vậy $T$ mang hình elip lớn nhất trong một vật thể $K$ thành hình elip lớn nhất trong $TK$.

Ta bắt đầu với một tam giác đều $R$ có đường tròn nội tiếp là $B$. Cạnh của nó là $2\sqrt{3}$ và diện tích của nó là $3\sqrt{3}$. Phép quay $Q$ một góc $2\pi/3$ quanh $0$ biến $R$ thành $R$. Vậy $Q$ biến hình elip lớn nhất $\mathcal{E}$ trong $R$ thành một hình elip trong $R$ có cùng diện tích, và tính duy nhất cho $Q\mathcal{E} = \mathcal{E}$. Khi đó tâm của $\mathcal{E}$ được $Q$ giữ cố định, nên tâm này là $0$. Viết $\mathcal{E} = \{ x : x^T M x \le 1 \}$ với $M$ đối xứng. Khi đó $Q^T M Q = M$, nên $M$ giao hoán với $Q$. Gọi $v \ne 0$ là một vectơ với $Mv = \lambda v$. Khi đó $MQv = QMv = \lambda Qv$, và $v$ cùng $Qv$ sinh ra mặt phẳng, nên $M = \lambda I$. Vậy $\mathcal{E}$ là một hình tròn tâm $0$ nằm trong $R$, và hình tròn lớn nhất như vậy là $B$. Tỉ số của hai diện tích là
$$ \frac{\operatorname{vol}(B)}{\operatorname{vol}(R)} = \frac{\pi}{3\sqrt{3}} \approx 0.6046 . $$

Bây giờ gọi $T$ là ánh xạ afin mang các đỉnh của $R$ đến các đỉnh của $\Delta$. Nó mang trung điểm của các cạnh đến các trung điểm, và mang $B$ đến hình elip lớn nhất trong $\Delta$. Hình elip này có tâm tại trọng tâm $(4/3, 1)$ và chạm các cạnh tại $(2, 0)$, $(0, 3/2)$ và $(2, 3/2)$. Tính $T$ ra, ta được phương trình
$$ 9 \left(x - \tfrac{4}{3}\right)^2 + 12 \left(x - \tfrac{4}{3}\right) (y - 1) + 16 (y - 1)^2 \le 12 . $$ {#eq:jhne-steiner}
Trên đường thẳng $y = 0$, với $X = x - 4/3$, biên cho $(3X - 2)^2 = 0$, nên hình elip gặp cạnh này chỉ tại $x = 2$. Hai cạnh kia cũng tương tự. Ma trận của dạng toàn phương có định thức $9 \cdot 16 - 6^2 = 108$, nên diện tích là $12\pi/\sqrt{108} = 2\pi/\sqrt{3} \approx 3.6276$. Đó là phần $\pi/(3\sqrt{3})$ của diện tích $6$ của $\Delta$, đúng như ánh xạ $T$ dự đoán. Hình elip này là elip nội tiếp Steiner của tam giác.

Vậy hình elip lớn nhất chạm tam giác tại ba điểm, và ở vị trí đều, ba điểm này là ba vectơ đơn vị $u_1, u_2, u_3$ cách nhau các góc $2\pi/3$. Với $c_i = 2/3$, chúng cho
$$ \sum_{i=1}^3 c_i u_i = 0 , \qquad \sum_{i=1}^3 c_i u_i u_i^T = I . $$
Đẳng thức thứ nhất đúng vì tổng của ba vectơ là $0$. Với đẳng thức thứ hai, $\sum_i \langle x, u_i \rangle^2 = \frac{3}{2} |x|^2$ với mỗi $x$, và đây là một tổng của ba bình phương côsin. Định lý John trong Mục 9.3 nói rằng các trọng số như vậy trên các điểm tiếp xúc đúng là dấu hiệu của một ellipsoid lớn nhất.

::: check chk:jhne-opening

1. Tìm hình elip lớn nhất trong tam giác có các đỉnh $(0, 0)$, $(2, 0)$ và $(0, 2)$: tâm và diện tích của nó.
2. Vì sao hình elip lớn nhất trong một hình vuông là một hình tròn?
3. Kiểm tra $\sum_i \langle x, u_i \rangle^2 = \frac{3}{2}$ cho $x = (1, 0)$ và $u_i = (\cos \theta_i, \sin \theta_i)$ với $\theta_i = \pi/2, 7\pi/6, 11\pi/6$.
:::
