---
title: Dữ liệu của cuốn sách này
source: content/P4-stochastic-processes/00-front/03-p4-data.md
source_hash: "69a5dece"
translator: agent
reviewed_by: ""
---

Mỗi quá trình của cuốn sách này gặp một ví dụ cụ thể trước khi gặp một định lý. Ví dụ là dữ liệu công khai thật hoặc dữ liệu mô phỏng, và văn bản luôn nói rõ là loại nào. Trang này giới thiệu sáu tập dữ liệu thật. Với mỗi tập, trang ghi nguồn, kích thước, giấy phép, ý nghĩa của một bản ghi và các chương dùng nó. Sau đó trang nói cuốn sách tạo dữ liệu mô phỏng thế nào. Các tệp nằm trong thư mục `examples/P4/data` của mã nguồn cuốn sách, cùng một tệp `README.md` ghi các thay đổi đã làm với từng tệp và tổng SHA-256 của nó. Gói Go `examples/P4/data` đọc từng tệp, và các phép thử của nó kiểm tra mọi con số mà trang này in ra.

## Mưa mùa đông ở Los Angeles

Gabriel và Neumann mô hình hóa các ngày mưa và ngày khô ở Tel Aviv bằng một xích Markov với hai trạng thái [@gabrielneumann1962]. Số liệu của họ nằm trong một bài báo không được đọc tự do, nên cuốn sách không chép chúng. Cuốn sách khớp cùng mô hình đó với một bản ghi mở: lượng mưa hằng ngày tại trạm LOS ANGELES DOWNTOWN/USC, với mã `USW00093134`, trong Mạng khí hậu học lịch sử toàn cầu hằng ngày (Global Historical Climatology Network Daily) của NOAA [@noaaghcnd2026; @menne2012].

Tệp `la-rain-djf.csv` chứa 2708 ngày từ 1 tháng 12 đến hết tháng 2 của 30 mùa đông từ 1991/92 đến 2020/21. Không thiếu ngày nào. Một bản ghi là một ngày, với ngày tháng, lượng mưa tính bằng mm và một cờ `T` cho một lượng mưa vết. Một ngày là ngày mưa khi lượng mưa của nó lớn hơn 0. Máy đo đo theo bước 0.01 inch, nên giá trị mưa nhỏ nhất là 0.3 mm. Cả 98 ngày có mưa vết đều được tính là ngày khô. Trong 2708 ngày, có 536 ngày mưa, một tỉ lệ $0.1979$, và một mùa đông mang lại trung bình 236.7 mm mưa.

Xích đếm các cặp ngày liên tiếp trong cùng một mùa đông. Có $2708 - 30 = 2678$ cặp như vậy.

| | sang một ngày khô | sang một ngày mưa |
| --- | --- | --- |
| từ một ngày khô | 1879 | 269 |
| từ một ngày mưa | 265 | 265 |

Vậy sau một ngày khô là một ngày mưa với xác suất $a = 269/2148 \approx 0.1252$, và sau một ngày mưa là một ngày khô với xác suất $b = 265/530 = 0.5$. Một đợt mưa kéo dài trung bình 2 ngày. Phân phối dừng của xích cho ngày mưa tỉ lệ $a/(a + b) \approx 0.2003$, so với tỉ lệ quan sát được $0.1979$. Phân phối của xích tiến đến phân phối dừng của nó với tốc độ $(1 - a - b)^n$, với $1 - a - b \approx 0.3748$. Chương 2 dùng bản ghi này cho định lý ergodic, và Chương 7 dùng nó cho định lý giới hạn trung tâm cho xích, qua số ngày mưa trong một mùa đông.

Giấy phép: thuộc phạm vi công cộng. Các bản ghi là của Cơ quan Thời tiết Quốc gia Hoa Kỳ, một tác phẩm của chính phủ Hoa Kỳ, và NOAA đề nghị trích dẫn như trên.

## Bom bay xuống London

Clarke chia một vùng ở phía nam London thành 576 ô vuông, mỗi ô rộng một phần tư kilômét vuông, và đếm số bom bay rơi xuống từng ô [@clarke1946]. Tệp `clarke1946.csv` chứa bảng của ông. Một bản ghi là một lớp ô vuông: số lần trúng, số ô có đúng ngần ấy lần trúng, và con số mà phân phối Poisson dự đoán. Tổng cộng 537 lần trúng cho cường độ $537/576 \approx 0.9323$ trên một ô.

