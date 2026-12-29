---
title: Cắt và ghép
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/04-meso-cut-and-paste.md
source_hash: "cb3b3812"
translator: agent
reviewed_by: ""
---

Chương 1 đã trích năm bước của BM 13901 #1 trong bản dịch của Høyrup (@sec:srcm-editions). Høyrup đọc các bước như những thao tác trên một hình vẽ [@hoyrup2017, pp. 40-41]. Không thể cộng một cạnh với một diện tích như chúng vốn là, nên người chép “đặt” phần nhô 1: một dải có chiều rộng 1 đứng trên cạnh của hình vuông. Hình vuông và dải tạo thành một hình chữ nhật có các cạnh $x$ và $x + 1$ và diện tích 45′. Người chép bẻ dải thành hai nửa và chuyển nửa ngoài xuống dưới hình vuông. Hình chữ nhật trở thành một hình dạng chữ L, một *gnomon*, theo lời Høyrup là “một hình vuông bị khuyết một hình vuông nhỏ hơn ở một góc” (p. 41). Người chép nối vào hình vuông còn thiếu có diện tích 15′, tìm cạnh 1 của hình vuông đã được hoàn thành, rồi lại xé ra 30′. @fig:meso-gnomon cho thấy các thao tác này với một dải có chiều rộng $b$ bất kỳ.

::: figure fig:meso-gnomon {fig=f12-meso-gnomon width=0.85}
Các thao tác của BM 13901 #1 với một dải có chiều rộng $b$. Bên trái: hình vuông $x^2$ và dải, được cắt thành hai nửa. Bên phải: nửa ngoài (tô màu) nằm dưới hình vuông, và hình chữ nhật trở thành một gnomon có cùng diện tích $c$. Góc nét đứt $(b/2)^2$ hoàn thành một hình vuông có cạnh $x + b/2$. Theo hình 3.1 của Høyrup, không theo tỉ lệ.
:::

**Hình học cắt và ghép** là phương pháp của những thao tác này. Các số chỉ độ dài và diện tích. Người giải cắt các hình thành các mảnh và di chuyển các mảnh, việc này giữ nguyên diện tích, cho đến khi một hình vuông có diện tích đã biết xuất hiện.

## Quy tắc tổng quát

Các thao tác không phụ thuộc vào các số 1 và 45′. Với một dải có chiều rộng $b$, hình chữ nhật có diện tích $x(x + b) = c$. Gnomon có cùng diện tích, và góc có diện tích $(b/2)^2$. Vậy hình vuông đã được hoàn thành có diện tích $(b/2)^2 + c$ và cạnh $x + b/2$.

::: proposition prop:meso-cut-and-paste (Quy tắc cắt và ghép) {lean="none: a short fact of school algebra"}
Cho $b > 0$ và $c > 0$. Phương trình $x^2 + bx = c$ có đúng một nghiệm dương,
$$ x = \sqrt{(b/2)^2 + c} - b/2. $$ {#eq:meso-cut-and-paste}
:::

::: proof
Với mọi số thực $x$, ta có $x^2 + bx + (b/2)^2 = (x + b/2)^2$. Vậy $x^2 + bx = c$ đúng khi và chỉ khi $(x + b/2)^2 = (b/2)^2 + c$. Đặt $s = \sqrt{(b/2)^2 + c}$. Vì $c > 0$, ta có $s^2 > (b/2)^2$, nên $s > b/2 > 0$. Bây giờ $(x + b/2)^2 = s^2$ đúng khi và chỉ khi $x + b/2 = s$ hoặc $x + b/2 = -s$. Vậy các nghiệm là $s - b/2$ và $-s - b/2$. Nghiệm thứ nhất dương vì $s > b/2$, và nghiệm thứ hai âm. Vậy đúng một nghiệm là dương, và đó là số trong @eq:meso-cut-and-paste.
:::

Với $b = 1$ và $c = 3/4$, @eq:meso-cut-and-paste cho $\sqrt{1/4 + 3/4} - 1/2 = 1/2$, tức là 30′ của tấm đất sét. Mỗi bước của người chép là một phép toán của công thức: “bẻ” cho $b/2$, “cho giữ” cho $(b/2)^2$, “nối” cộng thêm $c$, “là bằng” lấy cạnh $s$, và “xé ra” trừ đi $b/2$. Bảng của @sec:srcm-editions đặt các bước này bên cạnh đại số của chúng ta.

## Chứng minh thêm vào điều gì

Høyrup ghi nhận rằng văn bản đưa ra “không có lập luận tường minh nào” cho thấy thủ tục là đúng, và ông nói thêm: “Mặt khác, về mặt trực giác thì rõ ràng là phải như thế” (p. 41). Ông gọi cách tiếp cận này là “ngây thơ”, và nói rằng cách làm từng bước với phương trình của chúng ta cũng không kém ngây thơ (pp. 41-42). Chứng minh thêm ba điều vào văn bản. Nó đúng với mọi $b, c > 0$, không chỉ với một cặp số. Nó chỉ ra rằng không có số dương nào khác giải được bài toán, điều mà hình vẽ không cho thấy. Và nó tìm ra một nghiệm thứ hai, điều mà hình vẽ không thể chứa.

Nghiệm thứ hai là âm, và một cạnh không thể âm. Høyrup nói như sau: “Hiển nhiên là một nghiệm âm sẽ không có nghĩa gì trong cách diễn giải cụ thể này” (p. 42). Ông cũng sửa một câu chuyện phổ biến: “Một số trình bày tổng quát về lịch sử toán học khẳng định rằng người Babylon đã biết các số âm. Đây là một truyền thuyết dựa trên việc đọc cẩu thả.” (p. 42). Một số văn bản nói rằng $B$ thiếu so với $A$ một lượng $d$, ở chỗ các văn bản khác nói rằng $A$ vượt $B$ một lượng $d$. Neugebauer viết dạng thứ nhất là $B - A = -d$, và những người đọc các công thức của ông đã thấy những số âm mà các văn bản không có (pp. 42-43). Các đoạn trích lấy từ cuốn sách của Høyrup, theo giấy phép CC BY-NC-SA, và được dịch sang tiếng Việt.

Bài toán tiếp theo của tấm đất sét xé cạnh ra khỏi diện tích, $x^2 - x = 14,30$, và dùng cùng những thao tác đó (@exr:meso-bm13901-two). Các số của nó không có trong bảng bình phương, nên Høyrup kết luận rằng người chép đã dựng bài toán ngược từ một đáp số đã biết (p. 45).

@prop:meso-cut-and-paste hoàn thành bước 1 của mạch cột mốc (@sec:srcm-milestone). Tấm đất sét cho một thủ tục cho một bài toán. Mệnh đề cho quy tắc với mọi bài toán có dạng này, và một chứng minh rằng quy tắc tìm ra nghiệm dương duy nhất.

::: check chk:meso-cut-and-paste

1. Giải $x^2 + 2x = 3$ theo các bước của người chép, và kiểm tra đáp số.
2. Các nghiệm của $x^2 + bx - c$ có tích là $-c$. Dùng điều này để chỉ ra lại rằng $x^2 + bx = c$ với $b, c > 0$ có một nghiệm dương.
3. Phương trình $x^2 + 2 = 3x$ có hai nghiệm dương. Tìm chúng. Vì sao @prop:meso-cut-and-paste không áp dụng được cho nó?
:::
