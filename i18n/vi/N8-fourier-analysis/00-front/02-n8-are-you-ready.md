---
title: "Bạn đã sẵn sàng chưa?"
source: content/N8-fourier-analysis/00-front/02-n8-are-you-ready.md
source_hash: "3e24a7e7"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra những kỹ năng mà sách này dùng từ N5 Giải tích phức và N7 Giải tích hàm, và từ N6 Độ đo, N3 Giải tích thực và A2 Đại số tuyến tính nâng cao trong bao đóng của chúng. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:n8-answers, và mỗi đáp án chỉ ra mục của N5, N6, N7, N3 hoặc A2 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của nó chỉ ra trước khi tới chương của sách này cần đến nó. Các câu 4, 5, 7, 8, 10 và 15 cần từ Chương 1 trở đi, và các câu 2 và 14 cần từ Chương 2 trở đi. Các câu 9 và 12 cần cho Chương 3, và các câu 1, 3 và 6 cần cho Chương 5. Câu 11 cần cho Chương 6, và câu 13 cần cho Chương 9.

## Giải tích phức

1. Tính $\int_{-\infty}^{\infty} dx/(1 + x^2)$ bằng định lý thặng dư, với một nửa hình tròn trong nửa mặt phẳng trên. Sau đó tính $\int_{-\infty}^{\infty} \cos x/(1 + x^2) \, dx$ theo cùng cách, với $e^{iz}$ thay cho $\cos z$.
2. Với $0 \le r < 1$, đặt $P_r(t) = (1 - r^2)/(1 - 2r\cos t + r^2) = \sum_{n \in \mathbb{Z}} r^{|n|} e^{int}$. Tính tích phân Poisson $\frac{1}{2\pi}\int_{-\pi}^{\pi} P_r(\varphi - t)\cos t \, dt$. Đó là hàm điều hòa nào của $x + iy = re^{i\varphi}$?

## Độ đo và tích phân

3. Tính $\int_{\mathbb{R}^2} e^{-(x^2 + y^2)} \, dx \, dy$ trong tọa độ cực. Suy ra giá trị của $\int_{\mathbb{R}} e^{-x^2} \, dx$ và $\int_{\mathbb{R}} e^{-\pi x^2} \, dx$.
4. Tìm các chuẩn $\|f\|_1$ và $\|f\|_2$ của $f(x) = e^{-|x|}$ trên $\mathbb{R}$.
5. Cho $f = g = 1_{[0, 1]}$ trên $\mathbb{R}$. Tính $f * g$ và các chuẩn của nó trong $L^1$ và trong $L^2$. Kiểm tra bất đẳng thức Young $\|f * g\|_p \le \|f\|_1 \|g\|_p$ với $p = 1$ và với $p = 2$.
6. Chứng minh rằng $\int_{\mathbb{R}} e^{-x^2}\cos(tx) \, dx$ dần tới $\int_{\mathbb{R}} e^{-x^2} \, dx$ khi $t \to 0$. Định lý nào cho phép bạn đưa giới hạn vào trong tích phân, và với chặn nào?
7. Cho $f(x, y) = e^{-|x| - |y|}$ trên $\mathbb{R}^2$. Vì sao bạn có thể lấy tích phân $f$ theo thứ tự nào cũng được? Tính $\int_{\mathbb{R}^2} f$.
8. Gọi $\mu$ là độ đo Haar của nhóm đường tròn $\mathbb{T} = \{z \in \mathbb{C} : |z| = 1\}$ với $\mu(\mathbb{T}) = 1$. Tìm độ đo của cung $\{e^{it} : 0 \le t \le \pi/3\}$.

## Không gian Hilbert và toán tử

9. Trong $L^2[-\pi, \pi]$, tìm hình chiếu của $f(x) = x$ lên bao tuyến tính của $1$, $\cos x$ và $\sin x$. Tìm bình phương khoảng cách từ $f$ tới bao tuyến tính này.
10. Tính các hệ số $c_n = \frac{1}{2\pi}\int_{-\pi}^{\pi} \theta e^{-in\theta} \, d\theta$ của sóng răng cưa. Bất đẳng thức Bessel nói gì về $\sum_{n=1}^{N} 1/n^2$?
11. Cho $g = 1_{[0, 1]}$, và đặt $Tf = f * g$ trên $L^2(\mathbb{R})$. Chứng minh rằng $\|T\| \le 1$. Tính $\|Tf\|_2$ với $f = 1_{[0, n]}$, và tìm $\|T\|$.
12. Hãy cho một dãy hàm trên $[0, 1]$ dần tới 0 trong $L^2$ và không hội tụ tại điểm nào của $[0, 1]$.

## Đại số tuyến tính và giải tích thực

13. Với $N = 4$, biến đổi Fourier rời rạc của A2 là $X_k = \frac{1}{2}\sum_{j=0}^{3} e^{-2\pi ijk/4} x_j$. Tính nó cho $x = (1, 1, 0, 0)$, và kiểm tra rằng $\|X\| = \|x\|$.
14. Tìm biến phân toàn phần của $\sin x$ trên $[0, 2\pi]$.
15. Chứng minh rằng $\sum_{k=1}^{\infty} \cos(kx)/k^2$ hội tụ đều trên $[0, 2\pi]$. Dùng tiêu chuẩn M để chặn khoảng cách từ tổng của nó tới tổng riêng $\cos x + \cos(2x)/4$.
