---
title: Cạnh và đường chéo
source: content/F12-history-of-mathematics/03-greek-mathematics/01-eucl-opening.md
source_hash: "2fd6c825"
translator: agent
reviewed_by: ""
---

Lấy một hình vuông có cạnh $s$ và đường chéo $d$. Theo định lý Pythagore, $d^2 = 2s^2$. Một nhà hình học Hy Lạp hỏi liệu có một độ dài nhỏ $u$ nào đặt vừa khít một số nguyên lần vào $s$ và cũng vào $d$ hay không. Một $u$ như thế là một *độ đo chung* của $s$ và $d$. Nếu $s = 5u$ thì $d$ gần bằng $7u$, vì $7^2 = 49$ và $2 \cdot 5^2 = 50$. Heath thuật lại rằng tác phẩm Republic của Plato gọi 7 là đường kính hữu tỉ của 5 [@heath1921v1, p. 93]. Các cặp $(12, 17)$ và $(29, 41)$ còn gần hơn nữa, nhưng không cặp nào vừa khít. Người Hy Lạp đã chứng minh rằng không cặp nào có thể vừa khít.

## Chứng minh bằng lẻ và chẵn

Heath định niên đại phát hiện này vào thời phái Pythagoras. Ông đưa ra chứng minh mà Aristotle nhắc tới trong Prior Analytics, I.23, 41a26-27: nếu đường chéo thông ước với cạnh thì một số sẽ vừa lẻ vừa chẵn. Cũng chứng minh đó đứng ở cuối Quyển X của bộ Elements với tên X.117, một phần được thêm vào văn bản về sau [@heath1921v1, p. 91]. Đây là chứng minh đó bằng lời hiện đại.

Giả sử $u$ đo được cả hai, với $d = mu$ và $s = nu$ cho các số nguyên $m$ và $n$. Khi đó $m^2u^2 = 2n^2u^2$, nên $m^2 = 2n^2$. Nếu $m$ và $n$ đều chẵn thì $2u$ cũng là một độ đo chung, với các số $m/2$ và $n/2$. Số $n$ không thể chia đôi mãi, nên ta có thể chọn $u$ sao cho $m$ và $n$ không cùng chẵn. Bây giờ $m^2 = 2n^2$ là số chẵn, nên $m$ chẵn, và $n$ lẻ. Viết $m = 2k$. Khi đó $4k^2 = 2n^2$, nên $n^2 = 2k^2$, và $n$ chẵn. Vậy $n$ vừa lẻ vừa chẵn, điều này không thể xảy ra.

Đây là chứng minh của @thm:no-rational-square-two trong F1, với các độ dài thay cho các phân số. Không nguồn nào cho ta biết sự kiện này được tìm ra lần đầu như thế nào, và ta không biết chứng minh này có phải là chứng minh cổ nhất hay không. @sec:eucl-incommensurable đưa ra một chứng minh thứ hai, chứng minh này làm việc với hình vẽ và không cần đến lẻ và chẵn.

## “Đo” từng có nghĩa là gì

Phát biểu hiện đại “$\sqrt 2$ là số vô tỉ” nói về một số. Phát biểu Hy Lạp nói về hai đường thẳng và về một đường thẳng thứ ba có thể đo được cả hai. Với Euclid, một đường thẳng là một *đại lượng*. Một số là một “số lượng gồm các đơn vị”, như Heath tóm tắt định nghĩa của Quyển VII [@heath1908, vol. II, p. 112]. Tỉ số của hai đường thẳng không phải là một số, và hai đường thẳng tạo nên một hình chữ nhật, không phải một tích. Chương này giữ hai ngôn ngữ đó tách rời nhau. @sec:eucl-elements mô tả cuốn sách và văn bản của nó, và từ @sec:eucl-incommensurable tới @sec:eucl-eudoxus xây dựng lý thuyết tỉ số mà phát hiện này đã buộc phải có. @sec:eucl-geometric-algebra và @sec:eucl-exhaustion đọc Euclid về diện tích, @sec:eucl-numbers đọc lý thuyết số của ông, và @sec:eucl-problems chuyển sang ba bài toán mà người Hy Lạp không giải được bằng thước kẻ và compa.

::: check chk:eucl-opening

1. Chỉ ra rằng $41^2 - 2 \cdot 29^2 = -1$. Vì sao điều này không làm cho 29 và 41 thành một cạnh và một đường chéo?
2. Trong chứng minh, vì sao ta có thể chọn $u$ sao cho $m$ và $n$ không cùng chẵn?
3. Bước nào của chứng minh dùng định lý Pythagore?
:::
