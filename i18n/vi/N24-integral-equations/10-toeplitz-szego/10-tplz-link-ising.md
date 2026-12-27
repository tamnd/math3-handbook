---
title: "Liên kết: nam châm"
source: content/N24-integral-equations/10-toeplitz-szego/10-tplz-link-ising.md
source_hash: "f807d9db"
translator: agent
reviewed_by: ""
---

Mục này nối chương này với một mô hình của nam châm và với việc tính toán các tín hiệu trong C6. Không có phần nào về sau phụ thuộc vào mục này. Các khẳng định về nam châm được phát biểu bằng lời và không có chứng minh. Bạn có thể tìm thấy chúng trong [@mccoywu1973] và trong bài tổng quan [@deiftitskrasovsky2013].

## Mô hình Ising phẳng {#sec:tplz-link-magnet}

Tại mỗi điểm $(i, j)$ của một lưới vuông có một nam châm nhỏ, gọi là một *spin*, hướng lên hoặc hướng xuống. Ta viết $\sigma_{i,j} = 1$ hoặc $-1$. Các spin lân cận ưa cùng một hướng, và độ mạnh của sự ưa thích này là một số $J_1 > 0$ theo một phương của lưới và $J_2 > 0$ theo phương kia. Nhiệt làm rối loạn trật tự. Ở nhiệt độ $T$, mỗi cách sắp xếp các spin có một xác suất, và xác suất này giảm theo năng lượng của cách sắp xếp chia cho $k_B T$, trong đó $k_B$ là hằng số Boltzmann.

Một spin phụ thuộc mạnh đến mức nào vào một spin khác ở xa? Câu trả lời là giá trị trung bình của tích của hai spin. Nếu giá trị này tiến tới 0 khi khoảng cách tăng, thì không có trật tự ở khoảng cách xa. Nếu nó tiến tới một số dương $M^2$, thì vật liệu là một nam châm mà không cần tác động từ bên ngoài, và $M$ là *độ từ hóa tự phát* của vật liệu.

Với hai spin trên một đường chéo của lưới, giá trị trung bình này là một định thức Toeplitz:
$$ \langle \sigma_{1,1} \, \sigma_{1+n, 1+n} \rangle = D_n(\varphi) , \qquad \varphi(z) = \Big( \frac{1 - k/z}{1 - kz} \Big)^{1/2} , \qquad k = \Big( \sinh \frac{2J_1}{k_B T} \, \sinh \frac{2J_2}{k_B T} \Big)^{-1} . $$ {#eq:tplz-ising}
Số $k$ tăng theo nhiệt độ. Giá trị $k = 1$ ứng với *nhiệt độ tới hạn* $T_c$.

## Ba trường hợp {#sec:tplz-link-magnet-cases}

*Dưới nhiệt độ tới hạn.* Ở đây $0 < k < 1$. Lôgarit $b = \frac12 \log(1 - \frac kz) - \frac12 \log(1 - kz)$ có các hệ số $b_0 = 0$ và $b_l = \frac{k^l}{2l}$, $b_{-l} = - \frac{k^l}{2l}$ với $l \ge 1$. Vậy $G = 1$, và định lý giới hạn mạnh cho
$$ \lim_{n \to \infty} D_n(\varphi) = \exp \Big( - \sum_{l=1}^{\infty} \frac{k^{2l}}{4l} \Big) = (1 - k^2)^{1/4} , \qquad M = (1 - k^2)^{1/8} . $$ {#eq:tplz-magnetization}
Với $J_1 = J_2$, công thức cho các giá trị sau:

| $T / T_c$ | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 |
| --- | --- | --- | --- | --- | --- | --- |
| $k$ | 0.1250 | 0.2363 | 0.3814 | 0.5582 | 0.7647 | 0.8789 |
| $M$ | 0.9980 | 0.9928 | 0.9805 | 0.9544 | 0.8959 | 0.8311 |

Độ từ hóa vẫn lớn hơn 0.98 cho đến $T = 0.7 \, T_c$, rồi giảm về 0 với số mũ $\frac18$.

*Tại nhiệt độ tới hạn.* Với $k = 1$, thương là $\frac{1 - 1/z}{1 - z} = - \frac1z$. Vậy $\varphi = e^{-i(\theta - \pi)/2}$ với $0 < \theta < 2\pi$. Đây là một bước nhảy với $\beta = - \frac12$. Theo @thm:tplz-fisher-hartwig, tương quan giảm như $n^{-1/4}$. Nếu không kể phép đổi biến $\theta \mapsto -\theta$, đây là ký hiệu trong @ex:tplz-jump, và bảng ở đó cho các tương quan tại nhiệt độ tới hạn.

*Trên nhiệt độ tới hạn.* Với $k > 1$, ta đưa các nhân tử $-\frac kz$ và $-kz$ ra khỏi tử số và mẫu số. Ta được $\varphi = \frac1z \, \big( \frac{1 - z/k}{1 - 1/(kz)} \big)^{1/2}$ với dấu đúng của căn. Nhân tử $\frac1z$ quay một vòng quanh 0. Theo @exr:tplz-winding-one, dùng cho $\tilde\varphi$, các định thức tiến tới 0, và không có nam châm.

Lars Onsager công bố công thức của $M$ năm 1948 và không bao giờ đăng một chứng minh nào. Câu hỏi về giới hạn đúng của $D_n / G^n$ đến với Szegő theo con đường này, và nó dẫn tới bài báo năm 1952 của ông. Phép tính $M$ đầu tiên được đăng là của Chen Ning Yang, bằng một phương pháp khác [@yang1952]. Elliott Montroll, Renfrey Potts và John Ward đã dùng các định thức Toeplitz và định lý giới hạn mạnh năm 1963 [@montrollpottsward1963].

## Hệ phương trình Toeplitz {#sec:tplz-link-toeplitz-systems link=C6}

C6 gặp các ma trận $T_n(a)$ khi khử tác động của một bộ lọc hoặc dự báo một tín hiệu (@def:fftp-toeplitz). Ở đó, ký hiệu là biến đổi của bộ lọc. Với biến đổi Fourier nhanh, một phép nhân với $T_n(a)$ tốn cỡ $n \log n$ phép toán (@prop:fftp-toeplitz-product). Chương trình của ta trong @alg:tplz-determinant không dùng điều này và cần cỡ $n^3$ phép toán.

Để giải $T_n(a) x = y$ với $a > 0$, C6 dùng phương pháp gradient liên hợp với một ma trận tuần hoàn $C_n$ làm công cụ hỗ trợ. Phần lớn các trị riêng của $C_n^{-1} T_n(a)$ gần với 1 (@thm:fftp-circulant-preconditioner). Điều này phù hợp với @thm:tplz-distribution: các trị riêng của $C_n$ gần với các giá trị của $a$ tại $n$ điểm cách đều, và các trị riêng của $T_n(a)$ có cùng phân bố khi $n$ lớn. Định lý của C6 nói nhiều hơn, vì nó so sánh chính hai ma trận.
