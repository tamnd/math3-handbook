---
title: Hình dạng của dữ liệu
source: content/S13-data-and-chance/02-dot-plots-histograms/02-dph-shape.md
source_hash: "f074b304"
translator: agent
reviewed_by: ""
---

Ba lớp trả lời ba câu hỏi khác nhau, và mỗi lớp vẽ một biểu đồ chấm. Ba hình vẽ ở @fig:dph-shapes trông khác nhau. Ở hình (a), các chấm cao dần lên tới một đỉnh ở giữa rồi thấp xuống lại, giống nhau ở cả hai bên. Ở hình (b), phần lớn các chấm nằm bên trái, và một vài chấm lạc xa về bên phải. Ở hình (c), có hai nhóm chấm với một khoảng trống giữa chúng. Mỗi hình dạng kể một câu chuyện khác nhau về nhóm.

::: figure fig:dph-shapes {fig=s13-dph-shapes width=1}
Ba hình dạng của dữ liệu. (a) Đối xứng: nửa bên trái là ảnh qua gương của nửa bên phải. (b) Lệch phải: một cái đuôi dài gồm các giá trị lớn. (c) Hai cụm với một khoảng trống từ 5 đến 6.
:::

## Các từ chỉ hình dạng

Khi mô tả dữ liệu, trước hết ta nói dữ liệu nằm ở đâu và trải rộng thế nào. Sau đó ta dùng các từ sau.

- Một đỉnh là một giá trị, hoặc một vài giá trị cạnh nhau, ở đó các chấm chồng lên cao hơn các chỗ xung quanh.
- Một cụm là một nhóm chấm nằm gần nhau.
- Một khoảng trống là một phần trống của trục giữa các chấm.
- Đuôi của dữ liệu là phần ở một đầu, nơi các cột càng ngày càng thấp.

Đây là các từ thông thường, và chúng không chính xác. Hai người có thể không đồng ý với nhau về việc hai chấm có tạo thành một cụm hay không. Có hai hình dạng có tên gọi chính xác.

::: definition def:dph-symmetric (Dữ liệu đối xứng và dữ liệu lệch) {lean="none: the school names for data whose dot plot is its own mirror image about a vertical line, and for data with a long tail on one side"}
Dữ liệu là **dữ liệu đối xứng** qua một giá trị $c$ khi, với mỗi số $d$, giá trị $c - d$ có cùng tần số với giá trị $c + d$. Dữ liệu là **dữ liệu lệch** khi biểu đồ chấm có một cái đuôi dài ở một bên mà không có ở bên kia. Dữ liệu lệch phải khi cái đuôi dài gồm các giá trị lớn, và lệch trái khi nó gồm các giá trị nhỏ.
:::

Dữ liệu của hình (a) đối xứng qua 5. Giá trị 4 có tần số 4, và giá trị 6 cũng vậy. Các giá trị 3 và 7 đều có tần số 3, và cứ thế. Nếu ta gấp biểu đồ chấm theo một đường thẳng đứng đi qua 5, mỗi cột sẽ trùng lên một cột có cùng chiều cao.

Từ “đối xứng” là chính xác, nhưng dữ liệu thực tế hiếm khi đối xứng hoàn toàn. Ta nói “gần đối xứng” khi hai bên gần như là ảnh qua gương của nhau. Từ “lệch” thì không chính xác: nó nói điều mà mắt nhìn thấy.

::: example ex:dph-describe (Mô tả một hình dạng)
Hãy mô tả dữ liệu của @fig:dph-dot, số sách mà 24 học sinh đã đọc.

Bước 1. Dữ liệu nằm ở đâu? Từ 0 đến 6 cuốn sách.

Bước 2. Đỉnh: 2 cuốn sách, với 7 học sinh.

Bước 3. Đuôi: các cột thấp dần về bên phải, từ 7 chấm tại 2 xuống 1 chấm tại 6. Ở bên trái chỉ có hai cột, tại 0 và 1.

Bước 4. Hình dạng: dữ liệu lệch phải. Không có khoảng trống nào. Phần lớn học sinh đọc từ 1 đến 3 cuốn sách, và một vài bạn đọc nhiều hơn hẳn.
:::

Nhiều dữ liệu về thời gian hoặc tiền bạc lệch phải. Thời gian chờ đợi, giá nhà và số phút đọc sách của một lớp thuộc loại này. Không giá trị nào có thể nhỏ hơn 0, nhưng một vài giá trị có thể lớn hơn hẳn phần còn lại. Chiều cao và điểm của một bài kiểm tra lớn thường gần đối xứng.

## Hình dạng cho ta biết điều gì

Hai cụm thường có nghĩa là dữ liệu đến từ hai nhóm khác nhau. Nếu chiều cao của các học sinh và của cha mẹ các bạn nằm trong cùng một biểu đồ chấm, ta thấy một cụm trẻ em và một cụm người lớn. Một khoảng trống đặt ra một câu hỏi: vì sao không có giá trị dữ liệu nào rơi vào đây? Một giá trị nằm xa phần còn lại cũng đặt ra một câu hỏi. Nó có thể là một lỗi, như chiều cao 15 cm được viết thay cho 150 cm. Hoặc nó có thể là một trường hợp có thật và khác thường. Trong Chương 3, ta gọi một giá trị như vậy là giá trị ngoại lai.

::: example ex:dph-not-symmetric (Một phản ví dụ: một đỉnh ở giữa)
Các giá trị 1, 2, 2, 3, 3, 3, 4, 4 có các tần số 1, 2, 3 và 2. Biểu đồ chấm cao dần lên tới một đỉnh tại 3. Nhưng dữ liệu không đối xứng qua 3: giá trị 2 có tần số 2, và giá trị 4 có tần số 2, nhưng 1 có tần số 1 còn 5 có tần số 0. Chỉ một đỉnh ở giữa không làm cho dữ liệu đối xứng. Mỗi cặp $c - d$ và $c + d$ đều phải khớp nhau.
:::

::: pitfall pit:dph-tail-side (Cái đuôi cho biết tên của bên lệch)
Minh nhìn @fig:dph-shapes (b) và nói: “Dữ liệu lệch trái, vì phần lớn các chấm nằm bên trái.” Nhưng tên gọi đến từ cái đuôi, không đến từ chỗ các chấm dồn lại. Cái đuôi dài của hình (b) chỉ về bên phải, về phía các giá trị lớn, nên dữ liệu lệch phải.
:::

::: check chk:dph-shape
1. Dữ liệu 2, 3, 3, 4, 4, 4, 5, 5, 6 có đối xứng không? Đối xứng qua giá trị nào?
2. Hãy mô tả hình dạng của dữ liệu 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 6, 9.
3. Một biểu đồ chấm về tuổi của những người dự một buổi hòa nhạc ở trường cho thấy hai cụm. Hãy nêu một lý do.
4. Giá nhà ở một thị trấn có nhiều khả năng lệch phải hay lệch trái hơn? Vì sao?
:::
