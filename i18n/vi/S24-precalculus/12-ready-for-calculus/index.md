---
title: "Sẵn sàng cho giải tích"
source: content/S24-precalculus/12-ready-for-calculus/index.md
source_hash: "d89d5505"
translator: agent
reviewed_by: ""
---

Sau đây là ba nhiệm vụ. Thứ nhất, phác họa đồ thị của $y = x^2 e^{-x}$. Máy tính cho $0.368$ tại $x = 1$, $0.541$ tại $x = 2$ và $0.448$ tại $x = 3$. Nhưng nó cho $3710$ tại $x = -5$, và $0.000\,000\,8$ tại $x = 20$. Liệu $0.541$ có phải là điểm cao nhất ở bên phải không, và toàn bộ đồ thị trông như thế nào? Thứ hai, phác họa đường elip $\frac{x^2}{9} + \frac{y^2}{4} = 1$. Thứ ba, tìm hệ số góc của đồ thị $y = 2^x$ tại nơi nó cắt trục $y$. Cát tuyến từ $(0, 1)$ tới $(0.001, 2^{0.001})$ có hệ số góc $0.6934$. Có một con số chính xác nào đứng sau nó không?

::: figure fig:rfc-opening {fig=s24-rfc-opening width=1}
Ba nhiệm vụ của chương. (a) Đồ thị của $y = x^2 e^{-x}$, với điểm cao nhất ở bên phải tại $x = 2$. (b) Đường elip $\frac{x^2}{9} + \frac{y^2}{4} = 1$. (c) Đồ thị của $y = 2^x$ gần $(0, 1)$, một cát tuyến, và đường nét đứt qua $(0, 1)$ có hệ số góc bằng hệ số góc của đường cong tại đó.
:::

@fig:rfc-opening cho thấy các câu trả lời mà chương này đạt được. Chúng là cột mốc của cuốn sách, và chúng dùng gần như mọi chương. Chúng cần mười hai hàm số của Chương 1, đường elip của Chương 4, bậc thang tăng trưởng của Chương 8, và hệ số góc cùng diện tích của Chương 9 và Chương 10. Trên đường đi, ta giải những phương trình như $\cos x = x$, và ta thấy vì sao một đường cong trông thẳng khi ta phóng to.

::: note {for=teachers}
@sec:rfc-sketch đưa ra một kế hoạch để phác họa: tập xác định, nghiệm và dấu, tính đối xứng, hai đầu, và một bảng giá trị. Mục này chứng minh rằng $x^2 e^{-x}$ đạt đỉnh tại $x = 2$, dùng $e^u \ge 1 + u$ và không dùng giải tích. @sec:rfc-equations giải các phương trình như $\cos x = x$ và $x e^x = 1$ bằng đồ thị, sự đổi dấu và phương pháp chia đôi, với cận sai số giảm một nửa sau mỗi bước. @sec:rfc-slope-area đặt hai câu hỏi của giải tích cạnh nhau cho $y = 2^x$. Hệ số góc tại 0 là $\ln 2$, diện tích trên $[0, 1]$ là $\frac{1}{\ln 2}$, và hệ số góc của hàm diện tích là chiều cao. @sec:rfc-approximation xét năm xấp xỉ tuyến tính, chẳng hạn $e^x \approx 1 + x$, với sai số co lại như $x^2$. @sec:rfc-review ôn lại cuốn sách và đưa ra một bản đồ để tự kiểm tra. Những sai lầm thường gặp là tin vào một khung nhìn duy nhất của một chương trình vẽ đồ thị, và coi một sự đổi dấu qua một chỗ hổng của tập xác định là một nghiệm. Những sai lầm khác là thay $h = 0$ vào hệ số góc của một cát tuyến, hoặc dùng một xấp xỉ ở xa điểm của nó.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. phác họa đồ thị của một hàm số dựng từ mười hai hàm số cơ bản dựa vào tập xác định, nghiệm, dấu, tính đối xứng, hai đầu và một bảng giá trị của nó, và phác họa một đường elip từ phương trình của nó;
2. định vị các nghiệm của một phương trình như $\cos x = x$ bằng đồ thị và sự đổi dấu, và tìm chúng với độ chính xác cho trước bằng phương pháp chia đôi;
3. ước lượng hệ số góc của một đường cong tại một điểm bằng hệ số góc của các cát tuyến, và diện tích dưới nó bằng tổng các hình chữ nhật, và giải thích vì sao hai câu hỏi này đảo ngược nhau;
4. dùng các xấp xỉ tuyến tính của $\sqrt{1 + x}$, $(1 + x)^n$, $\sin x$, $e^x$ và $\ln(1 + x)$ gần 0, và chặn sai số của chúng;
5. tự kiểm tra trên toàn bộ cuốn sách, và nói được Cuốn N1 *Giải tích*, Cuốn A1 *Đại số tuyến tính* và Cuốn F1 *Chứng minh* bổ sung gì cho nó.

## Kiến thức cần có

Từ S9 bạn cần [[compound-interest|lãi kép]]. Từ S14 bạn cần [[slope-of-line|hệ số góc]] của một đường thẳng. Từ S17 bạn cần [[natural-domain|tập xác định tự nhiên]], [[sign-chart|bảng xét dấu]], [[even-function|hàm số chẵn]] và [[odd-function|hàm số lẻ]], [[fixed-point-of-function|điểm bất động]], và quy tắc đổi dấu @thm:pgr-ivt. Từ S18 bạn cần bất đẳng thức Bernoulli @prop:dbl-bernoulli, [[number-e|số $e$]] với lãi kép liên tục @def:enum-continuous, và [[natural-log|lôgarit tự nhiên]]. Từ S19 bạn cần [[radian|radian]] và [[small-angle-approximation|xấp xỉ góc nhỏ]]. Từ S20 bạn cần [[geometric-sequence|cấp số nhân]] và tổng của chúng. Từ S21 bạn cần [[binomial-theorem-school|định lý nhị thức]]. Từ cuốn sách này bạn cần các đặc điểm của @sec:twf-features, các tập xác định của @sec:nfo-domain-hunt và định lý kẹp @thm:nfo-sinc. Bạn cũng cần đường elip của @sec:con-ellipse, các đường cong tham số của @sec:pmc-motion, các giới hạn của @sec:sql-tends và bậc thang tăng trưởng @prop:sql-ladder.
