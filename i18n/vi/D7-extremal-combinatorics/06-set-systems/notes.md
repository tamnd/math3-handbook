---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/06-set-systems/notes.md
source_hash: "dd905a31"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. Sperner chứng minh định lý của ông năm 1928 [@sperner1928]. Bất đẳng thức đứng sau định lý này được tìm ra nhiều lần: bởi K. Yamamoto năm 1954 [@yamamoto1954], bởi L. D. Meshalkin năm 1963 [@meshalkin1963], và bởi D. Lubell năm 1966 [@lubell1966], người đã đếm các xích giống như ta. Năm 1965, B. Bollobás có một bất đẳng thức tổng quát hơn cho các cặp tập [@bollobas1965], và @sec:sset-sperner dùng nó cho chứng minh thứ hai.

N. G. de Bruijn, C. van Ebbenhorst Tengbergen và D. Kruyswijk tìm ra các xích đối xứng năm 1951, cho các ước của một số [@debruijntengbergen1951]. C. Greene và D. J. Kleitman đưa ra một quy tắc dùng các dấu ngoặc, tìm được trực tiếp xích của một tập [@greenekleitman1976]. Erdős dùng định lý Sperner cho bài toán Littlewood-Offord năm 1945 [@erdos1945]. Kleitman chứng minh định lý cho các vectơ trong mọi số chiều năm 1970 [@kleitman1970].

Bài báo của P. Erdős, Chao Ko và R. Rado xuất hiện năm 1961 [@ekr1961]. Bài báo này đưa ra các phép dịch. Chứng minh dùng đường tròn có từ năm 1972 [@katona1972]. A. J. W. Hilton và E. C. Milner tìm ra các họ tốt nhất không có phần tử chung năm 1967 [@hiltonmilner1967], và chứng minh của ta theo chứng minh ngắn của P. Frankl và Z. Füredi [@franklfuredi1986]. R. M. Wilson dùng trị riêng để xác định trọn vẹn phạm vi mà trong đó việc có một tập $t$ phần tử chung là tốt nhất [@wilson1984]. R. Ahlswede và L. H. Khachatrian giải bài toán với mọi $n$, $k$ và $t$ [@ahlswedekhachatrian1997].

Định lý về bóng là của J. B. Kruskal [@kruskal1963] và G. O. H. Katona [@katona1968]. Chứng minh trong @sec:sset-kruskal-katona theo một bài viết ngắn của Frankl năm 1984 [@frankl1984]. D. E. Daykin suy ra định lý Erdős-Ko-Rado từ định lý này năm 1974 [@daykin1974]. Các họ đạt đẳng thức được nghiên cứu bởi M. Mörs [@mors1985], và bởi Füredi và J. R. Griggs [@furedigriggs1986].

Định lý về các tập bị tách hoàn toàn được tìm ra ba lần vào khoảng năm 1970: bởi N. Sauer [@sauer1972], bởi S. Shelah trong lý thuyết mô hình [@shelah1972], và bởi V. N. Vapnik và A. Ya. Chervonenkis trong xác suất [@vapnik1971]. L. H. Harper chặn số cạnh bên trong một tập đỉnh của hình lập phương năm 1964 [@harper1964], và S. Hart đưa ra một chứng minh về sau [@hart1976]. Cận cho các đỉnh nằm trong một bài báo thứ hai của Harper [@harper1966].

## Đi tiếp từ đây

Chương 7 nghiên cứu các hoa hướng dương, và dùng chúng cho các họ trong đó hai thành viên bất kỳ có ít nhất $t$ phần tử chung. Chương 8 dùng không gian vectơ và đa thức để chặn các họ mà giao của các thành viên có những kích thước cho trước. Việc nghiên cứu các họ tập hợp với một thứ tự, tức quan hệ bao hàm, là một phần của lý thuyết về các tập sắp thứ tự, được trình bày trong D2. Các tập bị tách hoàn toàn là một khái niệm cơ bản của xác suất và của lý thuyết học. Chương 9 của P8 cho một chứng minh khác của bổ đề của Sauer và Shelah, và dùng nó cho các luật số lớn đều. Trong lý thuyết học, một lớp hàm có thể học được từ các ví dụ nếu số chiều của nó theo nghĩa của @sec:sset-traces là hữu hạn.

## Sách khác

Cuốn sách của Bollobás [@bollobas1986] trình bày phần lớn nội dung của chương này và đi xa hơn. S. Jukna trình bày các họ giao nhau, các xích và các tập bị tách hoàn toàn trong các Chương 7, 8 và 10 của [@jukna2011], với nhiều ứng dụng. M. Aigner và G. M. Ziegler trình bày định lý Sperner và đường tròn Katona trong Chương 30 của [@aigner2018]. Cuốn sách của K. Engel [@engel1997] viết về định lý Sperner trong các tập sắp thứ tự tổng quát.

Mathlib có phần lớn các kết quả này trong thư mục `Mathlib/Combinatorics/SetFamily` [@mathlib2026]. Ở đó bạn tìm thấy `lubell_yamamoto_meshalkin_inequality_sum_card_div_choose` và `IsAntichain.sperner`, định lý `kruskal_katona` và dạng `kruskal_katona_lovasz_form` của nó, và `erdos_ko_rado`, định lý có cận nhưng không có trường hợp đẳng thức. Khẳng định thứ nhất của @thm:sset-sauer-shelah là `card_le_card_shatterer`. Định lý thứ hai trong số này được dùng trong @exr:sset-lean-sperner.
