---
title: Ba bó thóc
source: content/F12-history-of-mathematics/05-china-and-india/01-cnin-opening.md
source_hash: "ab7f8d43"
translator: agent
reviewed_by: ""
---

Chương thứ tám của Cửu chương toán thuật mở đầu bằng một bài toán về thóc. Trong bản tiếng Anh năm 1913 của Mikami, bài toán bắt đầu như sau [@mikami1913, p. 18]:

> “Có ba loại thóc; ba bó loại thứ nhất, hai bó loại thứ hai và một bó loại thứ ba được 39 đấu.”

Hai bó loại thứ nhất, ba bó loại thứ hai và một bó loại thứ ba được 34 đấu. Một, hai và ba bó được 26 đấu. Bài toán hỏi số đấu thóc trong một bó của mỗi loại. Gọi $x$, $y$ và $z$ là ba số này. Khi đó
$$ 3x + 2y + z = 39, \qquad 2x + 3y + z = 34, \qquad x + 2y + 3z = 26. $$ {#eq:cnin-grain}
Trước khi đọc tiếp, bạn hãy giải hệ này theo cách của mình. A1 giải nó bằng phép khử trên các hàng (@ex:nine-chapters).

## Bảng que tính

Cửu chương toán thuật không viết phương trình nào. Các số của một điều kiện đứng trong một cột của bảng, từ trên xuống dưới, và số đấu đứng ở chân cột. Mikami in bảng với điều kiện thứ nhất ở cột bên phải và điều kiện thứ ba ở cột bên trái [@mikami1913, p. 18]. Hai trang sau, ông thêm một nhận xét (p. 20):

> “Tuy vậy, có vẻ chắc chắn rằng cách thao tác của người Trung Quốc đã được làm với các quân tính, không phải trên một sơ đồ viết ra.”

Vì vậy bảng của @fig:cnin-board là hình vẽ của chúng tôi cho các con số, không phải một trang sách.

Quy tắc làm việc trên cả cột. Bước thứ nhất của nó dùng cột bên phải, cột có số trên cùng là 3, để khử số trên cùng của hai cột kia:

1. nhân cột giữa $(2, 3, 1, 34)$ với 3 và trừ đi cột bên phải hai lần: $(6, 9, 3, 102) - (6, 4, 2, 78) = (0, 5, 1, 24)$;
2. nhân cột bên trái $(1, 2, 3, 26)$ với 3 và trừ đi cột bên phải một lần: $(0, 4, 8, 39)$.

Bước thứ hai dùng cột giữa mới, với số 5 ở vị trí thứ hai. Năm lần cột bên trái trừ bốn lần cột giữa cho $(0, 0, 36, 99)$. Bây giờ cột bên trái nói $36z = 99$, nên $z = 11/4$. Cột giữa nói $5y + z = 24$, nên $y = 17/4$, và cột bên phải cho $3x = 39 - 2y - z = 111/4$, nên $x = 37/4$. Tính bằng đấu,
$$ x = 9\tfrac14, \qquad y = 4\tfrac14, \qquad z = 2\tfrac34, $$
và đây là các số mà bản dịch của Mikami cho (p. 20). Mọi số trên bảng đều là số nguyên cho tới phép chia cuối cùng. Đó là mục đích của phép nhân chéo: một cột được nhân với phần tử trụ trước phép trừ, nên không có phân số nào xuất hiện.

## Điều mà chương này hỏi

Bảng que tính là một thuật toán có một chứng minh ẩn bên trong. Trong @sec:cnin-fangcheng ta chứng minh rằng các bước của nó là các phép biến đổi hàng trên hệ chuyển vị, và vì vậy luôn cho nghiệm khi hệ có nghiệm. Cùng một khuôn mẫu chạy suốt chương. Một văn bản cho một quy tắc với các con số. Ta phát biểu quy tắc theo ngôn ngữ hiện đại và chứng minh nó, rồi ta hỏi phát biểu lại bỏ sót điều gì. @sec:cnin-nine-chapters kể Cửu chương toán thuật đã đến với chúng ta như thế nào, và @sec:cnin-liu-hui chuyển sang hình tròn của Liu Hui và các giá trị của $\pi$ của Zu Chongzhi. @sec:cnin-remainders và @sec:cnin-kuttaka bàn về các số dư ở Trung Quốc và ở Ấn Độ. @sec:cnin-zero đọc số không của Brahmagupta và các niên đại của bản chép tay Bakhshali, và @sec:cnin-bhavana đọc công trình của ông về $x^2 - Ny^2 = 1$. @sec:cnin-kerala kết thúc với các chuỗi Kerala cho $\pi/4$.

::: check chk:cnin-opening

1. Kiểm tra rằng $(37/4, 17/4, 11/4)$ thỏa mãn cả ba phương trình của @eq:cnin-grain.
2. Trong bước thứ nhất, vì sao quy tắc nhân cột giữa với 3 trước khi trừ đi cột bên phải?
3. Đặt điều kiện thứ hai vào cột bên phải, và làm lại bước thứ nhất. Những số nào xuất hiện?

:::
