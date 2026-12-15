---
title: Không gian $\mathbb{R}^n$
source: content/N2-multivariable-calculus/01-rn/index.md
source_hash: "e3708e15"
translator: agent
reviewed_by: ""
---

Một chiếc máy bay không người lái bay trên một cánh đồng. Vị trí của nó là ba số $(x, y, z)$, và nhiệt độ tại vị trí đó là một số $T(x, y, z)$. Tốc độ của một phản ứng hóa học phụ thuộc vào nhiệt độ, áp suất và lượng của bốn chất: sáu số vào, một số ra. Giải tích nhiều biến nghiên cứu những hàm như vậy, có đầu vào là một điểm của $\mathbb{R}^n$ và đầu ra là một số hoặc một điểm của $\mathbb{R}^m$. Để nói về giới hạn, đạo hàm và tích phân của những hàm như vậy, trước hết ta phải nói khi nào hai điểm của $\mathbb{R}^n$ gần nhau. N1 đã làm điều này trên đường thẳng với $|x - y|$. Trong $\mathbb{R}^n$ có nhiều cách tự nhiên, và @fig:rn-unit-balls cho thấy ba cách trong số đó.

::: figure fig:rn-unit-balls {fig=n2-unit-balls width=0.95}
Các điểm có khoảng cách tới gốc tọa độ của mặt phẳng không vượt quá 1, với ba cách đo: (a) tổng $|x| + |y|$, (b) độ dài Euclid $\sqrt{x^2 + y^2}$, (c) giá trị lớn nhất $\max(|x|, |y|)$. Ba tập này khác nhau, nhưng mỗi tập nằm trong một bản thu phóng của mỗi tập khác. Vậy ba cách đo thống nhất với nhau về việc những điểm nào gần nhau, và chúng cho cùng các giới hạn.
:::

Chương này thiết lập $\mathbb{R}^n$ làm không gian cho phần còn lại của tập sách. Chương nhắc lại điểm và vectơ từ A1, rồi tích vô hướng, chuẩn Euclid và khoảng cách, với bất đẳng thức Cauchy-Schwarz và bất đẳng thức tam giác. Sau đó chương so sánh chuẩn Euclid với chuẩn max và chuẩn 1, và chứng minh rằng mọi chuẩn trên $\mathbb{R}^n$ cho cùng một khái niệm gần nhau. Các ánh xạ tuyến tính có một độ lớn riêng, chuẩn toán tử, chặn mức độ mà một ánh xạ có thể kéo dãn một vectơ; Chương 4 dùng nó cho đạo hàm, vốn là một ánh xạ tuyến tính. Chương kết thúc với đường thẳng, mặt phẳng và siêu phẳng, những đối tượng phẳng mà các chương sau dùng làm tiếp tuyến và tiếp diện.

## Mục tiêu

Sau chương này bạn có thể:

- tính chuẩn Euclid, chuẩn max, chuẩn 1 và khoảng cách của các điểm của $\mathbb{R}^n$, và chứng minh bất đẳng thức Cauchy-Schwarz và bất đẳng thức tam giác;
- chứng minh các bất đẳng thức giữa các chuẩn này, và giải thích vì sao mọi chuẩn trên $\mathbb{R}^n$ cho cùng các giới hạn;
- tính hoặc chặn chuẩn toán tử của một ánh xạ tuyến tính từ ma trận của nó, và dùng nó để chứng minh rằng các ánh xạ tuyến tính là liên tục;
- viết đường thẳng, mặt phẳng và siêu phẳng bằng phương trình tham số và phương trình pháp tuyến, và tính khoảng cách từ một điểm tới một siêu phẳng.

## Kiến thức cần có

Từ A1 bạn cần vectơ trong $\mathbb{R}^n$ cùng tổng và bội của chúng (@def:vector, @def:sum-and-multiple), và tích vô hướng và độ dài (@def:dot-product, @def:length). Bạn cũng cần đường thẳng và mặt phẳng (@def:line, @def:plane), ánh xạ tuyến tính và ma trận của chúng (@def:linear-map, @thm:matrix-of-map), và chuẩn phổ (@def:spectral-norm). Từ N1 bạn cần giá trị tuyệt đối và bất đẳng thức tam giác trên đường thẳng (@def:reals-absolute-value, @thm:reals-triangle), cận trên đúng (@def:reals-supremum), giới hạn của dãy (@def:sequence-limit) và định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass).
