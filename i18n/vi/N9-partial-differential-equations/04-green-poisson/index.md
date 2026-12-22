---
title: "Hàm Green và công thức Poisson"
source: content/N9-partial-differential-equations/04-green-poisson/index.md
source_hash: "c5f95633"
translator: agent
reviewed_by: ""
---

Một hình cầu đặc bán kính $1$ có nửa trên của mặt ngoài được giữ ở nhiệt độ $1$ và nửa dưới ở nhiệt độ $0$. Sau một thời gian dài, nhiệt độ bên trong trở nên dừng. Do tính đối xứng, nhiệt độ ở tâm bằng $\frac12$. Điểm trên trục, nằm giữa tâm và cực nóng, ấm đến mức nào? Nhiệt độ ở đó bằng $0.8292$, và một công thức dài một dòng cho ta con số này. @fig:pgn-hemisphere cho thấy toàn bộ hình cầu.

::: figure fig:pgn-hemisphere {fig=n9-pgn-hemisphere width=0.55}
Một lát cắt qua trục của hình cầu, với nửa trên của mặt cầu ở nhiệt độ $1$ và nửa dưới ở nhiệt độ $0$. Các đường cong nối các điểm có cùng nhiệt độ. Trên trục, ở độ cao $\frac12$, nhiệt độ bằng $0.8292$.
:::

Chương 3 đã chứng tỏ rằng bài toán Dirichlet có nhiều nhất một nghiệm. Chương đó chưa chứng tỏ rằng nghiệm tồn tại. Chương này đi tìm các nghiệm. Ta bắt đầu từ một hàm duy nhất, thế của một điện tích điểm. Tổng của các điện tích điểm giải $-\Delta u = f$ trên toàn không gian. Một điện tích thứ hai đặt ở ngoài một miền, ở một vị trí được chọn cẩn thận, làm cho thế triệt tiêu trên biên. Với nửa không gian và với hình cầu, ta biết vị trí đó, và điều này cho một tích phân biểu diễn nghiệm.

Với một miền tổng quát thì không có công thức nào. Khi đó phương pháp Perron dựng nghiệm như hàm lớn nhất trong tất cả các hàm điều hòa dưới nằm dưới dữ kiện. Kết quả luôn là một hàm điều hòa, nhưng nó không nhất thiết nhận các giá trị biên đã cho. Phần cuối của chương tìm xem khi nào nó nhận các giá trị đó.

## Mục tiêu

Sau chương này bạn có thể:

- giải $-\Delta u = f$ trên $\mathbb{R}^n$ bằng thế vị Newton;
- biểu diễn một hàm qua toán tử Laplace của nó, các giá trị của nó và đạo hàm theo pháp tuyến của nó trên biên;
- tìm hàm Green của một nửa không gian, một góc phần tư và một hình cầu bằng phương pháp ảnh;
- giải bài toán Dirichlet trong một hình cầu với mỗi hàm biên liên tục;
- so sánh các giá trị của một hàm điều hòa dương với các hằng số tốt nhất;
- biến một bài toán ở ngoài một mặt cầu thành một bài toán ở trong mặt cầu đó;
- chứng minh rằng bài toán Dirichlet có nghiệm trên mỗi miền bị chặn có các điểm biên chính quy;
- chỉ ra một miền và dữ kiện mà với chúng bài toán không có nghiệm;
- tính một hàm Green bằng các điện tích đặt ngoài miền, cùng một chặn cho sai số.

## Kiến thức cần có

Từ Chương 3 bạn cần tính chất giá trị trung bình, nguyên lý cực đại và nguyên lý Harnack (@thm:plp-mean-value, @thm:plp-strong-maximum, @cor:plp-harnack-principle). @sec:pgn-perron cũng cần các hàm điều hòa dưới và các nâng của chúng (@def:plp-subharmonic, @prop:plp-lift). Từ N6 bạn cần tọa độ cực, định lý hội tụ bị trội và đạo hàm của một tích phân phụ thuộc tham số (@thm:cvar-polar, @thm:mct-dominated, @thm:mct-parameter-derivative). N4 có các hàm Green của phương trình vi phân thường (@thm:bvp-green). N5 có tích phân Poisson trong hình tròn (@thm:harm-dirichlet-disc). Chúng được dùng làm ví dụ, và không chứng minh nào dựa vào chúng.

Trong chương này, $U$ là một tập mở khác rỗng trong $\mathbb{R}^n$ với $n \ge 2$, $\partial U$ là biên của nó, và $\nu$ là pháp tuyến đơn vị hướng ra ngoài. Ký hiệu $\omega_n$ chỉ thể tích của hình cầu đơn vị, nên mặt cầu đơn vị có diện tích $n\omega_n$. Ký hiệu $M_u(x, r)$ chỉ trung bình của $u$ trên mặt cầu $\partial B(x, r)$ (@def:plp-spherical-mean). Các hàm đều là hàm thực.
