---
title: "Liên kết: chuỗi sin trong N4"
source: content/N8-fourier-analysis/02-convergence-summability/09-fejr-sine-series.md
source_hash: "7859e060"
translator: agent
reviewed_by: ""
---

Mục này áp dụng các tiêu chuẩn của chương này cho chuỗi sin của N4. Các chương sau không phụ thuộc vào mục này.

## Chuỗi sin và bài toán biên {#sec:fejr-link-n4 link=N4}

N4 Chương 7 đã tìm các hàm riêng $\sin n\pi t$ của $-y'' = \lambda y$ trên $[0, 1]$ với các điều kiện Dirichlet $y(0) = y(1) = 0$ (@prop:bvp-dirichlet-eigen). Chương đó khai triển các hàm theo các hàm riêng này, với các hệ số
$$ b_n = 2 \int_0^1 f(t) \sin n\pi t \, dt , $$
và nó giả thiết chuỗi hội tụ, như với parabol $t(1 - t)$ của @ex:bvp-sine-series. Sau đó N4 Chương 8 chứng minh sự hội tụ cho các hàm riêng của mọi bài toán Sturm-Liouville chính quy (@thm:strm-expansion). Với $f$ liên tục, chuỗi hội tụ theo chuẩn bình phương trung bình, và nó hội tụ đều khi $f$ thuộc lớp $C^2$ và thỏa mãn các điều kiện biên.

Chuỗi sin là một chuỗi Fourier. Cho $f$ khả tích trên $[0, 1]$, và gọi $g$ là hàm có chu kỳ $2\pi$, lẻ, và bằng $f(\theta / \pi)$ với $0 < \theta < \pi$. Vì $g$ lẻ nên $\hat g(n) = -\frac{i}{\pi} \int_0^\pi f(\theta / \pi) \sin n\theta \, d\theta = -\frac{i}{2} b_n$, và $\hat g(-n) = -\hat g(n)$. Vậy
$$ S_N g(\pi t) = \sum_{n=1}^{N} b_n \sin n\pi t , $$ {#eq:fejr-sine-series}
và mọi kết quả của chương này áp dụng được cho chuỗi sin thông qua $g$. Từ đó có ba hệ quả.

Thứ nhất, cho $f$ có biến phân bị chặn trên $[0, 1]$; một hàm $f$ đơn điệu từng khúc là một ví dụ. Khi đó $g$ có biến phân bị chặn trên đường tròn, và theo @thm:fejr-jordan, chuỗi sin hội tụ tại mọi $t \in (0, 1)$ về $\frac12 \big( f(t+) + f(t-) \big)$. Tại $t = 0$ và $t = 1$, chuỗi hội tụ về $0$, vì $g(0+) + g(0-) = f(0+) - f(0+) = 0$ và $g(\pi+) + g(\pi-) = -f(1-) + f(1-) = 0$, bất kể các giá trị $f(0)$ và $f(1)$. Chuỗi luôn thỏa mãn các điều kiện Dirichlet, ngay cả khi $f$ không thỏa mãn.

Thứ hai, cho $f$ liên tục trên $[0, 1]$ với $f(0) = f(1) = 0$. Khi đó $g$ liên tục trên đường tròn, và theo @thm:fejr-fejer, các trung bình Fejér của chuỗi sin hội tụ đều về $f$. Không cần đạo hàm nào của $f$. Nếu thêm vào đó $f$ trơn từng khúc thì $\sum |b_n| < \infty$, theo lập luận của Mục 2.7, và bản thân chuỗi hội tụ đều. Phần 3 của @thm:strm-expansion đòi hỏi $C^2$.

Thứ ba, nếu $f(0+) \ne 0$, hàm $g$ nhảy tại $0$ một lượng $2 f(0+)$, và hiện tượng Gibbs của Mục 2.7 xuất hiện ở đầu mút của khoảng. Trường hợp đơn giản nhất là $f = 1$. Khi đó $b_n = \frac{4}{n\pi}$ với $n$ lẻ và $0$ với $n$ chẵn, và $g$ là sóng vuông: chuỗi sin là @eq:fejr-square-sum tại $\theta = \pi t$. Nó hội tụ về $1$ tại mỗi $t \in (0, 1)$ và về $0$ tại hai đầu mút, và các tổng riêng $S_N$ của nó vượt lên tới $1.17898$ gần $t = 0$ khi $N$ tăng. Hằng số $1$ không thỏa mãn các điều kiện Dirichlet, và phần 3 của @thm:strm-expansion không áp dụng được. Phần 2 thì áp dụng được, và chỉ cho sự hội tụ theo bình phương trung bình.

Với parabol của @ex:bvp-sine-series, $f(0) = f(1) = 0$ và $f$ trơn, nên tiêu chuẩn Dini, tiêu chuẩn Dirichlet-Jordan và định lý Fejér đều áp dụng được, và các hệ số $b_n$ có độ lớn $n^{-3}$ cho sự hội tụ đều một cách trực tiếp.