| số lần trúng | 0 | 1 | 2 | 3 | 4 | từ 5 trở lên |
| --- | --- | --- | --- | --- | --- | --- |
| số ô | 229 | 211 | 93 | 35 | 7 | 1 |
| phân phối Poisson | 226.74 | 211.39 | 98.54 | 30.62 | 7.14 | 1.57 |

Thống kê khi bình phương của sáu lớp là $1.17$. Chương 5 dùng bảng này cho các quá trình điểm Poisson trong mặt phẳng.

Giấy phép: tệp chứa các con số của một bảng đã công bố, là các dữ kiện chứ không phải một tác phẩm có bản quyền. Văn bản của bài báo không được chép lại.

## Các trận động đất lớn

Tệp `earthquakes-m7.csv` chứa 457 trận động đất có độ lớn từ 7 trở lên trên thế giới từ 1990 đến 2019, lấy từ danh mục của Cục Khảo sát Địa chất Hoa Kỳ [@usgs2026]. Trong số đó, 427 trận có độ lớn từ 7 đến 7.99, và 30 trận có độ lớn từ 8 trở lên. Một bản ghi là một trận động đất, với thời điểm theo giờ UTC, vĩ độ, kinh độ, độ sâu tính bằng km, độ lớn, loại thang độ lớn, mã trong danh mục và địa điểm. Trong 30 năm đó, trung bình mỗi năm có $15.23$ trận như vậy, với phương sai mẫu $12.87$. Năm ít nhất là 2017, với 7 trận, và năm nhiều nhất là 2010, với 24 trận. Chương 5 kiểm định các số đếm với phân phối Poisson và xem các độ lớn như các dấu, và Chương 7 dùng các khoảng thời gian giữa các trận động đất như một quá trình đổi mới. Chương 13 kiểm định các thời điểm với giả thuyết cường độ không đổi.

Giấy phép: thuộc phạm vi công cộng, một tác phẩm của chính phủ Hoa Kỳ. Danh mục có thể sửa một sự kiện sau ngày tải về, nên một lần tải mới có thể khác với tệp.

## Các thảm họa trong mỏ than

Tệp `coal.csv` chứa ngày của 191 vụ nổ trong các mỏ than ở Anh làm chết từ 10 người trở lên, từ 15 tháng 3 năm 1851 đến 22 tháng 3 năm 1962. Danh sách là của Jarrett [@jarrett1979], theo bản trong gói R boot [@canty2025]. Một bản ghi là một thảm họa, với ngày của nó viết dưới dạng năm thập phân. Năm thập phân là 1851 cộng với số ngày sau 31 tháng 12 năm 1850, chia cho 365.25. Trong 191 thảm họa, 125 vụ xảy ra trước năm 1891. Khoảng cách trung bình giữa hai thảm họa là 213.4 ngày, và hai thảm họa cùng xảy ra vào ngày 6 tháng 12 năm 1875. Chương 5 dùng các ngày này cho một quá trình Poisson với cường độ thay đổi, giảm xuống vào khoảng năm 1890. Một bài tập của Chương 13 kiểm định xem các khoảng cách có cùng một phân phối hay không.

Giấy phép: Unlimited, giấy phép của gói boot.

## Các con trai của đàn ông Mỹ

Lotka tính, từ các tỉ lệ sống sót và tỉ lệ sinh ở Hoa Kỳ năm 1920, một bé trai da trắng mới sinh sẽ có bao nhiêu con trai [@lotka1931]. Tệp `lotka1920.csv` chứa bảng của ông: trong 10 000 bé trai mới sinh, số bé sẽ có $k$ con trai, với $k$ từ 0 đến 10.

| số con trai | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| trong 10 000 | 4981 | 2103 | 1270 | 730 | 418 | 241 | 132 | 69 | 35 | 15 | 5 |

