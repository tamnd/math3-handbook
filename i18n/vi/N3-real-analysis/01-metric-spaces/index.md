---
title: "Khoảng cách: không gian mêtric từ các ví dụ"
source: content/N3-real-analysis/01-metric-spaces/index.md
source_hash: "7db235b6"
translator: agent
reviewed_by: ""
---

Một rô bốt giao hàng trong một thành phố có các khối nhà vuông chạy dọc theo các con phố. Với rô bốt này, khoảng cách từ một góc phố tới một góc phố khác là số khối nhà mà nó phải chạy qua, chứ không phải độ dài của đoạn thẳng nối hai góc. Một chương trình kiểm tra chính tả so sánh từ “metric” với “matrix” và hỏi nó phải đổi bao nhiêu chữ cái. Một nhà lý thuyết số gọi hai số nguyên là gần nhau khi hiệu của chúng chia hết cho một lũy thừa bậc cao của 2. Mỗi cách trên là một cách đo hai thứ cách nhau bao xa. Chúng thống nhất với nhau ở một vài quy tắc, và các quy tắc đó đủ để định nghĩa giới hạn, tính liên tục và phần lớn giải tích của N1.

::: figure fig:ms-opening {fig=n3-ms-opening width=0.75}
Các điểm của mặt phẳng có khoảng cách tới gốc tọa độ không quá 1, với ba cách đo khoảng cách từ $(x, y)$ tới $(0, 0)$. Các cách đó là tổng $|x| + |y|$ (hình vuông đứng trên một đỉnh, $d_1$), độ dài $\sqrt{x^2 + y^2}$ (hình tròn, $d_2$) và giá trị lớn nhất $\max(|x|, |y|)$ (hình vuông, $d_\infty$). Điểm $q = (0.6, 0.6)$ có khoảng cách tới gốc tọa độ không quá 1 theo cách thứ hai và cách thứ ba, nhưng không theo cách thứ nhất.
:::

Vì vậy câu hỏi “những điểm nào ở gần điểm này?” không có một câu trả lời duy nhất. Câu trả lời phụ thuộc vào khoảng cách mà ta chọn, và @fig:ms-opening cho thấy ba câu trả lời cho mặt phẳng. Trong N1, khoảng cách giữa hai số thực là $|x - y|$, và mọi định nghĩa về giới hạn đều dùng nó. Chương này thu thập nhiều khoảng cách khác, giữa các điểm của mặt phẳng, các điểm của một mặt cầu, các dãy, các hàm, các từ và các số hữu tỉ. Sau đó chương rút ra ba quy tắc mà tất cả các khoảng cách đó tuân theo. Một tập cùng với một hàm tuân theo các quy tắc này là một không gian mêtric, và phần còn lại của tập sách làm giải tích trong các không gian mêtric.

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra ba quy tắc của một mêtric cho một hàm cho trước, và chứng minh bất đẳng thức tam giác bằng bất đẳng thức Cauchy-Schwarz hoặc bằng một phép xét trường hợp ngắn;
- tính khoảng cách trong mặt phẳng theo khoảng cách taxi, khoảng cách Euclid và khoảng cách cực đại, trong các không gian dãy $\ell^1$, $\ell^2$ và $\ell^\infty$, và giữa các hàm theo khoảng cách đều và khoảng cách $L^1$;
- tính khoảng cách Hamming, tính khoảng cách chỉnh sửa bằng một bảng, và tính giá trị tuyệt đối $p$-adic của các số hữu tỉ;
- dùng bất đẳng thức siêu mêtric, và chứng minh rằng hai hình cầu của một không gian siêu mêtric hoặc lồng nhau hoặc rời nhau;
- vẽ hình cầu theo nhiều mêtric, và tính đường kính và khoảng cách từ một điểm đến một tập;
- nhận ra các phép đẳng cự, và so sánh các mêtric tích trên $X \times Y$.

## Kiến thức cần có

Từ N1, bạn cần giá trị tuyệt đối và bất đẳng thức tam giác (@def:reals-absolute-value, @thm:reals-triangle, @prop:reals-abs-rules), cận trên đúng và cận dưới đúng (@def:reals-supremum, @def:reals-infimum), các tập số bị chặn (@def:reals-bounded), và giới hạn của dãy (@def:sequence-limit). Bạn cũng cần chuỗi có các số hạng không âm và tiêu chuẩn so sánh (@def:series-converges, @thm:comparison-test), chuẩn đều của một hàm bị chặn (@def:uniform-norm, @prop:fs-norm-rules), và tích phân của một hàm liên tục cùng các quy tắc của nó (@thm:continuous-integrable, @thm:integral-properties, @prop:ri-positive-integral). Từ F1, bạn cần hàm số và đơn ánh (@def:function, @def:injective), tích Descartes (@def:cartesian-product), và số nguyên tố cùng định lý cơ bản của số học (@def:prime, @thm:fundamental-theorem-arithmetic).
