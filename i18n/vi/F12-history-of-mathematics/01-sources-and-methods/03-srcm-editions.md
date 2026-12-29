---
title: Ấn bản và bản dịch
source: content/F12-history-of-mathematics/01-sources-and-methods/03-srcm-editions.md
source_hash: "f4b02890"
translator: agent
reviewed_by: ""
---

Ít người đọc cuốn sách này đọc được chữ hình nêm hay tiếng Hy Lạp thời trung cổ. Họ đọc một ấn bản và một bản dịch, và cả hai đều có những lựa chọn.

## Các ấn bản phê bình

::: definition def:srcm-critical-edition (Ấn bản phê bình) {lean="none: a term of textual scholarship, not a mathematical object"}
Một **ấn bản phê bình** (critical edition) của một văn bản là một văn bản in mà một người biên tập dựng lên từ các bản sao còn lại. Người biên tập so sánh các bản sao, quyết định ở mỗi chỗ cách đọc nào là cổ nhất, và in cách đọc đó. Các cách đọc khác được đưa vào một danh sách, *phần khảo dị* (apparatus), thường ở cuối trang, để người đọc có thể kiểm tra mỗi quyết định.
:::

Ấn bản chuẩn của bộ Elements là ấn bản của Johan Ludvig Heiberg, xuất bản từ năm 1883 tới năm 1888 [@heath1908, vol. I, p. vii]. Nó dựa trên P và các bản chép tay Theon của @sec:srcm-kinds. Vì P đến từ một văn bản cổ hơn ấn bản của Theon, Heiberg có thể thấy nhiều thay đổi của Theon bằng cách so sánh P với các bản khác. Trước khi P được tìm thấy, những người biên tập chỉ có văn bản Theon và phải đoán Theon đã thay đổi nó ở đâu. Thomas Heath đã dịch văn bản của Heiberg sang tiếng Anh, cùng với lời kể của Heiberg về các bản chép tay [@heath1908, vol. I, p. 46]. Một ấn bản là một giả thuyết về một văn bản đã mất, và một ấn bản tốt cho thấy bằng chứng của nó.

## Ba cách dịch

Một bản dịch của một văn bản toán học có thể nhắm tới ba điều khác nhau.

1. Một bản dịch *từng chữ* theo các từ của bản gốc, từng từ một, trong chừng mực ngôn ngữ đích cho phép.
2. Một bản dịch *thoát ý* đưa ra ý nghĩa bằng các từ và các ký hiệu của người đọc. Nó có thể viết một phương trình ở chỗ bản gốc có một câu.
3. Một bản dịch *sát cấu trúc* giữ cấu trúc của bản gốc và cố định một từ cho mỗi từ.

::: definition def:srcm-conformal-translation (Bản dịch sát cấu trúc) {lean="none: a term of translation practice, not a mathematical object"}
Một **bản dịch sát cấu trúc** (conformal translation) dịch mỗi từ của bản gốc bằng một từ cố định của ngôn ngữ đích, và các từ khác nhau bằng các từ khác nhau. Nó giữ thứ tự và cấu trúc của các câu.
:::

Chúng tôi lấy thuật ngữ này từ Jens Høyrup. Ông gọi các bản dịch các văn bản thời Babylon cổ của mình là “trung thành với bản gốc” theo hai nghĩa [@hoyrup2017, p. 24]. Chúng giữ cấu trúc của các cụm từ. Chúng dùng cùng một cách dịch cho cùng một từ mỗi lần từ đó xuất hiện, và các cách dịch khác nhau cho các từ khác nhau trong bản gốc.

Cuốn sách của ông theo giấy phép CC BY-NC-SA 3.0 Germany. Ông cũng thừa nhận cái giá phải trả: các bản dịch sát cấu trúc không đọc trôi chảy như tiếng Anh thông thường [@hoyrup2017, p. 25].

## Một bài toán trong hai ngôn ngữ

Tấm đất sét thời Babylon cổ BM 13901 chứa một loạt bài toán. Høyrup mở đầu chương của ông về các kỹ thuật cơ bản của bậc hai bằng bài toán đầu tiên của nó. Dưới đây là bài toán đó trong bản dịch sát cấu trúc của ông, chuyển sang tiếng Việt cũng theo lối sát cấu trúc [@hoyrup2017, p. 39].

