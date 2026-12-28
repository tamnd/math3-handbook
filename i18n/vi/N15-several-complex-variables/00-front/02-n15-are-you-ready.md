---
title: "Bạn đã sẵn sàng chưa?"
source: content/N15-several-complex-variables/00-front/02-n15-are-you-ready.md
source_hash: "53d1531f"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này lấy từ N5 Giải tích phức, N7 Giải tích hàm, G4 Đa tạp, A7 Đại số giao hoán và A10 Đại số đồng điều. Bài có 15 câu hỏi. Hãy làm với bút chì. Phần lớn mọi người cần khoảng 75 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:n15-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 10 câu trở lên trong 12 câu đầu, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn học tới chương cần đến mục đó trong cuốn sách này. Câu 1, 2, 5, 6 và 10 cần cho Chương 1. Câu 3 và 12 cần cho Chương 2, còn câu 4 cần cho Chương 7. Câu 7, 8 và 9 cần cho Chương 5, còn câu 11 cần cho Chương 11.

Câu 13, 14 và 15 chỉ cần cho Chương 7 đến 10 và cho Mục 12.7 và 12.8. Nếu bạn muốn học tới cột mốc của cuốn sách, bạn có thể để các câu này lại sau.

## Một biến phức

1. Hàm nguyên $f$ thỏa mãn $\lvert f(z) \rvert \le 5 + \lvert z \rvert^{3/2}$ với mọi $z \in \mathbb{C}$. Chỉ ra rằng $f$ là một đa thức có bậc không quá 1.
2. Hàm $f$ chỉnh hình trên đĩa đơn vị, và $f\left(\frac1k\right) = 0$ với $k = 2, 3, 4, \ldots$ Hàm $f$ là hàm nào? Hàm $g(z) = \sin \frac{\pi}{1 - z}$ cũng chỉnh hình trên đĩa đơn vị. Tìm vô hạn không điểm của $g$. Vì sao $g$ không phải là hàm đồng nhất bằng 0?
3. Hàm $f$ chỉnh hình với $0 < \lvert z \rvert < 1$, và $\lvert f(z) \rvert \le \lvert z \rvert^{-1/2}$ ở đó. Chỉ ra rằng $f$ thác triển được thành một hàm chỉnh hình trên đĩa.
4. Đa thức $z^5 - 5z + 1$ có bao nhiêu không điểm trong $\lvert z \rvert < 1$? Đa thức này có bao nhiêu không điểm trong $\lvert z \rvert < 2$? Hãy đếm các không điểm tính cả bội.
5. Các hàm $f_1, f_2, \ldots$ chỉnh hình trên đĩa đơn vị và có $\lvert f_m \rvert \le 1$. Với mỗi $k \ge 2$, các số $f_m\left(\frac1k\right)$ tiến tới 0 khi $m \to \infty$. Chỉ ra rằng $f_m \to 0$ đều trên mỗi tập con compact của đĩa.
6. Đặt $f(z) = z \bar z^2$. Tính $\frac{\partial f}{\partial z}$ và $\frac{\partial f}{\partial \bar z}$. Hàm $f$ khả vi phức tại những điểm nào? Cho $g$ là một hàm chỉnh hình không có không điểm. Chỉ ra rằng $\log \lvert g \rvert$ là hàm điều hòa.

## Không gian Hilbert và phân bố

7. Với $f \in L^2(0, 1)$, đặt $\ell(f) = \int_0^{1/2} f$. Tìm hàm $g$ có $\ell(f) = \int_0^1 \bar g f$ với mọi $f$, và tìm chuẩn của $\ell$. Hằng số nào gần hàm $x$ nhất trong $L^2(0, 1)$, và hằng số này cách $x$ bao xa?
8. Các vectơ $x_m$ hội tụ yếu tới $x$ trong một không gian Hilbert. Chỉ ra rằng $\lVert x \rVert \le \liminf \lVert x_m \rVert$. Nêu một ví dụ về một dãy các vectơ đơn vị hội tụ yếu tới 0. Trong một không gian Hilbert, những dãy nào chắc chắn có một dãy con hội tụ yếu?
9. Giả sử $f_m \to f$ và $f_m' \to g$ trong $L^2(\mathbb{R})$, trong đó $f_m'$ là đạo hàm theo nghĩa phân bố. Chỉ ra rằng $f' = g$. Đây là tính chất nào của toán tử $f \mapsto f'$? Đạo hàm cấp một và đạo hàm cấp hai của phân bố $\lvert x \rvert$ là gì?

## Dạng vi phân và đa tạp

10. Đặt $\omega = \frac{x \, dy - y \, dx}{x^2 + y^2}$ trên mặt phẳng bỏ đi gốc tọa độ. Tính $d\omega$. Dạng $\omega$ có phải là vi phân của một hàm không?
11. Tìm $\int x \, dy \wedge dz$ trên mặt cầu đơn vị của $\mathbb{R}^3$, với pháp tuyến hướng ra ngoài.
12. Tập $K$ là compact, $U$ là tập mở trong $\mathbb{R}^n$, và $K \subset U$. Vì sao có một hàm trơn trên $\mathbb{R}^n$ bằng 1 ở gần $K$ và bằng 0 ở ngoài một tập con compact của $U$? Cho $p$ là một hàm thực trơn trên $\mathbb{R}^n$. Với những số $c$ nào thì tập $p = c$ là một siêu mặt trơn có $dp \ne 0$ tại mỗi điểm?

## Vành và bó

13. Cho $\mathfrak{m} = (x, y)$ là iđêan tối đại của $\mathbb{C}[[x, y]]$. Hai phần tử $x + y^2$ và $y - x^3$ có sinh ra $\mathfrak{m}$ không? Hai phần tử $x + y^2$ và $x - y^2$ có sinh ra iđêan này không?
14. Đặt $R = \mathbb{C}[x, y] / (y^2 - x^3)$. Chỉ ra rằng $R$ là một mở rộng hữu hạn của $\mathbb{C}[x]$, và tìm một cơ sở của $R$ trên $\mathbb{C}[x]$. Số chiều của $R$ là bao nhiêu? Những iđêan nguyên tố nào của $R$ có giao với $\mathbb{C}[x]$ là iđêan $(x)$?
15. Trên đường tròn $S^1$, cho $\mathcal{C}$ là bó các hàm liên tục có giá trị phức, và $\mathcal{C}^*$ là bó các hàm như vậy không có không điểm. Hàm mũ cho ta dãy khớp ngắn nào? Hàm $z$ trên $S^1$ có phải là hàm mũ của một hàm liên tục không? Dãy khớp dài nói gì về $H^1(S^1, \mathbb{Z})$?
