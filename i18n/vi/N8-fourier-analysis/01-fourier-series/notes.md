---
title: "Ghi chú"
source: content/N8-fourier-analysis/01-fourier-series/notes.md
source_hash: "0e639ad2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn Introductio năm 1748 của Leonhard Euler xem sin và cosin là các hàm của một biến thực và viết chúng qua hàm mũ, dưới dạng $e^{i v} = \cos v + i \sin v$ [@euler1748, Chapter 8].

Năm 1807, trong một bản báo cáo gửi Viện Hàn lâm Paris, Joseph Fourier khẳng định rằng một hàm tùy ý trên một khoảng là tổng của các sin và cosin. Cuốn sách năm 1822 của ông giải phương trình nhiệt trong một vòng, một hình cầu và một hình lập phương bằng những chuỗi như vậy, và tìm các hệ số bằng tích phân [@fourier1822]. Fourier không đưa ra chứng minh tổng quát nào cho sự hội tụ của chuỗi. @exr:fser-heat-ring đi theo chuỗi đầu tiên của ông.

Peter Gustav Lejeune Dirichlet đưa ra chứng minh đúng đầu tiên về sự hội tụ vào năm 1829 [@dirichlet1829]. Các hàm của ông đơn điệu từng khúc với hữu hạn bước nhảy, và tại một bước nhảy, chuỗi hội tụ về trung bình của hai giới hạn một phía. Chương 2 chứng minh định lý của ông bằng nhân mà ngày nay mang tên ông.

Bernhard Riemann viết luận văn Habilitationsschrift về chuỗi lượng giác năm 1854, và Richard Dedekind công bố nó năm 1867, sau khi Riemann qua đời [@riemann1867]. Để nghiên cứu những hàm mà một chuỗi như vậy có thể biểu diễn, Riemann định nghĩa tích phân của mình bằng các tổng trên các phân hoạch. Ông cũng chứng minh rằng các hệ số của một hàm khả tích dần tới $0$, bằng lập luận của @exr:fser-riemann-lemma.

Georg Cantor chứng minh năm 1872 rằng một chuỗi lượng giác hội tụ về $0$ tại mọi điểm nằm ngoài một tập thuộc một loại nhất định thì có mọi hệ số bằng $0$ [@cantor1872]. Để mô tả các tập ngoại lệ, ông định nghĩa các điểm giới hạn của một tập và tập dẫn xuất. Định lý của Cantor nói về các chuỗi lượng giác tùy ý, không chỉ chuỗi Fourier, nên đó là một phát biểu khác với @thm:fser-uniqueness.

Các bài giảng năm 1906 của Henri Lebesgue xây dựng lại lý thuyết bằng tích phân của ông [@lebesgue1906]. Chúng chứng minh rằng các hệ số của mọi hàm khả tích dần tới $0$, tức dạng của @thm:fser-riemann-lebesgue trong chương này, và chúng xét các hàm có biến phân bị chặn.

## Đi tiếp từ đây

Chương 2 viết nhân Dirichlet của @sec:fser-convolution dưới dạng đóng và hỏi khi nào $S_N f(\theta)$ hội tụ về $f(\theta)$. Chương đó chứng minh các tiêu chuẩn của Dini và của Dirichlet và Jordan, lấy tổng chuỗi bằng các trung bình Fejér và Abel, và đo độ vượt quá của sóng vuông gần bước nhảy của nó. Chương 3 chứng minh lại đẳng thức Parseval bằng ngôn ngữ của chương này, định nghĩa các không gian Sobolev trên đường tròn qua tốc độ giảm của các hệ số, và tính tổng $\zeta(2k)$. Chương 4 giải phương trình nhiệt trên đường tròn, bài toán của @exr:fser-heat-ring, và chứng minh định lý phân bố đều của Weyl.

Trên $\mathbb{R}^n$, hệ số trở thành biến đổi Fourier của Chương 5. Bổ đề Riemann-Lebesgue, quy tắc tích cho tích chập và tốc độ giảm của các hàm trơn đều đúng ở đó, và chứng minh của chúng đi theo các chứng minh trong chương này.

## Sách khác

[@steinshakarchi2003a, Chapters 2 and 3] trình bày chuỗi Fourier trên đường tròn, tích chập, nhân tốt và tính duy nhất. [@katznelson2004, Chapter I] làm việc trong $L^1(\mathbb{T})$ ngay từ đầu, nghiên cứu tốc độ giảm của các hệ số, và chứng minh rằng mọi dãy chẵn, lồi, dần tới $0$ đều là dãy hệ số của một hàm khả tích. Hãy so sánh với @ex:fser-slow-decay, nơi các hệ số giảm chậm tùy ý. [@folland1999, Chapter 8] trình bày tích chập và chuỗi Fourier trên xuyến ở số chiều bất kỳ.

Trong Mathlib [@mathlib2026], đường tròn có độ dài $T$ là `AddCircle T` với độ đo `AddCircle.haarAddCircle` có khối lượng $1$, sóng $e_n$ là `fourier n`, và hệ số là `fourierCoeff`. Với một hàm trên một khoảng, `fourierCoeffOn_eq_integral` cho tích phân của @def:fser-fourier-coefficient. @prop:fser-derivative là `fourierCoeffOn_of_hasDerivAt`, @thm:fser-absolute-convergence là `hasSum_fourier_series_of_summable`, và `span_fourier_closure_eq_top` cho tính trù mật đứng sau @thm:fser-uniqueness. Mathlib có bổ đề Riemann-Lebesgue trên $\mathbb{R}$ (`Real.zero_at_infty_fourier`) và trên $\mathbb{R}^n$ (`Real.zero_at_infty_vector_fourierIntegral`), nhưng chưa có bổ đề trên đường tròn, cũng chưa có quy tắc tích cho các hệ số của một tích chập.
