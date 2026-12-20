---
title: Dữ liệu của cuốn sách này
source: content/C5-data-analysis/00-front/03-c5-data.md
source_hash: "245f3d2f"
translator: agent
reviewed_by: ""
---

Chín tập dữ liệu công khai xuyên suốt cuốn sách này. Các bản sao là các tệp CSV với một hàng tiêu đề, dấu phẩy và giá trị `NA` cho một ô bị thiếu, nằm trong thư mục `examples/C5/data/`, và mỗi tệp nhỏ hơn 300 KB. Tệp `README.md` của thư mục ấy ghi nguồn, DOI hay địa chỉ, giấy phép, ngày tải về và tổng SHA-256 của mỗi tệp. Các chương trình của `examples/C5` và `figs/C5` chỉ đọc các tệp này. Một chương gặp một tập dữ liệu lần đầu sẽ nhắc lại nguồn, kích thước của nó và ý nghĩa của một hàng.

## Hoa diên vĩ

Dữ liệu hoa diên vĩ của Fisher và Anderson [@fisher1936; @anderson1935] cho bốn số đo, tính bằng centimét, của 150 bông hoa: chiều dài và chiều rộng của đài hoa và của cánh hoa. Một hàng là một bông hoa, với loài của nó, là một trong setosa, versicolor và virginica, mỗi loài 50 bông. Nguồn là tệp `bezdekIris.data` của UCI Machine Learning Repository, DOI 10.24432/C56C76, theo giấy phép CC BY 4.0. Tệp này sửa các hàng 35 và 38 của tệp cũ hơn `iris.data`, và là tệp của A1 Chương 14. Bản sao `iris.csv` thêm một tiêu đề và bỏ tiền tố `Iris-` khỏi tên loài. Các Chương 1, 3 và 7 dùng nó.

## Chim cánh cụt Palmer

Dữ liệu chim cánh cụt của Gorman, Williams và Fraser [@gorman2014] mô tả 344 con chim thuộc ba loài trên ba hòn đảo gần Trạm Palmer, châu Nam Cực. Một hàng là một con chim, với loài, đảo, chiều dài mỏ, độ sâu mỏ, chiều dài vây, khối lượng cơ thể, giới tính và năm. 342 con có đủ cả bốn số đo cơ thể, và 333 con trong số đó còn có giới tính. Nguồn là tệp `penguins.csv` của gói R palmerpenguins, DOI 10.5281/zenodo.3960218, theo giấy phép CC0. Bản sao `penguins.csv` chính là tệp ấy, không thay đổi. Các Chương 1, 3, 5, 7 và 8 dùng nó.

## Old Faithful

Dữ liệu mạch nước phun của Azzalini và Bowman [@azzalini1990] cho 299 lần phun của mạch nước phun Old Faithful vào tháng 8 năm 1985. Một hàng là một lần phun, với thời gian chờ trước nó và thời lượng của nó, tính bằng phút. Nguồn là tập dữ liệu `geyser` của gói R MASS, theo giấy phép GPL-2 hoặc GPL-3, trong bản sao CSV của dự án Rdatasets. Vào ban đêm, một số thời lượng chỉ được ghi là ngắn, vừa hoặc dài, và MASS mã hóa chúng thành 2, 3 và 4 phút. Bản sao `geyser.csv` bỏ số thứ tự hàng và thêm cột `duration_coded`, bằng 1 cho 78 thời lượng được mã hóa: 23 ngắn, 2 vừa và 53 dài. Thời gian chờ thì đầy đủ, và mọi chỗ dùng thời lượng chỉ giữ 221 lần phun có thời lượng được đo. Chương 1 và 8 dùng nó.

## Rượu vang đỏ

Dữ liệu rượu vang của Cortez và các cộng sự [@cortez2009] cho 1599 loại rượu vang đỏ của vùng Vinho Verde ở Bồ Đào Nha. Một hàng là một loại rượu, với 11 số đo hóa học, như độ axit và nồng độ cồn, và một điểm chất lượng từ 0 đến 10. Nguồn là tệp `winequality-red.csv` của kho UCI, DOI 10.24432/C56S3T, theo giấy phép CC BY 4.0. Bản sao dùng dấu phẩy thay cho dấu chấm phẩy và dấu gạch dưới thay cho dấu cách trong tên cột. Các Chương 1, 4, 6 và 10 dùng nó.

## Khối u vú

