---
title: Ghi chú
source: content/P3-probability-theory/01-measure-foundations/notes.md
source_hash: "2052ae79"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1909, Émile Borel đặt câu hỏi về xác suất để một số được chọn ngẫu nhiên có một tính chất cho trước của các chữ số của nó [@borel1909]. Ông xem các chữ số nhị phân của một điểm trong $[0, 1]$ như các lần tung độc lập của một đồng xu cân đối, và ông chứng minh rằng hầu hết mọi số đều chuẩn tắc. Đây là mô hình chữ số nhị phân của Mục 1.1. Tính cộng tính đếm được của ông, tức là các “xác suất đếm được” trong tên bài báo của ông, là bước vượt ra ngoài các trò chơi hữu hạn của lý thuyết trước đó.

Andrey Kolmogorov đưa ra hệ tiên đề năm 1933 [@kolmogorov1933]. Một xác suất là một độ đo có khối lượng $1$ trên một σ-đại số, một biến ngẫu nhiên là một hàm đo được, và kỳ vọng là tích phân Lebesgue. Cuốn sách của ông cũng dựng một xác suất trên một không gian các dãy từ các phân phối hữu hạn chiều tương thích, đó là định lý mở rộng mà Chương 3 phát biểu. Nhờ định lý này, các câu hỏi của Borel về các dãy vô hạn phép thử trở thành các câu hỏi về một không gian xác suất duy nhất.

σ-đại số của một biến ngẫu nhiên và phép phân tích của @thm:pspace-doob-dynkin bắt nguồn từ lý thuyết kỳ vọng có điều kiện. Joseph Doob dùng phép phân tích này trong cuốn sách năm 1953 của ông [@doob1953], nơi ông xây dựng kỳ vọng có điều kiện và martingale trên hệ tiên đề của Kolmogorov. Bổ đề mang tên Doob và Eugene Dynkin.

Tập Cantor xuất hiện trong một bài báo năm 1884 của Georg Cantor [@cantor1884], cùng với một hàm liên tục, hằng trên mỗi khoảng bị bỏ đi. Năm 1904, Henri Lebesgue dùng những hàm như vậy [@lebesgue1904] để chỉ ra rằng một hàm tăng liên tục không nhất thiết là tích phân của đạo hàm của nó. Phân tích Lebesgue của một độ đo thành một phần liên tục tuyệt đối và một phần kỳ dị là dạng tổng quát của ví dụ này. Chứng minh của @thm:pspace-lebesgue-decomposition-law, với tổng $\nu + \gamma$, dùng một ý tưởng trong chứng minh của John von Neumann cho định lý Radon-Nikodym. Tập năm 1905 của Giuseppe Vitali [@vitali1905] là lý do khiến các biến cố tạo thành một σ-đại số chứ không phải họ mọi tập con, như @exr:pspace-flip-vitali cho thấy với việc tung đồng xu.

## Đi tiếp từ đây

Chương 2 biến kỳ vọng của P1 thành tích phân của N6 và chứng minh các định lý hội tụ cho biến ngẫu nhiên. Chương 3 định nghĩa tính độc lập qua các σ-đại số như $\sigma(X)$, dựng các không gian tích, và chứng minh luật 0-1 của Kolmogorov cho các biến cố đuôi của một dãy. Chương 4 chứng minh luật mạnh với kỳ vọng hữu hạn trên không gian của @prop:pspace-quantile-sample. Chương 5 nghiên cứu sự hội tụ của các phân phối, trong đó các hàm phân phối của Mục 1.5 hội tụ tại các điểm liên tục của chúng. Chương 9 định nghĩa kỳ vọng có điều kiện khi biết một σ-đại số, và bổ đề Doob-Dynkin biến $\mathbb{E}[Y \mid \sigma(X)]$ thành một hàm của $X$. Chương 10 dùng các họ tăng các σ-đại số, như trong @ex:pspace-digits-information, cho martingale. P4 xem các hàm ngẫu nhiên như các phần tử ngẫu nhiên của một không gian các quỹ đạo, như trong @ex:pspace-random-function.

## Sách khác

Rick Durrett (2019) xây dựng không gian xác suất và biến ngẫu nhiên trong chương đầu tiên, trên cùng nền tảng lý thuyết độ đo [@durrett2019, Chapter 1]. David Williams (1991) trình bày mô hình chữ số nhị phân và bổ đề Doob-Dynkin theo một văn phong ngắn gọn và sinh động [@williams1991, Chapters 1 to 3]. Patrick Billingsley (1995) trình bày các số chuẩn tắc của Borel, hàm Cantor và phân tích Lebesgue với chứng minh đầy đủ [@billingsley1995, Sections 1, 14 and 31].

## Lean

Trong Mathlib, một phần tử ngẫu nhiên là một hàm đo được `X : Ω → E`, và phân phối của nó là độ đo ảnh `MeasureTheory.Measure.map X P`, như ở @def:pspace-law. Bổ đề `MeasureTheory.Measure.map_apply` tính độ đo này trên một tập đo được. σ-đại số $\sigma(X)$ của @def:pspace-generated là `MeasurableSpace.comap X inferInstance`, và `comap_measurable` nói rằng $X$ đo được đối với σ-đại số này. Tiêu chuẩn `measurable_generateFrom` là @prop:pspace-measurable-generator. Định lý `MeasureTheory.ext_of_generate_finite` là @thm:pspace-law-unique, và `MeasureTheory.Measure.ext_of_Iic` là dạng của nó cho các nửa đường thẳng.

Bổ đề Doob-Dynkin là `Measurable.exists_eq_measurable_comp`, cho giá trị trong một không gian Borel chuẩn (`StandardBorelSpace`), và `MeasureTheory.StronglyMeasurable.exists_eq_measurable_comp` là dạng của nó cho các hàm đo được mạnh. @exr:pspace-lean dùng dạng thứ nhất. Bổ sung đầy đủ của @prop:pspace-complete là `MeasureTheory.Measure.completion`, và `MeasureTheory.Measure.IsComplete` nói rằng một độ đo là đầy đủ.

Mathlib có phân tích Lebesgue hai phần của một độ đo $\mu$ đối với $\nu$: `MeasureTheory.Measure.haveLebesgueDecomposition_add` viết $\mu$ thành `μ.singularPart ν + ν.withDensity (μ.rnDeriv ν)`, với phần kỳ dị `MeasureTheory.Measure.singularPart` và quan hệ `MeasureTheory.Measure.MutuallySingular`. Dạng ba phần của @thm:pspace-lebesgue-decomposition-law, với các nguyên tử được tách riêng, không có trong Mathlib. Hàm phân phối của một phân phối trên $\mathbb{R}$ là `ProbabilityTheory.cdf`.
