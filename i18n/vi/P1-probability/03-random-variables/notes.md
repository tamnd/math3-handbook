---
title: Ghi chú
source: content/P1-probability/03-random-variables/notes.md
source_hash: "61bda675"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong một thời gian dài, biến ngẫu nhiên là một đại lượng có giá trị phụ thuộc vào may rủi, và người ta mô tả nó bằng phân phối của nó: một bảng các giá trị và xác suất, hoặc một đường cong mật độ. Không ai hỏi đại lượng đó là hàm trên tập nào. Năm 1933, Andrey Kolmogorov định nghĩa nó là một hàm trên không gian mẫu sao cho mỗi tập $\{X < x\}$ là một biến cố [@kolmogorov1933]. Chỉ với một điều kiện này, toàn bộ cách làm trước đó, với các bảng và các mật độ, trở thành một phần của lý thuyết độ đo. Kolmogorov viết hàm phân phối với bất đẳng thức ngặt, $F(x) = \mathbb{P}(X < x)$, nên hàm $F$ của ông liên tục bên trái; @pit:rv-less-or-equal bắt nguồn từ đây.

Hàm của @fig:rv-cantor xuất phát từ việc nghiên cứu các tập điểm. Năm 1884, Georg Cantor mô tả tập thu được bằng cách bỏ đi các đoạn một phần ba ở giữa, như một ví dụ về một tập hoàn hảo không trù mật trong bất kỳ khoảng nào, cùng với một hàm liên tục không đổi trên mỗi khoảng bị bỏ đi [@cantor1884]. Henri Lebesgue dùng những hàm như vậy trong các bài giảng về tích phân năm 1904 [@lebesgue1904] để chỉ ra rằng một hàm liên tục tăng không nhất thiết là tích phân của đạo hàm của nó. Theo ngôn ngữ của chương này, một hàm phân phối liên tục không nhất thiết có mật độ.

Tập thứ nhất trong bộ sách của William Feller, ở lần xuất bản thứ ba năm 1968, chủ ý chỉ xét các không gian mẫu rời rạc [@feller1968]. Nó cho thấy hàm khối xác suất và các tổng có thể đi xa đến đâu trước khi xuất hiện bất kỳ tích phân nào, và phần lớn @sec:rv-discrete theo phong cách của nó. Năm 1995, Patrick Billingsley trình bày đầy đủ theo lý thuyết độ đo, với định lý duy nhất và phép đổi biến tổng quát [@billingsley1995].

## Đi tiếp từ đây

Chương 4 định nghĩa kỳ vọng, trước hết là một tổng theo hàm khối xác suất, sau đó là một tích phân theo mật độ. Chương 5 và Chương 6 lần lượt nghiên cứu từng phân phối có tên trong @ex:rv-pmf-examples và @ex:rv-density-examples. Chương 7 đặt nhiều biến ngẫu nhiên trên cùng một không gian xác suất và nghiên cứu phân phối đồng thời và tính độc lập của chúng. Chương 13 dùng phép biến đổi phân vị của @thm:quantile-transform làm phương pháp mô phỏng đầu tiên, và dùng khoảng cách $D_n$ của @sec:rv-quantiles để kiểm tra một bộ sinh mẫu. Trong N6, @thm:rv-uniqueness được chứng minh, và mật độ trở thành đạo hàm của một độ đo theo một độ đo khác.

## Đọc thêm

Charles Grinstead và Laurie Snell (1997) trình bày phân phối rời rạc và phân phối liên tục trong các chương riêng, với nhiều chương trình [@grinstead1997, Chapters 1 and 2]. Joseph Blitzstein và Jessica Hwang (2019) trình bày biến ngẫu nhiên và phân phối của chúng với nhiều câu chuyện và hình vẽ [@blitzstein2019, Chapters 3 and 5]. Geoffrey Grimmett và David Stirzaker (2020) đưa ra các định nghĩa theo lý thuyết độ đo ở trình độ của chương này [@grimmett2020, Chapter 2].

## Lean

Trong Mathlib, một biến ngẫu nhiên là một hàm `X : Ω → ℝ` có tính chất `Measurable X`, như ở @def:random-variable. Phân phối của nó là độ đo ảnh `MeasureTheory.Measure.map X P`, và `MeasureTheory.Measure.map_apply` tính độ đo đó trên một tập đo được, như ở @def:distribution. Mệnh đề `ProbabilityTheory.HasLaw X μ P` nói rằng $X$ có phân phối $\mu$, tức là $X \sim \mu$ của chương này.

Hàm phân phối của một xác suất `μ : Measure ℝ` là `ProbabilityTheory.cdf μ`. Mathlib xây dựng nó như một `StieltjesFunction`, một hàm không giảm và liên tục bên phải, và các phần còn lại của @thm:cdf-properties là `ProbabilityTheory.cdf_nonneg`, `ProbabilityTheory.cdf_le_one`, `ProbabilityTheory.tendsto_cdf_atBot` và `ProbabilityTheory.tendsto_cdf_atTop`. Định lý `MeasureTheory.Measure.cdf_eq_iff` chính là @thm:cdf-determines-distribution, và chứng minh của nó dựa trên `MeasureTheory.Measure.ext_of_Iic`, một dạng của @thm:rv-uniqueness. @exr:rv-lean-cdf-limits dùng các giới hạn này. Mật độ là `MeasureTheory.HasPDF` và `MeasureTheory.pdf`, được định nghĩa cho một độ đo tổng quát trên tập giá trị, nên tổng quát hơn @def:density.
