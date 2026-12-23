---
title: "Ghi chú"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/notes.md
source_hash: "9e9ef46a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert chứng minh định lý phổ cho các dạng toàn phương bị chặn trên $\ell^2$ trong bài thứ tư của loạt bài về phương trình tích phân của ông [@hilbert1906]. Bên cạnh các trị riêng, ông tìm ra một “phổ liên tục”, mà ông mô tả bằng các tích phân được định nghĩa qua những giới hạn của riêng mình. F. Riesz, người đã chỉ ra rằng các phiếm hàm tuyến tính liên tục trên $C[a, b]$ là các tích phân Stieltjes [@riesz1909], viết các tích phân này dưới dạng tích phân Stieltjes [@birkhoffkreyszig1984], và các độ đo của @sec:spbd-borel là dạng hiện đại của chúng. Riesz cũng phát biểu lại định lý cho các toán tử thay vì các dạng, và dựng họ phổ $E(t)$ từ các giới hạn đơn điệu của các đa thức theo $A$, con đường của @exr:spbd-riesz-monotone. Cuốn sách của ông với Sz.-Nagy trình bày nó ở dạng cuối cùng [@riesznagy1955]. Herglotz đặc trưng các dãy xác định dương là các dãy hệ số Fourier của các độ đo dương trên đường tròn [@herglotz1911]. Đây là kết quả đứng sau các độ đo phổ của toán tử unita trong @sec:spbd-normal.

Von Neumann đưa ra không gian Hilbert trừu tượng và chứng minh định lý phổ cho các toán tử tự liên hợp không bị chặn [@vonneumann1930]. Ông dùng phép biến đổi Cayley để đưa nó về trường hợp unita, như trong @exr:spbd-von-neumann, và định lý của ông chứa trường hợp chuẩn tắc bị chặn. Cuốn sách năm 1932 của Stone trình bày lý thuyết dưới dạng các họ phổ, với nhiều ví dụ [@stone1932]. Việc tách phổ thành các phần điểm thuần túy, liên tục tuyệt đối và kỳ dị liên tục bằng phân tích Lebesgue được dùng khắp vật lý toán. Ở đó, phổ kỳ dị liên tục, từng bị xem là kỳ lạ, hóa ra lại xuất hiện với các toán tử tự nhiên.

Lanczos đưa ra quá trình của mình vào năm 1950 để tính các trị riêng của các ma trận lớn [@lanczos1950]. Golub và Welsch chỉ ra vào năm 1969 rằng các nút và trọng số của một công thức Gauss là các trị riêng và bình phương thành phần thứ nhất của các vectơ riêng của một ma trận Jacobi [@golub1969], và đó là @prop:spbd-gauss-quadrature.

## Đi tiếp từ đây

Chương 4 mở rộng định lý phổ và dạng nhân cho các toán tử tự liên hợp không bị chặn, qua phép biến đổi Cayley hoặc qua giải thức. Khi đó $-\Delta$ trên $\mathbb{R}^n$ và các toán tử Hamilton của cơ học lượng tử trở thành các toán tử nhân. Chương 5 nghiên cứu các nhóm unita $e^{-itA}$ cho bởi phép tính Borel và chứng minh định lý Stone. Phân tích của @sec:spbd-types trở lại trong lý thuyết tán xạ, ở đó không gian con liên tục tuyệt đối mang các trạng thái thoát ra vô cùng. Mối liên hệ giữa các ma trận Jacobi, các đa thức trực giao và các công thức Gauss của @sec:spbd-computing được xét tiếp trong các tập về tính toán. C1, Chương 6, tính các công thức Gauss cho các hàm trọng số tổng quát, và C3, Chương 10, đọc quá trình Lanczos như phép cầu phương Gauss.

## Sách khác

[@reedsimon1972, Chapter VII] chứng minh định lý phổ cho toán tử tự liên hợp bị chặn theo thứ tự của chương này: phép tính liên tục, độ đo phổ, dạng nhân, độ đo giá trị phép chiếu, và sự phân tích phổ. [@schmudgen2012, Chapters 4 and 5] xét chi tiết các độ đo giá trị phép chiếu và chứng minh định lý cho các toán tử chuẩn tắc bị chặn và không bị chặn. [@teschl2014, Chapter 3] cho một phép chứng minh ngắn qua phép biến đổi Borel của độ đo phổ, hướng tới các toán tử Schrödinger. [@rudin1991, Chapter 12] chứng minh định lý cho các toán tử chuẩn tắc từ lý thuyết Gelfand của các C*-đại số giao hoán, con đường mà @sec:spbd-normal đi qua N7.

Mathlib có phép tính hàm liên tục `cfc` cho các phần tử của các C*-đại số, kể cả các toán tử bị chặn `H →L[ℂ] H`, xây trên đồng cấu sao `cfcHom`, với `cfc_comp` cho phép hợp, và `IsSelfAdjoint.mem_spectrum_eq_re` cho phổ thực. Trong số chiều hữu hạn, `LinearMap.IsSymmetric.eigenvectorBasis` và `LinearMap.IsSymmetric.eigenvalues` chéo hóa một ánh xạ đối xứng, và `LinearMap.IsSymmetric.orthogonalFamily_eigenspaces` nói rằng các không gian riêng của nó trực giao với nhau. Các độ đo giá trị phép chiếu và phép tính Borel chưa có trong Mathlib [@mathlib2026].
