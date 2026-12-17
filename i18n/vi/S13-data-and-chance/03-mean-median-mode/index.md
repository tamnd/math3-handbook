---
title: "Trung tâm của dữ liệu: số trung bình cộng, số trung vị và mốt"
source: content/S13-data-and-chance/03-mean-median-mode/index.md
source_hash: "1a7cdef7"
translator: agent
reviewed_by: ""
---

Mười học sinh ghi lại tiền tiêu vặt của mình trong một tuần. Các số tiền là 5, 10, 10, 10, 15, 15, 20, 20, 25 và 120 đồng xu. Ben cộng mười số tiền lại và chia đều tổng, và bạn ấy nói rằng mức trung bình là 25. Mai sắp xếp các số tiền theo thứ tự và lấy số ở giữa, và bạn ấy nói rằng mức trung bình là 15. Kim tìm số tiền xuất hiện nhiều nhất, và bạn ấy nói rằng mức trung bình là 10. Ai đúng? Cả ba đều đã tính đúng, và @fig:mid-opening cho thấy ba con số của các bạn trên cùng một biểu đồ chấm.

::: figure fig:mid-opening {fig=s13-mid-opening width=1}
Tiền tiêu vặt của 10 học sinh trong một tuần. Mốt là 10, số trung vị là 15 và số trung bình cộng là 25. Một học sinh được 120, nhiều hơn hẳn các bạn khác, và giá trị này kéo số trung bình cộng sang phải.
:::

Ben đã tìm số trung bình cộng, Mai đã tìm số trung vị, và Kim đã tìm mốt. Mỗi số là một cách cho biết điểm giữa của dữ liệu bằng một con số. Chỉ một trong mười học sinh được 25 hoặc nhiều hơn, nên con số của Ben không mô tả tốt một học sinh bình thường. Trong chương này, ta học ba con số đó, cách tìm chúng từ một danh sách hoặc một bảng, và cách chọn con số phù hợp.

::: note {for=teachers}
Học sinh đã biết số trung bình cộng từ S8, nơi các em san bằng các tháp và học “cộng lại, rồi chia đều”. Mục thứ nhất tìm số trung bình cộng từ một bảng tần số và ước lượng nó từ một bảng ghép nhóm. Mục thứ hai định nghĩa số trung vị và chứng minh rằng nhiều nhất một nửa số giá trị nằm dưới nó và nhiều nhất một nửa nằm trên nó. Mục thứ ba định nghĩa mốt, gọi tên ba số đo xu thế trung tâm, và chứng minh rằng cộng một số vào mỗi giá trị thì làm cả ba số đo dịch chuyển đúng bằng số đó. Mục thứ tư cho thấy một giá trị ngoại lai làm dịch chuyển số trung bình cộng nhưng không làm dịch chuyển số trung vị, và chứng minh rằng số trung bình cộng của dữ liệu đối xứng là tâm đối xứng. Các lỗi hay gặp là lấy số trung vị từ một danh sách chưa sắp xếp và chia tổng của một bảng cho số hàng. Các lỗi khác là đưa ra tần số thay cho giá trị khi nói về mốt, và dùng số trung bình cộng cho dữ liệu lệch nhiều.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm số trung bình cộng của dữ liệu từ một danh sách và từ một bảng tần số, và ước lượng nó từ một bảng tần số ghép nhóm;
- tìm số trung vị của dữ liệu, với một số lẻ và với một số chẵn giá trị;
- tìm mốt của dữ liệu, kể cả với dữ liệu định tính;
- nói một giá trị ngoại lai làm thay đổi số trung bình cộng và số trung vị thế nào;
- chọn một số đo xu thế trung tâm phù hợp với dữ liệu, và giải thích lựa chọn của mình.

## Trước khi bắt đầu

Bạn cần số trung bình cộng của S8: cộng các giá trị và chia tổng cho số giá trị. Từ Chương 1, bạn cần [[numerical-data|dữ liệu định lượng]], [[categorical-data|dữ liệu định tính]] và [[frequency-table|bảng tần số]], và từ Chương 2, bạn cần [[dot-plot|biểu đồ chấm]], [[grouped-frequency-table|bảng tần số ghép nhóm]] và các hình dạng của [[symmetric-data|dữ liệu đối xứng]] và [[skewed-data|dữ liệu lệch]].
