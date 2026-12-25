---
title: "Công thức tổng Poisson và các hàm theta"
source: content/N8-fourier-analysis/07-poisson-summation/index.md
source_hash: "b9b60b7b"
translator: agent
reviewed_by: ""
---

$\sum_{n \in \mathbb{Z}} \frac{1}{1 + n^2}$ lớn bao nhiêu? Các số hạng giảm chậm. Tổng trên $|n| \le 1000$ là $3.1513491$, và phần bị bỏ lại vẫn còn khoảng $0.002$. Bây giờ lấy một tổng khác, $\sum_{k \in \mathbb{Z}} \pi e^{-2\pi |k|}$. Các số hạng của nó với $|k| \le 1$ cho $3.1533261$, và các số hạng với $|k| \le 3$ cho $3.1533481$, với sai số dưới $10^{-10}$. Hai chuỗi, vẽ trong @fig:psum-opening, có cùng tổng.

::: figure fig:psum-opening {fig=n8-psum-opening width=0.95}
Hai chuỗi có tổng $\pi \coth \pi = 3.1533481$. (a) Các số hạng $\frac{1}{1 + n^2}$ với $|n| \le 10$, giảm như $\frac{1}{n^2}$. (b) Các số hạng $\pi e^{-2\pi |k|}$ với $|k| \le 3$: số hạng giữa là $\pi$, hai số hạng kế tiếp mỗi số là $0.00587$, và các số hạng khác không nhìn thấy được.
:::

Các số hạng ở bên phải là các giá trị tại các số nguyên của biến đổi Fourier của $\frac{1}{1 + x^2}$. Với mọi hàm giảm đủ nhanh cùng với biến đổi của nó, tổng trên các số nguyên của hàm bằng tổng trên các số nguyên của biến đổi. Chứng minh nối hai nửa của cuốn sách này. Nó quấn một hàm trên đường thẳng quanh đường tròn và khai triển kết quả thành chuỗi Fourier.

Công thức cho nhân nhiệt trên đường tròn dưới dạng một tổng các hàm Gauss và chứng minh quy luật của hàm theta. Từ quy luật này suy ra phương trình hàm của hàm zeta và giá trị của một tổng của Gauss. Công thức cũng giải thích vì sao có thể lưu một âm thanh dưới dạng một danh sách các số.

## Mục tiêu

Sau chương này, bạn có thể:

- quấn một hàm khả tích quanh đường tròn, và tìm các hệ số Fourier của kết quả từ biến đổi Fourier;
- phát biểu và chứng minh công thức tổng Poisson trên $\mathbb{R}$ và cho một dàn trong $\mathbb{R}^n$, và đưa ra một hàm mà công thức sai;
- tính một tổng hội tụ chậm từ một tổng hội tụ nhanh, và giải thích vì sao công thức hình thang chính xác đến thế cho một hàm Gauss;
- chứng minh quy luật biến đổi của hàm theta, và tính $\vartheta(t)$ với đầy đủ độ chính xác từ nhiều nhất bảy số hạng cho mọi $t > 0$;
- tính tổng Gauss bậc hai theo một số nguyên dương bất kỳ làm môđun;
- chứng minh định lý lấy mẫu, tìm tốc độ Nyquist của một tín hiệu, và chặn sai số của một tổng bị cắt và của một tốc độ quá thấp.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ số Fourier (@def:fser-fourier-coefficient), tính duy nhất (@thm:fser-uniqueness) và định lý về các hệ số khả tổng (@thm:fser-absolute-convergence). Từ các Chương 3 và 4 bạn cần đẳng thức Parseval (@thm:ltwo-parseval-fejer) và nhân nhiệt (@def:fwrk-heat-kernel). Từ Chương 5 bạn cần các biến đổi của @ex:ftr-four, các quy tắc của @prop:ftr-rules, hàm Gauss (@thm:ftr-gaussian), không gian Schwartz (@def:ftr-schwartz) và phép nghịch đảo (@thm:ftr-inversion). Mục 7.6 cũng dùng phép biến đổi trên $L^2(\mathbb{R})$ (@def:plch-transform-l2, @thm:plch-plancherel). Từ N5 bạn cần định lý đồng nhất (@thm:cif-identity) và hàm theta (@def:gz-theta).
