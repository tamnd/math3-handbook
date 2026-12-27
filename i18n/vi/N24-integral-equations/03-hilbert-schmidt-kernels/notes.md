---
title: "Ghi chú"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/notes.md
source_hash: "de4d3c14"
translator: agent
reviewed_by: ""
---

## Lịch sử

Erhard Schmidt là học trò của Hilbert. Trong một bài báo năm 1907, ông tìm ra khai triển của @sec:hske-expansion cho các nhân không nhất thiết đối xứng, và ông chứng minh rằng tổng các số hạng đầu của khai triển là xấp xỉ tốt nhất [@schmidt1907]. Carl Eckart và Gale Young tìm lại định lý này cho các ma trận năm 1936 [@eckart1936]. Vì lý do ấy, định lý thường chỉ mang tên hai người này. Chúng tôi lấy điều này và các sự kiện tiếp theo từ bài tổng quan trong [@stewart1993]. Năm 1909, Émile Picard kết hợp khai triển của Schmidt với một định lý năm 1907 của Frigyes Riesz [@riesz1907a], và ông tìm ra tiêu chuẩn của @sec:hske-picard. Trong bài báo năm 1910, ông nói về các giá trị kỳ dị, nhưng cho các nhân đối xứng [@picard1910]. Frank Smithies dùng thuật ngữ này theo nghĩa hiện nay trong những năm 1930 [@smithies1938].

Issai Schur chứng minh bất đẳng thức $\sum |\mu_j|^2 \le \sum s_j^2$ năm 1909 [@schur1909]. Bài báo ngắn của Hermann Weyl có các tích và các tổng [@weyl1949]. Trước đó, người ta đã biết các cận cho tích các trị riêng của một ma trận. Bước tiến của Weyl là đi từ các tích đến tổng các lũy thừa nhờ một hàm lồi. Theo [@dymkatsnelson2007], trước đó S.-H. Chang đã chứng minh rằng $\sum s_j^p < \infty$ kéo theo $\sum |\mu_j|^p < \infty$, với một chứng minh dài hơn và không có bất đẳng thức. Điều này đã khiến Weyl đi tìm bất đẳng thức ấy. Một năm sau, George Pólya bổ sung một nhận xét về bước dùng hàm lồi [@polya1950]. Trước đó, Einar Hille và Jacob Tamarkin đã nghiên cứu các trị riêng của một nhân phụ thuộc vào độ trơn của nó như thế nào [@hilletamarkin1931].

Oskar Perron chứng minh năm 1907 rằng một ma trận với các phần tử dương có một trị riêng dương lớn hơn môđun của mỗi trị riêng khác [@perron1907]. Robert Jentzsch chuyển kết quả này sang các phương trình tích phân năm 1912 [@jentzsch1912], và cùng năm đó Georg Frobenius nghiên cứu các ma trận có phần tử bằng 0 [@frobenius1912]. Mark Krein và Mark Rutman thay các hàm dương bằng một nón trong một không gian Banach năm 1948 [@kreinrutman1948].

Jacques Hadamard đòi hỏi các bài toán phải có nghiệm, và nghiệm ấy phải duy nhất và phụ thuộc liên tục vào dữ kiện [@hadamard1902; @hadamard1923]. Theo @thm:hske-picard, một phương trình loại một với một toán tử compact có hạng vô hạn không bao giờ có đủ cả ba tính chất. Andrei Tikhonov đề xuất phương pháp của @sec:hske-tikhonov cho các phương trình tích phân năm 1963 [@tikhonov1963].

## Đi tiếp từ đây

Chương 4 tìm độ lớn của các giá trị kỳ dị của toán tử Abel, với công cụ là @lem:hske-approximation-numbers. Các giá trị này chỉ giảm như một lũy thừa của $\frac1n$ với số mũ nhỏ, nên phương trình Abel phản ứng với sai số ít hơn so với các phương trình của @sec:hske-picard có nhân trơn. Chương 12 nghiên cứu sai số của các công thức cầu phương. Ở đó, một nhân trơn cho sự hội tụ nhanh, vì cùng lý do như trong @sec:hske-smooth và @sec:hske-analytic.

Lý thuyết của @sec:hske-picard và @sec:hske-tikhonov được tiếp tục trong tập dự kiến Bài toán ngược, với các phương pháp khác và với các quy tắc chọn $\alpha$ từ dữ kiện. Các tổng $\sum s_n^p$ dẫn đến các lớp Schatten của N12. Mục Liên kết của chương này chỉ ra mối liên hệ đó.

## Sách khác

Cuốn [@kress2014, Chương 15 và 16] có các phương trình loại một và phương pháp Tikhonov, cùng với nhiều phương pháp khác. Cuốn [@engl1996, Chương 2 và 5] trình bày chi tiết hơn các phương trình trong không gian Hilbert và các tốc độ của @sec:hske-tikhonov. Hai cuốn [@gohbergkrein1969, Chương 2] và [@simon2005, Chương 1] nghiên cứu các giá trị kỳ dị của các toán tử compact và các bất đẳng thức như trong @sec:hske-weyl. Bài báo [@hansen1990] là một bài ngắn về tiêu chuẩn Picard cho các ma trận.

Trong Mathlib [@mathlib2026], một toán tử compact là `IsCompactOperator`, toán tử liên hợp là `ContinuousLinearMap.adjoint`, và `exists_hilbertBasis` cho một hệ trực chuẩn đầy đủ. Các không gian riêng của một toán tử compact tự liên hợp sinh ra một không gian con trù mật theo `ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot`. Các giá trị kỳ dị là `LinearMap.singularValues`, dành cho các ánh xạ tuyến tính giữa các không gian có số chiều hữu hạn và được đánh số từ 0. Mathlib không có khai triển Schmidt của một toán tử compact, không có toán tử Hilbert-Schmidt và không có số xấp xỉ. Mathlib cũng không có bất đẳng thức nào của Weyl, không có tiêu chuẩn Picard và không có định lý Jentzsch. Với các ma trận, có một định nghĩa của ma trận nguyên thủy, `Matrix.IsPrimitive`, nhưng không có định lý Perron.
