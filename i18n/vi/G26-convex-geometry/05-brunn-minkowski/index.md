---
title: "Bất đẳng thức Brunn-Minkowski"
source: content/G26-convex-geometry/05-brunn-minkowski/index.md
source_hash: "3cc897b6"
translator: agent
reviewed_by: ""
---

Lấy một hình chữ nhật cao và một hình chữ nhật rộng có cùng diện tích, rồi cộng chúng như cộng hai tập. Tổng là một hình vuông, và diện tích của nó lớn hơn nhiều so với tổng hai diện tích. Chương này chứng minh rằng tổng của hai tập không bao giờ nhỏ theo nghĩa này. Với các tập compact khác rỗng $A$ và $B$ trong $\mathbb{R}^n$,
$$ \operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} , $$
và với các vật thể lồi có điểm trong, dấu bằng xảy ra chỉ khi $B$ là ảnh tịnh tiến của một ảnh vị tự của $A$. Đây là bất đẳng thức của Brunn và Minkowski. Trong @fig:brmk-rectangles, mỗi hình chữ nhật có diện tích $4$, và tổng của chúng có diện tích $25$.

::: figure fig:brmk-rectangles {fig=g26-brmk-rectangles width=0.9}
(a) Các hình chữ nhật $A = [0, 1] \times [0, 4]$ và $B = [0, 4] \times [0, 1]$, cả hai có diện tích $4$. (b) Tổng $A + B = [0, 5]^2$ của chúng có diện tích $25$. Các đường đứt nét cho thấy bản sao của $A$ tại góc $0$ và ảnh tịnh tiến $B + (1, 4)$; cả hai nằm trong $A + B$.
:::

Bất đẳng thức này có nhiều dạng, và chương này trình bày bốn dạng. Các thiết diện song song của một vật thể lồi thay đổi theo kiểu lõm, và đây là định lý Brunn về thiết diện. Một siêu phẳng qua trọng tâm của một vật thể để lại ở mỗi phía ít nhất phần $(n/(n + 1))^n$ của thể tích. Thể tích của $K + tL$ tăng ít nhất tuyến tính theo $t$ tại $t = 0$, và khi $L$ là một hình cầu, điều này cho một cận dưới của dung lượng của biên. Vật thể hiệu $K - K$ có thể tích không quá $\binom{2n}{n}$ lần thể tích của $K$, và một đơn hình đạt cận này.

Các chứng minh dùng lý thuyết độ đo theo dạng của N6, cùng các vật thể lồi của Chương 2 của sách này. Chứng minh bất đẳng thức cắt hai hợp của các hộp bằng các siêu phẳng song song. Chứng minh cho trường hợp dấu bằng xảy ra ghép các thiết diện song song của hai vật thể theo thể tích của chúng. Chứng minh này theo chứng minh của Định lý 3.4.2 trong bài giảng mở của Hug và Weil [@hugweil2011]. Mục cuối phát biểu không chứng minh một định lý năm 2009. Định lý này đo hai vật thể gần vị tự đến mức nào khi bất đẳng thức gần thành đẳng thức.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh bất đẳng thức Brunn-Minkowski cho các hộp, cho các hợp của các hộp và cho các tập compact, và chuyển qua lại giữa dạng cộng và dạng nhân của nó;
- chứng minh rằng căn $v(s)^{1/(n - 1)}$ của thể tích các thiết diện song song của một vật thể lồi là hàm lõm, và tìm thiết diện lớn nhất của một vật thể đối xứng;
- chứng minh cận của Grünbaum cho các nửa không gian qua trọng tâm, và kiểm tra nó trên các tam giác và các hình nón;
- quyết định khi nào bất đẳng thức là một đẳng thức cho các vật thể lồi;
- chặn dưới tốc độ tăng của $\operatorname{vol}(K + tL)$ tại $t = 0$ và dung lượng Minkowski của một tập compact;
- chặn trên và chặn dưới thể tích của vật thể hiệu $K - K$, và tính nó cho một đơn hình.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần các tập lồi và các bao lồi. Từ Chương 2 bạn cần các vật thể lồi, tổng và hàm tựa của chúng (@def:cbod-convex-body, @def:cbod-minkowski-sum, @def:cbod-support-function, @def:cbod-width) và các quy tắc cho hàm tựa (@thm:cbod-support, @prop:cbod-support-rules). Bạn cũng cần các ảnh vị tự của một vật thể (@exr:cbod-dilates), cận Lipschitz cho các hàm lồi (@thm:cbod-lipschitz), tổng của một hình vuông và một hình tròn (@eq:cbod-square-disc) và tổng của một tam giác với ảnh đối xứng của nó (@ex:cbod-triangle-hexagon).

Từ N1 bạn cần các hàm lồi và hàm lõm một biến (@def:convex-function, @lem:mvt-three-chords) và định lý giá trị trung gian (@thm:intermediate-value). Bạn cũng cần các hàm ngược và đạo hàm của chúng (@thm:continuous-inverse, @thm:inverse-derivative), các hàm có cùng đạo hàm (@cor:mvt-same-derivative), và các tích phân tính bằng định lý cơ bản, bằng tích phân từng phần và bằng phép đổi biến (@cor:ftc-continuous, @thm:integration-by-parts, @thm:substitution). Từ N2 bạn cần bất đẳng thức giữa trung bình cộng và trung bình nhân (@prop:lag-am-gm), định lý giá trị cực trị (@thm:extreme-value-rn) và thể tích của hình cầu (@thm:volume-ball).

Từ N6 bạn cần độ đo Lebesgue trên $\mathbb{R}^n$ cùng các phép co giãn của nó (@sec:omeas-rn, @prop:omeas-dilation), tính chính quy của nó (@thm:omeas-regularity) và tính liên tục của độ đo (@thm:salg-continuity). Bạn cũng cần các độ đo tích và các định lý Tonelli và Fubini (@thm:fub-product-measure, @prop:fub-borel-plane, @ex:fub-product-examples, @thm:fub-tonelli, @thm:fub-fubini). Các công cụ khác là công thức bánh nhiều tầng (@prop:fub-layer-cake), tích phân Riemann xem như tích phân Lebesgue (@thm:lint-riemann) và các phép đổi biến tuyến tính (@thm:cvar-linear).
