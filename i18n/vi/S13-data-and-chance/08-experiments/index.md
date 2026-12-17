---
title: "Thực nghiệm: khi nào tần số ổn định?"
source: content/S13-data-and-chance/08-experiments/index.md
source_hash: "78fae96c"
translator: agent
reviewed_by: ""
---

Mai thả một chiếc đinh ghim xuống bàn. Nó rơi với mũi chĩa lên, hoặc nằm nghiêng. Leo hỏi: “Xác suất mũi chĩa lên là bao nhiêu?” Ở Chương 7, ta đã đếm các kết quả đồng khả năng. Nhưng chiếc đinh ghim không có tính đối xứng: hai kết quả của nó không đồng khả năng, và không thể cắt chúng thành những kết quả nhỏ hơn bằng nhau. Vì vậy Mai thả chiếc đinh ghim 100 lần và đếm. @fig:frq-opening cho thấy kết quả của bạn ấy: 62 lần mũi chĩa lên.

::: figure fig:frq-opening {fig=s13-frq-opening width=0.95}
Một chiếc đinh ghim rơi với mũi chĩa lên (bên trái) hoặc nằm nghiêng (bên phải). Mai đã thả nó 100 lần: 62 lần mũi chĩa lên và 38 lần nằm nghiêng.
:::

Vậy xác suất mũi chĩa lên có phải là 0.62 không? Không hẳn. 100 lần thả khác có thể cho 58 hoặc 65. Nhưng Mai thả càng nhiều lần thì tỉ lệ mũi chĩa lên càng ít thay đổi. Trong chương này, ta nghiên cứu tỉ lệ đó, tức là tần số tương đối. Ta quan sát nó ổn định dần khi phép thử được lặp lại, ta dùng nó để ước lượng một xác suất mà ta không đếm được, và ta để một con xúc xắc hay các chữ số ngẫu nhiên thực hiện phép thử thay cho ta.

::: note {for=teachers}
Chương này nối xác suất của Chương 7 với dữ liệu của các Chương 1 đến 6. Mục thứ nhất định nghĩa một phép thử và tần số tương đối, và chứng minh rằng các tần số tương đối có tính chất như các xác suất: mỗi tần số tương đối từ 0 đến 1, và chúng cộng lại bằng 1. Mục thứ hai vẽ tần số tương đối theo số lần thử, và chứng minh rằng mỗi lần thử mới làm nó thay đổi ngày càng ít. Việc nó ổn định gần xác suất là một sự thật của kinh nghiệm, chỉ được chứng minh trong một cuốn sách sau. Mục thứ ba ước lượng một xác suất từ nhiều lần thử và gộp dữ liệu của cả lớp. Mục cuối dùng con xúc xắc và các chữ số ngẫu nhiên để mô phỏng một phép thử. Các lỗi hay gặp là coi tần số tương đối của vài lần thử là xác suất, chờ đợi một số đếm chính xác, và tin rằng một đồng xu sẽ bù lại cho một loạt mặt sấp.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm tần số tương đối của một biến cố từ kết quả của một phép thử;
- vẽ và đọc đồ thị của tần số tương đối theo số lần thử;
- giải thích vì sao tần số tương đối thay đổi ngày càng ít, và vì sao một đồng xu không bù lại cho một loạt mặt sấp;
- ước lượng một xác suất từ nhiều lần thử, gộp kết quả của cả lớp, và dự đoán một số đếm;
- lập kế hoạch và thực hiện một mô phỏng bằng con xúc xắc hoặc bằng các chữ số ngẫu nhiên.

## Trước khi bắt đầu

Từ Chương 1, bạn cần [[frequency|tần số]] của một giá trị, từ một bảng kiểm đếm hoặc một bảng. Từ Chương 7, bạn cần [[probability-of-event|xác suất]] khi có [[equally-likely-outcomes|các kết quả đồng khả năng]], và [[complementary-event|biến cố đối]] “không A”. Từ S5 và S9, bạn cần viết một phân số dưới dạng số thập phân và dưới dạng phần trăm, và làm tròn một số thập phân.
