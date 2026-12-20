---
title: "Liên kết: nhóm quay"
source: content/G5-algebraic-topology/04-covering-spaces/07-covr-link-g4.md
source_hash: "284f0244"
translator: agent
reviewed_by: ""
---

G4 tìm thấy một vòng các phép quay không co lại được, trong khi cùng vòng đó chạy hai lần thì co lại được. Mục này đọc sự kiện đó như một phát biểu về một không gian phủ. Các chương sau không phụ thuộc vào nó.

## Nhóm quay và mẹo thắt lưng {#sec:covr-link-belt link=G4}

G4 dựng một ánh xạ $\rho \colon S^3 \to SO(3)$ từ các quaternion đơn vị, với $\rho(q)(v) = q v \bar{q}$ (@thm:lgp-su2-so3). Nó là một đồng cấu lên $SO(3)$ với hạt nhân $\{ 1, -1 \}$, và nó cảm sinh một phép đồng phôi từ $S^3 / \{ \pm 1 \} = \mathbb{R}P^3$ lên $SO(3)$.

::: proposition prop:covr-so3 (Nhóm cơ bản của nhóm quay)
Ánh xạ $\rho$ là một ánh xạ phủ $2$ lá, $S^3$ là phủ phổ dụng của $SO(3)$, và $\pi_1(SO(3)) \cong \mathbb{Z}/2$. Lớp không tầm thường là lớp của vòng $\gamma$ gồm các phép quay $R(\mathbf{n}, \theta)$, $0 \le \theta \le 2 \pi$, quanh một trục $\mathbf{n}$.
:::

::: proof
Nhóm $\{ 1, -1 \}$ tác động lên $S^3$ bởi $q \mapsto -q$, và $\rho(-q) = \rho(q)$. Theo @lem:covr-finite-free tác động này là một tác động phủ, nên ánh xạ thương $S^3 \to S^3 / \{ \pm 1 \}$ là một ánh xạ phủ (@thm:covr-orbit). Hợp với phép đồng phôi lên $SO(3)$, nó là $\rho$. Vậy $\rho$ là một ánh xạ phủ có hai lá, các thớ là $\{ q, -q \}$. Mặt cầu $S^3$ đơn liên, nên nó là phủ phổ dụng, và $\pi_1(SO(3)) \cong \mathbb{Z}/2$ theo @cor:covr-rpn. Theo phần 2 của @thm:lgp-su2-so3, phép nâng của $\gamma$ từ $1$ là $\theta \mapsto \cos \frac{\theta}{2} + \sin \frac{\theta}{2} \, \mathbf{n}$, và nó kết thúc tại $-1$. Nó không phải là một vòng, nên lớp của $\gamma$ không nằm trong ảnh của $\rho_*$, ảnh này tầm thường.
:::

G4 chứng minh hai sự kiện đó về $\gamma$ bằng tay (@prop:lgp-loop), với một bổ đề nâng cho $\rho$ là trường hợp riêng của @thm:covr-homotopy-lifting. Mệnh đề cho chúng ngay lập tức: $[\gamma]$ là phần tử cấp $2$, nên $[\gamma] \ne 1$ và $[\gamma]^2 = 1$.

Mô hình quả cầu của G4 (@prop:smf-so3-ball) cho thấy đồng luân co $\gamma^2$ lại. Trong mô hình đó, phép quay một góc $\theta \in [0, \pi]$ quanh trục $\mathbf{n}$ là điểm $\theta \mathbf{n}$ của quả cầu đóng bán kính $\pi$, và các điểm đối diện của mặt cầu biên là cùng một phép quay. Vòng $\gamma$ chạy từ tâm $I$ dọc một đường kính tới điểm biên $\pi \mathbf{n}$, xuất hiện lại tại điểm đối diện $-\pi \mathbf{n}$, và chạy trở về tâm. Vòng $\gamma^2$ cắt biên hai lần. @fig:covr-belt cho thấy đồng luân đó trong một mặt phẳng đi qua tâm.

::: figure fig:covr-belt {fig=g5-covr-belt width=1.0}
Vòng $\gamma^2$ co lại trong mô hình quả cầu của $SO(3)$, vẽ trong một mặt phẳng đi qua tâm. Các điểm đối diện của đường tròn biên là một phép quay, và mỗi lần cắt biên được vẽ như một cặp điểm đối diện có cùng một hình dạng. (a) Vòng $\gamma^2$ cắt biên hai lần, gần đỉnh và gần đáy, với cặp thứ hai được dịch đi một chút để có thể nhìn thấy. (b) Cặp thứ hai quay quanh đường tròn. (c) Cặp thứ hai đã quay gần nửa vòng, và các điểm của nó nằm gần các điểm của cặp thứ nhất, theo thứ tự ngược lại. (d) Khi các cặp gặp nhau, hai lần cắt triệt tiêu nhau, và vòng nằm bên trong quả cầu, nơi nó co về tâm.
:::

Trong mỗi khung hình, hai điểm của một lần cắt luôn đối diện nhau, nên mỗi khung hình là một vòng trong $SO(3)$. Cho $P$ và $-P$ là các điểm của cặp thứ nhất. Sau nửa vòng, cặp thứ hai nằm tại $-P$ và $P$. Khi đó vòng chạy từ tâm tới $P$ và xuất hiện lại tại $-P$. Nó chạy vào trong quả cầu và trở lại $-P$, xuất hiện lại tại $P$, và chạy trở về tâm. Phần từ $-P$ tới $-P$ nằm trong quả cầu, và nó co về điểm đó. Phần còn lại chạy tới $P$ rồi quay về theo cùng một đường, và nó co về tâm. Một vòng chỉ có một lần cắt thì không thể biến đổi theo cách này. Số lần cắt theo mod $2$ không đổi khi các cặp điểm cắt di chuyển, nhập lại hay tách ra, và số này là lớp trong $\mathbb{Z}/2$.

Mẹo thắt lưng của G4 là cùng đồng luân đó được làm bằng một chiếc thắt lưng (@fig:lgp-belt). Giữ cố định một đầu của thắt lưng và xoay đầu kia một góc $4 \pi$ quanh đường thẳng của thắt lưng. Theo mệnh đề, có một chuyển động gỡ được vòng xoắn này, và không chuyển động nào gỡ được một vòng xoắn $2 \pi$.

Trong vật lý, phủ kép $\rho$ là lý do của spin: trạng thái của một electron đổi dấu dưới phép quay một góc $2 \pi$. Với $n \ge 3$ nhóm $SO(n)$ cũng có $\pi_1 \cong \mathbb{Z}/2$, và phủ phổ dụng của nó là nhóm spin.

::: check chk:covr-link-g4
1. Trong mô hình quả cầu, một vòng các phép quay cắt mặt cầu biên năm lần. Nó có đồng luân không trong $SO(3)$ không?
2. Hãy tìm hai điểm của $S^3$ nằm trên phép quay $R(\mathbf{n}, \pi)$, theo phần 2 của @thm:lgp-su2-so3.
:::
