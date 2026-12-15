---
title: Dữ liệu và thành phần chính
source: content/A1-linear-algebra/14-data-pca/index.md
source_hash: "6156a7a8"
translator: agent
reviewed_by: ""
---

Đầu những năm 1930, nhà thực vật học Edgar Anderson đo 150 bông hoa diên vĩ thuộc ba loài [@anderson1935]. Với mỗi bông hoa, ông ghi lại bốn độ dài tính bằng centimét: chiều dài và chiều rộng của đài hoa, chiều dài và chiều rộng của cánh hoa. Kết quả là một bảng có 150 hàng và 4 cột, tức là một ma trận cỡ $150 \times 4$. @fig:pca-opening vẽ hai cột của bảng, cột này theo cột kia. Đám điểm dài và hẹp, và nghiêng về một phía.

::: figure fig:pca-opening {fig=a1-pca-opening width=0.8}
150 bông hoa diên vĩ của Anderson, với chiều dài cánh hoa trên trục hoành và chiều dài đài hoa trên trục tung, cả hai tính bằng cm. Mũi tên màu là hướng chính thứ nhất và mũi tên đen là hướng chính thứ hai, cả hai vẽ từ điểm trung bình; mỗi mũi tên dài bằng hai lần độ lệch chuẩn của dữ liệu theo hướng của nó. Elip là tập các điểm cách điểm trung bình hai lần độ lệch chuẩn.
:::

Hai thông tin mô tả trục dài của một đám điểm như vậy: một hướng, và độ phân tán của các điểm theo hướng đó. Một hướng thứ hai, vuông góc với hướng thứ nhất, mô tả trục ngắn. Chương này tìm các hướng đó cho một đám điểm trong không gian có số chiều bất kỳ. Chúng là các vectơ riêng của một ma trận đối xứng lập từ dữ liệu, gọi là ma trận hiệp phương sai, nên định lý phổ của Chương 12 áp dụng được. Chúng cũng là các vectơ kỳ dị phải của chính ma trận dữ liệu, nên SVD của Chương 13 tính được chúng. Phương pháp này là phân tích thành phần chính, gọi tắt là PCA.

PCA trả lời ba câu hỏi về một bảng số. Những tổ hợp nào của các cột biến thiên nhiều nhất? Cần giữ bao nhiêu số cho mỗi hàng để giữ lại phần lớn thông tin? Đường thẳng, mặt phẳng hay không gian con nào nằm gần các hàng nhất? Ba câu hỏi có chung một câu trả lời, và định lý Eckart-Young của Chương 13 chứng minh điều đó. Cuối chương, ta áp dụng PCA cho cả bốn cột của bảng hoa diên vĩ bằng Go, và xem xét những trường hợp PCA cho một bức tranh sai lệch.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một tập dữ liệu dưới dạng ma trận, quy tâm và chuẩn hóa nó;
- tính ma trận hiệp phương sai mẫu và giải thích vì sao nó nửa xác định dương;
- tìm các hướng chính, phương sai theo các hướng đó và các điểm thành phần chính, bằng tay khi có hai hoặc ba đặc trưng;
- tính PCA từ SVD của dữ liệu đã quy tâm, và giải thích vì sao cách này tốt hơn việc đưa ma trận hiệp phương sai cho một chương trình tính trị riêng;
- chứng minh rằng $k$ hướng chính đầu tiên sinh ra không gian con gần dữ liệu nhất, và so sánh đường thẳng tốt nhất với đường hồi quy;
- chạy PCA bằng Go trên dữ liệu hoa diên vĩ, đọc kết quả, và nhận ra những dữ liệu mà PCA gây hiểu lầm.

## Kiến thức cần có

Bạn cần ma trận [[transpose]], [[trace]] và [[rank-of-matrix|hạng]], và từ Chương 10, bạn cần [[orthogonal-projection|phép chiếu trực giao]] cùng tính chất xấp xỉ tốt nhất của nó. Từ Chương 11, bạn cần [[regression-line|đường hồi quy]]. Chương 12 cho [[spectral-decomposition|định lý phổ]], các ma trận [[positive-semidefinite|nửa xác định dương]] và [[rayleigh-quotient|thương Rayleigh]]. Chương 13 cho [[svd|phân tích giá trị kỳ dị]] và định lý Eckart-Young về [[frobenius-norm|chuẩn Frobenius]] của sai số khi xấp xỉ bằng một ma trận có hạng thấp hơn. Các đoạn mã Go dùng gói của Chương 13.
