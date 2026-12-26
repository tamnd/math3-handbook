---
title: "Định lý Bombieri-Vinogradov"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/index.md
source_hash: "d126efd4"
translator: agent
reviewed_by: ""
---

Có 78498 số nguyên tố không vượt quá $x = 10^6$. Với một môđun $q$, chúng chia nhau $\varphi(q)$ lớp, và mỗi lớp phải được khoảng $\frac{\operatorname{li}(x)}{\varphi(q)}$ số. Một trong các lớp là lớp xấu nhất. @fig:anbv-opening cho thấy sai số của lớp đó với mỗi $q \le 300$.

::: figure fig:anbv-opening {fig=t3-anbv-opening width=0.98}
Chấm: sai số lớn nhất $|\pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)}|$ trên các lớp $a$ nguyên tố cùng nhau với $q$, với $x = 10^6$ và mỗi $q \le 300$. Vạch nhỏ: các mốc $\frac{\sqrt x}{\varphi(q)}$ dưới 180.
:::

Mọi sai số này đều nhỏ, và giả thuyết Riemann tổng quát nói rằng chúng luôn nhỏ. Tính đến tháng 12 năm 2026, giả thuyết này chưa có chứng minh nào đã được bình duyệt, ngay cả cho một môđun riêng lẻ. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết này cho mọi môđun [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Chương này chứng minh rằng các sai số nhỏ khi lấy trung bình theo các môđun. Ta cộng các sai số lớn nhất với mọi $q$ tới gần $\sqrt x$. Tổng này nhỏ hơn $x$ một thừa số là lũy thừa cố định bất kỳ của $\log x$. Trong nhiều ứng dụng, điều này làm được công việc của giả thuyết.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển sai số trong một lớp sang các đặc trưng nguyên thủy, và nói mỗi bước tốn bao nhiêu;
- chứng minh định lý giá trị trung bình cho $\psi(y, \chi)$ từ đồng nhất thức Vaughan và sàng lớn;
- chứng minh định lý Bombieri-Vinogradov, và chỉ ra bước duy nhất mà chứng minh không cho cách tính hằng số;
- tìm trung bình bình phương của các sai số với các môđun tới $x$, và số trung bình các ước của $p - 1$;
- nói một mức phân bố là gì, và tính các sai số với mọi môđun tới $Q$.

## Kiến thức cần có

Chương này kết hợp ba công cụ: đồng nhất thức Vaughan (@thm:anex-vaughan), sàng lớn song tuyến tính với một giá trị lớn nhất (@thm:anls-bilinear) và định lý Siegel-Walfisz (@thm:ansg-siegel-walfisz). Ta cũng dùng các đặc trưng nguyên thủy (@thm:anch-primitive), bất đẳng thức Pólya-Vinogradov (@thm:anch-polya-vinogradov) và bất đẳng thức Brun-Titchmarsh (@thm:anls-brun-titchmarsh).

Như trong Chương 8, $\operatorname{li}(x) = \int_2^x \frac{dt}{\log t}$. Tổng $\sum^*_{\chi \bmod q}$ chạy trên các đặc trưng nguyên thủy modulo $q$. Trong chương này, $C$ không có chỉ số là số $\frac{\zeta(2)\zeta(3)}{\zeta(6)} = 1.9436\ldots$ của @lem:anbv-phi-sum.
