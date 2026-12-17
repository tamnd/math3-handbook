---
title: "Hàm số là gì? Quy tắc, bảng và đồ thị"
source: content/S14-linear-functions/01-rules-tables-graphs/index.md
source_hash: "ca7dcfc6"
translator: agent
reviewed_by: ""
---

Một cửa hàng gần công viên cho thuê xe đạp. Mỗi lần thuê tính 6 lúc bắt đầu, cho mũ bảo hiểm và khóa xe, rồi tính 4 cho mỗi giờ. Mai đạp xe 7 giờ. Bạn ấy phải trả bao nhiêu? Leo có 30 để tiêu. Bạn ấy đạp xe được bao nhiêu giờ? @fig:fn-opening cho thấy quy tắc dưới dạng hai cỗ máy xếp liền nhau. Số giờ đi vào, cỗ máy thứ nhất nhân nó với 4, và cỗ máy thứ hai cộng thêm 6.

::: figure fig:fn-opening {fig=s14-fn-opening width=0.8}
Quy tắc tính tiền thuê xe dưới dạng hai cỗ máy. Số giờ $h$ đi vào, và số tiền $4h + 6$ đi ra. Dưới các mũi tên, bằng màu, là trường hợp 7 giờ: $4 \times 7 = 28$ và $28 + 6 = 34$.
:::

Với Mai, các cỗ máy cho $4 \times 7 + 6 = 34$. Với Leo, ta phải cho các cỗ máy chạy ngược lại: lấy 30 bớt đi 6 rồi chia cho 4. Ta được 6 giờ. Trong cả hai câu hỏi, số tiền phụ thuộc vào thời gian. Khi bạn biết số giờ, bạn biết số tiền.

Chương này nói về những quy tắc loại này. Một quy tắc nhận một số, gọi là đầu vào, và trả lại đúng một số, gọi là đầu ra. Ta có thể viết một quy tắc bằng lời, bằng công thức, bằng bảng hoặc bằng đồ thị. Ta học bốn cách nhìn này và đi từ mỗi cách sang các cách còn lại. Hầu hết các quy tắc trong cuốn sách này có một tính chất đặc biệt: các bước bằng nhau của đầu vào cho các bước bằng nhau của đầu ra. Một quy tắc như vậy là một hàm số bậc nhất, và đồ thị của nó là một dãy điểm đi lên hoặc đi xuống với một tốc độ đều. Chương 2 chứng minh rằng các điểm này nằm trên cùng một đường thẳng.

::: note {for=teachers}
Chương này xây dựng khái niệm hàm số như sự phụ thuộc của một đại lượng vào một đại lượng khác, với đầu vào và đầu ra là các số. Chương không đưa ra định nghĩa bằng tập hợp, với tập xác định và tập đích. Định nghĩa đó để dành cho S17. Phép thử chính là mỗi đầu vào có đúng một đầu ra, và chương cho thấy điều đó bằng sơ đồ mũi tên. Hàm số bậc nhất $y = mx + b$ được định nghĩa ở đây, và tính chất đầu tiên của nó được chứng minh bằng đại số: khi đầu vào tăng $h$ thì đầu ra thay đổi $m \times h$. Chương cho thấy các điểm của một hàm số bậc nhất tạo thành một cầu thang có các bậc bằng nhau, nhưng phép chứng minh rằng chúng nằm trên một đường thẳng phải chờ các tam giác đồng dạng của Chương 2. Các lỗi hay gặp là nghĩ rằng hai đầu vào không được có chung một đầu ra, và đọc các bước của một bảng khi các đầu vào không tăng từng 1 một. Người học cũng nối các điểm của một đồ thị khi chỉ các số tự nhiên mới có nghĩa, và đọc một đồ thị từ nhầm trục.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói đại lượng nào là đầu vào và đại lượng nào là đầu ra của một quy tắc trong đời sống;
- đi qua lại giữa bốn cách nhìn một quy tắc: bằng lời, bằng công thức, bằng bảng và bằng đồ thị;
- quyết định từ một bảng hoặc một sơ đồ mũi tên xem mỗi đầu vào có đúng một đầu ra không;
- nhận ra một hàm số bậc nhất từ công thức của nó hoặc từ các bước bằng nhau trong bảng của nó, và tìm công thức từ bảng;
- vẽ đồ thị của một quy tắc từ một bảng, và quyết định có nên nối các điểm hay không;
- đọc đầu ra ứng với một đầu vào cho trước trên một đồ thị, và đầu vào ứng với một đầu ra cho trước;
- biết từ công thức $y = mx + b$ đồ thị đi lên hay đi xuống từ trái sang phải.

## Trước khi bắt đầu

Bạn cần [[variable|chữ thay cho số]] và [[table-of-values|bảng giá trị]] từ S11, Chương 1, và [[linear-expression|biểu thức bậc nhất]] như $3x + 1$ từ S11, Chương 3. Bạn cần giải phương trình bậc nhất như trong S11, Chương 6 và Chương 7. Bạn cần [[coordinate-plane|mặt phẳng tọa độ]] với bốn góc phần tư từ S10, Chương 11. Từ S9, bạn cần [[rate|tỉ suất]] và [[proportional-relationship|quan hệ tỉ lệ thuận]] $y = kx$, với đồ thị đi qua gốc tọa độ.