> Bề mặt và sự đối mặt của tôi, tôi đã chất đống: 45′ là nó. 1, phần nhô, bạn đặt. Phần nửa của 1 bạn bẻ, 30′ và 30′ bạn cho giữ. 15′ vào 45′ bạn nối: theo 1, 1 là bằng. 30′ mà bạn đã cho giữ, từ bên trong của 1 bạn xé ra: 30′ sự đối mặt.

Ở đây 45′ nghĩa là $45/60 = 3/4$, còn 30′ và 15′ nghĩa là $1/2$ và $1/4$. Høyrup đọc “sự đối mặt” là hình vuông được tham số hóa bởi cạnh của nó, và “bề mặt” là diện tích của hình vuông đó [@hoyrup2017, p. 39]. Bảng dưới đây đặt mỗi bước bên cạnh bản dịch thoát ý của nó sang đại số hiện đại, với $x$ là cạnh.

| Bước | Bản dịch sát cấu trúc | Đại số hiện đại |
| --- | --- | --- |
| 1 | Bề mặt và sự đối mặt của tôi, tôi đã chất đống: 45′ là nó. | $x^2 + x = \frac{3}{4}$ |
| 2 | 1, phần nhô, bạn đặt. | hệ số của $x$ là $1$ |
| 3 | Phần nửa của 1 bạn bẻ, 30′ và 30′ bạn cho giữ. | $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$ |
| 4 | 15′ vào 45′ bạn nối: theo 1, 1 là bằng. | $\frac{1}{4} + \frac{3}{4} = 1$ và $\sqrt{1} = 1$ |
| 5 | 30′ mà bạn đã cho giữ, từ bên trong của 1 bạn xé ra: 30′ sự đối mặt. | $x = 1 - \frac{1}{2} = \frac{1}{2}$ |

Cột bên phải là công thức cho một nghiệm của $x^2 + bx = c$, cụ thể là $x = \sqrt{(b/2)^2 + c} - b/2$, với $b = 1$ và $c = 3/4$ (@thm:qf-formula). Nó đúng, và nó ngắn hơn. Nhưng nó mất đi năm điều mà cột bên trái cho thấy.

1. Các từ là các từ của một hình vẽ. “Chất đống” là phép cộng mà các văn bản dùng cho các đại lượng khác loại, ở đây là một diện tích và một cạnh [@hoyrup2017, p. 39]. “Phần nhô” 1 đặt một hình chữ nhật có chiều rộng 1 bên cạnh hình vuông, để tổng trở thành một diện tích (p. 40).
2. “Bẻ” phần nửa và “cho giữ” là các thao tác cắt một hình chữ nhật làm hai và đặt hai nửa để tạo thành một hình vuông. Mục 2.4 cho thấy hình vẽ.
3. Mỗi bước có một con số và không có chữ cái nào. Văn bản giải bài toán này, không phải một lớp bài toán.
4. Chỉ một đáp số xuất hiện, như một độ dài. Nghiệm âm $-\frac{3}{2}$ của phương trình hiện đại không có chỗ trong văn bản. Høyrup ghi nhận rằng một nghiệm âm không có nghĩa trong bối cảnh cụ thể này [@hoyrup2017, p. 42].
5. Giá trị theo hàng trôi nổi. Ký hiệu 45 có thể nghĩa là $45/60$ hoặc 45 hoặc $45 \cdot 60$, và tấm đất sét không nói là số nào [@hoyrup2017, p. 14]. Høyrup đánh dấu bậc độ lớn bằng một dấu phẩy trên, như trong 45′. Dấu này là một quy ước của người dịch, không phải một ký hiệu của tấm đất sét (p. 14).

Một bản dịch thoát ý là công cụ đúng để kiểm tra toán học, và một bản dịch sát cấu trúc là công cụ đúng để thấy nó đã được làm như thế nào. Cuốn sách này in cả hai ở những chỗ mà sự khác biệt có ý nghĩa.

::: check chk:srcm-editions

1. Một người biên tập thấy cách đọc “9 01” trong một bản sao của một bảng và “8 01” trong một bản sao khác, và chỉ “8 01” là đúng. Người biên tập in cách đọc nào, và cách đọc kia được đưa vào đâu?
2. Giải $x^2 + x = 3/4$ bằng công thức ở dưới bảng, và tìm nghiệm thứ hai. Vì sao văn bản không đưa ra nghiệm đó?
3. Một bản dịch dịch cùng một động từ tiếng Akkad một lần là “cộng” và một lần là “nối”. Bản dịch đó có sát cấu trúc không?
:::