Các số cộng lại bằng 9999, đúng như Lotka in. Chia cho tổng 9999 cho một phân phối của số con trai. Phân phối này cho xác suất không có con trai là $0.4981$ và trung bình là $1.1451$. Trung bình lớn hơn 1, nên một dòng nam có xác suất dương để tồn tại mãi mãi. Xác suất tuyệt chủng của nó, nghiệm nhỏ nhất của $f(s) = s$ với $f$ là hàm sinh của bảng, là $0.8797$, đúng như Lotka tìm ra. Lotka cũng khớp một phân phối trơn với bảng trong một bài báo thứ hai [@lotka1931b], mà cuốn sách không dùng. Chương 8 dùng bảng này cho sự tuyệt chủng của các dòng họ.

Giấy phép: tệp chứa các con số của một bảng đã công bố, là các dữ kiện chứ không phải một tác phẩm có bản quyền. Văn bản của bài báo không được chép lại.

## Khí carbon dioxide ở Mauna Loa

Tệp `co2_mm_mlo.txt` chứa nồng độ trung bình hằng tháng của khí carbon dioxide trong không khí ở Mauna Loa, Hawaii, tính bằng phần triệu (ppm), từ tháng 3 năm 1958 đến tháng 12 năm 2025 [@noaagml2026]. Các tháng từ tháng 3 năm 1958 đến tháng 4 năm 1974 lấy từ C. David Keeling của Viện Hải dương học Scripps, và các tháng sau đó từ NOAA. Một bản ghi là một tháng, với năm, tháng, ngày dạng thập phân, trung bình tháng và trung bình đã bỏ chu kỳ mùa. Tiếp theo là số ngày có dữ liệu, độ lệch chuẩn của các ngày và độ bất định của trung bình. Một giá trị $-1$, $-9.99$ hoặc $-0.99$ cho biết con số đó không được biết.

Tệp có 814 tháng không có khoảng trống nào. Trung bình đầu tiên là 315.71 ppm và trung bình cuối cùng là 427.49 ppm. Trung bình của mười hai tháng năm 1959 là 315.98 ppm, và của năm 2025 là 427.35 ppm. Với 194 tháng từ Scripps, số ngày, độ lệch chuẩn và độ bất định không được biết. Một số tháng được điền bằng nội suy, như phần đầu của tệp nói. Với các tháng của NOAA, một độ lệch chuẩn âm đánh dấu chúng, và đó là tháng 12 năm 1975 và tháng 4 năm 1984. Từ tháng 12 năm 2022 đến đầu tháng 7 năm 2023, dữ liệu lấy từ Maunakea, sau đợt phun trào của Mauna Loa. Chương 9 khớp một quá trình Gauss với bản ghi, với một xu hướng và một chu kỳ mùa, và dự báo các tháng tiếp theo.

Giấy phép: tệp nói rằng dữ liệu được cung cấp tự do cho công chúng và cho khoa học, và đề nghị ghi công cho NOAA GML và các đối tác của nó.

## Dữ liệu mô phỏng

Đôi khi một định lý cần một sự thật đã biết: một hàng đợi với các cường độ đã biết, một xích với một phân phối dừng đã biết, hoặc một quỹ đạo Brown. Khi đó cuốn sách dùng dữ liệu mô phỏng. Chương 1 mô phỏng các lần tung đồng xu và một bước ngẫu nhiên Gauss. Các Chương 2 và 3 mô phỏng các bước ngẫu nhiên và các hàng đợi, Chương 4 xáo các bộ bài, và các Chương 5 đến 8 mô phỏng các quá trình điểm, các hàng đợi, các lần đổi mới và các quá trình phân nhánh. Các Chương 9 đến 13 mô phỏng các quá trình Gauss, các quỹ đạo Brown và các bước ngẫu nhiên dài.

Văn bản, chú thích hình và chương trình đều gọi các dữ liệu này là dữ liệu mô phỏng, và mỗi lần chạy cố định hạt giống của nó, nên nó cho cùng các con số mỗi lần. Một chương trình Go nhận một hạt giống và dựng bộ sinh của nó bằng `rand.New(rand.NewPCG(seed, 2026))` từ gói `math/rand/v2`, như trong P3. Một chương trình vẽ hình vẽ bằng `numpy.random.default_rng(seed)`. Vì vậy các mẫu trong một hình khác với các mẫu của một ví dụ Go có cùng hạt giống. Văn bản ghi hạt giống và số lần chạy, và các phép thử của mỗi gói kiểm tra các con số mà văn bản in ra.
