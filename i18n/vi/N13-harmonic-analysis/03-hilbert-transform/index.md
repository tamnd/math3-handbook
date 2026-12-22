---
title: "Biến đổi Hilbert"
source: content/N13-harmonic-analysis/03-hilbert-transform/index.md
source_hash: "e195435a"
translator: agent
reviewed_by: ""
---

Trên $L^2(\mathbb{R})$, biến đổi Hilbert nhân biến đổi Fourier với $-i \operatorname{sgn} \xi$. Vậy nó bảo toàn mọi chuẩn $\lVert f \rVert_2$. Nó làm gì với các chuẩn khác $\lVert f \rVert_p$? Như trong @exr:plch-hilbert-interval, biến đổi của khối $1_{[0, 1]}$ là
$$ H 1_{[0,1]}(x) = \frac1\pi \log \Big| \frac{x}{x - 1} \Big| . $$ {#eq:hht-block}
@fig:hht-opening cho thấy hàm này. Khối nằm trong mọi $L^p$. Biến đổi của nó không bị chặn, vì có các lôgarit tại $0$ và $1$. Biến đổi đó cũng không khả tích, vì nó gần với $\frac{1}{\pi x}$ khi $|x|$ lớn. Vậy $H$ không bị chặn trên $L^\infty$ và cũng không bị chặn trên $L^1$. Nhưng tích phân của $|H 1_{[0,1]}|^p$ hữu hạn với mỗi $p$ mà $1 < p < \infty$.

::: figure fig:hht-opening {fig=n13-hht-opening width=0.8}
Khối $1_{[0,1]}$ (nét đứt) và biến đổi Hilbert của nó. Biến đổi này tiến tới $-\infty$ tại $0$ và tới $\infty$ tại $1$, và nó có giá trị $\frac{1}{\pi} \log 2 = 0.2206$ tại $x = 2$. Đường cong $\frac{1}{\pi x}$ (nét mảnh) cho thấy tốc độ giảm.
:::

Chương này chứng minh rằng $H$ bị chặn trên $L^p(\mathbb{R})$ với $1 < p < \infty$, và tìm xem còn lại gì tại $p = 1$. Nhân $\frac{1}{\pi x}$ không khả tích, nên không có cận nào suy ra được từ độ lớn của nhân. Mỗi chứng minh phải dùng việc hai phần của nhân ở hai phía của $0$ triệt tiêu lẫn nhau.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh cận của $H$ trên $L^p$ bằng một đẳng thức đại số, và cho các hằng số với $p = 2, 4, 8, \dots$;
- chứng minh cận yếu tại $p = 1$ bằng cách chia $f$ thành một phần tốt và một phần xấu;
- tìm độ đo của tập mà trên đó $|H 1_E| > \alpha$, với mỗi tập $E$ có độ đo hữu hạn;
- kiểm soát mọi phép cắt của nhân cùng một lúc, và tìm $Hf(x)$ như một giới hạn với hầu khắp $x$;
- suy ra rằng các chuỗi Fourier và các tích phân Fourier hội tụ trong $L^p$ với $1 < p < \infty$;
- chứng minh định lý của Rademacher và Menshov, và nói định lý Carleson thêm được điều gì;
- chuyển các cận sang cho dãy;
- tính các biến đổi Hilbert và các tập mức của chúng.

## Kiến thức cần có

Từ N8 bạn cần biến đổi Hilbert trên $L^2(\mathbb{R})$ (@def:plch-hilbert, @thm:plch-hilbert-unitary, @prop:plch-principal-value) và chuỗi Fourier (@def:fser-partial-sum, @thm:fejr-fejer). Từ Chương 1 bạn cần không gian $L^p$ yếu (@def:hmx-weak-lp), bổ đề mặt trời mọc (@lem:hmx-rising-sun) và @thm:hmx-majorant. Từ Chương 2 bạn cần định lý của Riesz và Thorin (@thm:hip-riesz-thorin) và kiểu yếu hạn chế (@thm:hip-restricted). Từ N6 bạn cần hàm cực đại (@thm:ldiff-maximal-inequality, @prop:ldiff-maximal-lp) và sự hội tụ theo độ đo (@prop:lsp-modes).

Mọi hàm đều nhận giá trị phức trừ khi có nói rõ là thực, và $\log$ là lôgarit tự nhiên. Với $f \in L^2(\mathbb{R})$ ta viết $\hat f$ cho biến đổi $\mathcal{F} f$ của N8. Ký hiệu $S(\mathbb{R})$ là không gian các hàm đơn giản triệt tiêu ở ngoài một tập có độ đo hữu hạn.