Dữ liệu chẩn đoán Wisconsin của Street, Wolberg và Mangasarian [@street1993] mô tả 569 khối u vú, 212 ác tính và 357 lành tính. Một hàng là một khối u, với một mã định danh, chẩn đoán `M` hoặc `B`, và 30 số đo của các nhân tế bào trong một ảnh. Đó là trung bình, sai số chuẩn và trung bình của ba giá trị lớn nhất của 10 đại lượng. Nguồn là tệp `wdbc.data` của kho UCI, DOI 10.24432/C5DW2B, theo giấy phép CC BY 4.0. Bản sao `wdbc.csv` thêm một tiêu đề với các tên trong tệp `wdbc.names`. 30 số đo tách hai lớp bằng một siêu phẳng, nên các mô hình khớp logistic của Chương 5 dùng 10 cột trung bình. Chương 5 và 11 dùng nó.

## Chữ số viết tay

Các chữ số của Alpaydin và Kaynak [@alpaydin1998] là tập kiểm tra gồm 1797 chữ số viết tay của tập dữ liệu Optical Recognition of Handwritten Digits trong kho UCI. DOI của nó là 10.24432/C50P49, và giấy phép của nó là CC BY 4.0. Cuốn sách giữ hai dạng của mỗi chữ số.

- `digits8x8.csv`, từ tệp `optdigits.tes`: một hàng là một ảnh gồm 8 nhân 8 khối, với 64 số đếm từ 0 đến 16 và chữ số. Cột `p` theo sau là $8i + j$ chứa khối ở hàng $i$ và cột $j$, đếm từ 0. Các Chương 3, 5, 9, 10 và 12 dùng nó.
- `digits32-part1.csv` và `digits32-part2.csv`, từ tệp `optdigits-orig.windep`: cùng các chữ số ấy theo cùng thứ tự, dưới dạng ảnh bitmap nhị phân 32 nhân 32 điểm ảnh, 899 hàng và 898 hàng. Một hàng là một ảnh bitmap viết thành 256 chữ số thập lục phân, cùng chữ số. Mỗi số đếm của `digits8x8.csv` là số điểm ảnh bằng 1 trong một khối 4 nhân 4 điểm ảnh. Chương 10 dùng các ảnh bitmap.

## Xe hơi

Dữ liệu Auto MPG của Quinlan [@quinlan1993] cho 398 chiếc xe. Một hàng là một chiếc xe, với số dặm trên một galông, số xi lanh, dung tích xi lanh, mã lực, khối lượng, gia tốc, năm sản xuất, xuất xứ và tên. Sáu chiếc thiếu mã lực, nên 392 hàng là đầy đủ. Nguồn là tệp `auto-mpg.data` của kho UCI, DOI 10.24432/C5859H, theo giấy phép CC BY 4.0. Bản sao `auto-mpg.csv` dùng dấu phẩy, thêm một tiêu đề và viết `NA` cho mã lực bị thiếu. Các Chương 1, 2, 6, 8 và 11 dùng nó.

## Câu lạc bộ karate của Zachary

Zachary [@zachary1977] ghi lại các mối quan hệ giữa 34 thành viên của một câu lạc bộ karate ở một trường đại học trước khi câu lạc bộ tách làm hai. Nguồn là hàm `karate_club_graph` của gói Python NetworkX, theo giấy phép BSD 3-Clause. Trong `karate-edges.csv`, một hàng là một trong 78 mối quan hệ, cho bởi hai thành viên của nó. Trong `karate-members.csv`, một hàng là một thành viên, với câu lạc bộ mà thành viên ấy gia nhập sau khi tách. Các thành viên được đánh số từ 1 đến 34, như trong bài báo. NetworkX cho một trọng số với mỗi mối quan hệ, nhưng ở 7 cặp, hai phần tử tương ứng của ma trận của nó khác nhau, nên bản sao bỏ các trọng số đi. Chương 9 dùng nó.

## Các thành phố thế giới

Tệp `cities.csv` cho 20 thành phố lớn trên sáu châu lục, lấy từ tệp `cities15000` của danh bạ địa danh GeoNames [@geonames], theo giấy phép CC BY 4.0. Một hàng là một thành phố, với tên, mã quốc gia, mã định danh GeoNames, vĩ độ và kinh độ. Chương 3 dùng khoảng cách giữa các thành phố cho phép thang đo đa chiều.

## Dữ liệu mô phỏng

Dữ liệu mô phỏng chỉ xuất hiện khi một định lý cần một sự thật đã biết, như một vectơ thưa cho lasso hay một ma trận có hạng đã biết cho bài toán hoàn thiện. Văn bản, chú thích hình và chương trình gọi những dữ liệu ấy là dữ liệu mô phỏng. Chương trình cố định hạt giống, nên mỗi lần chạy cho cùng các con số. Dữ liệu mô phỏng không được lưu trong `examples/C5/data/`.
