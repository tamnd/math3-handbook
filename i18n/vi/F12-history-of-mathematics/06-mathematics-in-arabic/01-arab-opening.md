---
title: Mười căn và ba mươi chín dirhem
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/01-arab-opening.md
source_hash: "67b413ea"
translator: agent
reviewed_by: ""
---

Muhammad ibn Musa al-Khwarizmi viết một cuốn sách ngắn về đại số cho khalip al-Mamun. Frederic Rosen xuất bản văn bản tiếng Ả Rập cùng một bản dịch tiếng Anh vào năm 1831. Trong bản tiếng Anh của Rosen, tác giả nói [@rosen1831, p. 3]:

> “Lòng yêu khoa học, mà nhờ đó Thượng đế đã làm cho Imam al Mamun, Thủ lĩnh của các tín đồ, nổi bật ... đã khích lệ tôi soạn một tác phẩm ngắn về việc Tính toán theo (các quy tắc của) Bổ sung và Rút gọn”

Mục 1.9 đặt al-Khwarizmi vào phần đầu thế kỷ 9 (@sec:srcm-milestone). Các chữ “Bổ sung và Rút gọn” dịch *al-jabr* và *al-muqabala*, hai phép toán của nhan đề. Mục 6.3 định nghĩa chúng.

## Bài toán thứ nhất

Bài toán giải mẫu thứ nhất của cuốn sách viết [@rosen1831, p. 8]:

> “một bình phương, và mười căn của chính nó, cộng lại được ba mươi chín dirhem”

Dirhem là một đồng tiền, và ở đây nó gọi tên một số đơn thuần. “Bình phương” là bình phương chưa biết, và một “căn” là cạnh của nó. Rồi al-Khwarizmi cho quy tắc bằng lời. Lấy một nửa số căn, được năm. Nhân năm với chính nó, được hai mươi lăm. Cộng số này với ba mươi chín, được sáu mươi tư. Lấy căn của sáu mươi tư, là tám, và trừ đi năm. Phần còn lại, ba, là căn, và bình phương là chín.

Trong ký hiệu của chúng ta, bài toán là phương trình
$$ x^2 + 10x = 39, $$ {#eq:arab-first}
và quy tắc tính
$$ x = \sqrt{5^2 + 39} - 5 = \sqrt{64} - 5 = 3 . $$
Phép thử là $9 + 30 = 39$. Đây là hàng thứ hai của bảng ở đầu cuốn sách này.

Cuốn sách không viết phương trình nào và không dùng chữ cái nào. Mỗi bước gọi tên một phép toán trên một số mà người đọc đang có trong tay. Thế nhưng các bước không phụ thuộc vào các số 10 và 39. Với $b$ căn và $c$ dirhem, cùng các bước đó cho
$$ x = \sqrt{(b/2)^2 + c} - b/2 . $$ {#eq:arab-first-rule}
Đây là quy tắc của phép [[cut-and-paste-geometry|cắt và ghép]] ở Chương 2 (@prop:meso-cut-and-paste). Một người chép thời Babylon cổ giải các bài toán như thế từng bài một. Al-Khwarizmi phát biểu quy tắc cho cả một lớp bài toán, và ông chứng minh nó bằng một hình vẽ. @fig:arab-first-figure cho thấy hình vẽ thứ nhất của ông cho @eq:arab-first, với các diện tích thay cho các chữ cái của ông.

Phần tô màu là $x^2 + 10x$, tức là 39. Bốn hình vuông ở góc thêm 25, nên cả hình vuông là 64 và cạnh của nó là 8. Khi đó $x = 8 - 5 = 3$. Mục 6.4 biến hình vẽ này thành một chứng minh.

## Kế hoạch của chương

Mạch của cuốn sách này là việc giải các phương trình đa thức. Chương này theo mạch đó qua bốn tác giả viết bằng tiếng Ả Rập, và qua các bản dịch Latinh đã đưa công trình của họ tới châu Âu.

1. Al-Khwarizmi xếp các phương trình bậc hai thành sáu loại. Ông cho một quy tắc cho mỗi loại, và ông chứng minh các quy tắc bằng hình vẽ (các Mục 6.3 và 6.4).
2. Omar Khayyam xếp các phương trình có bậc nhiều nhất là ba thành hai mươi lăm loại. Ông tìm một nghiệm của mỗi loại bậc ba như một điểm mà tại đó hai đường cônic cắt nhau (các Mục 6.5 và 6.6).
3. Sharaf al-Din al-Tusi hỏi một phương trình bậc ba như thế có bao nhiêu nghiệm dương (Mục 6.7).
4. Jamshid al-Kashi tính $2\pi$ tới chín vị trí trong cơ số 60 bằng các đa giác có $3 \cdot 2^{28}$ cạnh (Mục 6.8).

Chương trình Go trong examples/F12/arabic tính lại mọi con số của chương. Mục 6.2 nói các tác giả này là ai, và các nguồn mà chúng tôi đã mở nói gì về họ.

::: check chk:arab-opening

1. Dùng các bước của al-Khwarizmi cho $x^2 + 6x = 16$. Kiểm tra đáp số trong phương trình.
2. Phương trình $x^2 + 10x = 39$ có một nghiệm thứ hai. Tìm nó, và nói vì sao quy tắc không cho nghiệm đó.
3. Nếu 39 đổi thành 56, những số nào trong các bước thay đổi, và nghiệm mới là gì?
:::
