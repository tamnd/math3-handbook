---
title: "Phương trình y = mx + b"
source: content/S14-linear-functions/03-slope-intercept/index.md
source_hash: "c1e21a40"
translator: agent
reviewed_by: ""
---

Một cây nến cao 20 cm khi ta thắp nó, và nó cháy 2 cm mỗi giờ. Chiều cao của nó sau $t$ giờ là $y = -2t + 20$. @fig:yeq-opening cho thấy đồ thị. Hai chỗ trên đồ thị kể câu chuyện chỉ trong một cái nhìn. Đường thẳng bắt đầu trên trục thẳng đứng tại độ cao 20, chiều cao của cây nến mới. Nó chạm trục nằm ngang tại thời điểm 10, khi cây nến đã cháy hết.

::: figure fig:yeq-opening {fig=s14-yeq-opening width=0.6}
Chiều cao của cây nến, $y = -2t + 20$. Đường thẳng cắt trục thẳng đứng tại 20, chiều cao lúc đầu, và cắt trục nằm ngang tại 10, thời điểm cây nến cháy hết. Ở giữa, nó xuống thấp 2 cm với mỗi giờ.
:::

Trong Chương 2, ta đã chứng minh rằng đồ thị của $y = mx + b$ là một đường thẳng có hệ số góc $m$. Trong chương này, ta học số còn lại, $b$. Nó là chỗ đường thẳng cắt trục thẳng đứng. Với hệ số góc và một điểm này, ta có thể vẽ một đường thẳng từ phương trình của nó, và viết phương trình của một đường thẳng từ đồ thị của nó. Ta cũng gặp các phương trình như $2x + 3y = 6$, trong đó không chữ nào đứng riêng ở một vế, và ta chứng minh rằng đồ thị của chúng cũng là các đường thẳng.

::: note {for=teachers}
Chương này định nghĩa hai giá trị chặn, tung độ gốc và hoành độ giao điểm với trục hoành, là các số, và định nghĩa dạng hệ số góc và tung độ gốc $y = mx + b$. Chương chứng minh rằng mỗi đường thẳng không thẳng đứng có đúng một phương trình ở dạng này, trong đó $m$ là hệ số góc và $b$ là tung độ gốc. Sau đó chương xét phương trình bậc nhất hai ẩn $px + qy = r$ và chứng minh rằng các nghiệm của nó tạo thành một đường thẳng. Điều này bao gồm cả các đường thẳng đứng. Mục cuối thay đổi $m$ và $b$, mỗi lần một số. Các lỗi hay gặp là nhầm lẫn tung độ gốc với hoành độ giao điểm với trục hoành, làm mất dấu của $b$ trong $y = 3x - 4$, và một bước chỉ chia một hạng tử khi người học giải để tìm $y$. Người học cũng lấy số đầu tiên của $y = 5 - 2x$ làm hệ số góc, và nghĩ rằng $b$ lớn hơn thì đường thẳng dốc hơn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm tung độ gốc và hoành độ giao điểm với trục hoành của một đường thẳng từ đồ thị và từ phương trình của nó;
- giải thích ý nghĩa của tung độ gốc và hoành độ giao điểm với trục hoành trong một câu chuyện;
- đọc hệ số góc và tung độ gốc từ một phương trình $y = mx + b$, và vẽ đường thẳng;
- viết phương trình $y = mx + b$ của một đường thẳng từ đồ thị của nó;
- viết lại một phương trình như $2x + 3y = 6$ ở dạng $y = mx + b$, và vẽ nó bằng tung độ gốc và hoành độ giao điểm với trục hoành;
- viết phương trình của các đường thẳng nằm ngang và thẳng đứng;
- mô tả đường thẳng di chuyển thế nào khi $m$ hoặc $b$ thay đổi.

## Trước khi bắt đầu

Từ Chương 2, bạn cần hệ số góc của một đường thẳng, và các sự kiện rằng đồ thị của $y = mx + b$ là một đường thẳng có hệ số góc $m$ và một đường thẳng có hệ số góc thì chỉ có một hệ số góc. Từ Chương 1, bạn cần [[linear-function|hàm số bậc nhất]] và đồ thị của chúng. Bạn cần giải [[linear-equation|phương trình bậc nhất]] một ẩn, như trong S11, Chương 6 và Chương 7. Từ S11, Chương 11, bạn cần [[change-the-subject|đổi biến chính]] của một công thức. Từ S10, bạn cần [[coordinate-plane|mặt phẳng tọa độ]] và các phép tính với số âm và phân số.
