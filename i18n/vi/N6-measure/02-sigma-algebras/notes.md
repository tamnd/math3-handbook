---
title: Ghi chú
source: content/N6-measure/02-sigma-algebras/notes.md
source_hash: "9446e752"
translator: agent
reviewed_by: ""
---

## Lịch sử

Émile Borel là người đầu tiên đòi hỏi một độ đo cộng tính đếm được cho các tập. Trong các bài giảng năm 1898, ông đo các tập của $[0, 1]$ đạt được từ các khoảng bằng hợp đếm được các tập rời nhau và bằng phép lấy hiệu [@borel1898]. Mỗi tập nhận tổng hoặc hiệu của các độ đo. Đây là các tập Borel của @sec:salg-generated, và @exr:salg-borel-1898 chỉ ra rằng hai phép toán của ông đã đạt tới tất cả các tập ấy. Borel chưa chứng minh trọn vẹn rằng giá trị của một tập không phụ thuộc vào cách dựng nó. Độ đo ngoài của Lebesgue làm được điều này vào năm 1902, và Chương 3 đi theo con đường của ông.

Maurice Fréchet bước từ đường thẳng sang một tập bất kỳ vào năm 1915 [@frechet1915]. Ông xét một họ các tập con của một tập trừu tượng, đóng với hợp đếm được và phép lấy hiệu, một hàm tập cộng tính đếm được trên họ ấy, và tích phân theo một hàm như vậy. Với bài báo này, độ đo không còn gắn với độ dài. Andrey Kolmogorov đặt nền móng cho xác suất trên cùng những khái niệm này vào năm 1933: một xác suất là một độ đo có tổng khối lượng $1$ trên một σ-đại số các biến cố, và một biến ngẫu nhiên là một hàm đo được [@kolmogorov1933].

Định lý π-λ có hai nguồn gốc. Wacław Sierpiński năm 1928 chứng minh một định lý tổng quát về các họ tập đóng với một số phép toán [@sierpinski1928], đã chứa lập luận của @thm:salg-pi-lambda. Eugene Dynkin biến định lý này thành một công cụ chuẩn của xác suất trong cuốn sách của ông về các quá trình Markov [@dynkin1961], và các họ của @def:salg-dynkin mang tên ông. Định lý lớp đơn điệu của @exr:salg-monotone-class là một dạng cũ hơn của cùng ý tưởng ấy.

## Đi tiếp từ đây

Chương 3 xây dựng độ đo Lebesgue trên $\mathcal{B}(\mathbb{R})$ và trên bổ sung của nó, và cùng với đó là các độ đo của các hàm tăng, mà tính duy nhất của chúng là @cor:salg-line. Chương 4 định nghĩa hàm đo được, và việc $\sigma(\mathcal{C})$ là σ-đại số nhỏ nhất chứa $\mathcal{C}$ đưa phép kiểm tra tính đo được về các phần tử sinh. Chương 7 xây dựng tích của hai độ đo và dùng định lý π-λ để chứng minh rằng nó duy nhất. Chương 12 chỉ ra rằng một độ đo Radon được xác định bởi các tích phân của các hàm liên tục. Trong xác suất, P3 xây dựng kỳ vọng có điều kiện và các σ-đại số độc lập trên cùng những công cụ này.

## Sách khác

Sách của Billingsley phát triển nội dung của chương này cho xác suất, với π-hệ và hệ Dynkin ngay từ chương đầu [@billingsley1995, Chapter 1]. Sách của Folland chứng minh định lý π-λ dưới dạng định lý lớp đơn điệu và đưa ra các độ đo Borel trên đường thẳng qua các hàm phân phối [@folland1999, Chapter 1]. Trong Mathlib, một σ-đại số trên một kiểu là lớp `MeasurableSpace`, các phần tử của nó thỏa `MeasurableSet`, σ-đại số sinh bởi một họ là `MeasurableSpace.generateFrom`, và σ-đại số Borel là `borel`. Các độ đo là `MeasureTheory.Measure`, với `Measure.count` và `Measure.dirac`. Các họ của @sec:salg-pi-lambda là `IsPiSystem` và `MeasurableSpace.DynkinSystem`, định lý π-λ là `MeasurableSpace.induction_on_inter`, và @thm:salg-uniqueness là `MeasureTheory.ext_of_generate_finite` [@mathlib2026].
