---
title: "Đáp án bài kiểm tra"
source: content/N11-elliptic-equations/99-back/01-n11-answers.md
source_hash: "c0c919c2"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n11-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Trong tọa độ cực, $\int_B |x|^{-pa} \, dx = 4\pi\int_0^1 r^{2 - pa} \, dr$, tích phân này hữu hạn khi và chỉ khi $pa < 3$. Vậy $|x|^{-a}$ thuộc $L^2(B)$ khi $a < 3/2$ và thuộc $L^6(B)$ khi $a < 1/2$. (N6, Mục 11.4.)
2. Với mỗi $x \in (0, 1)$ ta có $f_k(x) = 0$ ngay khi $1/k \le x$, nên giới hạn là 0. $\lVert f_k \rVert_{L^1} = \sqrt{k}/k = k^{-1/2}$ tiến tới 0, nên $f_k$ hội tụ tới 0 trong $L^1$. $\lVert f_k \rVert_{L^2} = 1$ với mọi $k$. Một giới hạn trong $L^2$ cũng sẽ là giới hạn trong $L^1$, tức là 0, nên $f_k$ không hội tụ trong $L^2$. (N6, Mục 8.5.)
3. $\int_0^1 f^2 \, dx = \int_0^\infty 2t \, m\{f > t\} \, dt$. Độ đo không vượt quá 1, và không vượt quá $t^{-3}$. Vậy tích phân không vượt quá $\int_0^1 2t \, dt + \int_1^\infty 2t^{-2} \, dt = 1 + 2 = 3$. (N6, Mục 7.6.)
4. Cho $x > 1$. Khoảng $(x - r, x + r)$ chỉ giao với $[-1, 1]$ khi $r > x - 1$. Độ dài của phần chung là $r - (x - 1)$ cho tới $r = x + 1$, và sau đó giữ nguyên bằng 2. Vậy trung bình tăng cho tới $r = x + 1$ rồi giảm, và $Mf(x) = 2/(2(x + 1)) = 1/(|x| + 1)$. Bên trong $[-1, 1]$, giá trị ít nhất là $1/2$. Vậy $Mf > 1/4$ khi và chỉ khi $|x| < 3$, một tập có độ đo 6. Bất đẳng thức cực đại cho cận $3 \cdot 2/(1/4) = 24$. (N6, Mục 10.3.)
5. $B$ không đối xứng, vì $B(e_1, e_2) = -1$ và $B(e_2, e_1) = 1$. $B(u, u) = u_1^2 + u_2^2$, nên $\alpha = 1$. Định lý Lax-Milgram nói rằng có đúng một $u$, và rằng $|u| \le |\ell|/\alpha = |\ell|$. Ở đây có thể tính được $u$, và $|u| = |\ell|/\sqrt{2}$. (N7, Mục 2.7.)
6. Với $y \in H$, bất đẳng thức Bessel nói rằng $\sum |\langle e_k, y \rangle|^2 \le \lVert y \rVert^2$, nên $\langle e_k, y \rangle$ tiến tới 0. Một toán tử compact biến hội tụ yếu thành hội tụ theo chuẩn, nên $Te_k$ tiến tới 0 theo chuẩn. Toán tử đồng nhất không làm điều này, vì $\lVert e_k \rVert = 1$. Vậy toán tử đồng nhất của một không gian Hilbert vô hạn chiều không compact. (N7, Mục 7.1 và 9.2.)
7. Phương trình là $(1 - 1/k)a_k = f_k$ với mỗi $k$. Với $k = 1$, nó nói rằng $f_1 = 0$. Nếu $f_1 = 0$ thì $a_k = f_k/(1 - 1/k)$ với $k \ge 2$ cho một dãy thuộc $\ell^2$, vì $1 - 1/k \ge 1/2$, và $a_1$ tùy ý. Vậy có nghiệm khi và chỉ khi $f$ trực giao với $e_1$, và khi đó có vô số nghiệm. Nếu $u - Tu = 0$ chỉ có nghiệm 0 thì định lý luân phiên nói rằng $u - Tu = f$ có đúng một nghiệm với mọi $f$. (N7, Mục 9.5.)
8. Đạo hàm cấp một là $\operatorname{sign} x$, và đó là một hàm. Đạo hàm cấp hai là $2\delta$, hai lần khối lượng điểm tại 0, và đó không phải là một hàm. (N7, Mục 12.6.)
9. Tích phân của $(1 + \xi^2)^s \cdot 4(1 + 4\pi^2\xi^2)^{-2}$ hữu hạn khi và chỉ khi $2s - 4 < -1$, tức là $s < 3/2$. (N8, Mục 8.7.)
10. Biến đổi của $\partial_1\partial_2 u$ là $-4\pi^2\xi_1\xi_2\,\hat{u}$, và biến đổi của $\Delta u$ là $-4\pi^2|\xi|^2\,\hat{u}$. Vì $|\xi_1\xi_2| \le \frac{1}{2}|\xi|^2$ nên tại mỗi điểm $\xi$, giá trị tuyệt đối của biến đổi thứ nhất không vượt quá một nửa của biến đổi thứ hai. Định lý Plancherel cho điều cần chứng minh. (N8, Mục 6.3 và 12.5.)
11. $u(0)$ là trung bình của $\cos^2\theta$ trên đường tròn, tức là $1/2$. Giá trị lớn nhất là 1, theo nguyên lý cực đại, và $u$ nhận nó tại $\theta = 0$ và $\theta = \pi$. Theo nguyên lý cực đại mạnh, $u$ không thể nhận giá trị này ở bên trong, vì nó không phải là hằng số. Thật ra $u = \frac{1}{2} + \frac{1}{2}(x^2 - y^2)$. (N9, Mục 3.2 và 3.3.)
12. $\Delta|x|^2 = 2n$, nên $k = 1/(2n)$. Hiệu của hai nghiệm điều hòa, liên tục trên hình cầu đóng, và bằng 0 trên mặt cầu. Theo nguyên lý cực đại cho nó và cho hàm đối của nó, nó bằng 0. (N9, Mục 3.3.)
13. $\nabla\Phi = -x/(4\pi|x|^3)$, nên $\nabla\Phi \cdot \nu = -1/(4\pi r^2)$, và tích phân bằng $-1$ với mọi $r$. Thông lượng không phụ thuộc vào $r$, vì $\Phi$ điều hòa ngoài điểm 0. Theo nghĩa phân bố trên $\mathbb{R}^3$, $-\Delta\Phi = \delta$. (N9, Mục 4.1.)
14. Các tích $\sin jx \sin ky$ có trị riêng $j^2 + k^2$, nên $\lambda_1 = 2$. Với hình vuông cạnh $2\pi$, nó là $(1/2)^2 + (1/2)^2 = 1/2$, nhỏ hơn, vì hình vuông lớn hơn. Với các hàm thử trên $(0, \pi)^2$, trị riêng nhỏ nhất cho $\int |\nabla u|^2 \ge 2\int u^2$. (N9, Mục 7.2 và 7.5.)
15. Hiệu $w$ của hai nghiệm thỏa mãn $\int \nabla w \cdot \nabla v = 0$ với mọi $v \in V(U)$. Với $v = w$, điều này cho $\nabla w = 0$, và $\lambda_1\int w^2 \le \int |\nabla w|^2 = 0$, nên $w = 0$. Để có cận, lấy $v = u$. Khi đó $\lVert \nabla u \rVert^2 = \int fu \le \lVert f \rVert\,\lVert u \rVert \le \lambda_1^{-1/2}\lVert f \rVert\,\lVert \nabla u \rVert$. Chia cho $\lVert \nabla u \rVert$ nếu nó khác 0. (N9, Mục 7.5 và 8.3.)
