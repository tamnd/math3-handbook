---
title: Ghi chú
source: content/N3-real-analysis/01-metric-spaces/notes.md
source_hash: "cd1c8d99"
translator: agent
reviewed_by: ""
---

## Lịch sử

Khoảng cách trên các tập trừu tượng ra đời từ giải tích các hàm số. Trong luận án năm 1906 của mình, Maurice Fréchet nghiên cứu giới hạn và tính liên tục cho các tập mà mỗi điểm là một hàm số hay một đường cong [@frechet1906]. Ông gán cho mỗi hai điểm của một tập như vậy một số $(x, y)$, gọi là écart, và chỉ đòi hỏi ba quy tắc của @def:ms-metric-space. Ông gọi các tập này là các lớp (E), và ông chứng minh rằng phần lớn giải tích trên đường thẳng vẫn đúng trong chúng. Felix Hausdorff đặt cho chúng cái tên không gian mêtric trong cuốn sách năm 1914 của ông về lý thuyết tập hợp [@hausdorff1914]. Cuốn sách cũng định nghĩa các không gian tô pô, mà G1 nghiên cứu, và nó biến không gian mêtric thành một đối tượng chuẩn mực.

Khoảng cách giữa các từ ra đời từ kỹ thuật. Richard Hamming làm việc tại Bell Telephone Laboratories, nơi các máy tính rơle dừng lại ở mỗi lỗi mà các phép kiểm tra phát hiện ra. Năm 1950, ông công bố các mã sửa được một lỗi chứ không chỉ phát hiện nó [@hamming1950]. Bài báo đo khoảng cách giữa hai từ bằng số vị trí mà chúng khác nhau, dùng bất đẳng thức tam giác như trong @prop:ms-code-corrects, và đếm các hình cầu rời nhau như trong @thm:ms-packing-bound. Năm 1965, Vladimir Levenshtein nghiên cứu các mã nhị phân sửa được các phép xóa và chèn bit, và ông dùng số nhỏ nhất các phép chỉnh sửa như vậy làm một khoảng cách [@levenshtein1966]. Bảng của @alg:ms-edit-distance được nhiều nhóm tìm ra vào khoảng năm 1970, trong các công trình về tiếng nói và về protein. Robert Wagner và Michael Fischer phát biểu nó cho khoảng cách chỉnh sửa của các xâu vào năm 1974 [@wagner1974].

Các số $p$-adic có trước các không gian mêtric. Năm 1897, Kurt Hensel viết rằng một số hữu tỉ có thể khai triển theo các lũy thừa của một số nguyên tố $p$, giống như cách một hàm số được khai triển thành chuỗi lũy thừa gần một điểm [@hensel1897]. Trong bức tranh này, chuỗi $1 + 2 + 4 + \cdots$ của @ex:ms-2-adic-series hội tụ, và khoảng cách $p$-adic đo độ gần nhau của hai khai triển. Năm 1916, Alexander Ostrowski chứng minh rằng giá trị tuyệt đối thông thường và các giá trị tuyệt đối $p$-adic là, sai khác một lũy thừa, các giá trị tuyệt đối duy nhất trên $\mathbb{Q}$ [@ostrowski1916]; @exr:ms-ostrowski đi theo chứng minh của ông. Năm 1935, Kazimierz Kuratowski chỉ ra rằng mỗi không gian mêtric nằm trong một không gian các hàm bị chặn qua một phép đẳng cự [@kuratowski1935], kết quả của @exr:ms-kuratowski.

## Đi tiếp từ đây

Chương 2 dùng các hình cầu của @sec:ms-balls để định nghĩa tập mở, tập đóng và giới hạn trong mỗi không gian mêtric, và @sec:ms-isometries quay lại ở đó: các mêtric so sánh được với các hệ số có cùng các tập mở. Chương 3 hỏi không gian nào trong chương này là đầy đủ, và dựng lại các số thực như bổ sung đầy đủ của $\mathbb{Q}$ với khoảng cách thông thường. Cùng cách dựng đó với khoảng cách $p$-adic cho trường $\mathbb{Q}_p$ của các số $p$-adic. Chương 3 cũng chứng minh rằng $B(X)$ là đầy đủ, và Chương 7 nghiên cứu không gian con $C(K)$ các hàm liên tục của nó, nơi khoảng cách đều biến hội tụ đều thành hội tụ trong một không gian mêtric. Khoảng cách đến một tập quay lại trong Chương 5, nơi nó dựng các hàm liên tục tách hai tập đóng. Các không gian $\ell^p$ và khoảng cách $L^1$ dẫn tới tích phân Lebesgue của Chương 13, và tới N7 về giải tích hàm. Khoảng cách Hamming và khoảng cách chỉnh sửa thuộc về lý thuyết mã và về việc nghiên cứu các thuật toán trên xâu.

## Sách khác

[@rudin1976, Chapter 2] định nghĩa không gian mêtric trong vài dòng và đi ngay tới tập mở và tính compact. [@pugh2015, Chapter 2] có nhiều hình vẽ và ví dụ về không gian mêtric, và các bài tập hay. [@tao2016b, Chapter 1] chứng minh cẩn thận từng bước, và mêtric rời rạc nằm trong số các ví dụ đầu tiên của nó. [@searcoid2006] là cả một cuốn sách về không gian mêtric, với nhiều ví dụ. [@gouvea1997, Chapters 2 and 3] giới thiệu các số $p$-adic cho bạn đọc đã biết chút giải tích, và chứng minh định lý Ostrowski. Mathlib phát biểu các kết quả của chương này cho một kiểu với lớp `MetricSpace`, với `Metric.ball`, `Metric.diam`, `Metric.infDist`, `Isometry`, `hammingDist` và `padicNorm` [@mathlib2026].
