---
title: Ghi chú
source: content/N3-real-analysis/13-lebesgue/notes.md
source_hash: "c8a8f050"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bernhard Riemann định nghĩa tích phân của ông năm 1854, trong luận văn về chuỗi lượng giác mà ông viết để có quyền giảng dạy ở Göttingen. Nó chỉ được công bố năm 1867, sau khi ông mất [@riemann1867]. Riemann đưa ra hai điều kiện khả tích. Điều kiện thứ hai là điều kiện của @prop:leb-bad-length: với mỗi $\sigma > 0$, tổng độ dài của các mảnh mà dao độ vượt quá $\sigma$ phải trở nên nhỏ khi các mảnh trở nên ngắn. Ông cũng đưa ra một hàm khả tích gián đoạn tại mỗi điểm hữu tỉ có mẫu số chẵn, được dựng từ một chuỗi các hàm răng cưa.

Điều kiện của Riemann dẫn tới việc nghiên cứu kích thước của các tập. Hermann Hankel viết năm 1870 về các hàm dao động vô hạn lần; bài báo được in lại trong Mathematische Annalen năm 1882 [@hankel1882]. Hankel khẳng định rằng một hàm khả tích khi các điểm có dao độ lớn của nó tạo thành một tập không đâu trù mật. Henry Smith chỉ ra năm 1875 rằng điều này sai [@smith1875]. Ông bỏ đi các phần của một khoảng qua vô hạn bước, với các phần nhỏ đi đủ nhanh. Kết quả là một tập đóng không đâu trù mật mà các khoảng có tổng độ dài nhỏ không phủ được. Đây là các tập Cantor béo của @sec:leb-consequences, tám năm trước tập của chính Cantor. Vito Volterra, khi đó là sinh viên ở Pisa, đã dùng một tập như vậy năm 1881 để có một hàm có đạo hàm bị chặn không khả tích Riemann [@volterra1881]. Đây là hàm của @rem:leb-volterra và @exr:leb-volterra.

Camille Jordan định nghĩa thể tích trong và thể tích ngoài của một tập bằng hữu hạn khoảng năm 1892 [@jordan1892]. Một tập có thể tích không khi thể tích ngoài của nó bằng $0$, và thể tích của một miền là diện tích của N2. Émile Borel cho phép đếm được các khoảng năm 1895 [@borel1895]. Ông chứng minh rằng một khoảng không bị phủ bởi đếm được các khoảng mở có tổng độ dài nhỏ hơn, đó là @thm:leb-interval-not-null.

Henri Lebesgue xây dựng độ đo và tích phân của ông trong luận án năm 1902 [@lebesgue1902], luận án này cũng chứa tiêu chuẩn của @thm:leb-criterion. Các bài giảng của ông tại Collège de France, xuất bản năm 1904, trình bày tích phân bằng các lát cắt của miền giá trị như trong @fig:leb-slicing [@lebesgue1904]. Chúng cũng giải quyết bài toán về hàm Volterra: với tích phân mới, một đạo hàm bị chặn luôn khả tích, và tích phân của nó cho lại hàm ban đầu.

Cách xây dựng của @sec:leb-riesz-integral, không dùng độ đo, đến từ hai hướng. Percy John Daniell năm 1918 bắt đầu từ một tích phân sơ cấp trên một không gian các hàm đơn giản và mở rộng nó bằng các giới hạn đơn điệu [@daniell1918]. Frigyes Riesz năm 1920 đưa ra cách xây dựng từ các hàm bậc thang với hai bổ đề của @thm:leb-monotone-lemmas [@riesz1920]. Riesz và Béla Szőkefalvi-Nagy đưa nó thành chương đầu tiên về tích phân trong cuốn sách giải tích hàm của họ [@riesznagy1955]. Thomas Hawkins viết lịch sử của tích phân từ Riemann tới Lebesgue [@hawkins1970]. David Bressoud đi theo cùng lịch sử đó dưới dạng một khóa học, với các bài toán đã buộc từng bước phải ra đời [@bressoud2008].

## Đi tiếp từ đây

N6 xây dựng độ đo Lebesgue trên $\mathbb{R}^n$ và tích phân theo một độ đo tổng quát. Nó chứng minh các định lý hội tụ của @sec:leb-next, định lý Fubini cho tích phân bội và định lý của Lebesgue rằng một hàm đơn điệu có đạo hàm hầu khắp nơi. N7 nghiên cứu các không gian $L^p$, mà tính đầy đủ của chúng mở rộng @thm:leb-l1-complete. Trong xác suất, P1 tính kỳ vọng bằng mật độ và bằng hàm phân phối, và các định lý về giới hạn của kỳ vọng chính là các định lý hội tụ. Các tập về giải tích Fourier dùng $L^1$ và $L^2$ cho các hệ số của một chuỗi Fourier.

## Sách khác

[@apostol1974, Chapter 7] chứng minh tiêu chuẩn Lebesgue bằng dao độ, như trong chương này, và [@apostol1974, Chapter 10] xây dựng tích phân Lebesgue từ các hàm bậc thang và các hàm trên theo cách của Riesz. [@rudin1976, Chapter 11] xây dựng độ đo trước, rồi so sánh hai tích phân và chứng minh tiêu chuẩn bằng các hàm trên và hàm dưới. [@riesznagy1955, Chapter 2] là nguồn của phương pháp ở @sec:leb-riesz-integral. Trong Mathlib, độ dài trên $\mathbb{R}$ là độ đo `volume`, và `Real.volume_Icc` cho độ dài của một khoảng. Một tập đếm được có độ đo không theo `Set.Countable.measure_zero`. Các tính chất hầu khắp nơi dùng bộ lọc `MeasureTheory.ae`, với `MeasureTheory.ae_iff`. Tích phân là `MeasureTheory.integral` cho các hàm thỏa mãn `MeasureTheory.Integrable`, và `intervalIntegral` là tích phân trên một khoảng. Các định lý hội tụ là `MeasureTheory.integral_tendsto_of_tendsto_of_monotone` và `MeasureTheory.tendsto_integral_of_dominated_convergence`, và không gian $L^1$ là `MeasureTheory.Lp`, đầy đủ theo `MeasureTheory.Lp.instCompleteSpace`. Mathlib không có tích phân Riemann theo dạng của N1, nên nó không có dạng nào của @thm:leb-criterion. Tích phân hộp của nó, với `MeasureTheory.IntegrableOn.hasBoxIntegral`, là dạng gần nhất với @thm:leb-riemann-agree [@mathlib2026].
