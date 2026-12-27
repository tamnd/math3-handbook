---
title: "Nhân Hilbert-Schmidt và khai triển theo hàm riêng"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/index.md
source_hash: "6b54b917"
translator: agent
reviewed_by: ""
---

Một nhân $k(x, y)$ trên một hình vuông viết được thành một tổng các tích $s_n \, a_n(x) \, b_n(y)$, trong đó các số $s_n$ giảm về 0. Nếu ta dừng khi sai số là $10^{-6}$, thì nhân $e^{-(x - y)^2}$ cần 5 tích, còn nhân $\min(x, y)$ cần 1507 tích. @fig:hske-decay cho thấy lý do.

::: figure fig:hske-decay {fig=n24-hske-decay width=0.75}
Các số $s_n$ của hai nhân $\min(x, y)$ và $e^{-(x - y)^2}$ trên $[0, 1]^2$, trên thang lôgarit. Đường nét đứt nằm ở mức $10^{-6}$.
:::

Các số $s_n$ là các giá trị kỳ dị của toán tử tích phân $K$ với nhân $k$. Chương này đặt hai câu hỏi về chúng. Câu hỏi thứ nhất là các số này giảm nhanh đến mức nào. Câu trả lời nằm ở độ trơn của nhân: mỗi đạo hàm cho thêm một lũy thừa của $\frac1n$, còn một nhân giải tích cho một dãy hình học.

Câu hỏi thứ hai là tốc độ này có ý nghĩa gì đối với phương trình $K f = g$ với hàm ẩn $f$. Ở đây, giảm nhanh lại là điều xấu. Một sai số nhỏ của dữ kiện theo hướng thứ $n$ bị chia cho $s_n$, nên nó có thể phá hỏng nghiệm. Ta sẽ tìm xem với những $g$ nào thì phương trình có nghiệm, và thay phương trình bằng một phương trình ổn định.

Giữa hai nửa của chương là một bất đẳng thức của Hermann Weyl cho các nhân không đối xứng. Bất đẳng thức này chặn các trị riêng bằng các giá trị kỳ dị. Mục cuối dành cho các nhân có giá trị dương.

## Mục tiêu

Sau chương này bạn có thể:

- viết một nhân trong $L^2$ thành một chuỗi các tích của những hàm kỳ dị, và tính chuỗi ấy bằng một công thức cầu phương;
- nói được một nhân xấp xỉ được tốt đến mức nào bằng $N$ tích, và chứng minh rằng không có xấp xỉ nào tốt hơn;
- chặn các giá trị kỳ dị của một nhân nhờ các đạo hàm hoặc nhờ thác triển giải tích của nhân ấy;
- chặn các trị riêng của một toán tử compact tổng quát bằng các giá trị kỳ dị của nó;
- dùng tiêu chuẩn Picard để quyết định một phương trình loại một có nghiệm hay không, và nói được phương trình ấy phản ứng thế nào với các sai số;
- tính một nghiệm thay thế ổn định bằng phương pháp Tikhonov, và chọn tham số của phương pháp theo độ lớn của các sai số;
- tìm trị riêng lớn nhất của một nhân dương và hàm riêng dương của nó, với các cận từ cả hai phía.

## Kiến thức cần có

Chương này tiếp nối chương về toán tử compact trong N7. Bạn cần các giá trị kỳ dị của một toán tử compact và khai triển Schmidt (@def:cst-singular-values, @thm:cst-schmidt), cùng với các toán tử Hilbert-Schmidt và nhân của chúng (@prop:cst-hs-compact, @thm:cst-hilbert-schmidt-kernel). Bạn cũng cần định lý phổ cho toán tử tự liên hợp compact và nguyên lý min-max (@thm:cst-spectral, @thm:cst-min-max). Hai ví dụ được dùng nhiều lần là nhân $\min(x, y)$ và toán tử lấy tích phân $V$ (@prop:cst-min-kernel, @prop:cst-volterra-norm).

@sec:hske-weyl dùng lý thuyết Riesz về các trị riêng cùng với bội (@prop:fred-chains, @thm:fred-spectrum) và dạng tam giác của một ma trận (@thm:spec-schur, @thm:jor-decomposition). @sec:hske-jentzsch dùng định lý điểm bất động Schauder (@thm:fred-schauder-fixed-point) và định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli). Từ N3 bạn cần các đa thức Chebyshev (@def:sw-chebyshev-polynomial), từ N5 bạn cần chuỗi Laurent (@thm:laur-laurent), và từ N6 bạn cần các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini) cùng các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc).

Các hàm nhận giá trị phức, trừ khi văn bản nói rõ là “thực”. Tích trong $\langle f, g \rangle = \int \overline{f} g$ tuyến tính theo biến thứ hai. Hai hàm trong $L^2$ bằng nhau hầu khắp nơi được xem là một. Chữ $\lambda$ đứng trước toán tử, như trong $u - \lambda K u = g$, còn $\mu$ là một trị riêng của $K$. Vậy $\mu = \frac1\lambda$ tại mỗi giá trị $\lambda$ sao cho $u - \lambda K u = 0$ có một nghiệm $u \ne 0$.
