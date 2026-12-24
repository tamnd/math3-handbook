---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/notes.md
source_hash: "a71a53f3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Fisher chứng minh bất đẳng thức của ông cho các thiết kế khối năm 1940 [@fisher1940]. K. N. Majumdar bỏ điều kiện về các kích thước năm 1953 [@majumdar1953]. E. R. Berlekamp nghiên cứu các tập có mọi giao chẵn năm 1969 [@berlekamp1969], và các thị trấn với các câu lạc bộ là một dạng về sau của những câu hỏi này. R. L. Graham và H. O. Pollak chứng minh định lý của họ năm 1971, trong một bài báo về việc định tuyến trong mạng điện thoại [@grahampollak1971]. H. Tverberg cho chứng minh ngắn năm 1982 [@tverberg1982].

Phương pháp dùng đa thức cho các tập điểm bắt đầu với D. G. Larman, C. A. Rogers và J. J. Seidel năm 1977 [@larman1977]. A. Blokhuis thêm vào các đa thức bổ sung [@blokhuis1984]. D. K. Ray-Chaudhuri và R. M. Wilson dùng các ma trận bao hàm trong công trình của họ về các thiết kế [@raychaudhuri1975]. P. Frankl và Wilson tìm ra dạng modulo một số nguyên tố, và họ cho hai ứng dụng đầu tiên trong chương này: các đồ thị Ramsey và sắc số của không gian [@franklwilson1981]. Năm 1947, Erdős đã cho thấy có những đồ thị Ramsey lớn hơn nhiều [@erdos1947], nhưng chứng minh của ông không chỉ ra một đồ thị nào. V. Grolmusz cho thấy năm 2000 rằng cận này sai modulo 6 [@grolmusz2000]. Các họ của ông là các họ trong @exr:ldim-mod-six.

K. Borsuk nêu câu hỏi của ông năm 1933 [@borsuk1933]. Câu trả lời của J. Kahn và G. Kalai là một bài báo dài ba trang [@kahnkalai1993]. Bài báo cho số chiều 1325. Trong một thời gian, người ta nghi ngờ một nhân tử trong phép đếm cho số chiều này. T. Jenrich kiểm tra lại phép đếm trong một bản thảo năm 2018, chưa được bình duyệt, và xác nhận nó [@jenrich2018]. Chứng minh đầy đủ nằm trong @sec:ldim-borsuk. A. Nilli giảm số chiều xuống còn 946, trong một ghi chú dài hai trang [@nilli1994]. A. Hinrichs và C. Richter đạt đến 298 [@hinrichs2003]. A. V. Bondarenko tìm được một tập hai khoảng cách gồm 416 điểm trong không gian 65 chiều, và tập này cần ít nhất 84 phần [@bondarenko2014]. T. Jenrich và A. E. Brouwer lấy 352 điểm trong số đó, nằm trong một không gian 64 chiều, và chúng cần ít nhất 71 phần [@jenrich2014]. Đây là số chiều nhỏ nhất trong một bài báo đã được bình duyệt mà chúng tôi biết vào tháng 12 năm 2026.

Hai văn bản của năm 2026 tuyên bố nhiều hơn. Không văn bản nào đã được bình duyệt, và không có gì trong chương này phụ thuộc vào chúng. Một bản thảo tháng 5 năm 2026 của M. Grinsztajn tuyên bố có một tập gồm 321 điểm trong không gian 63 chiều cần ít nhất 65 phần [@grinsztajn2026]. Một bản thảo ngày 23 tháng 9 năm 2026 của OpenAI tuyên bố có một tập compact vô hạn trong không gian 9 chiều mà không phải là hợp của mười tập có đường kính nhỏ hơn [@openai2026g].

B. Bollobás chứng minh bất đẳng thức cho các cặp tập năm 1965 [@bollobas1965], và ông hỏi về các đồ thị bão hòa yếu nhỏ nhất năm 1968 [@bollobas1968]. L. Lovász đưa các không gian con và các tích ngoài vào nhóm câu hỏi này năm 1977 [@lovasz1977]. Dạng lệch cho các tập nằm trong một bài báo của Frankl năm 1982 [@frankl1982]. G. Kalai chứng minh cận cho các đồ thị bão hòa yếu bằng lý thuyết các khung cứng [@kalai1984]. N. Alon xét các tập được chia thành các phần [@alon1985a], như trong @exr:ldim-parts.

## Đi tiếp từ đây

Chương 9 của tập này lại dùng các đa thức. Trong chương đó, các nghiệm của một đa thức làm phần việc chính, và phép đếm số chiều chỉ là bước đầu tiên. Lý thuyết thiết kế của D19 bắt đầu từ bất đẳng thức Fisher, và các ma trận bao hàm trở lại trong tập đó. D5 chứng minh bất đẳng thức này cho các thiết kế trong lý thuyết mã, và cũng trình bày các hệ Steiner. Các không gian con $U \subseteq U^{\perp}$ của @thm:ldim-eventown là các mã tự trực giao của D5. D3 nghiên cứu các đồ thị bằng các giá trị riêng của ma trận của chúng, và nhận xét về các giá trị riêng âm trong @sec:ldim-graham-pollak thuộc về chủ đề đó. Các vectơ gồm mọi tích $x_i x_j$ là một ví dụ đầu tiên của tích tenxơ trong A2.

## Sách khác

J. Matoušek tập hợp các ứng dụng ngắn của đại số tuyến tính trong [@matousek2010]. Cuốn sách này dễ đọc, và có thị trấn lẻ, định lý Graham-Pollak và bài toán Borsuk. S. Jukna trình bày phương pháp này trong Chương 13 và Chương 14 của [@jukna2011], với các ứng dụng trong khoa học máy tính. M. Aigner và G. M. Ziegler trình bày định lý Graham-Pollak và phản ví dụ cho bài toán Borsuk trong [@aigner2018]. Bài giảng của L. Babai và P. Frankl [@babai1992] là nguồn kinh điển cho toàn bộ chủ đề.

Mathlib có phần đại số tuyến tính của chương này [@mathlib2026]. Cận cho số vectơ độc lập là `LinearIndependent.fintype_card_le_finrank`, và @exr:ldim-lean dùng nó. Định thức với các lũy thừa của các số là `Matrix.det_vandermonde`.
