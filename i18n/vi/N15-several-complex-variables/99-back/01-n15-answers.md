---
title: "Đáp án bài kiểm tra"
source: content/N15-several-complex-variables/99-back/01-n15-answers.md
source_hash: "913d27a3"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n15-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Viết $f(z) = \sum c_k z^k$. Ước lượng Cauchy trên đường tròn bán kính $r$ cho ta $\lvert c_k \rvert \le \frac{5 + r^{3/2}}{r^k}$. Với $k \ge 2$, vế phải tiến tới 0 khi $r \to \infty$. Vậy $c_k = 0$ với $k \ge 2$. (N5, Mục 4.3.)
2. Các không điểm $\frac1k$ có điểm giới hạn 0 nằm trong đĩa, nên $f = 0$ theo định lý đồng nhất. Hàm $g$ bằng 0 tại các điểm $1 - \frac1k$ với $k = 1, 2, 3, \ldots$, vì $\sin k\pi = 0$. Các không điểm này tiến tới 1, là điểm không thuộc đĩa, nên định lý không nói gì. Ngoài ra, $g\left(\frac13\right) = \sin \frac{3\pi}{2} = -1$. (N5, Mục 4.5.)
3. Hàm $z f(z)$ bị chặn bởi $\lvert z \rvert^{1/2}$, nên tiến tới 0 tại gốc tọa độ. Do đó điểm kỳ dị là bỏ được. Bạn cũng có thể thấy điều này từ chuỗi Laurent: $\lvert c_{-k} \rvert \le r^{k - 1/2}$ với mỗi $r < 1$, nên $c_{-k} = 0$ với $k \ge 1$. (N5, Mục 5.1 và 5.3.)
4. Trên $\lvert z \rvert = 1$ ta có $\lvert 5z \rvert = 5 > 2 \ge \lvert z^5 + 1 \rvert$. Vậy theo định lý Rouché, trong $\lvert z \rvert < 1$ đa thức có số không điểm bằng số không điểm của $-5z$, tức là một. Trên $\lvert z \rvert = 2$ ta có $\lvert z^5 \rvert = 32 > 11 \ge \lvert -5z + 1 \rvert$, nên đa thức có năm không điểm trong $\lvert z \rvert < 2$. (N5, Mục 7.3.)
5. Theo định lý Montel, mỗi dãy con lại có một dãy con hội tụ tới một hàm chỉnh hình $h$, đều trên các tập con compact. Khi đó $h\left(\frac1k\right) = 0$ với mọi $k \ge 2$, nên $h = 0$. Nếu cả dãy không tiến đều tới 0 trên một tập compact nào đó thì với một dãy con, giá trị lớn nhất của $\lvert f_m \rvert$ trên tập ấy luôn lớn hơn một số dương cố định. Điều này mâu thuẫn với khẳng định ở đầu đáp án này. (N5, Mục 10.2 và 4.5.)
6. Ta có $\frac{\partial f}{\partial z} = \bar z^2$ và $\frac{\partial f}{\partial \bar z} = 2 z \bar z = 2 \lvert z \rvert^2$. Vậy $f$ chỉ khả vi phức tại $z = 0$. Ở gần mỗi điểm, $g$ có một lôgarit chỉnh hình $h$, và $\log \lvert g \rvert$ là phần thực của $h$, nên là hàm điều hòa. (N5, Mục 1.6 và 8.1.)
7. Hàm $g$ bằng 1 trên $\left(0, \frac12\right)$ và bằng 0 trên $\left(\frac12, 1\right)$. Chuẩn của $\ell$ là $\lVert g \rVert = \frac{1}{\sqrt2}$. Hằng số gần nhất là hình chiếu của $x$ lên các hằng số, tức là trung bình $\int_0^1 x \, dx = \frac12$. Khoảng cách là căn bậc hai của $\int_0^1 \left(x - \frac12\right)^2 dx = \frac{1}{12}$, khoảng 0.289. (N7, Mục 2.3 và 2.4.)
8. Ta có $\lVert x \rVert^2 = \lim \langle x, x_m \rangle \le \liminf \lVert x \rVert \lVert x_m \rVert$. Hãy chia cho $\lVert x \rVert$ nếu $x \ne 0$. Một dãy trực chuẩn $e_1, e_2, \ldots$ hội tụ yếu tới 0, theo bất đẳng thức Bessel. Mỗi dãy bị chặn có một dãy con hội tụ yếu. (N7, Mục 7.2 và 7.5.)
9. Với một hàm trơn $\chi$ có giá compact, $\int f_m \chi' = -\int f_m' \chi$. Qua giới hạn, $\int f \chi' = -\int g \chi$, và điều này nói rằng $f' = g$. Vậy toán tử này đóng. Đạo hàm cấp một của $\lvert x \rvert$ là dấu của $x$, và đạo hàm cấp hai là $2\delta_0$. (N7, Mục 5.5, 12.5 và 12.6.)
10. Ta có $d\omega = 0$. Trong tọa độ cực, $\omega$ về mặt địa phương là $d\theta$. Tích phân của $\omega$ trên đường tròn đơn vị là $2\pi$, còn tích phân của một vi phân $dh$ trên một đường cong đóng bằng 0. Vậy $\omega$ đóng và không khớp. (G4, Mục 8.4 và 8.6.)
11. Ta có $d(x \, dy \wedge dz) = dx \wedge dy \wedge dz$. Theo định lý Stokes, tích phân này là thể tích của hình cầu đơn vị, tức là $\frac{4\pi}{3}$. (G4, Mục 9.5.)
12. Các tập mở $U$ và $\mathbb{R}^n \setminus K$ phủ $\mathbb{R}^n$. Trước hết, hãy thay $U$ bằng một tập mở nhỏ hơn chứa $K$ và có bao đóng compact nằm trong $U$. Sau đó hãy thay $K$ bằng một lân cận compact của $K$. Phần ứng với $U$ của một phân hoạch đơn vị trơn là hàm cần tìm. Với câu hỏi thứ hai, câu trả lời là hầu hết mọi $c$, tức là mọi $c$ ở ngoài một tập có độ đo 0. Đây là định lý Sard. (G4, Mục 4.1, 4.2 và 4.4.)
13. Cặp thứ nhất thì có. Các lớp của cặp này trong $\mathfrak{m} / \mathfrak{m}^2$ là các lớp của $x$ và $y$, tạo thành một cơ sở, nên theo bổ đề Nakayama cặp này sinh ra $\mathfrak{m}$. Cặp thứ hai thì không. Cả hai lớp đều là lớp của $x$, còn $\mathfrak{m} / \mathfrak{m}^2$ có số chiều 2. (A7, Mục 2.8 và 11.2.)
14. Lớp của $y$ là một nghiệm của đa thức monic $t^2 - x^3$ trên $\mathbb{C}[x]$. Vậy $R$ hữu hạn trên $\mathbb{C}[x]$, với cơ sở $1, y$. Một mở rộng nguyên giữ nguyên số chiều, nên $\dim R = 1$. Một iđêan nguyên tố của $R$ chứa $x$ thì chứa $y^2 = x^3$, nên chứa $y$. Vậy iđêan nguyên tố duy nhất như vậy là $(x, y)$. (A7, Mục 1.7, 5.2 và 5.4.)
15. Dãy này là $0 \to \mathbb{Z} \to \mathcal{C} \to \mathcal{C}^* \to 0$ với $f \mapsto e^{2\pi i f}$ là ánh xạ thứ hai. Dãy là khớp, vì một hàm không có không điểm thì có một lôgarit ở gần mỗi điểm. Hàm $z$ không phải là hàm mũ của một hàm liên tục trên $S^1$, vì acgumen của $z$ tăng thêm $2\pi$ sau một vòng. Vậy ảnh của $z$ trong $H^1(S^1, \mathbb{Z})$ khác 0. Thật ra $H^1(S^1, \mathbb{Z}) \cong \mathbb{Z}$, và ảnh của $z$ sinh ra nhóm này. (A10, Mục 4.6 và 4.8.)
