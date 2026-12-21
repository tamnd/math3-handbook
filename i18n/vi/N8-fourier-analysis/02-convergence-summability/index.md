---
title: "Hội tụ và khả tổng: nhân Dirichlet và nhân Fejér"
source: content/N8-fourier-analysis/02-convergence-summability/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Sóng vuông bằng $1$ trên $(0, \pi)$ và bằng $-1$ trên $(-\pi, 0)$. Chuỗi Fourier của nó là $\frac{4}{\pi} \big( \sin\theta + \frac13 \sin 3\theta + \frac15 \sin 5\theta + \cdots \big)$. Tại $\theta = 0$ mọi số hạng đều bằng $0$, nên chuỗi cho $0$, tức trung bình của hai phía của bước nhảy. @fig:fejr-opening cho thấy $S_9$ vượt lên quá $1$ tới $1.18233$ trước khi ổn định. Thêm nhiều số hạng hơn sẽ đẩy đỉnh này về phía bước nhảy, nhưng không hạ thấp nó.

::: figure fig:fejr-opening {fig=n8-fejr-opening width=0.95}
Sóng vuông và tổng riêng $S_9$ của nó trên $[-\pi, \pi]$. Tại bước nhảy, tổng riêng nhận giá trị trung bình $0$. Giá trị lớn nhất của nó là $1.18233$, tại $\theta = \pi/10$, cao hơn mức $1$ của sóng.
:::

Chương 1 đã viết tổng riêng $S_N f$ thành tích chập của $f$ với nhân Dirichlet $D_N$. Nhân này có trung bình $1$, nhưng nó đổi dấu, và giá trị tuyệt đối của nó có trung bình tăng như $\log N$. Vì lý do này, các tổng riêng của một số hàm liên tục phân kỳ. Các trung bình cộng của các tổng riêng thì dùng nhân Fejér, một nhân dương. Các trung bình đó hội tụ với mọi hàm liên tục, và chúng không vượt quá.

## Mục tiêu

Sau chương này, bạn có thể:

- viết $S_N f$ bằng nhân Dirichlet, và ước lượng các hằng số Lebesgue của nó;
- quyết định sự hội tụ tại một điểm bằng nguyên lý địa phương hóa, tiêu chuẩn Dini và tiêu chuẩn Dirichlet-Jordan;
- chứng minh rằng một nhân tốt cho sự hội tụ đều với các hàm liên tục và sự hội tụ trong $L^p$;
- chứng minh định lý Fejér, và suy ra rằng các đa thức lượng giác trù mật trong $C(\mathbb{T})$;
- lấy tổng một chuỗi Fourier bằng phương pháp Abel, và liên hệ nó với bài toán Dirichlet trên hình tròn;
- tính độ vượt quá của hiện tượng Gibbs, $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$ với một bước nhảy từ $-1$ lên $1$;
- xây dựng một hàm liên tục có chuỗi Fourier phân kỳ tại một điểm.

## Kiến thức cần có

Từ Chương 1, bạn cần các hệ số Fourier $\hat f(n)$, các tổng riêng $S_N f$, tích chập trên đường tròn và bổ đề Riemann-Lebesgue. Từ N3, bạn cần nhân Dirichlet và các hằng số Lebesgue của Mục 9.6 (@eq:baire-dirichlet-kernel, @prop:baire-lebesgue-constants), các hàm có biến phân bị chặn (@thm:bv-jordan) và định lý Weierstrass (@lem:sw-landau-kernel, @cor:sw-trigonometric). Từ N5, bạn cần nhân Poisson và bài toán Dirichlet trên hình tròn (@def:harm-poisson-kernel, @thm:harm-dirichlet-disc). Từ N6, bạn cần các không gian $L^p$, các điểm Lebesgue và bất đẳng thức cực đại (@def:ldiff-lebesgue-point, @thm:ldiff-maximal-inequality). Mục 2.8 dùng định lý Banach-Steinhaus của N7 (@thm:omap-banach-steinhaus).

Các hàm trên đường tròn $\mathbb{T}$ là các hàm trên $\mathbb{R}$ có chu kỳ $2\pi$. Tích phân trên đường tròn được lấy trên $[-\pi, \pi]$, và $\lVert f \rVert_p$ là chuẩn với độ đo $d\theta / 2\pi$. Các vô hướng là số phức.
