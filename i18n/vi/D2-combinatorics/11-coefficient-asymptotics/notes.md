---
title: Ghi chú
source: content/D2-combinatorics/11-coefficient-asymptotics/notes.md
source_hash: "6777a321"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. L. Cauchy tìm ra bán kính của một chuỗi lũy thừa dưới dạng $1/\limsup \lvert a_n \rvert^{1/n}$ trong giáo trình năm 1821 của ông [@cauchy1821], và J. Hadamard tìm lại nó năm 1892 [@hadamard1892], cùng với mối liên hệ giữa bán kính và các điểm kỳ dị của hàm. G. Vivanti và A. Pringsheim chứng minh trong những năm 1890 rằng một chuỗi có hệ số không âm có một điểm kỳ dị trên nửa trục thực dương. J. Stirling công bố công thức của ông cho $n!$ năm 1730 [@stirling1730], với hằng số $\sqrt{2\pi}$ mà A. de Moivre còn để ngỏ.

Phương pháp điểm yên ngựa bắt nguồn từ P. Debye, người dùng nó năm 1909 cho các hàm Bessel, và trước ông là B. Riemann. W. K. Hayman đưa ra định lý tổng quát cho các hệ số của chuỗi lũy thừa năm 1956 [@hayman1956], với tiêu đề “A generalisation of Stirling's formula”. L. Moser và M. Wyman tìm ra tiệm cận của các số Bell năm 1955 [@moserwyman1955]. Cuốn sách năm 1958 của N. G. de Bruijn [@debruijn1958] biến phương pháp này thành một công cụ chuẩn.

G. Pólya tìm ra tốc độ tăng của các cây có gốc và của các ankan năm 1937 [@polya1937] từ một điểm kỳ dị căn bậc hai, và R. Otter tính các hằng số năm 1948 [@otter1948]. P. Flajolet và A. Odlyzko chứng minh các định lý chuyển năm 1990 [@flajoletodlyzko1990], và phương pháp giải tích kỳ dị của họ nay là công cụ chính cho việc đếm các cây và các lớp tổ hợp nói chung.

G. H. Hardy và S. Ramanujan tìm ra chuỗi tiệm cận cho $p(n)$ năm 1918 [@hardyramanujan1918]. P. A. MacMahon đã tính $p(n)$ tới $n = 200$ cho họ, và tám số hạng của chuỗi của họ cho $p(200) = 3{,}972{,}999{,}029{,}388$ với sai số khoảng $0.004$. H. Rademacher biến chuỗi của họ thành một chuỗi hội tụ năm 1937. P. Erdős chứng minh $\log p(n) \sim \pi\sqrt{2n/3}$ bằng phương pháp sơ cấp năm 1942 [@erdos1942].

## Đi tiếp từ đây

Chương 12 tìm các hệ số của những chuỗi là nghiệm của các phương trình như $T = x \, \phi(T)$, và điểm kỳ dị căn bậc hai của chương này là trường hợp tổng quát ở đó. D6 dùng phương pháp điểm yên ngựa cho các hệ số của các tích và cho các hình dạng giới hạn của phân hoạch. N5 Giải tích phức chứng minh các sự kiện của các mục Liên kết của chương này: hàm giải tích, công thức Cauchy và chu tuyến của định lý chuyển. P1 chứng minh định lý giới hạn trung tâm mà hàm Gauss của phương pháp điểm yên ngựa phản ánh. Các số đếm của những cấu trúc ngẫu nhiên lớn, như số chu trình của một hoán vị ngẫu nhiên, có phân phối chuẩn theo cùng cơ chế đó.

## Sách khác

P. Flajolet và R. Sedgewick [@flajolet2009, Chapters IV to VIII] là tài liệu tham khảo chuẩn cho cả chương, với nhiều ví dụ hơn, các chứng minh đầy đủ của các định lý chuyển và định lý Hayman. H. S. Wilf [@wilf2006, Chapter 5] là một nhập môn ngắn và dễ đọc về tiệm cận của các hệ số. N. G. de Bruijn [@debruijn1958] trình bày sâu về phương pháp điểm yên ngựa và các phương pháp họ hàng của nó.
