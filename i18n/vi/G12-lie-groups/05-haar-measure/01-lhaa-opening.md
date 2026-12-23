---
title: "Một phép quay ngẫu nhiên"
source: content/G12-lie-groups/05-haar-measure/01-lhaa-opening.md
source_hash: "eaaad252"
translator: agent
reviewed_by: ""
---

Mỗi phép quay của $\mathbb{R}^3$ là một phép xoay $R(\mathbf{n}, \theta)$ quanh một vectơ đơn vị $\mathbf{n}$ một góc $\theta \in [0, \pi]$. Ta muốn chọn một phép quay ngẫu nhiên. Cách chọn phải công bằng: nếu một người bạn nhân mỗi kết quả với cùng một phép quay cố định $h$ thì thống kê của các kết quả không đổi.

**Lần thử thứ nhất.** Chọn $\mathbf{n}$ đều trên mặt cầu $S^2$, và $\theta$ đều trên $[0, \pi]$. Khi đó một góc nhiều nhất $10^\circ$ có xác suất $1/18 \approx 0.0556$. Bây giờ cho $h$ là phép xoay góc $90^\circ$ quanh trục thẳng đứng, và nhìn vào các tích $hg$. Tích $hg$ có góc nhiều nhất $10^\circ$ đúng khi $g$ là $h^{-1}$ nhân với một phép xoay góc nhiều nhất $10^\circ$. Khi đó $g$ có góc giữa $80^\circ$ và $100^\circ$ và có trục nằm trong một phần nhỏ của mặt cầu. Xác suất chỉ khoảng $0.00028$. Vậy cách chọn này không công bằng.

**Một cách chọn công bằng.** Ta đi đến các quaternion đơn vị. Theo @thm:lgp-su2-so3, có một đồng cấu $\rho$ từ $S^3$ lên $SO(3)$, và
$$ \rho(q) = R(\mathbf{n}, \theta) \qquad \text{với } q = \cos\tfrac{\theta}{2} + \sin\tfrac{\theta}{2} \, \mathbf{n} . $$ {#eq:lhaa-quaternion}
Chọn $q$ đều trên $S^3$, tức là theo độ đo mặt $\sigma$ của mặt cầu chia cho tổng khối lượng $2\pi^2$ của nó. Với một quaternion đơn vị $p$, ánh xạ $q \mapsto pq$ tuyến tính trên $\mathbb{R}^4$ và bảo toàn độ dài. Vậy nó bảo toàn $\sigma$ (@thm:cvar-polar). Do đó $pq$ có cùng phân phối với $q$, và $\rho(p)\rho(q)$ có cùng phân phối với $\rho(q)$. Mỗi $h \in SO(3)$ là một $\rho(p)$ nào đó, nên cách chọn này công bằng.

::: example ex:lhaa-angle (Góc của một phép quay ngẫu nhiên)
Góc có phân phối nào? Cho $\psi = \theta/2$. Các điểm $q = \cos\psi + \sin\psi \, \mathbf{n}$ của $S^3$ với $\psi \in (0, \pi)$ cố định tạo thành một mặt cầu có bán kính $\sin\psi$ và diện tích $4\pi\sin^2\psi$. Các đường cong với $\mathbf{n}$ cố định cắt các mặt cầu này dưới một góc vuông với tốc độ $1$. Vậy phần của $S^3$ giữa $\psi$ và $\psi + d\psi$ có độ đo $4\pi\sin^2\psi \, d\psi$, và mật độ của $\psi$ là $\frac{2}{\pi}\sin^2\psi$ trên $[0, \pi]$.

Nếu $2\psi > \pi$ thì phép xoay góc $2\psi$ quanh $\mathbf{n}$ là phép xoay góc $2\pi - 2\psi$ quanh $-\mathbf{n}$. Vậy góc $\theta \in [0, \pi]$ đến từ $\psi = \theta/2$ và từ $\psi = \pi - \theta/2$. Mật độ của nó là
$$ 2 \cdot \tfrac12 \cdot \tfrac{2}{\pi}\sin^2\tfrac{\theta}{2} = \frac{1 - \cos\theta}{\pi} , \qquad 0 \le \theta \le \pi . $$ {#eq:lhaa-angle}
Do đó góc nhiều nhất là $t$ với xác suất $(t - \sin t)/\pi$. Với $t = 10^\circ = 0.174533$, số này là $0.000282$, chứ không phải $0.0556$. Góc trung bình là $\frac{1}{\pi}\int_0^\pi \theta(1 - \cos\theta) \, d\theta = \frac{\pi}{2} + \frac{2}{\pi} \approx 2.2074$, tức là $126.48^\circ$.
:::

Trục phân phối đều trên mặt cầu và độc lập với góc. Vậy lần thử thứ nhất có trục đúng và góc sai.

Có phân phối công bằng nào khác không? Mục tiếp theo cho thấy rằng chỉ có một, và rằng mỗi nhóm Lie có một phân phối như vậy.

::: check chk:lhaa-opening
1. Với phân phối công bằng, một góc lớn hơn $90^\circ$ có xác suất cao hơn một góc nhỏ hơn không? Tìm xác suất.
2. Những điểm ngẫu nhiên $q \in S^3$ nào cho một phép quay có góc nhiều nhất $10^\circ$?
3. Cho người bạn nhân từ bên phải, $gh$ thay cho $hg$. Cách chọn bằng $S^3$ có còn công bằng không?
:::
