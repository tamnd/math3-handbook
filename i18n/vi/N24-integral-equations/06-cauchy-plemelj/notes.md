---
title: "Ghi chú"
source: content/N24-integral-equations/06-cauchy-plemelj/notes.md
source_hash: "59940c3b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Yulian Sokhotski nghiên cứu các tích phân Cauchy trong luận án tiến sĩ của ông ở St Petersburg năm 1873, và ở đó ông tìm ra các công thức cho giới hạn của các tích phân này ở hai phía của một đường cong [@oconnor2007so]. Năm 1908, Josip Plemelj công bố các công thức này trong một bài báo ngắn [@plemelj1908] và dùng chúng cho một bài toán của Riemann về phương trình vi phân. Vì vậy các công thức mang cả hai tên, và nhiều cuốn sách tiếng Anh gọi chúng là các công thức Plemelj.

Ivan Privalov tập hợp các kết quả của ông về giá trị biên của tích phân Cauchy trong một chuyên khảo, “Tích phân Cauchy”, xuất bản năm 1918 [@oconnor2010pr]. Định lý nói rằng $S$ bảo toàn các lớp Hölder mang tên ông.

Công thức đổi thứ tự hai giá trị chính mang tên Henri Poincaré và Gaston Bertrand. Bertrand nghiên cứu các phương trình tích phân có giá trị chính cho lý thuyết thủy triều, và bài báo dài của ông về các phương trình đó ra đời năm 1923 [@bertrand1923].

Năm 1928, Marcel Riesz chứng minh rằng hàm liên hợp cho một toán tử bị chặn trên $L^p$ với $1 < p < \infty$ [@riesz1928]. Với các đường cong có điểm gãy, câu hỏi vẫn khó, ngay cả trong $L^2$. Alberto Calderón giải quyết câu hỏi này năm 1977 cho các đường cong Lipschitz có hằng số nhỏ [@calderon1977]. Ronald Coifman, Alan McIntosh và Yves Meyer bỏ được điều kiện này năm 1982 [@coifman1982].

## Đi tiếp từ đây

Toán tử $S$ với $S^2 = I$ là phần chính của các phương trình tích phân kỳ dị $a\varphi + bS\varphi = f$ trong Chương 7. Các phép chiếu $P_+$ và $P_-$ và các hiệu compact của @sec:plem-circle là các công cụ ở đó. Với cánh mỏng và với các vết nứt, đường cong là một cung, và ta cần dáng điệu tại các đầu mút trong @sec:plem-arcs.

Trong Chương 8, các công thức này giải các bài toán giá trị biên. Ta tìm một hàm chỉnh hình $\Phi$ có bước nhảy cho trước, hoặc có tỉ số của $\Phi^+$ và $\Phi^-$ cho trước. Lôgarit biến bài toán thứ hai thành bài toán thứ nhất, và @thm:plem-sokhotski-plemelj cho nghiệm.

Trong vật lý, công thức $\frac{1}{x - i0} = \operatorname{PV} \frac1x + \pi i \delta$ xuất hiện ở mọi nơi có một độ tắt dần nhỏ tiến tới 0. Khi đó @cor:plem-half-plane được gọi là một hệ thức tán sắc: hệ thức này cho phép tính sự khúc xạ của ánh sáng từ sự hấp thụ.

Chương 12 trở lại công thức cầu phương của @alg:plem-singular, và trở lại các giá trị của các thế vị lớp tại những điểm ở sát đường cong.

## Sách khác

Cuốn [@muskhelishvili1977] là cuốn sách kinh điển về tích phân Cauchy với mật độ Hölder và về các phương trình của Chương 7. Cuốn sách này cũng xét các cung và các đầu mút của chúng. Cuốn [@kress2014] có một phần trình bày ngắn hơn cho các đường cong kín và nối phần đó với các phương pháp số. Về các toán tử trên $L^p$ và về các giới hạn tại hầu khắp mọi điểm, xem N13 và các cuốn sách mà N13 nêu tên.

Trong Mathlib [@mathlib2026], `circleIntegral.integral_sub_center_inv` là tích phân của $\frac{1}{\tau - a}$ trên một đường tròn tâm $a$. Tích phân Cauchy của một mật độ trên một đường tròn xuất hiện dưới dạng chuỗi lũy thừa `cauchyPowerSeries`. Điều kiện Hölder là `HolderWith`, và `hasSum_sq_fourierCoeff` là đẳng thức Parseval cho chuỗi Fourier. Mathlib không có giá trị chính trên đường cong, không có toán tử Cauchy kỳ dị và không có các công thức bước nhảy.
