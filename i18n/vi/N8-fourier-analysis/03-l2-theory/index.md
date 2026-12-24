---
title: "Lý thuyết $L^2$ và đẳng thức Parseval"
source: content/N8-fourier-analysis/03-l2-theory/index.md
source_hash: "6a6cd35b"
translator: agent
reviewed_by: ""
---

Năng lượng của một sóng được chia cho các họa âm của nó như thế nào? Sóng tam giác $|\theta|$ có năng lượng $\frac{1}{2\pi} \int_{-\pi}^{\pi} \theta^2 \, d\theta = \frac{\pi^2}{3}$. Trung bình $\frac{\pi}{2}$ của nó mang $\frac{\pi^2}{4}$ trong số đó, các họa âm $e^{\pm i\theta}$ mang phần lớn phần còn lại, và các họa âm cao hơn mang ngày càng ít. @fig:ltwo-opening cho thấy tổng các phần bằng toàn bộ năng lượng.

::: figure fig:ltwo-opening {fig=n8-ltwo-opening width=0.95}
(a) Các năng lượng $|\hat f(n)|^2$ của sóng tam giác với $|n| \le 7$. Cột tại $0$ là $\frac{\pi^2}{4} \approx 2.4674$, các cột tại $\pm 1$ là $\frac{4}{\pi^2} \approx 0.4053$, và các cột chẵn khác bằng $0$. (b) Năng lượng $\sum_{|n| \le N} |\hat f(n)|^2$ của $S_N f$ với $N = 0, \dots, 9$, và năng lượng $\frac{\pi^2}{3} \approx 3.2899$ của $f$ (nét đứt).
:::

Việc các năng lượng cộng lại thành toàn bộ chính là đẳng thức Parseval, mà N7 đã chứng minh cho mọi hệ trực chuẩn đầy đủ. Chương này chứng minh lại nó từ định lý Fejér. Sau đó chương đồng nhất $L^2(\mathbb{T})$ với không gian các dãy bình phương khả tổng, đọc độ trơn và sự hội tụ tuyệt đối từ các hệ số, mở rộng các hệ số cho độ đo, và tính tổng các chuỗi $\sum 1/n^{2k}$.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh tính đầy đủ của hệ lượng giác và đẳng thức Parseval từ các trung bình Fejér, và dùng chúng để tính tổng chuỗi;
- chứng minh định lý Riesz-Fischer trên đường tròn, và chuyển qua lại giữa một hàm của $L^2(\mathbb{T})$ và dãy các hệ số của nó;
- quyết định với những $s$ nào thì một hàm nằm trong không gian Sobolev $H^s(\mathbb{T})$, và chứng minh rằng chuỗi của nó hội tụ tuyệt đối khi $s > \frac12$;
- chứng minh định lý Bernstein về hội tụ tuyệt đối cho các hàm Hölder với số mũ $\alpha > \frac12$;
- tính các hệ số Fourier-Stieltjes của một độ đo, và chứng minh định lý Herglotz về các dãy xác định dương;
- tính $\zeta(2k)$ từ chuỗi Fourier của các đa thức Bernoulli.

## Kiến thức cần có

Từ Chương 1 và 2, bạn cần các hệ số $\hat f(n)$, các tổng riêng $S_N f$ và quy tắc đạo hàm (@def:fser-fourier-coefficient, @def:fser-partial-sum, @prop:fser-derivative), cùng các trung bình Fejér với định lý Fejér (@def:fejr-cesaro-mean, @thm:fejr-fejer). Từ N6, bạn cần tính đầy đủ của $L^2$ (@thm:lsp-riesz-fischer), các hàm liên tục tuyệt đối (@thm:ldiff-ftc) và định lý biểu diễn Riesz (@thm:rmk-riesz). Từ N7, bạn cần bất đẳng thức Bessel và đẳng thức Parseval (@prop:hilb-bessel, @thm:hilb-parseval). Mục 3.7 dùng các giá trị của $\zeta$ từ N5 (@eq:gz-zeta-even).
