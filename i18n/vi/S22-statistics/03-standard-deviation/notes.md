---
title: Ghi chú
source: content/S22-statistics/03-standard-deviation/notes.md
source_hash: "bfc30261"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ý tưởng về sai số trung bình bình phương đã có khoảng hai thế kỷ, nhưng tên gọi độ lệch chuẩn (standard deviation) chỉ xuất hiện năm 1893. Karl Pearson đưa ra nó trong một bài giảng ngày 31 tháng 1 năm 1893, thay cho các tên cũ hơn như “root mean square error” và “mean error” [@miller2026s]. Trong một bài báo năm 1894, ông ký hiệu độ lệch chuẩn là $\sigma$ [@miller2026s]. Ronald Fisher gọi bình phương của độ lệch chuẩn là phương sai (variance) trong một bài báo năm 1918 [@fisher1918].

Bất đẳng thức ở Mục 4 mang tên Pafnuty Chebyshev, người đã chứng minh nó năm 1867 cho tổng các đại lượng ngẫu nhiên độc lập và suy ra từ nó một luật số lớn [@chebyshev1867]. Irénée-Jules Bienaymé đã công bố cùng bất đẳng thức đó năm 1853 [@bienayme1853]. Vì vậy một số sách gọi nó là bất đẳng thức Bienaymé và Chebyshev.

## Đi tiếp đến đâu

Chương 4 dùng trung bình và độ lệch chuẩn để khớp một đường cong chuẩn với một biểu đồ tần số ghép nhóm, và Chương 5 đo mỗi giá trị bằng số độ lệch chuẩn tính từ trung bình, gọi là điểm z. Chương 6 xây dựng hệ số tương quan từ tích của các điểm z như vậy. Các Chương 8 đến 10 dùng độ lệch chuẩn của tổng thể để tìm độ phân tán của một trung bình mẫu, và dùng độ lệch chuẩn mẫu $s$ để ước lượng nó.

## Các sách khác

Freedman, Pisani và Purves [@freedman2007] định nghĩa độ lệch chuẩn với số chia $n$ và gọi phiên bản với $n - 1$ là SD+. Chương về độ lệch chuẩn của họ có nhiều bài tập ước lượng độ lệch chuẩn từ một biểu đồ tần số ghép nhóm bằng mắt. Sách OpenIntro [@diez2019] định nghĩa phương sai mẫu với $n - 1$ ngay từ đầu, trong chương thứ hai. Cả hai sách đều dùng các ví dụ như công cụ, không phải như chứng minh, nên các chứng minh của chương này bổ sung cho chúng.
