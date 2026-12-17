---
title: "Ghi chú"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/notes.md
source_hash: "af22c099"
translator: agent
reviewed_by: ""
---

## Lịch sử

Charles Sturm đọc tiểu luận của mình về các phương trình tuyến tính cấp hai trước Viện Hàn lâm Khoa học Paris ngày 28 tháng 9 năm 1833. Tiểu luận được in năm 1836 trong tập đầu tiên của tạp chí mà Joseph Liouville sáng lập [@sturm1836]. Phần mở đầu nói rằng các bài toán về nhiệt và về dao động nhỏ dẫn tới những phương trình như vậy, và rằng chúng hiếm khi tích phân được. Vì thế tiểu luận tìm các không điểm, các lần đổi dấu và các cực đại của nghiệm trực tiếp từ chính các phương trình. Sturm viết phương trình dưới dạng $\frac{d}{dx}\big( K \frac{dV}{dx} \big) + G V = 0$, với các hệ số phụ thuộc vào một tham số $m$. Công cụ chính của ông là tỉ số $K \frac{dV}{dx} / V$, chính là $\cot\theta$ với góc Prüfer của @def:strm-pruefer. Ông theo dõi tỉ số này thay đổi thế nào khi $G$ tăng hoặc $K$ giảm. Định lý của Mục XII, mà @exr:strm-sturm-paper đi qua từng bước, chứa định lý so sánh và phép đếm không điểm khi tham số tăng.

Liouville trình bày tiểu luận của mình về khai triển hàm ngày 30 tháng 11 năm 1835, và nó được in trong cùng tập đó [@liouville1836]. Ông bắt đầu từ nhiệt trong một thanh có nhiệt dung riêng $g$, độ dẫn nhiệt $k$ và hệ số bức xạ $l$ thay đổi dọc theo thanh, với một điều kiện kiểu Robin tại mỗi đầu. Phương pháp tách biến dẫn tới bài toán giá trị riêng cho các hàm $V$, và ông khai triển một nhiệt độ ban đầu tùy ý theo chúng. Ông dùng các kết quả của Sturm về các nghiệm và các không điểm, và tính trực giao suy ra từ tính đối xứng của @eq:strm-green. @exr:strm-liouville-paper đọc mục đầu tiên. Phép đổi biến của @exr:strm-liouville, phép biến bài toán thành một bài toán với $p = w = 1$, mang tên Liouville.

Chứng minh tính đầy đủ trong @thm:strm-expansion bắt nguồn từ David Hilbert. Từ năm 1904 tới năm 1910, ông công bố sáu thông báo về các phương trình tích phân tuyến tính [@hilbert1904]. Thông báo đầu tiên chứng minh rằng một phương trình tích phân với nhân đối xứng liên tục có các trị riêng thực, và khai triển các hàm theo các hàm riêng của nó. Các thông báo sau áp dụng điều này cho các hàm Green của các bài toán biên, biến các bài toán của Sturm và Liouville thành các bài toán cho các toán tử đối xứng compact, như trong @prop:strm-green-compact.

Năm 1926, Heinz Prüfer viết nghiệm dưới dạng cực, với $y = \rho \sin\theta$ và $p y' = \rho \cos\theta$, sao cho góc là nghiệm của một phương trình cấp một riêng của nó, @eq:strm-pruefer [@pruefer1926]. Với góc này, ông suy ra các trị riêng của một bài toán chính quy, số không điểm của các hàm riêng và khai triển của các hàm liên tục theo chúng. Ngày nay góc này là công cụ chuẩn cho lý thuyết dao động và cho các phương pháp số đếm trị riêng.

Năm 1920, Richard Courant đặc trưng các trị riêng của các toán tử vi phân bằng nguyên lý min-max @eq:strm-minmax, và ông dùng nó để so sánh các trị riêng của các miền khác nhau và các hệ số khác nhau [@courant1920]. Lord Rayleigh đã dùng thương @eq:strm-rayleigh với các hàm thử để ước lượng cao độ của các hệ dao động trong cuốn sách của ông về lý thuyết âm thanh vào những năm 1870.

## Đi tiếp từ đây

N7 chứng minh định lý phổ cho các toán tử tự liên hợp compact trên một không gian Hilbert, mà @thm:strm-expansion là một trường hợp cụ thể. Nó cũng trình bày thương Rayleigh và nguyên lý min-max trong khuôn khổ đó. N8 trình bày chuỗi Fourier, khai triển cho $-y'' = \lambda y$, với sự hội tụ của chúng tại từng điểm, điều mà lý thuyết ở đây chỉ cho với các hàm trơn. N9 tách biến các phương trình nhiệt, sóng và Laplace trong các miền của mặt phẳng và của không gian. Các phương trình sau khi tách là các bài toán Sturm-Liouville, thường là các bài toán kỳ dị như các phương trình Bessel và Legendre. Nguyên lý Courant ở đó so sánh các trị riêng của các miền khác nhau, và định luật Weyl @eq:strm-weyl trở thành một định luật cho số trị riêng của toán tử Laplace dưới một ngưỡng. N10 dùng sự quay của một góc, như trong phép biến đổi Prüfer, cho các dòng trên đường tròn và trên mặt xuyến. N23 phát triển các hàm đặc biệt Bessel, Legendre, Hermite và Laguerre như các hàm riêng của các bài toán kỳ dị, với các không điểm và tính trực giao của chúng. C1 trình bày việc tính số các trị riêng bằng phương pháp bắn và bằng sai phân hữu hạn, với các chặn sai số mà thí nghiệm của @exr:strm-compute gợi ý.

## Sách khác

[@teschl2012, Chapter 5] trình bày các bài toán Sturm-Liouville trong khuôn khổ các toán tử đối xứng compact. Mục 5.3 và 5.4 trình bày các bài toán chính quy với hàm Green và khai triển theo hàm riêng của chúng, và Mục 5.5 trình bày lý thuyết dao động với góc Prüfer. Mục 5.6 trình bày các bài toán tuần hoàn, mà chương này chỉ chạm tới trong @exr:strm-periodic.

Mathlib không có lý thuyết Sturm-Liouville và không có các định lý dao động. Nó có thương Rayleigh của một ánh xạ tuyến tính liên tục trên một không gian tích trong, `ContinuousLinearMap.rayleighQuotient`. Nó cũng chứng minh rằng một điểm mà tại đó thương này đạt cực đại hoặc cực tiểu trên một mặt cầu là một vectơ riêng, `IsSelfAdjoint.hasEigenvector_of_isMaxOn` và `IsSelfAdjoint.hasEigenvector_of_isMinOn`. Đây là dạng trừu tượng của lập luận cho @thm:strm-expansion. Các đạo hàm của @exr:strm-lean dùng `HasDerivAt.sin`, `HasDerivAt.cos` và `HasDerivAt.const_mul` [@mathlib2026].
