---
title: "Ghi chú"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/notes.md
source_hash: "a803e974"
translator: agent
reviewed_by: ""
---

## Lịch sử

Johnson và Lindenstrauss chứng minh bổ đề năm 1984, như một bước trong một bài báo về việc thác triển các ánh xạ Lipschitz vào một không gian Hilbert [@johnson1984]. Theo lời kể của Dasgupta và Gupta [@dasgupta2003], chứng minh của hai ông chiếu các điểm lên một không gian con ngẫu nhiên, và Frankl và Maehara đã làm đơn giản chứng minh đó; Frankl và Maehara chỉ ra rằng $9(\varepsilon^2 - 2\varepsilon^3/3)^{-1} \ln n + 1$ chiều là đủ. Dasgupta và Gupta nói thêm rằng các chứng minh của Indyk và Motwani [@indyk1998] và của Achlioptas [@achlioptas2003] cho các cận của $k$ cùng bậc với cận của họ. Chứng minh của chính họ, mà @sec:dimr-jl đi theo, chỉ cần hàm sinh mômen của một biến có phân phối khi bình phương.

Indyk và Motwani định nghĩa các họ nhạy địa phương năm 1998 và dựng các bảng băm của @sec:dimr-lsh [@indyk1998]. Andoni và Indyk ghi công phép lấy mẫu bit cho cùng bài báo đó [@andoniindyk2008]. Bản đăng tạp chí [@harpeledindykmotwani2012] gộp bài báo này với một bài báo tại FOCS 2001, trong một số đặc biệt của Theory of Computing để tưởng nhớ Rajeev Motwani. Charikar kể rằng Broder và các đồng tác giả đã dựng MinHash từ các thứ tự ngẫu nhiên, để tìm các bản gần giống của văn bản trong chỉ mục của AltaVista [@charikar2002]. Ông nói thêm rằng MinHash là một họ nhạy địa phương theo nghĩa của Indyk và Motwani. Chính Charikar đã biến siêu phẳng ngẫu nhiên của Goemans và Williamson, một phương pháp làm tròn cho bài toán lát cắt cực đại, thành SimHash. Sau đó Datar, Immorlica, Indyk và Mirrokni băm các điểm của $\mathbb{R}^d$ bằng cách cắt một đường thẳng ngẫu nhiên [@dataretal2004].

## Các phiên bản chúng tôi đã đọc

Với bài báo của Indyk và Motwani [@indyk1998], chúng tôi đọc bản đăng tạp chí [@harpeledindykmotwani2012]; @thm:dimr-lsh đi theo Theorem 3.4 của bản này, với hằng số $4$ thay cho $3$. Với Larsen và Nelson [@larsen2017], chúng tôi đọc phiên bản arXiv:1609.02094; với O'Donnell, Wu và Zhou [@odonnellwuzhou2014], phiên bản arXiv:0912.0250; và với Andoni và Razenshteyn [@andonirazenshteyn2015], phiên bản arXiv:1501.01062v3. Chúng tôi không có các bài báo của Johnson và Lindenstrauss và của Broder [@broder1997], cũng không có các bài báo của Welch, Levenshtein, Alon, Motwani, Naor và Panigrahy, và của Broder, Charikar, Frieze và Mitzenmacher. Chúng tôi phát biểu nội dung của chúng theo lời kể của Dasgupta và Gupta, Larsen và Nelson, Charikar, Andoni và Indyk, và O'Donnell, Wu và Zhou.

## Đi tiếp từ đây

Chương 3 băm bằng các họ phổ quát, các họ này trải mọi khóa ra khắp bảng; một họ nhạy địa phương làm điều ngược lại với các điểm gần nhau. Chương về các bản phác thảo của luồng dữ liệu lại dùng các dấu ngẫu nhiên và các hàm băm, để giữ một bản tóm tắt ngắn của một luồng dài. Chương sau tìm ra bằng một thuật toán những đối tượng mà bổ đề địa phương của D4, Chương 5 chỉ chứng minh là có tồn tại. Tập C5 Phân tích dữ liệu áp dụng các phép chiếu ngẫu nhiên cho các bảng dữ liệu, và tập P8 Xác suất nhiều chiều đặt bổ đề vào khung của sự tập trung của độ đo.

## Sách khác

Bài tổng quan của Andoni và Indyk [@andoniindyk2008] trình bày phép băm nhạy địa phương cho khoảng cách Hamming, cho khoảng cách Euclid và cho độ tương đồng Jaccard, cùng với họ có số mũ $1/c^2 + o(1)$ của hai ông. Bài báo của Dasgupta và Gupta [@dasgupta2003] là một bản trình bày ngắn và đầy đủ về @sec:dimr-jl.

Mathlib có hàm sinh mômen, `ProbabilityTheory.mgf`, và cận Chernoff dưới hai dạng, `ProbabilityTheory.measure_ge_le_exp_mul_mgf` với hàm sinh mômen và `ProbabilityTheory.measure_ge_le_exp_cgf` với lôgarit của nó [@mathlib2026]. Phân phối chuẩn trên đường thẳng thực là `ProbabilityTheory.gaussianReal`, và `ProbabilityTheory.iIndepFun.mgf_sum` cho hàm sinh mômen của một tổng các biến độc lập. Khoảng cách Hamming là `hammingDist`, và `norm_add_sq_real` là khai triển của $\lVert x + y \rVert^2$ đứng sau đẳng thức phân cực. Tại commit mà cuốn sách này dùng, Mathlib không có bổ đề của Johnson và Lindenstrauss và không có phép băm nhạy địa phương. @exr:dimr-lean chứng minh rằng $D > 0$.
