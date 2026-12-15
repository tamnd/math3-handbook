---
title: "Hàm số là một cỗ máy: tập xác định và tập giá trị"
source: content/S17-functions-and-graphs/01-function-machine/index.md
source_hash: "4d8ea625"
translator: agent
reviewed_by: ""
---

Hãy hình dung một cỗ máy có một cửa ở mỗi bên. Một số đi vào ở bên trái. Cỗ máy nhân đôi nó rồi cộng thêm 3, và kết quả đi ra ở bên phải. Cho 5 vào, thì 13 đi ra. Cho $-2$ vào, thì $-1$ đi ra. Cho cùng một số vào hai lần, thì cùng một kết quả đi ra hai lần. @fig:dom-opening cho thấy cỗ máy, và bên cạnh nó là các cặp (đầu vào, đầu ra) được biểu diễn thành các điểm trong mặt phẳng.

::: figure fig:dom-opening {fig=s17-dom-opening width=1}
(a) Một cỗ máy nhân đôi đầu vào rồi cộng thêm 3. Các đầu vào 5 và $-2$ cho các đầu ra 13 và $-1$. (b) Các cặp (đầu vào, đầu ra) được biểu diễn thành các điểm. Tất cả chúng đều nằm trên đường thẳng $y = 2x + 3$, đồ thị của cỗ máy.
:::

Mỗi cỗ máy kiểu này đi kèm ba câu hỏi. Nó chấp nhận những đầu vào nào? Những đầu ra nào có thể đi ra? Ta có thể thấy toàn bộ công việc của nó trong một hình không? Với cỗ máy trong hình, các câu trả lời rất ngắn. Nó chấp nhận mọi số. Mọi số đều có thể đi ra: để được 7, hãy cho 2 vào. Hình ảnh của nó là một đường thẳng. Với cỗ máy “chia 1 cho đầu vào”, các câu trả lời khác hẳn. Nó từ chối đầu vào 0, và đầu ra 0 không bao giờ đi ra.

Một cỗ máy kiểu này là một hàm số. Hàm số là ngôn ngữ của khoa học. Quãng đường rơi của một hòn đá phụ thuộc vào thời gian. Giá của một cuộc gọi phụ thuộc vào độ dài của nó, và diện tích của một hình vuông phụ thuộc vào cạnh của nó. Trong chương này ta định nghĩa chính xác một hàm số, cùng với tập các đầu vào của nó, gọi là tập xác định, và tập các đầu ra của nó, gọi là tập giá trị. Ta đọc và viết ký hiệu $f(x)$, và ta vẽ đồ thị của một hàm số. Mọi chương sau của cuốn sách đều dùng những ý tưởng này.

::: note {for=teachers}
Mục 1 định nghĩa hàm số, tập xác định, tập đích và tập giá trị của nó, với các sơ đồ mũi tên và các bảng, và quyết định khi nào hai hàm số bằng nhau. Mục 2 luyện tập ký hiệu $f(x)$, với các biểu thức làm đầu vào; lỗi cần tránh của mục này, đọc $f(a + b)$ thành $f(a) + f(b)$, là lỗi thường gặp nhất của cả tập sách. Mục 3 định nghĩa đồ thị và chứng minh phép thử đường thẳng đứng. Mục 4 giới thiệu ký hiệu khoảng và tập xác định tự nhiên. Mục 5 tìm tập giá trị theo hai phần, “mọi giá trị đều nằm trong $R$” và “mọi phần tử của $R$ đều là một giá trị”. Hãy đòi hỏi cả hai phần; học sinh thường chỉ đưa ra phần thứ nhất. Phần tìm tập giá trị từ biệt thức trong Mục 5 là không bắt buộc với một lớp yếu hơn.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. quyết định một quy tắc, một bảng hay một sơ đồ mũi tên có phải là một hàm số hay không, và chỉ ra tập xác định, tập đích và tập giá trị của nó;
2. tính các giá trị như $f(3)$, $f(a + 1)$ và $f(x + h)$, và tránh lỗi $f(a + b) = f(a) + f(b)$;
3. quyết định bằng phép thử đường thẳng đứng một đường cong có phải là đồ thị của một hàm số hay không, và đọc các giá trị, tập xác định và tập giá trị từ một đồ thị;
4. viết các tập số dưới dạng khoảng, và tìm tập xác định tự nhiên của một công thức;
5. tìm tập giá trị của một hàm số và chứng minh rằng câu trả lời là đầy đủ.

## Kiến thức cần có

Từ S14, Chương 1, bạn cần ý tưởng về một quy tắc có bảng và đồ thị, và từ S14, Chương 2, hệ số góc của một đường thẳng. Từ S15, bạn cần căn bậc hai (Chương 2), phân tích thành nhân tử (Chương 5), tính chất tích bằng không (@thm:zp-zero-product), công thức nghiệm và biệt thức (@thm:qf-formula và @thm:qf-discriminant), và dạng đỉnh của một parabol (@def:par-vertex-form). Từ S11, Chương 10, bạn cần biết giải các bất phương trình bậc nhất.
