---
title: Đáp án bài kiểm tra
source: content/N9-partial-differential-equations/99-back/01-n9-answers.md
source_hash: "5138125d"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n9-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Ta có $\operatorname{div} F = 3$, nên tích phân thứ nhất bằng $3 \cdot \frac{4}{3}\pi = 4\pi$. Trên mặt cầu $\nu = x$, nên $F \cdot \nu = |x|^2 = 1$, và tích phân thứ hai là diện tích $4\pi$ của mặt cầu. Định lý divergence nói rằng chúng bằng nhau. (N2, Mục 15.4 và 15.5.)
2. Các đạo hàm cấp hai của đa thức là 2, 2 và $-4$, nên toán tử Laplace cho 0. Với $w(r) = r^{-1}$ ta có $w' = -r^{-2}$ và $w'' = 2r^{-3}$, nên $\Delta w = 2r^{-3} - 2r^{-3} = 0$. Cả hai hàm đều điều hòa, hàm thứ hai thì ở ngoài điểm 0. (N2, Mục 6.6.)
3. Mặt cầu bán kính $r$ có diện tích $4\pi r^2$, nên tích phân bằng $\int_0^1 r^2 \cdot 4\pi r^2 \, dr = 4\pi/5$. Thể tích của $B$ là $4\pi/3$, nên trung bình bằng $3/5$. (N2, Mục 11.4.)
4. Từ $x'/x^2 = 1$ ta được $-1/x = t - 1/a$, nên $x(t) = a/(1 - at)$. Nghiệm tồn tại với $t < 1/a$ và tiến ra vô cùng khi $t$ tiến tới $1/a$. Vậy dòng của trường này không xác định với mọi $t$: một điểm với $a > 0$ đi ra xa vô cùng sau thời gian hữu hạn $1/a$. (N4, Mục 3.3, 3.4 và 3.6.)
5. Với $\lambda = \mu^2$ và $\mu > 0$, một nghiệm có $y(0) = 0$ là một bội của $\sin\mu x$, và $\sin\mu = 0$ cho $\mu = k\pi$. Vậy $\lambda = k^2\pi^2$ với $k = 1, 2, \ldots$, và các nghiệm là $c\sin k\pi x$. Nếu $y$ là một nghiệm, hãy nhân phương trình với $y$ rồi tích phân từng phần: $\lambda\int_0^1 y^2 = \int_0^1 y'^2$. Điều này buộc $\lambda > 0$, trừ khi $y' = 0$ khắp nơi, và khi đó $y = 0$. (N4, Mục 7.5.)
6. Ta có $y(x) = (1 - x)\int_0^x s \, ds + x\int_x^1 (1 - s) \, ds = \frac{1}{2}(1 - x)x^2 + \frac{1}{2}x(1 - x)^2 = \frac{1}{2}x(1 - x)$. Vậy $y'' = -1$, và $y(0) = y(1) = 0$. (N4, Mục 7.3.)
7. Hàm $u$ là phần thực của $e^z$, vì $e^{x + iy} = e^x(\cos y + i\sin y)$. Theo tính chất giá trị trung bình, trung bình trên đường tròn bằng $u(0, 0) = 1$, với bán kính này và với mọi bán kính khác. (N5, Mục 8.2.)
8. Ước lượng Cauchy trên đường tròn $|z| = r$ cho $|f^{(k)}(0)| \le k!/r^k$ với mọi $r < 2$. Cho $r$ tiến tới 2. Khi đó $|f^{(k)}(0)| \le k!/2^k$. (N5, Mục 4.3.)
9. Theo định lý Fubini, tích phân bằng lũy thừa bậc $n$ của $\int_{\mathbb{R}} e^{-s^2/(4t)} \, ds$. Phép thế $s = 2\sqrt{t}\,v$ biến tích phân này thành $2\sqrt{t}\int_{\mathbb{R}} e^{-v^2} \, dv = \sqrt{4\pi t}$. Vậy tích phân bằng $(4\pi t)^{n/2}$. (N6, Mục 11.5.)
10. Giả sử $|g| \le C$. Với $t > t_0/2$, đạo hàm theo $t$ của hàm dưới dấu tích phân có giá trị tuyệt đối không vượt quá $Cx^2e^{-t_0x^2/2}$. Chặn trên này khả tích và không phụ thuộc vào $t$, nên bạn có thể lấy đạo hàm dưới dấu tích phân tại $t_0$. (N6, Mục 6.5.)
11. Giá trị $(\eta_\varepsilon * g)(x)$ là tích phân của $\eta_\varepsilon(x - y)$ trên $-1 \le y \le 1$, và $\eta_\varepsilon(x - y)$ triệt tiêu khi $|x - y| \ge \varepsilon$. Vậy giá trị này bằng 1 khi $|x| \le 1 - \varepsilon$ và bằng 0 khi $|x| \ge 1 + \varepsilon$. Giữa hai tập đó, hàm trơn và nhận các giá trị từ 0 đến 1. Với một số hàm $\eta$, các tập mà trên đó hàm bằng 1 và bằng 0 lớn hơn một chút. (N6, Mục 8.6.)
12. Hàm cần tìm là $w(x) = x$. Theo định lý Riesz, $\|\ell\| = \|w\| = (\int_0^1 x^2 \, dx)^{1/2} = 1/\sqrt{3}$. (N7, Mục 2.4.)
13. Toán tử $T$ là giới hạn theo chuẩn của các toán tử chỉ giữ lại $m$ số hạng đầu, vì phần còn lại có chuẩn $(m + 1)^{-2}$. Các toán tử này có hạng hữu hạn, nên $T$ compact. Với một vectơ đơn vị $v = \sum_{k \ge 2} a_k e_k$ ta có $\langle Tv, v \rangle = \sum_{k \ge 2} k^{-2}|a_k|^2 \le 1/4$, và dấu bằng xảy ra với $v = e_2$. Giá trị $1/4$ là trị riêng thứ hai. (N7, Mục 9.2, 10.2 và 10.3.)
14. Nghiệm là $u(\theta, t) = e^{-t}\cos\theta + e^{-9t}\cos 3\theta$. Tại $\theta = 0$ và $t = 1$, các số hạng là $e^{-1}$ và $e^{-9}$, nên số hạng thứ nhất lớn hơn $e^8 \approx 2981$ lần. (N8, Mục 4.5.)
15. Biến đổi của $u''$ là $(2\pi i\xi)^2\hat{u} = -4\pi^2\xi^2\hat{u}$, nên $(1 + 4\pi^2\xi^2)\hat{u} = \hat{f}$ và $\hat{u} = \hat{f}/(1 + 4\pi^2\xi^2)$. Mẫu số không nhỏ hơn 1. Với $u + u'' = f$, thừa số là $1 - 4\pi^2\xi^2$, và nó triệt tiêu tại $\xi = \pm 1/(2\pi)$. Vậy một nghiệm Schwartz chỉ có thể tồn tại khi $\hat{f}$ triệt tiêu tại hai điểm này. (N8, Mục 5.3 và 5.5.)
