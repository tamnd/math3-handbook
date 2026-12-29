---
title: "Bạn đã sẵn sàng chưa?"
source: content/C17-convex-analysis/00-front/02-c17-are-you-ready.md
source_hash: "71729665"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ C4 Tối ưu hóa và N7 Giải tích hàm, và từ N2, N3 và G1, các cuốn làm nền tảng cho chúng. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối sách, trong @sec:c17-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 11 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 và 2 cần cho Chương 1 và 7, Câu 3 cần cho Chương 2 và 3, và Câu 4 cần cho Chương 4, 6 và 9. Câu 5 cần cho Chương 7, Câu 6 cần cho Chương 11 và 12, và Câu 7 cần cho Chương 5 và 7.

Các Câu 8 đến 12 nói về N7. Phần I và II cần chúng, và các mục của Phần III và IV có dùng Phần I cũng vậy. Bạn có thể đọc Chương 7, hoặc Mục 11.2 đến 11.4 và 12.2 đến 12.4, mà không cần chúng. Câu 8 cần cho các Chương 1 đến 3, Câu 9 cần cho Chương 1 và 2, và Câu 10 cần cho Chương 1, 2 và 5. Câu 11 cần cho Chương 4 và 6, và Câu 12 cần cho Chương 2, 4 và 5. Câu 13 cần cho Chương 6 và 11, Câu 14 cần cho Chương 1 và 2, và Câu 15 cần cho Chương 1 và 4.

## Tính lồi và tối ưu hóa

1. Cho $C$ là hình tròn đơn vị đóng của mặt phẳng, và cho $y = (3, 4)$. Tìm điểm của $C$ gần $y$ nhất. Sau đó tìm một vectơ $a$ và một số $\beta$ sao cho $\langle a, x \rangle < \beta < \langle a, y \rangle$ với mọi $x \in C$.
2. Dùng các nhân tử không âm, chứng minh rằng hệ $x_1 + x_2 \le 2$, $x_1 \ge 2$, $x_2 \ge 1$ vô nghiệm.
3. Tìm các hàm liên hợp của $f(x) = x^2/2$ và $g(x) = \lvert x \rvert$ trên $\mathbb{R}$. Dưới vi phân của $g$ tại 0 là gì, và tại 2 là gì?
4. Cực tiểu hóa $x_1^2 + x_2^2$ với điều kiện $x_1 + x_2 \ge 2$. Tính hàm đối ngẫu $q(\lambda)$ và giá trị lớn nhất của nó. Điều kiện nào bảo đảm, ngay cả khi bạn chưa tính, rằng giá trị của bài toán và giá trị của bài toán đối ngẫu bằng nhau?
5. Cực đại hóa $x_1 + x_2$ với các điều kiện $x_1 + 2x_2 \le 4$, $3x_1 + x_2 \le 6$ và $x_1, x_2 \ge 0$. Viết bài toán đối ngẫu, và chứng minh đáp số của bạn bằng một điểm của bài toán đó.
6. Với $t > 0$, cho $\varphi_t(x) = tx - \log x$ trên $(0, \infty)$. Tìm điểm cực tiểu của nó. Giá trị $x$ tại điểm này cách infimum của $x$ trên $(0, \infty)$ bao xa? Tính bước của phương pháp Newton cho $\varphi_1$ từ $x = 1/2$, và độ giảm Newton ở đó.
7. Toán tử gần kề của $\lvert x \rvert$ biến $v$ thành điểm cực tiểu của $\lvert x \rvert + \frac{1}{2}(x - v)^2$. Tính nó tại $v = 3$, $v = 1/2$ và $v = -2$. Vì sao nó không bao giờ làm tăng khoảng cách giữa hai điểm?

## Giải tích hàm

8. Cho $F(f) = \int_0^1 x f(x) \, dx$ trên $L^3[0, 1]$. Tìm chuẩn của $F$ và một hàm mà tại đó chuẩn đạt được. Bây giờ cho $G(x) = \sum_{n \ge 1} \left(1 - \frac{1}{n}\right) x_n$ trên $\ell^1$. Tìm chuẩn của nó. Chuẩn này có đạt được không?
9. Cho $e_n$ là các vectơ đơn vị của $\ell^2$. Chứng minh rằng $e_n$ dần yếu tới 0 nhưng không dần tới 0 theo chuẩn. Tìm các tổ hợp lồi của các $e_n$ dần tới 0 theo chuẩn.
10. Cho $f$ là một hàm lồi liên tục trên một hình cầu đóng của một không gian Hilbert. Vì sao $f$ có một điểm cực tiểu, dù nói chung hình cầu này không compact?
11. Cho $T_n$ là các toán tử bị chặn từ một không gian Banach $X$ vào một không gian định chuẩn $Y$ sao cho $T_n x$ hội tụ với mỗi $x \in X$. Bạn nói được gì về chuẩn của các $T_n$ và về giới hạn? Trên không gian các dãy hữu hạn với chuẩn $\max_k \lvert x_k \rvert$, cho $T_n x = n x_n$. Điều gì hỏng ở đây?
12. Viết dạng yếu của $-u'' + u = f$ trên $(0, 1)$ với $u(0) = u(1) = 0$, cho $f \in L^2(0, 1)$. Định lý nào cho một nghiệm duy nhất, và trong không gian nào?

## Giải tích và tôpô

13. Cho $f(x_1, x_2) = \log(e^{x_1} + e^{x_2})$. Tìm gradient và ma trận Hesse của nó tại 0, và viết công thức Taylor cấp hai ở đó. Dạng toàn phương trong công thức này có xác định dương không?
14. Cho $C$ là một tập con lồi đóng của một không gian Banach $X$ sao cho $X$ là hợp của các tập $nC$ với $n = 1, 2, 3, \ldots$. Chứng minh rằng $C$ có một điểm trong.
15. Cho $K$ là một không gian compact khác rỗng. Cho $f \colon K \to \mathbb{R}$ là một hàm sao cho $\{f \le a\}$ đóng với mỗi số thực $a$. Chứng minh rằng $f$ có giá trị nhỏ nhất.
