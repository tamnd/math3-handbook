---
title: "Hàm số học và chuỗi Dirichlet"
source: content/T3-analytic-number-theory/01-dirichlet-series/index.md
source_hash: "4a5cd779"
translator: agent
reviewed_by: ""
---

Số 180 có 18 ước, còn số 181 ngay cạnh nó chỉ có hai. Số ước $\tau(n)$ cứ nhảy như vậy mãi, và không có đường cong đơn giản nào đi theo nó. Nhưng hãy cộng các giá trị từ $\tau(1)$ tới $\tau(200)$ rồi chia cho 200. Bạn được $5.49$, và $\log 200$ là $5.30$. Với một triệu số nguyên đầu tiên, trung bình là $13.970$, và lôgarit là $13.816$. Các chấm trong @fig:ands-opening nhảy lung tung, còn trung bình của chúng thì đều đặn.

::: figure fig:ands-opening {fig=t3-ands-opening width=1}
Số ước $\tau(n)$ với $n \le 200$, vẽ bằng các chấm. Đường liền tại $n$ là trung bình của 41 giá trị từ $\tau(n - 20)$ tới $\tau(n + 20)$. Đường cong nét đứt là $\log x + 2\gamma$, trong đó $\gamma = 0.5772\ldots$ là hằng số Euler.
:::

Lôgarit từ đâu ra, và hiệu $0.154$ là gì? Với $\tau$, bạn có thể tìm câu trả lời bằng cách đếm các điểm dưới một hypebol. Chương này còn có một phương pháp dùng được cho nhiều hàm. Ta đưa các giá trị của một hàm số học vào một chuỗi $\sum a_n n^{-s}$, tức là một hàm của biến $s$. Tích của các hàm như vậy là một tổng theo các ước, và một tích theo các số nguyên tố nói rằng mỗi số nguyên có đúng một cách phân tích. Chỗ mà chuỗi thôi hội tụ cho biết tổng các hệ số của nó tăng nhanh đến đâu.

Nửa đầu của chương dựng cuốn từ điển này, và nửa sau tìm các giá trị trung bình, mỗi giá trị kèm một số hạng sai số. Các kết quả cuối cùng là các định lý Mertens về các số nguyên tố không vượt quá $x$, những kết quả tốt nhất có thể chứng minh được trước định lý số nguyên tố.

## Mục tiêu

Sau chương này bạn có thể:

- đổi một tổng theo các số nguyên thành một tích phân bằng phép lấy tổng từng phần, và chặn sai số;
- tìm miền hội tụ của một chuỗi Dirichlet, và nói nó hội tụ đều ở đâu;
- nhân hai chuỗi Dirichlet, và viết chuỗi của một hàm nhân tính theo $\zeta(s)$;
- chứng minh rằng một chuỗi có các hệ số $\ge 0$ có một điểm kỳ dị trên trục thực;
- tìm các giá trị trung bình bằng phương pháp hyperbol, với sai số cỡ $\sqrt x$;
- chứng minh các định lý Mertens, với hằng số $e^{-\gamma}$, và dùng chúng để tìm độ lớn của $\varphi(n)$;
- tính $\mu$, $\Lambda$ và $\tau$ theo từng khối, và tính hằng số Mertens tới mười chữ số.

## Kiến thức cần có

Từ T1 bạn cần các hàm của Chương 5 cùng với tích chập Dirichlet (@def:arf-convolution), các cận của Chebyshev (@thm:cheb-bounds) và phép đếm các tổng của hai bình phương (@prop:sqs-r2). Từ N5 bạn cần giới hạn của các hàm chỉnh hình (@thm:cif-weierstrass), định lý đồng nhất (@thm:cif-identity) và những sự kiện đầu tiên về $\zeta(s)$ (@thm:gz-euler-product, @thm:gz-zeta-continuation). Chữ $p$ luôn là một số nguyên tố.
