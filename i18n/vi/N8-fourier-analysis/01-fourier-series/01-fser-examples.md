---
title: "Các sóng"
source: content/N8-fourier-analysis/01-fourier-series/01-fser-examples.md
source_hash: "335ecce7"
translator: agent
reviewed_by: ""
---

Năm 1807, Joseph Fourier trình bày trước Viện Hàn lâm Paris một luận văn về sự truyền nhiệt. Khẳng định chính của nó là mọi hàm tùy ý trên một khoảng đều là một tổng các hàm sin và cosin. Cuốn sách năm 1822 của ông phát triển khẳng định này [@fourier1822].

## Nhiệt trong một vòng kim loại

Lấy một vòng kim loại mỏng, và gọi $u(\theta, t)$ là nhiệt độ tại góc $\theta$ ở thời điểm $t$. Với các đơn vị thích hợp, dòng nhiệt dọc theo vòng cho phương trình
$$ \frac{\partial u}{\partial t} = \frac{\partial^2 u}{\partial \theta^2} , $$ {#eq:fser-heat}
và $u$ có chu kỳ $2\pi$ theo $\theta$. Với mỗi số nguyên $n$, hàm $e^{-n^2 t} e^{i n \theta}$ là một nghiệm, và mỗi tổng hữu hạn
$$ u(\theta, t) = \sum_{|n| \le N} c_n e^{-n^2 t} e^{i n \theta} . $$
cũng vậy. Tại thời điểm $0$, tổng này là [[trigonometric-polynomial|đa thức lượng giác]] $\sum c_n e^{i n \theta}$. Nếu nhiệt độ ban đầu là một tổng như vậy, mỗi sóng tắt dần theo tốc độ riêng $e^{-n^2 t}$ của nó.

Câu hỏi của Fourier là những nhiệt độ ban đầu nào là tổng kiểu này, với vô hạn số hạng. Cùng câu hỏi đó đã nảy sinh ở thế kỷ mười tám cho dây rung, mà các chuyển động là tổng của các sóng $\sin(n x) \cos(n t)$.

## Các hệ số của một đa thức lượng giác

Viết $e_n(\theta) = e^{i n \theta}$ với $n \in \mathbb{Z}$. Với các số nguyên $m$ và $n$,
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i m \theta} e^{-i n \theta} \, d\theta = \begin{cases} 1 & m = n, \\ 0 & m \ne n, \end{cases} $$ {#eq:fser-orthogonality}
vì với $m \ne n$, hàm $e^{i (m - n) \theta}$ có nguyên hàm $e^{i (m - n) \theta} / (i (m - n))$ với chu kỳ $2\pi$. Vậy nếu $P = \sum_{|m| \le N} c_m e_m$, ta nhân với $e^{-i n \theta}$ và lấy tích phân:
$$ c_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} P(\theta) e^{-i n \theta} \, d\theta . $$
Tích phân ở vế phải có nghĩa với mọi hàm khả tích $f$, không chỉ với một đa thức lượng giác. Nó định nghĩa các hệ số của $f$, và khẳng định của Fourier trở thành: $f$ là tổng của chuỗi $\sum c_n e^{i n \theta}$ với các hệ số này.

## Ba sóng

[Sóng vuông]{.idx}, [sóng tam giác]{.idx} và [sóng răng cưa]{.idx} là các hàm có chu kỳ $2\pi$ lần lượt bằng $\operatorname{sign} \theta$, $|\theta|$ và $\theta$ trên $(-\pi, \pi)$. Mục 1.3 tính các hệ số của chúng, và các chuỗi thu được là
$$ \operatorname{sign} \theta \sim \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\sin k \theta}{k} , \qquad |\theta| \sim \frac{\pi}{2} - \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\cos k \theta}{k^2} , \qquad \theta \sim 2 \sum_{n = 1}^{\infty} \frac{(-1)^{n+1} \sin n \theta}{n} . $$ {#eq:fser-three-waves}
Dấu $\sim$ chỉ có nghĩa là vế phải là chuỗi của hàm. Các tổng theo $k$ chạy trên các số nguyên dương lẻ.

@fig:fser-opening cho thấy các tổng riêng của chuỗi thứ nhất và chuỗi thứ ba, và @fig:fser-triangle trong Mục 1.7 cho thấy các tổng riêng của chuỗi thứ hai.

::: check chk:fser-examples
1. Hãy tìm các hệ số $c_n$ của $P(\theta) = 3 + 2 \cos \theta - \sin 2\theta$.
2. Tổng của chuỗi của sóng răng cưa tại $\theta = \pi$ bằng bao nhiêu? Vì sao nó không bằng $\pi$?
3. Hãy chứng minh rằng trung bình $\frac{1}{2\pi} \int_{-\pi}^{\pi} u(\theta, t) \, d\theta$ của một tổng hữu hạn là nghiệm của @eq:fser-heat không thay đổi theo $t$.
:::
