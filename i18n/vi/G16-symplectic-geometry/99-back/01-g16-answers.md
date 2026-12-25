---
title: "Đáp án bài kiểm tra"
source: content/G16-symplectic-geometry/99-back/01-g16-answers.md
source_hash: "2a9c2f6f"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:g16-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Lấy $a_1 = e_1$ và $b_1 = e_2$. Các vectơ $v$ với $\omega(e_1, v) = \omega(e_2, v) = 0$ là các vectơ có $v_2 + v_3 = 0$ và $v_1 = 0$. Các vectơ $e_3 - e_2$ và $e_4$ là một cơ sở của mặt phẳng này, và $\omega(e_3 - e_2, e_4) = 2$. Vậy lấy $a_2 = e_3 - e_2$ và $b_2 = \frac12 e_4$. Cùng phương pháp này tìm được các cặp như vậy cho mỗi dạng không suy biến, nên số chiều là chẵn. (A2, Mục 10.6.)
2. Nghiệm với $x(0) = x_0$ là $x(t) = \frac{x_0}{1 - t x_0}$. Với $x_0 > 0$, nó kết thúc tại thời điểm $\frac{1}{x_0}$, nên trường không đầy đủ. Trên một đa tạp compact không có biên, mỗi trường đều đầy đủ. (G4, Mục 5.2 đến 5.4.)
3. $F^* \omega = r \, dr \wedge d\theta$. Một cách chọn là $\lambda = p \, dq$, vì $d(p \, dq) = dp \wedge dq = -dq \wedge dp$. Một cách chọn khác là $\frac12 (p \, dq - q \, dp)$. (G4, Mục 8.3 và 8.4.)
4. $i_Z \omega = \frac12 (q \, dp - p \, dq)$. Theo công thức Cartan, $\mathcal{L}_Z \omega = d(i_Z \omega) + i_Z d\omega = dq \wedge dp = \omega$. Vậy dòng tại thời điểm $t$ nhân mỗi diện tích với $e^t$. (G4, Mục 8.5.)
5. Nó đóng. Nó không khớp, vì tích phân của nó trên đường tròn đơn vị là $2\pi$. Nếu một dạng diện tích trên một mặt đóng là $d\beta$, thì tích phân của nó bằng 0 theo định lý Stokes. Nhưng tích phân của một dạng diện tích theo định hướng của chính nó là số dương. (G4, Mục 8.6 và 9.5.)
6. Vi phân của $f$ chỉ bằng 0 tại gốc tọa độ, nên mỗi số khác 0 là một giá trị chính quy. Với $c > 0$, tập mức là một đa tạp compact có số chiều 3, và với $c < 0$ nó rỗng. Các thớ là các đường tròn gồm mọi điểm $(e^{it} z_1, e^{it} z_2)$. (G4, Mục 3.5 và 3.6.)
7. Một nguyên hàm là $\beta = -q p \, dq$, vì $d\beta = -q \, dp \wedge dq = q \, dq \wedge dp$. Nó bằng 0 tại nơi $p = 0$. Định lý là bổ đề Poincaré. (G4, Mục 10.2.)
8. $d\theta = dq \wedge dp$, nên $\theta \wedge d\theta = dz \wedge dq \wedge dp$, và dạng này không có không điểm nào. Các trường $X = \frac{\partial}{\partial q} + p \frac{\partial}{\partial z}$ và $Y = \frac{\partial}{\partial p}$ sinh ra các mặt phẳng, và $[X, Y] = -\frac{\partial}{\partial z}$ không nằm trong chúng. Vậy không có mặt nào như vậy. (G4, Mục 11.2 và 11.3.)
9. Đó là không gian mọi ma trận phản Hermite, tức là $B^* = -B$. Quỹ đạo của $\operatorname{diag}(1, 0)$ là tập mọi ma trận Hermite có các giá trị riêng 1 và 0. Đó là các phép chiếu lên các đường thẳng phức của $\mathbb{C}^2$, nên quỹ đạo là một mặt cầu $\mathbb{C}P^1$. Nhóm con ổn định là nhóm các ma trận đường chéo trong $U(2)$, và nó là một xuyến $T^2$. (G4, Mục 12.3, 12.5 và 12.6.)
10. $q' = 2\pi p$ và $p' = -2\pi q$. Vậy $q + ip$ tại thời điểm $t$ bằng $e^{-2\pi i t}$ nhân với giá trị của nó tại thời điểm 0. Chu kỳ là 1, và chuyển động đi theo chiều kim đồng hồ. (C8, Mục 7.3 và 7.4.)
11. Chỉ các số hạng với $i = 3$ khác 0, và chúng cho $\{L_1, L_2\} = q_1 p_2 - q_2 p_1 = L_3$. Nếu $\{f, H\} = 0$, thì $f$ là hằng dọc theo mỗi nghiệm của $H$. (C8, Mục 8.2 và 8.3.)
12. Ánh xạ thứ nhất, thứ hai và thứ tư giữ nguyên dạng. Với ánh xạ thứ tư, $2q \, dq \wedge \left( \frac{dp}{2q} - \frac{p \, dq}{2q^2} \right) = dq \wedge dp$. Ánh xạ thứ ba nhân dạng với 4. (C8, Mục 8.1 và 8.4.)
13. Đường nâng là đường $t \mapsto (2t, 0)$ trong $\mathbb{R}^2$. Nó kết thúc tại $(2, 0)$ chứ không tại điểm đầu của nó, nên vòng không co được. Nhóm cơ bản là $\mathbb{Z}^2$, và một vòng ứng với điểm cuối của đường nâng bắt đầu tại $(0, 0)$ của nó. (G5, Mục 4.2 đến 4.5.)
14. Các bậc là 3 và $-1$. Bậc thứ ba là 0. Mặt cầu bỏ đi một điểm là co được, nên ánh xạ đồng luân với một ánh xạ hằng. (G5, Mục 8.2.)
15. $a^2 = 0$ và $b^2 = 0$, vì chúng đến từ $H^4(S^2; \mathbb{R}) = 0$. Các lớp bậc 2 giao hoán, nên $(xa + yb)^2 = 2xy \, ab$, và $ab$ sinh ra $H^4(S^2 \times S^2; \mathbb{R})$. Với $S^4$ không có lớp nào, vì $H^2(S^4; \mathbb{R}) = 0$. (G5, Mục 10.2 và 10.4.)
16. Nó bằng $2 - 2g$. Số Lefschetz của một ánh xạ đồng luân với ánh xạ đồng nhất là đặc trưng Euler. Với $S^2$, số này là 2, nên có một điểm bất động. Với $T^2$, nó bằng 0, và định lý không nói gì. Phép tịnh tiến theo $\left( \frac12, 0 \right)$ đồng luân với ánh xạ đồng nhất và không có điểm bất động nào. (G5, Mục 8.5, 12.4 và 12.5.)
