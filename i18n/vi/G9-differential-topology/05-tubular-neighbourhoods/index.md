---
title: "Lân cận ống"
source: content/G9-differential-topology/05-tubular-neighbourhoods/index.md
source_hash: "dcdd8503"
translator: agent
reviewed_by: ""
---

Hãy cắt một dải giấy và nối hai đầu của nó. Nếu xoắn dải nửa vòng trước khi nối, bạn được một dải Möbius, nếu không xoắn, bạn được một hình vành khăn. @fig:tubn-opening cho thấy cả hai dải cùng với đường cong ở giữa. Bây giờ hãy đọc các hình theo chiều ngược lại: lấy một đường cong trong một mặt, và chỉ nhìn vào một dải mỏng quanh nó. Dải này biết gì về mặt, bạn có thể trượt nó đến một chỗ khác không, và bạn dựng được gì nếu cắt dọc theo mép của nó rồi dán lại?

::: figure fig:tubn-opening {fig=g9-tubn-opening width=0.95}
Hai dải quanh một đường cong đóng. (a) Một hình vành khăn. Mép của nó gồm hai đường tròn. (b) Một dải Möbius. Mép của nó là một đường tròn chạy quanh hai vòng.
:::

Chương này tạo ra các công cụ để cắt và dán. Mỗi đa tạp con có một lân cận là một bản sao của phân thớ pháp của nó. Mỗi chuyển động của một đa tạp con compact mở rộng được thành một chuyển động của cả đa tạp. Vì vậy một ống, một vành cổ và một đĩa nhúng đều là duy nhất sai khác một chuyển động như thế. Nhờ đó các đa tạp được dán, các đa tạp nhân đôi và các tổng liên thông đều được xác định tốt.

## Mục tiêu

Sau chương này bạn có thể:

- tìm một ống quanh một đa tạp con, và viết một đa tạp con có phân thớ pháp tầm thường dưới dạng một tập mức;
- mở rộng một phép đẳng luân ra cả đa tạp, và dùng điều này để chứng minh rằng hai đa tạp con có các phần bù vi phôi với nhau;
- dán hai đa tạp dọc theo biên của chúng, và xác định những ánh xạ dán nào cho cùng một kết quả;
- tính đồng điều của một tổng liên thông, và nói rõ khi nào định hướng của các mảnh có ảnh hưởng;
- làm tròn một góc của một tích của hai đa tạp có biên;
- chứng minh rằng một phép ngập riêng là một phân thớ, và tìm nguyên nhân nếu một phép ngập cho trước không phải là phân thớ;
- tính bán kính lớn nhất của một ống từ các độ cong và các chỗ thắt, và chặn bán kính này bằng một chương trình.

## Kiến thức cần có

Từ Chương 1 bạn cần định lý nhúng Whitney (@thm:msrd-whitney). Từ Chương 2 bạn cần phép co rút lên một đa tạp con (@lem:trnv-retraction) và ống của một đa tạp con compact (@lem:trnv-compact-tube), và từ Chương 3 bạn cần các đường cong một phía (@prop:mint-one-sided). Từ G4 bạn cần [[normal-bundle|phân thớ pháp]] và các [[tubular-neighbourhood|ống]] trong $\mathbb{R}^N$ (@thm:vbd-tubular), [[flow-of-vector-field|dòng]] của một trường vectơ (@thm:vff-fundamental-flows) và các [[smooth-partition-of-unity|phân hoạch đơn vị]] (@thm:pou-partition-exists). Từ G5 bạn cần các [[homology-group|nhóm đồng điều]] cùng với dãy Mayer-Vietoris (@thm:exc-mayer-vietoris) và [[connected-sum|tổng liên thông]] của các mặt. Hai bài tập dùng định lý Poincaré-Hopf và các số móc nối của Chương 4.
