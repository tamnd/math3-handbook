---
title: "Bốn góc phần tư: toàn bộ mặt phẳng tọa độ"
source: content/S10-integers-and-rational-numbers/11-coordinate-plane/index.md
source_hash: "fee3f003"
translator: agent
reviewed_by: ""
---

Một thị trấn nhỏ có tòa thị chính ở giữa bản đồ. Hai con đường thẳng cắt nhau tại tòa thị chính, một đường từ tây sang đông và một đường từ nam lên bắc. Cứ mỗi 100 mét trên đường lại có một cột mốc. Có người hỏi đường tới trường học. Bạn trả lời: “Từ tòa thị chính, đi 3 cột mốc về phía đông, rồi 2 cột mốc về phía bắc.” Cặp số đó, 3 và 2, cho biết vị trí trường học, như @fig:quad-opening cho thấy.

::: figure fig:quad-opening {fig=s10-quad-opening width=0.85}
Một bản đồ thị trấn với tòa thị chính ở chỗ hai con đường cắt nhau. Trường học cách 3 cột mốc về phía đông và 2 cột mốc về phía bắc. Công viên cách 3 cột mốc về phía tây và 2 cột mốc về phía bắc. Cái ao cách 2 cột mốc về phía tây và 3 cột mốc về phía nam.
:::

Công viên cách 3 cột mốc về phía tây và 2 cột mốc về phía bắc. Làm sao nói “phía tây” bằng một con số? Chương 1 đã cho câu trả lời trên một đường thẳng: một số âm là một bước theo hướng ngược lại. Trên bản đồ, phía đông là dương và phía tây là âm, phía bắc là dương và phía nam là âm. Vậy trường học ở $(3, 2)$, công viên ở $(-3, 2)$, và cái ao ở $(-2, -3)$. Mỗi chỗ trên bản đồ có một cặp số nguyên hoặc số hữu tỉ, và mỗi cặp như vậy chỉ một chỗ.

Chương này xây dựng tấm bản đồ đó cho toàn bộ toán học. Hai trục số cắt nhau tại điểm 0 của chúng và tạo thành mặt phẳng tọa độ. Hai đường thẳng chia mặt phẳng thành bốn phần, gọi là các góc phần tư. Dấu của hai số cho biết một điểm nằm ở phần nào. Đổi dấu cho ta ảnh đối xứng của một điểm. Các quy tắc khoảng cách ở Chương 4 cho ta độ dài các cạnh của một hình chữ nhật trên mặt phẳng.

::: note {for=teachers}
Chương này không giả định rằng người học đã gặp tọa độ trước đó. Chương bắt đầu từ đầu với các điểm trên một lưới ô vuông, rồi mở rộng lưới tới các số âm theo cả hai hướng. Kết quả chính là mỗi điểm của mặt phẳng có đúng một cặp tọa độ, và mỗi cặp có đúng một điểm. Chứng minh dùng tính duy nhất của điểm trên trục số ứng với mỗi số. Trong lời văn của mình, chương gọi hai số là $a$ và $b$, và giữ tên $x$ và $y$ cho các trục. Chữ cái làm ẩn số để dành cho S11. Các lỗi thường gặp là đổi chỗ hai tọa độ, đếm lên trước rồi mới đếm ngang, xếp một điểm nằm trên trục vào một góc phần tư, và quên giá trị tuyệt đối khi tính khoảng cách.
:::

## Mục tiêu

Sau chương này bạn có thể:

- vẽ mặt phẳng tọa độ với hai trục và gốc tọa độ, và đọc tọa độ của một điểm;
- biểu diễn một điểm từ tọa độ của nó, kể cả khi một hoặc cả hai tọa độ là số âm;
- gọi tên góc phần tư của một điểm từ dấu các tọa độ của nó;
- tìm ảnh đối xứng của một điểm qua một trục và qua gốc tọa độ;
- tìm khoảng cách giữa hai điểm trên một đường nằm ngang hoặc thẳng đứng, và các cạnh, diện tích và chu vi của một hình chữ nhật trên mặt phẳng;
- đọc và vẽ một đồ thị đơn giản có giá trị âm, chẳng hạn đồ thị nhiệt độ dưới 0.

## Trước khi bắt đầu

Bạn cần trục số với các số âm ở Chương 1, và [[opposite-number|số đối]] ở Chương 2. Bạn cần khoảng cách giữa hai số ở Chương 4, và [[rational-number-on-line|các số hữu tỉ]] ở Chương 9. Từ các cuốn sách trước, bạn cần diện tích và chu vi của hình chữ nhật. Chương này bắt đầu từ đầu với các điểm trên lưới ô vuông, nên bạn không cần biết trước về tọa độ.
