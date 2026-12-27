---
title: "Liên kết: tích phân số"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/10-opol-link-numerical-integration.md
source_hash: "78f25738"
translator: agent
reviewed_by: ""
---

Giải tích số xây dựng các quy tắc cầu phương cho các chương trình. Mục này so sánh cách nhìn đó với cách nhìn của ta, và xét một câu hỏi thực tế: làm sao biết được sai số?

## Trọng số và độ đo {#sec:opol-link-weights link=C1}

C1 dùng [[orthogonal-polynomial|các đa thức trực giao]] như một công cụ. Cuốn này định nghĩa chúng đối với một hàm trọng liên tục trên một khoảng (@def:bap-orthogonal-polynomials). Hệ thức truy hồi trong C1 dành cho các đa thức có hệ số đầu bằng 1. Vậy [[three-term-recurrence|hệ thức truy hồi ba số hạng]] (@thm:bap-three-term) là @eq:opol-monic của ta, với $\alpha_k = b_k$ và $\beta_k = a_k^2$. Để chứng minh rằng quy tắc Gauss chính xác (@thm:qdr-gauss-exact), C1 dùng phép chia trong @sec:opol-opening. Các nút đến từ cùng một ma trận (@prop:qdr-golub-welsch).

Một độ đo tổng quát hơn theo hai cách. Độ đo cho phép một hàm trọng kỳ dị, như trong @ex:opol-singular, và cho phép các tổng. Nếu $\mu$ có một khối lượng tại mỗi số nguyên $0, 1, 2, \dots$ thì một quy tắc Gauss thay một chuỗi vô hạn bằng một ít số hạng chứa giá trị của hàm tại những điểm không nhất thiết nguyên. Các chứng minh không thay đổi, và định lý Favard nói rằng không thể có gì tổng quát hơn.

## Một ước lượng sai số có giá trị như một chứng minh {#sec:opol-link-error link=C1}

Một chương trình không thể dùng trực tiếp @thm:opol-gauss-error, vì chương trình không biết $f^{(2n)}$. Có ba cách trả lời thường gặp.

- C1 so sánh các quy tắc có nút chung. [[clenshaw-curtis-quadrature|Cầu phương Clenshaw-Curtis]] (@def:qdr-clenshaw-curtis) dùng các điểm $\cos\frac{k\pi}{n}$. Nếu tăng $n$ gấp đôi thì mọi giá trị cũ được dùng lại. Các quy tắc Gauss không có tính chất này (@pit:qdr-gauss-not-nested).
- [[adaptive-quadrature|Cầu phương thích nghi]] (@def:qdr-adaptive) so sánh hai quy tắc trên mỗi khoảng nhỏ và chia nhỏ các khoảng có hiệu lớn. Hiệu này là một ước lượng, không phải là một cận.
- Nếu ta biết dấu của hai đạo hàm thì hai quy tắc cho cận từ hai phía.

Ý tưởng cuối cùng dùng chương này. Giả sử giá của $\mu$ chứa trong $[a, b]$, và $f^{(2n)} \ge 0$ trên $[a, b]$. Theo @thm:opol-gauss-error, quy tắc Gauss với $n$ nút cho giá trị không vượt quá $\int f \, d\mu$. Một quy tắc Radau có thêm một nút tại một đầu của khoảng. Với một nút tại $b$ và $n$ nút khác, quy tắc này chính xác đến bậc $2n$. Lập luận của @exr:opol-radau với độ đo $(b - x) \, d\mu$ cho quy tắc này. Sai số của quy tắc là $\frac{f^{(2n+1)}(\xi)}{(2n+1)!}$ nhân với tích phân của $(x - b) \, q(x)^2$, trong đó $q$ là một đa thức, và tích phân này âm. Chứng minh giống như của @thm:opol-gauss-error, với một đa thức nội suy có thêm giá trị $f(b)$ tại $b$. Vậy khi $f^{(2n+1)} \ge 0$, quy tắc cho giá trị ít nhất bằng $\int f \, d\mu$. Golub và Meurant dùng những cặp cận như vậy cho các phần tử của các hàm của ma trận [@golubmeurant2010].

::: example ex:opol-link-bounds (Hai cận)
Cho $f(x) = e^x$ trên $[-1, 1]$ với hàm trọng Legendre. Mọi đạo hàm đều dương. Quy tắc Gauss với 3 nút cho $2.3503369$. Quy tắc Radau với nút 1 và hai nút khác cho $2.3513512$. Vậy không cần biết thêm điều gì khác, ta có
$$ 2.3503369 \le \int_{-1}^1 e^x \, dx \le 2.3513512 . $$
Giá trị đúng là $2.3504024$. Với nút $-1$ thay cho nút 1, quy tắc Radau cho $2.3495063$. Đây là một cận dưới, vì khi đó thừa số là $x + 1 \ge 0$, và quy tắc Gauss với 3 nút tốt hơn.
:::

Nên chọn cách nào? Với một hàm trơn, nếu cần một quy tắc ít tốn kém, hãy lấy quy tắc Gauss hoặc quy tắc Clenshaw-Curtis, và tăng $n$ gấp đôi cho đến khi hai giá trị phù hợp với nhau. Với một hàm có một thừa số kỳ dị ở hai đầu, hãy lấy quy tắc Gauss của thừa số này. Với một hàm có một đỉnh ở vị trí chưa biết, hãy lấy cầu phương thích nghi.

::: check chk:opol-link-numerical-integration
1. Đối với hàm trọng Legendre, C1 có các số $\alpha_k$ và $\beta_k$ nào?
2. Cho $f(x) = \frac{1}{2 + x}$ trên $[-1, 1]$. Giá trị của quy tắc Gauss nằm ở phía nào của tích phân? Còn quy tắc Radau với một nút tại $1$, và quy tắc Radau với một nút tại $-1$ thì sao?
:::
