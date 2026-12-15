---
title: "Các miền trong mặt phẳng: bất phương trình bậc nhất"
source: content/S14-linear-functions/11-half-planes/index.md
source_hash: "bd50efc1"
translator: agent
reviewed_by: ""
---

Một câu lạc bộ của trường có nhiều nhất là 20 để chi tiêu. Một cây bút giá 2 và một quyển vở giá 5. Câu lạc bộ mua $x$ cây bút và $y$ quyển vở, nên nó chi $2x + 5y$, và nó cần $2x + 5y \leq 20$. Năm cây bút và hai quyển vở tốn đúng 20, nên chúng được phép. Ba cây bút và ba quyển vở tốn 21, nên chúng không được phép. Trong Chương 10, mỗi phương án là một đường thẳng. Ở đây, một bất phương trình cho cả một miền, và @fig:hpl-opening cho thấy miền đó.

::: figure fig:hpl-opening {fig=s14-hpl-opening width=0.6}
Các cặp gồm số bút $x$ và số vở $y$ có giá nhiều nhất là 20. Đường thẳng $2x + 5y = 20$ đi qua $(10, 0)$ và $(0, 4)$. 29 cặp số tự nhiên mà câu lạc bộ có thể mua là các chấm trong hình tam giác được tô màu ở dưới đường thẳng, kể cả các chấm trên đường thẳng và trên các trục.
:::

Tất cả các cặp được phép đều nằm về một phía của đường thẳng $2x + 5y = 20$. Trong chương này, ta chứng minh rằng các nghiệm của một bất phương trình bậc nhất hai ẩn luôn là các điểm nằm về một phía của một đường thẳng. Sau đó ta kết hợp nhiều bất phương trình, và dùng các miền để chọn phương án tốt nhất trong một câu chuyện.

::: note {for=teachers}
Chương này định nghĩa nửa mặt phẳng và đường biên của nó, và chứng minh rằng các nghiệm của $y > mx + b$ là các điểm ở phía trên đường thẳng $y = mx + b$. Mục thứ hai đưa mọi bất phương trình $px + qy < r$ về dạng này, với quy tắc của S11 rằng chia cho một số âm thì đổi chiều bất phương trình, và giải thích vì sao điểm thử dùng được. Mục thứ ba xét nhiều bất phương trình cùng một lúc: miền là phần chung của các nửa mặt phẳng, các đỉnh của nó là nghiệm của các hệ hai phương trình, và nó chứa trung điểm của hai điểm bất kỳ của nó. Mục cuối tìm phương án tốt nhất trong một câu chuyện tại một đỉnh. Các lỗi thường gặp là một đường biên nét liền cho một bất phương trình ngặt, một điểm thử nằm trên đường biên, một dấu không được đổi chiều, và một đỉnh không phải là điểm có tọa độ nguyên.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một điểm có phải là nghiệm của một bất phương trình bậc nhất hai ẩn hay không;
- vẽ nửa mặt phẳng của một bất phương trình bậc nhất, với đường biên nét liền hoặc nét đứt;
- dùng một điểm thử để chọn phía của đường biên;
- vẽ miền của hai hoặc nhiều bất phương trình, và tìm các đỉnh của nó;
- viết các bất phương trình cho một câu chuyện, và tìm lựa chọn tốt nhất tại một đỉnh của miền.

## Trước khi bắt đầu

Từ S11, bạn cần [[inequality|bất phương trình]] và [[solution-set|tập nghiệm]] của nó, và cần giải một [[linear-inequality|bất phương trình bậc nhất]], với quy tắc rằng nhân hoặc chia cho một số âm thì đổi chiều bất phương trình. Từ S10, bạn cần [[coordinate-plane|mặt phẳng tọa độ]]. Từ Chương 3, bạn cần [[slope-intercept-form|dạng hệ số góc và tung độ gốc]] và đồ thị của một [[linear-equation-in-two-variables|phương trình bậc nhất hai ẩn]]. Từ Chương 6 đến Chương 8, bạn cần giải một [[system-of-equations|hệ hai phương trình]].
