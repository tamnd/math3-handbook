---
title: Đáp án bài kiểm tra
source: content/G6-riemann-surfaces/99-back/01-g6-answers.md
source_hash: "8f150e74"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:g6-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của N5, G4 hoặc G5 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Vì $z^2 + 1 = (z - i)(z + i)$, cực điểm tại $i$ là cực điểm đơn, và thặng dư là giá trị của $1/(z + i)$ tại $i$. Giá trị đó là $1/(2i) = -i/2$. (N5, Mục 6.1.)
2. Trên đường tròn $|z| = 1$ ta có $|3z| = 3$ và $|z^5 + 1| \leq 2 < 3$. Theo định lý Rouché, đa thức $z^5 + 3z + 1$ có cùng số không điểm trong đĩa với $3z$, tính cả bội. Vậy nó có đúng một không điểm ở đó. (N5, Mục 7.3.)
3. Trên $0 < |z| < 1$, chuỗi hình học cho $1/(z - 1) = -(1 + z + z^2 + \cdots)$. Vậy $1/(z(z - 1)) = -1/z - 1 - z - z^2 - \cdots$. Hệ số của $1/z$ là $-1$, và đó là thặng dư tại 0. (N5, các Mục 5.1 và 5.2.)
4. Ánh xạ cần tìm là $f(z) = (1 + iz)/(1 - iz)$. Thật vậy $f(0) = 1$, $f(1) = (1 + i)/(1 - i) = (1 + i)^2/2 = i$, và $f(z) \to i/(-i) = -1$ khi $z \to \infty$. Một ánh xạ Möbius được xác định bởi ảnh của ba điểm, nên đó là ánh xạ duy nhất. Với $x$ thực, các số $1 + ix$ và $1 - ix$ có cùng môđun, nên $f$ biến đường thẳng thực vào đường tròn đơn vị. Một ánh xạ Möbius biến các đường tròn và đường thẳng thành các đường tròn và đường thẳng, nên ảnh của đường thẳng thực cùng với $\infty$ là toàn bộ đường tròn đơn vị. (N5, các Mục 9.2 và 9.3.)
5. Ta có $u_{xx} + u_{yy} = 2 - 2 = 0$, nên $u$ điều hòa. Một liên hợp $v$ thỏa mãn $v_y = u_x = 2x$ và $v_x = -u_y = 2y$, nên $v = 2xy$, sai khác một hằng số. Khi đó $u + iv = (x + iy)^2 = z^2$. (N5, Mục 8.1.)
6. Trong một hình bình hành chu kỳ, hàm $\wp$ có một cực điểm, cấp 2, tại điểm của $\Lambda$. Một hàm eliptic có số không điểm bằng số cực điểm, tính cả bội, nên $\wp$ có hai không điểm. Đạo hàm $\wp'$ là hàm lẻ và có lưới chu kỳ $\Lambda$, nên $\wp'(\omega/2) = -\wp'(-\omega/2) = -\wp'(\omega/2)$ với mỗi chu kỳ $\omega$. Vậy $\wp'$ triệt tiêu tại ba nửa chu kỳ $\omega_1/2$, $\omega_2/2$ và $(\omega_1 + \omega_2)/2$. Nó có một cực điểm cấp 3, nên nó có ba không điểm, và đây là tất cả các không điểm của nó, mỗi không điểm đều đơn. (N5, các Mục 13.2, 13.3 và 13.4.)
7. Ánh xạ chuyển là $u \mapsto u/\|u\|^2$ trên $\mathbb{R}^2$ bỏ đi gốc tọa độ, tức phép nghịch đảo qua đường tròn đơn vị. Theo tọa độ phức, nó là $u \mapsto u/|u|^2 = 1/\bar{u}$. Nó không chỉnh hình: định thức Jacobi của nó là $-1/\|u\|^4 < 0$, nên nó đảo hướng. Nếu bạn thay $\varphi_S$ bằng liên hợp phức của nó, ánh xạ chuyển trở thành $u \mapsto 1/u$, một ánh xạ chỉnh hình. Chương 1 dựng các bản đồ của $\mathbb{P}^1$ theo cách này. (G4, Mục 1.3.)
8. Ta có $d(x \, dy - y \, dx) = dx \wedge dy - dy \wedge dx = 2 \, dx \wedge dy$. (G4, Mục 8.4.)
9. Đặt $x = \cos t$ và $y = \sin t$ với $0 \leq t \leq 2\pi$. Khi đó $x^2 + y^2 = 1$ và $x \, dy - y \, dx = (\cos^2 t + \sin^2 t) \, dt = dt$. Vậy tích phân bằng $2\pi$. (G4, các Mục 8.6 và 9.4.)
10. Dạng $\omega$ là dạng góc $d\theta$. Một phép tính cho $d\omega = 0$, nên $\omega$ đóng. Nó không khớp trên $\mathbb{R}^2$ bỏ đi gốc tọa độ. Nếu $\omega = df$ thì tích phân của $\omega$ trên mọi đường cong đóng sẽ bằng 0, theo định lý cơ bản cho tích phân đường, nhưng câu 9 cho $2\pi$. (G4, Mục 8.6.)
11. Ta có $H^0(T^2) = \mathbb{R}$, vì $T^2$ liên thông. Tiếp theo, $H^1(T^2) = \mathbb{R}^2$, với một cơ sở cho bởi các dạng đóng $d\theta_1$ và $d\theta_2$, các dạng góc của hai nhân tử. Cuối cùng, $H^2(T^2) = \mathbb{R}$, với một cơ sở cho bởi $d\theta_1 \wedge d\theta_2$. (G4, Mục 10.4.)
12. Ta có $\pi_1(T^2) \cong \mathbb{Z}^2$, tích của hai bản sao của $\pi_1(S^1) \cong \mathbb{Z}$. Mỗi điểm của $T^2$ có một lân cận, ảnh của một hình vuông mở cạnh 1, mà nghịch ảnh của nó là hợp các tịnh tiến rời nhau của hình vuông theo $\mathbb{Z}^2$. Ánh xạ biến mỗi tịnh tiến đồng phôi lên lân cận đó, nên nó là một phép phủ. Mặt phẳng đơn liên, nên đây là phủ phổ dụng. Nhóm biến đổi phủ của nó là $\mathbb{Z}^2$, tác động bằng các phép tịnh tiến $(s, t) \mapsto (s + m, t + n)$. (G5, các Mục 2.5, 4.1, 4.4 và 4.5.)
13. Mặt $M_3$ là đa giác $12$ cạnh với từ $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1} a_3 b_3 a_3^{-1} b_3^{-1}$. Nó có một đỉnh, 6 cạnh và một mặt, nên $\chi = 1 - 6 + 1 = -4$. Tổng quát, $\chi(M_g) = 2 - 2g$. (G5, các Mục 5.5 và 8.5.)
14. Mỗi $w \neq 0$ có ba căn bậc ba $z$, $\zeta z$ và $\zeta^2 z$, với $\zeta = e^{2\pi i/3}$, nên phép phủ có 3 lá. Nhóm biến đổi phủ là nhóm cyclic cấp 3, sinh bởi $z \mapsto \zeta z$. Nó tác động bắc cầu trên mỗi thớ, nên phép phủ là chuẩn tắc. (G5, các Mục 4.1 và 4.4.)
15. Các vòng $a$ và $b$ gặp nhau một lần, và $a \cdot b = 1$ với định hướng của mặt phẳng. Dạng giao là thay phiên, nên $b \cdot a = -1$ và $a \cdot a = b \cdot b = 0$. Ma trận của dạng giao trong cơ sở $a$, $b$ có các hàng $(0, 1)$ và $(-1, 0)$. (G5, Mục 11.6.)
