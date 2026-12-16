---
title: Ghi chú
source: content/P2-statistics/08-rank-permutation-tests/notes.md
source_hash: "f73051b7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các lập luận dựa trên tính đối xứng còn cũ hơn cả từ thống kê. Năm 1710, John Arbuthnot nhận thấy sổ sách ở London ghi nhận số bé trai được rửa tội nhiều hơn bé gái trong 82 năm liên tiếp. Nếu mỗi năm là một đồng xu cân đối, điều này có xác suất $2^{-82}$, và ông coi đó là bằng chứng của một sự sắp đặt [@arbuthnot1710]. Theo ngôn ngữ ngày nay, ông đã thực hiện một kiểm định dấu.

Năm 1904, Spearman đề xuất đo mức độ liên hệ giữa hai đại lượng bằng hệ số tương quan của các hạng của chúng [@spearman1904]. Năm 1938, Kendall đưa ra hệ số $\tau$ của ông, xây dựng từ các cặp cùng chiều và ngược chiều, và nghiên cứu phân phối dưới giả thuyết không của nó [@kendall1938].

Năm 1935, Fisher đặt lập luận hoán vị làm nền tảng cho thiết kế thí nghiệm [@fisher1935]. Chương II của ông kể về người phụ nữ tự nhận có thể phân biệt sữa hay trà được rót vào tách trước. Trong 70 cách chọn 4 tách từ 8 tách, chỉ một cách đúng hoàn toàn, và thứ tự ngẫu nhiên của các tách làm cho 70 cách này đồng khả năng. Mục 21 quay lại 15 cặp cây ngô giao phấn chéo và tự thụ phấn của Darwin. Fisher gán cho mỗi hiệu số cả hai dấu và đếm được 863 trong $2^{15} = 32768$ mẫu dấu có tổng ít nhất bằng tổng quan sát được, một giá trị p một phía 2.6% [@fisher1935, Section 21]. Kiểm định $t$ cho kết quả gần như vậy, và Fisher xem điều này là sự ủng hộ cho kiểm định $t$. Năm 1937, Pitman chỉ ra cách áp dụng các kiểm định như vậy cho mẫu từ một tổng thể bất kỳ, và tính các mômen của phân phối hoán vị [@pitman1937].

Năm 1933, Kolmogorov tìm ra phân phối giới hạn của $\sqrt n \, D_n$ [@kolmogorov1933b]. Smirnov mở rộng kết quả này cho hai mẫu, và năm 1948 ông công bố một bảng của phân phối giới hạn [@smirnov1948].

Năm 1945, Frank Wilcoxon công bố cả hai kiểm định của ông trong một bài báo dài bốn trang, cho hai mẫu cùng cỡ và cho dữ liệu ghép cặp. Ông tìm các xác suất chính xác bằng cách đếm và dùng hạng trung bình cho các giá trị bằng nhau [@wilcoxon1945]. Năm 1947, Mann và Whitney cho phép các cỡ mẫu khác nhau. Họ viết kiểm định qua số đếm $U$, tìm phân phối dưới giả thuyết không của nó bằng một hệ thức truy hồi, lập bảng cho tới 8 giá trị mỗi mẫu, và chứng minh tính chuẩn tiệm cận của nó [@mann1947]. Năm 1952, Kruskal và Wallis mở rộng kiểm định tổng hạng cho nhiều mẫu, kèm xấp xỉ khi bình phương và một lịch sử dài về các phương pháp hạng [@kruskal1952].

Mối ngờ vực về các kiểm định hạng là cái giá của chúng: chúng dường như lãng phí thông tin nằm trong độ lớn của các giá trị. Năm 1956, Hodges và Lehmann chứng minh rằng kiểm định Wilcoxon không bao giờ cần nhiều hơn $\frac{125}{108}$ lần số quan sát của kiểm định $t$, và điều tương tự đúng cho kiểm định Kruskal-Wallis so với kiểm định $F$ [@hodges1956]. Năm 1963, họ biến các kiểm định hạng thành các ước lượng, trong đó có trung vị của các trung bình Walsh [@hodges1963].

## Đi tiếp từ đây

Chương 9 kiểm định bằng cách lấy mẫu lại từ một phân phối thỏa mãn giả thuyết, và so sánh kiểm định bootstrap với kiểm định hoán vị của chương này. Chương 11 kiểm định sự bằng nhau của nhiều trung bình bằng kiểm định $F$, người bạn đồng hành theo lý thuyết chuẩn của kiểm định Kruskal-Wallis. P7 trình bày lý thuyết tiệm cận đứng sau @def:perm-are: các giả thuyết đối địa phương, tính tiếp giáp và phép chiếu các thống kê hạng lên tổng của các số hạng độc lập. Trong genomics và khoa học thần kinh, các kiểm định hoán vị trên hàng nghìn giả thuyết kiểm soát tỉ lệ sai lầm của cả họ. Trong học máy, một kiểm định hoán vị kiểm tra xem một bộ phân loại có làm tốt hơn đoán ngẫu nhiên hay không, và hoán vị từng đầu vào một đo tầm quan trọng của đầu vào đó.

## Đọc thêm

Sách của Lehmann trình bày các kiểm định của chương này, các ước lượng và hiệu quả của chúng, với nhiều ví dụ [@lehmann2006]. Về lý thuyết hiệu quả tương đối tiệm cận, xem van der Vaart (1998), Chương 14, về hiệu quả Pitman, và Chương 13 về các thống kê hạng [@vandervaart1998].

## Lean

@thm:perm-ranks-uniform là một mệnh đề về phân phối đều trên `Equiv.Perm (Fin n)`. Kích thước của tập này được cho bởi `Fintype.card_perm`, bằng $n!$. Kế hoạch ban đầu gọi phân phối đều là `PMF.uniformOfFintype`, nhưng từ 2026-10-04 Mathlib đánh dấu tên này là lỗi thời, thay bằng `MeasureTheory.Measure.uniformOfFinset` áp dụng cho `Finset.univ`. Mô-đun `Math3/P2/Ch08RankTests.lean` sẽ phát biểu @thm:perm-ranks-uniform và @thm:perm-exact-level với độ đo này. Nó sẽ chứng minh @thm:perm-signed-rank-null bằng quy nạp theo $n$, với hàm sinh là một đa thức. Mathlib chưa có phân phối giới hạn Kolmogorov, nên @eq:perm-kolmogorov vẫn ở dạng không hình thức.
