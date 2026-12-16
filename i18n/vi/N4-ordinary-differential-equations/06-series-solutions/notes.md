---
title: Ghi chú
source: content/N4-ordinary-differential-equations/06-series-solutions/notes.md
source_hash: "89c993a2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các hàm của chương này xuất hiện trong cơ học và thiên văn học từ rất lâu trước khi có lý thuyết về chúng. Lịch sử của Watson trong [@watson1922, Chapter I] lần theo dấu chúng. Daniel Bernoulli gặp một chuỗi dạng Bessel năm 1738, khi ông nghiên cứu dao động của một sợi xích nặng treo ở một đầu. Euler đi tới phương trình Bessel năm 1764 khi nghiên cứu dao động của một màng tròn, tức là mặt trống của @sec:frob-bessel-zeros. Fourier dùng hàm cấp không cho dòng nhiệt trong một hình trụ đặc.

Friedrich Wilhelm Bessel nghiên cứu tích phân của $\cos(n\theta - x \sin\theta)$ trong một công trình năm 1824 về nhiễu động hành tinh, và từ đó các hàm $J_n$ mang tên ông. Trong bài toán Kepler, dị thường tâm sai của một hành tinh là tổng $M + \sum_n \frac{2}{n} J_n(ne) \sin(nM)$, chuỗi của @exr:frob-watson-paper [@watson1922, Section 17.2].

Năm 1866, Lazarus Fuchs đặt câu hỏi phương trình tuyến tính nào có các nghiệm mà tất cả đều trở thành hữu hạn gần một điểm kỳ dị sau khi nhân với một lũy thừa của $t - t_0$ [@fuchs1866]. Ông thấy rằng các hệ số phải có cực điểm với cấp bị chặn tại đó, điều mà với một phương trình cấp hai chính là điều kiện của @def:frob-regular-singular. Các lũy thừa có thể có là các nghiệm của một phương trình đại số, đó là phương trình chỉ số của @def:frob-indicial.

Georg Frobenius đưa ra một phương pháp trực tiếp năm 1873 [@frobenius1873]. Ông lập một chuỗi theo $t$ và một số mũ biến thiên $r$ mà ảnh của nó qua phương trình là một số hạng duy nhất $F(r) \, t^r$. Ông chứng minh rằng chuỗi hội tụ đều theo $r$, và ông thu được các nghiệm có logarit bằng cách lấy đạo hàm theo $r$ tại một nghiệm bội, như ở cuối @sec:frob-method và trong @exr:frob-frobenius-paper.

Chuyên khảo năm 1922 của Watson tập hợp lý thuyết về các hàm Bessel [@watson1922]. Sách bắt đầu từ hàm sinh @eq:frob-generating, chứng minh tích phân Bessel, và bàn về các không điểm, các dạng tiệm cận và các bảng trong khoảng 800 trang.

## Đi tiếp từ đây

Chương 7 đặt phương trình Legendre và phương trình Bessel với các điều kiện ở cả hai đầu của một khoảng, và Chương 8 chứng minh định lý so sánh Sturm đã dùng trong @sec:frob-bessel-zeros. Ở đó tính trực giao của @thm:frob-legendre-orthogonal và của @exr:frob-hermite-orthogonal trở thành một trường hợp của tính trực giao của các hàm riêng của một bài toán Sturm-Liouville, và các không điểm của $J_\nu$ trở thành các giá trị riêng.

N5 xét cùng các phương trình đó với biến phức. Một nghiệm tại một điểm thường được thác triển dọc theo mỗi đường đi tránh các điểm kỳ dị, và bán kính của @ex:frob-radius là khoảng cách tới điểm kỳ dị gần nhất trong mặt phẳng phức. Đi vòng quanh một điểm kỳ dị chính quy nhân $t^r$ với $e^{2\pi i r}$ và cộng một bội của $2\pi i$ vào $\ln t$, điều này giải thích các số mũ và các logarit của chương này.

N9 tách biến các phương trình Laplace, phương trình nhiệt và phương trình sóng trong tọa độ cầu và tọa độ trụ, điều này cho phương trình Legendre và phương trình Bessel, và khai triển các nghiệm theo các hàm $P_n$ và $J_n(j_{n,k} r)$. N23 chứng minh các dạng tiệm cận @eq:frob-airy-plus, @eq:frob-airy-minus và @eq:frob-bessel-asymptotic, và bàn về các chuỗi phân kỳ tại một điểm kỳ dị không chính quy.

## Sách khác

[@teschl2012, Chapter 4] bàn về các phương trình trong miền phức, với phương pháp Frobenius cho các phương trình cấp hai trong Mục 4.2 và cho các hệ tuyến tính có kỳ dị. [@olver2026] tập hợp các công thức cho các hàm Airy trong Chương 9, cho các hàm Bessel trong Chương 10 và cho các đa thức trực giao cổ điển trong Chương 18.

Trong Mathlib, các đa thức Hermite là `Polynomial.hermite`, theo cách chuẩn hóa cho trọng $e^{-t^2/2}$ với hệ số dẫn đầu $1$, tức là $2^{-n/2} H_n(t/\sqrt{2})$. Các đa thức Legendre xuất hiện dưới dạng `Polynomial.shiftedLegendre` trên $[0, 1]$, liên hệ với $P_n$ qua $t \mapsto 2t - 1$. Hàm gamma là `Real.Gamma`, với `Real.Gamma_add_one` cho $\Gamma(s + 1) = s \Gamma(s)$ và `Real.Gamma_one_half_eq` cho $\Gamma(\frac12) = \sqrt{\pi}$ [@mathlib2026]. Các hàm Bessel chưa có trong Mathlib.
