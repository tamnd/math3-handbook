---
title: "Đáp án bài kiểm tra"
source: content/N13-harmonic-analysis/99-back/01-n13-answers.md
source_hash: "73f16767"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án cho @sec:n13-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Trong tọa độ cực, $\int |x|^{-ap} \, dx = 4\pi\int r^{2 - ap} \, dr$. Ở gần 0, tích phân này hữu hạn đúng khi $ap < 3$, và ở gần $\infty$ đúng khi $ap > 3$. Vậy $f$ không thuộc $L^p(\mathbb{R}^3)$ nào. Tập mà trên đó $f > t$ là hình cầu $|x| < t^{-1/a}$ bỏ đi tâm, và độ đo của nó là $\frac{4\pi}{3}t^{-3/a}$. (N6, Mục 11.4.)
2. $\int f^2 \, dx = \int_0^\infty 2t \, m\{f > t\} \, dt$, theo định lý Tonelli. Tập đó rỗng với $t \ge 1$. Vậy tích phân không quá $\int_0^1 2t \cdot \frac{A}{t} \, dt = 2A$. (N6, Mục 7.6.)
3. Các hình cầu có thể chồng lên nhau, nên tổng độ đo của chúng đếm các phần của $\int |f|$ nhiều lần. Bổ đề phủ Vitali chọn từ họ đó các hình cầu $B_i$ rời nhau sao cho các hình cầu $3B_i$, có bán kính gấp ba, phủ hợp của họ. Vậy độ đo của hợp không quá $3^n\sum |B_i| \le \frac{3^n}{\alpha}\sum\int_{B_i}|f| \, dx \le \frac{3^n}{\alpha}\int |f| \, dx$. (N6, Mục 10.2 và 10.3.)
4. Bất đẳng thức Hölder trên khoảng có độ dài 1 cho $|h(x)| \le \lVert g \rVert_{L^p} \cdot 1^{1/p'}$. Với chặn thứ hai, $h$ là tích chập của $g$ với hàm chỉ thị của $[0, 1]$, có tích phân bằng 1. Vậy bất đẳng thức Young cho $\lVert h \rVert_{L^p} \le 1 \cdot \lVert g \rVert_{L^p}$. (N6, Mục 8.2 và 8.6.)
5. Giới hạn là $f(x)$ tại mỗi điểm Lebesgue của $f$, tức hầu khắp nơi, vì các khoảng $(x, x + 1/k)$ co lại đều về $x$. Nó cũng hội tụ trong $L^1$. Chuẩn của $A_k f - f$ không quá chuẩn lớn nhất của $f(\cdot + s) - f$ với $0 \le s \le 1/k$, và chuẩn này dần tới 0, vì phép tịnh tiến liên tục trong $L^1$. (N6, Mục 8.4, 10.4 và 10.5.)
6. $g$ thuộc $L^{p'}$ với $\lVert g \rVert_{L^{p'}} \le A$. Ta chứng minh điều này với $f = |g|^{p' - 1}\overline{\operatorname{sign} g}$ trên tập mà ở đó $|g| \le k$ và $|x| \le k$, rồi cho $k \to \infty$. Định lý Riesz về đối ngẫu của $L^p$ nói rằng mỗi phiếm hàm bị chặn có dạng $f \mapsto \int fg \, dx$ với một $g \in L^{p'}$. (N7, Mục 6.1 và 6.2.)
7. Các hàm có giá compact trù mật trong $L^2$. Nếu $f_k \to f$ với các $f_k$ như vậy, thì $\lVert Tf_k - Tf_l \rVert \le 3\lVert f_k - f_l \rVert$, nên $Tf_k$ là một dãy Cauchy và có một giới hạn. Giới hạn không phụ thuộc vào dãy, và nó là giá trị duy nhất có thể có của một mở rộng liên tục. Các giá trị $Tf_k(x)$ không nhất thiết hội tụ, nhưng một dãy con hội tụ với hầu khắp $x$. (N3, Mục 3.6, và N6, Mục 8.4 và 8.5.)
8. Các chuẩn $\lVert S_N \rVert$ bị chặn, theo định lý Banach-Steinhaus. Với phần thứ hai, cho $\varepsilon > 0$ và lấy $g$ trong tập con trù mật với $\lVert f - g \rVert \le \varepsilon$. Khi đó $\lVert S_N f - f \rVert \le C\varepsilon + \lVert S_N g - g \rVert + \varepsilon$, và số hạng ở giữa dần tới 0. (N7, Mục 5.2.)
9. Với $1 < p < \infty$, một dãy con hội tụ yếu đến một $f$ nào đó với $\lVert f \rVert \le 1$, vì $L^p$ là phản xạ. Với $p = 1$, giả sử một dãy con của $k\,1_{(0, 1/k)}$ hội tụ yếu đến $g$. Thử với $1_{(a, 1)}$ cho $\int_a^1 g \, dx = 0$ với mỗi $a > 0$, nên $g = 0$. Thử với hằng số 1 cho $\int_0^1 g \, dx = 1$, mâu thuẫn. (N7, Mục 7.1, 7.5 và 7.6.)
10. $\hat{f}(\xi) = \frac{\sin \pi\xi}{\pi\xi}$, với giá trị 1 tại 0. Theo định lý Plancherel, $\int |\hat{f}|^2 \, d\xi = \int |f|^2 \, dx = 1$. Nếu $\hat{f}$ khả tích, thì công thức nghịch đảo sẽ làm cho $f$ bằng một hàm liên tục hầu khắp nơi, và các bước nhảy của $f$ cấm điều này. (N8, Mục 5.6, 5.7 và 6.3.)
11. $\hat{g}(\xi) = 2^{-jn}\hat{f}(2^{-j}\xi)$. Vậy $\hat{g}(\xi)$ chỉ có thể khác 0 với $|\xi| \le 2^j$. Phép đổi biến $y = 2^j x$ cho $\lVert g \rVert_{L^p} = 2^{-jn/p}\lVert f \rVert_{L^p}$. (N8, Mục 5.2.)
12. Nhân tử có môđun 1 với $\xi \ne 0$, nên định lý Plancherel cho khẳng định thứ nhất. Bình phương của nó là $-1$, và điều này cho khẳng định thứ hai. Theo phép nghịch đảo, $Hf(x) = 2\pi\int_0^\infty e^{-2\pi\xi}\sin(2\pi x\xi) \, d\xi = 2\pi \cdot \frac{2\pi x}{(2\pi)^2 + (2\pi x)^2} = \frac{x}{1 + x^2}$. (N8, Mục 6.6.)
13. Biến đổi của $\partial_1\partial_2 u$ là $-4\pi^2\xi_1\xi_2\,\hat{u}$, và biến đổi của $\Delta u$ là $-4\pi^2|\xi|^2\,\hat{u}$. Vậy $m(\xi) = \xi_1\xi_2/|\xi|^2$. Chuẩn trên $L^2$ là cận trên cốt yếu của $|m|$. Nó bằng $\frac{1}{2}$, giá trị trên đường thẳng $\xi_1 = \xi_2$. (N8, Mục 12.5.)
14. $\cos 2\pi x = \frac{1}{2}(e^{2\pi ix} + e^{-2\pi ix})$, và biến đổi của $e^{2\pi iax}$ là $\delta_a$, khối lượng điểm tại $a$. Vậy biến đổi là $\frac{1}{2}(\delta_1 + \delta_{-1})$. Hàm này không thuộc $L^1$ và cũng không thuộc $L^2$, nên tích phân không hội tụ và định lý Plancherel không áp dụng được. (N8, Mục 8.4.)
15. $\partial_t\hat{u} = -4\pi^2i|\xi|^2\,\hat{u}$, nên $\hat{u}(\xi, t) = e^{-4\pi^2it|\xi|^2}\hat{f}(\xi)$. Thừa số có môđun 1, nên định lý Plancherel nói rằng chuẩn trong $L^2$ không đổi. Chặn nói rằng giá trị lớn nhất giảm như $|t|^{-n/2}$. Năng lượng giữ nguyên, nên sóng phải lan ra trên một tập ngày càng lớn. (N8, Mục 12.6.)
