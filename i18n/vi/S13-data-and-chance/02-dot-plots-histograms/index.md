---
title: Biểu đồ chấm và biểu đồ tần số ghép nhóm
source: content/S13-data-and-chance/02-dot-plots-histograms/index.md
source_hash: "1e8b54dd"
translator: agent
reviewed_by: ""
---

Leo đo chiều cao của 30 học sinh trong lớp mình, làm tròn đến xăng-ti-mét. Bạn ấy viết chúng thành một danh sách: 151, 146, 163, 150, 139, và cứ thế. Hầu như mỗi chiều cao một khác, nên một bảng tần số sẽ có khoảng 30 hàng, mỗi hàng có tần số 1 hoặc 2. Nhìn một bảng như vậy, Leo không thấy được cả lớp. Bạn ấy ghép các chiều cao thành các khoảng 5 cm và vẽ một cột cho mỗi khoảng, ở @fig:dph-opening. Bây giờ Leo thấy ngay rằng khoảng một nửa số học sinh cao từ 145 cm đến 155 cm, và rất ít bạn thấp hơn 140 cm hoặc cao hơn 165 cm.

::: figure fig:dph-opening {fig=s13-dph-opening width=0.6}
Chiều cao của 30 học sinh lớp Leo, theo các khoảng 5 cm. Cột từ 150 đến 155 cm là cột cao nhất: 8 học sinh có chiều cao trong khoảng này.
:::

Leo đã vẽ một biểu đồ tần số ghép nhóm. Trong chương này, ta học hai cách vẽ dữ liệu định lượng: biểu đồ chấm, cho dữ liệu có ít giá trị khác nhau, và biểu đồ tần số ghép nhóm, cho dữ liệu có nhiều giá trị khác nhau. Ta cũng học cách đọc hình dạng của dữ liệu từ hình vẽ.

::: note {for=teachers}
Chương này biểu diễn dữ liệu định lượng bằng hình vẽ. Mục thứ nhất vẽ biểu đồ chấm và chứng minh rằng nó chứa cùng thông tin với bảng tần số. Mục thứ hai đọc hình dạng của một phân bố: các đỉnh, các cụm và các khoảng trống, và phân bố đối xứng hay lệch. Mục thứ ba ghép dữ liệu vào các khoảng nhóm có độ rộng bằng nhau, mỗi khoảng chứa đầu mút trái và không chứa đầu mút phải, và chứng minh rằng mỗi giá trị rơi vào đúng một khoảng. Mục thứ tư vẽ biểu đồ tần số ghép nhóm và chứng minh rằng diện tích các cột tỉ lệ với các tần số. Khi các độ rộng không bằng nhau, chiều cao phải là tần số trên mỗi đơn vị. Các lỗi hay gặp là để khoảng trống giữa các cột của biểu đồ tần số ghép nhóm và đếm hai lần một giá trị nằm trên ranh giới. Các lỗi khác là vẽ các khoảng có độ rộng khác nhau với chiều cao là tần số, và đọc biểu đồ tần số ghép nhóm như một biểu đồ cột của các loại.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ một biểu đồ chấm và đọc các tần số từ nó;
- mô tả hình dạng của dữ liệu: các đỉnh, các cụm, các khoảng trống, và dữ liệu đối xứng hay lệch;
- ghép dữ liệu định lượng vào các khoảng nhóm có độ rộng bằng nhau và lập một bảng tần số ghép nhóm;
- vẽ và đọc một biểu đồ tần số ghép nhóm;
- chọn một độ rộng tốt cho các khoảng, và vẽ đúng các khoảng có độ rộng khác nhau.

## Trước khi bắt đầu

Từ Chương 1, bạn cần [[numerical-data|dữ liệu định lượng]], [[frequency|tần số]] của một giá trị và [[frequency-table|bảng tần số]]. Từ S3, bạn cần biểu đồ cột, và từ S6, bạn cần làm tròn một số đo. Từ S9, bạn cần một [[rate|tỉ suất]], cho phần cuối của chương.
