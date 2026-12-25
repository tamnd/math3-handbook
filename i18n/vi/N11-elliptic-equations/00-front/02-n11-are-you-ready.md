---
title: "Bạn đã sẵn sàng chưa?"
source: content/N11-elliptic-equations/00-front/02-n11-are-you-ready.md
source_hash: "d85c2c40"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ N9 Phương trình đạo hàm riêng, và từ N6, N7 và N8, những cuốn sách mà N9 dựa vào. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:n11-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 2, 8 và 9 cần từ Chương 1 trở đi, và Câu 3, 4 và 6 cần từ Chương 2 trở đi. Câu 5, 7 và 15 cần cho Chương 3, Câu 10 cho Chương 4, và Câu 11, 12 và 14 cho Chương 5. Câu 13 cần cho Chương 7.

## Độ đo và các không gian $L^p$

1. Gọi $B$ là hình cầu đơn vị của $\mathbb{R}^3$. Với những số thực $a$ nào thì $|x|^{-a}$ thuộc $L^2(B)$, và với những số nào thì nó thuộc $L^6(B)$?
2. Cho $f_k = \sqrt{k}$ trên $(0, 1/k)$ và $f_k = 0$ trên phần còn lại của $(0, 1)$. Hãy tìm giới hạn của $f_k(x)$ với mỗi $x$. $f_k$ có hội tụ trong $L^1(0, 1)$ không? Nó có hội tụ trong $L^2(0, 1)$ không?
3. Cho $f \ge 0$ đo được trên $(0, 1)$, và giả sử tập mà trên đó $f > t$ có độ đo không vượt quá $t^{-3}$ với mọi $t > 0$. Hãy chứng tỏ rằng $\int_0^1 f^2 \, dx \le 3$.
4. Cho $f = 1_{[-1, 1]}$ trên $\mathbb{R}$, và cho $Mf(x)$ là trung bình lớn nhất của $f$ trên một khoảng có tâm $x$. Hãy tìm $Mf(x)$ với $|x| > 1$, và độ đo của tập mà trên đó $Mf > 1/4$. Hãy so sánh nó với cận mà bất đẳng thức cực đại cho, với hằng số 3.

## Giải tích hàm

5. Trên $\mathbb{R}^2$ cho $B(u, v) = u_1v_1 + u_2v_1 - u_1v_2 + u_2v_2$. $B$ có đối xứng không? Hãy tìm số $\alpha$ lớn nhất sao cho $B(u, u) \ge \alpha|u|^2$ với mọi $u$. Định lý nào nói rằng với mỗi $\ell \in \mathbb{R}^2$ có đúng một $u$ với $B(u, v) = \ell \cdot v$ với mọi $v$, và nó cho cận nào cho $|u|$?
6. Cho $e_1, e_2, \ldots$ là một dãy trực chuẩn trong một không gian Hilbert $H$, và cho $T$ là một toán tử compact trên $H$. Vì sao $e_k$ hội tụ yếu tới 0? Từ đó suy ra điều gì cho $Te_k$? Vì sao toán tử đồng nhất của $H$ không compact?
7. Trên $\ell^2$ cho $T(a_1, a_2, a_3, \ldots) = (a_1, a_2/2, a_3/3, \ldots)$. Với những $f \in \ell^2$ nào thì $u - Tu = f$ có nghiệm, và có bao nhiêu nghiệm? Định lý luân phiên Fredholm nói gì về một toán tử compact $T$ khi $u - Tu = 0$ chỉ có nghiệm 0?
8. Hãy tìm đạo hàm cấp một và cấp hai của $|x|$ trên $\mathbb{R}$ theo nghĩa phân bố. Mỗi đạo hàm đó có là một hàm không?

## Giải tích Fourier

9. Dùng biến đổi $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi}\,dx$. Biến đổi của $e^{-|x|}$ trên $\mathbb{R}$ là $2/(1 + 4\pi^2\xi^2)$. Với những $s$ nào thì $e^{-|x|}$ thuộc không gian $H^s(\mathbb{R})$ của N8?
10. Cho $u$ là một hàm Schwartz trên $\mathbb{R}^2$. Hãy chứng tỏ rằng $\lVert \partial_1\partial_2 u \rVert_{L^2} \le \frac{1}{2}\lVert \Delta u \rVert_{L^2}$.

## Phương trình đạo hàm riêng

11. Cho $u$ điều hòa trong đĩa đơn vị của $\mathbb{R}^2$, liên tục trên đĩa đóng, và bằng $\cos^2\theta$ tại điểm của đường tròn đơn vị có góc $\theta$. Hãy tìm $u(0)$. Giá trị lớn nhất của $u$ trên đĩa đóng là bao nhiêu? $u$ có thể nhận giá trị này bên trong đĩa không?
12. Hãy tìm một hằng số $k$ sao cho $u = k(1 - |x|^2)$ là nghiệm của $-\Delta u = 1$ trong hình cầu đơn vị của $\mathbb{R}^n$. Vì sao không có nghiệm nào khác liên tục trên hình cầu đóng và bằng 0 trên mặt cầu?
13. Cho $\Phi(x) = 1/(4\pi|x|)$ trên $\mathbb{R}^3$ bỏ đi điểm 0. Hãy tính tích phân của $\nabla\Phi \cdot \nu$ trên mặt cầu bán kính $r$ với pháp tuyến đơn vị hướng ra ngoài $\nu$. Kết quả nói gì về $-\Delta\Phi$ trên $\mathbb{R}^3$?
14. Hãy tìm trị riêng nhỏ nhất $\lambda_1$ của $-\Delta$ trên hình vuông $(0, \pi)^2$ với giá trị 0 trên biên. Với hình vuông $(0, 2\pi)^2$ thì nó là bao nhiêu? Nó cho bất đẳng thức nào giữa $\int |\nabla u|^2$ và $\int u^2$ với các hàm thử $u$ trên hình vuông thứ nhất?
15. Cho $U$ mở và bị chặn, cho $f \in L^2(U)$, và cho $u$ trong không gian năng lượng $V(U)$ thỏa mãn $\int_U \nabla u \cdot \nabla v \, dx = \int_U fv \, dx$ với mọi $v \in V(U)$. Hãy chứng tỏ rằng không có $u$ thứ hai như vậy, và rằng $\lVert \nabla u \rVert_{L^2} \le \lambda_1^{-1/2}\lVert f \rVert_{L^2}$, trong đó $\lambda_1$ là trị riêng nhỏ nhất của $-\Delta$ trên $U$.
