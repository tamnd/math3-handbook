---
title: Đường bậc ba phẳng và quy tắc dây cung và tiếp tuyến
source: content/T4-elliptic-curves/01-plane-cubics/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một bài toán trong cuốn Arithmetica của Diophantus tìm một số chính phương mà khi cộng thêm 2 thì thành một lập phương. Đáp án $25 + 2 = 27$ cho điểm $(3, 5)$ trên đường cong $y^2 = x^3 - 2$. Bachet in văn bản tiếng Hy Lạp cùng một bản dịch tiếng Latin năm 1621, và lời bình của ông tìm ra thêm các điểm hữu tỉ từ điểm này [@bachet1621]. Tiếp tuyến của đường cong tại $(3, 5)$ cắt đường cong tại thêm một điểm, và điểm đó là $(129/100, 383/1000)$. Vậy
$$ \left( \frac{383}{1000} \right)^2 + 2 = \left( \frac{129}{100} \right)^3 , $$
vì $146\,689 + 2\,000\,000 = 2\,146\,689 = 129^3$. @fig:cubc-opening cho thấy đường cong, tiếp tuyến và điểm mới.

::: figure fig:cubc-opening {fig=t4-cubc-opening width=0.8}
Các điểm thực của $y^2 = x^3 - 2$. Tiếp tuyến tại $(3, 5)$ có hệ số góc $27/10$ và cắt đường cong thêm một lần nữa tại $(129/100, 383/1000)$. Ảnh phản xạ $(129/100, -383/1000)$ qua trục $x$ cũng nằm trên đường cong; @sec:cubc-chord-tangent gọi nó là $(3, 5) + (3, 5)$.
:::

Một đường thẳng cắt một đường bậc ba tại ba điểm, nên hai điểm hữu tỉ, hoặc một điểm và tiếp tuyến tại đó, cho một điểm thứ ba. Đây là quy tắc dây cung và tiếp tuyến, mà Chương 2 biến thành một luật nhóm. Mục 1.2 và 1.3 dựng các điểm ở vô cực và bội, Mục 1.4 tìm các đường bậc ba mà trên đó quy tắc này thất bại, và Mục 1.5 phát biểu quy tắc. Mục 1.6 chứng minh rằng $y^2 = x^3 - x$, khác với một conic có một điểm hữu tỉ, không có phép tham số hóa bằng các hàm hữu tỉ.

Bốn đường cong xuất hiện xuyên suốt T4:

- $y^2 = x^3 - 2$, với điểm $(3, 5)$ của Diophantus;
- $y^2 = x^3 + 1$, với sáu điểm hữu tỉ $O$, $(-1, 0)$, $(0, \pm 1)$, $(2, \pm 3)$;
- $y^2 = x^3 - x$, chỉ với các điểm hữu tỉ $O$, $(0, 0)$ và $(\pm 1, 0)$;
- $y^2 + y = x^3 - x$, trên đó các bội $2P, 3P, \dots$ của $P = (0, 0)$ là $(1, 0)$, $(-1, -1)$, $(2, -3)$, $(1/4, -5/8)$, $(6, 14)$, và cứ thế.

Ở đây $O$ là điểm ở vô cực.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong mặt phẳng xạ ảnh, và tìm bội giao, tiếp tuyến và điểm uốn;
- tìm các điểm kỳ dị, và từ biệt thức quyết định xem $y^2 = f(x)$ có không kỳ dị hay không;
- tính $P * Q$ và $P + Q$ bằng tay và bằng Go;
- chứng minh rằng $y^2 = x^3 - x$ không có phép tham số hóa hữu tỉ.

## Kiến thức cần có

Từ T1, Chương 9, bạn cần [[rational-point|các điểm hữu tỉ]] của một đường cong và đường thẳng qua một điểm của một conic (@prop:dio-conic-line), phương trình $y^2 = x^3 - 2$ (@prop:dio-mordell-minus-two), và [[infinite-descent|phương pháp xuống thang vô hạn]] của Fermat. Phương pháp xuống thang loại trừ $x^4 \pm y^4 = z^2$ (@thm:dio-fermat-four, @lem:dio-four-minus) và cho định lý tam giác vuông của ông (@thm:dio-right-triangle). Từ A5 bạn cần [[formal-derivative|đạo hàm hình thức]] (@def:sepn-formal-derivative) và [[multiple-root|nghiệm bội]] (@thm:sepn-multiple-root), [[polynomial-discriminant|biệt thức của đa thức]] (@def:cgal-discriminant, @prop:cgal-cubic-formula), [[finite-field|trường hữu hạn]] (@def:ffld-finite-field), [[algebraic-closure|bao đóng đại số]] (@def:aclo-closure) và [[purely-transcendental-extension|mở rộng siêu việt thuần túy]] cùng với đường tròn và định lý Lüroth (@def:aclo-pure, @prop:aclo-circle, @thm:aclo-luroth). Từ A1 bạn cần [[homogeneous-coordinates|tọa độ thuần nhất]] (@def:homogeneous-coordinates) và các không gian con của $K^3$. Các đường cong eliptic của N5, Chương 13, chỉ xuất hiện trong phần ghi chú.
