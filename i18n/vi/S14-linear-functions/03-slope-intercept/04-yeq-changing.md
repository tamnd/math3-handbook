---
title: Thay đổi m và thay đổi b
source: content/S14-linear-functions/03-slope-intercept/04-yeq-changing.md
source_hash: "ad4df9ac"
translator: agent
reviewed_by: ""
---

Ba hãng taxi hoạt động trong một thị trấn. Hãng A tính 3 lúc bắt đầu và 2 cho mỗi ki-lô-mét: $y = 2x + 3$. Hãng B tính 5 lúc bắt đầu và cũng 2 cho mỗi ki-lô-mét: $y = 2x + 5$. Hãng C tính 3 lúc bắt đầu và 3 cho mỗi ki-lô-mét: $y = 3x + 3$. Đồ thị của chúng khác nhau thế nào? Mỗi cặp hãng chỉ khác nhau ở một số. Trong mục này, ta thay đổi từng số của $y = mx + b$, mỗi lần một số, và quan sát đường thẳng.

## Cùng b, khác m

Mọi đường thẳng $y = mx + 2$ đều đi qua điểm $(0, 2)$, dù hệ số góc $m$ là bao nhiêu. @fig:yeq-same-b cho thấy bốn đường thẳng như vậy.

::: figure fig:yeq-same-b {fig=s14-yeq-same-b width=0.55}
Các đường thẳng $y = 2x + 2$, $y = \tfrac{1}{2}x + 2$, $y = 2$ và $y = -x + 2$. Chúng đều đi qua $(0, 2)$. Khi hệ số góc dương, hệ số góc lớn hơn làm đường thẳng quay về phía thẳng đứng.
:::

Khi hệ số góc tăng, đường thẳng quay quanh điểm $(0, b)$. Ở bên phải trục thẳng đứng, nó nâng lên, và ở bên trái, nó hạ xuống. Hãng A và hãng C có cùng khoản phí lúc bắt đầu, nên các đường thẳng của chúng gặp nhau tại $(0, 3)$. Với mỗi cuốc xe dài hơn 0 km, hãng C đắt hơn, vì đường thẳng của nó dốc hơn: với một cuốc xe dài $x$ km, hiệu của hai tiền cước là $(3x + 3) - (2x + 3) = x$.

## Cùng m, khác b

Các đường thẳng $y = \tfrac{1}{2}x + b$ đều có hệ số góc $\tfrac{1}{2}$. @fig:yeq-same-m cho thấy bốn đường thẳng như vậy, với $b = -3$, $-1$, 1 và 3.

::: figure fig:yeq-same-m {fig=s14-yeq-same-m width=0.55}
Các đường thẳng $y = \tfrac{1}{2}x - 3$, $y = \tfrac{1}{2}x - 1$, $y = \tfrac{1}{2}x + 1$ và $y = \tfrac{1}{2}x + 3$. Chúng có cùng hệ số góc. Mỗi đường thẳng là đường thẳng $y = \tfrac{1}{2}x$ được dời lên hoặc xuống. Chúng không bao giờ gặp nhau.
:::

::: proposition prop:yeq-shift (Thay đổi b dời đường thẳng lên hoặc xuống)
Cho $k$ là một số. Đồ thị của $y = mx + b + k$ là đồ thị của $y = mx + b$ được dời lên $k$ đơn vị. Khi $k$ âm, nó được dời xuống $|k|$ đơn vị.
:::

::: proof
Với mỗi đầu vào $x$, đường thẳng thứ nhất có điểm $(x, mx + b)$ và đường thẳng thứ hai có điểm $(x, mx + b + k)$. Điểm thứ hai là điểm thứ nhất được dời lên $k$ đơn vị. Vậy dời mọi điểm của đường thẳng thứ nhất lên $k$ đơn vị thì được mọi điểm của đường thẳng thứ hai.
:::

::: proposition prop:yeq-never-meet (Cùng hệ số góc, khác tung độ gốc)
Cho $b \neq c$. Các đường thẳng $y = mx + b$ và $y = mx + c$ không có điểm chung nào.
:::

::: proof
Giả sử một điểm $(x, y)$ nằm trên cả hai đường thẳng. Khi đó $y = mx + b$ và $y = mx + c$, nên $mx + b = mx + c$. Trừ $mx$ ở cả hai vế: $b = c$. Điều này sai. Vậy không có điểm nào nằm trên cả hai đường thẳng.
:::

Các đường thẳng của hãng A và hãng B có cùng hệ số góc 2 và các tung độ gốc 3 và 5. Theo @prop:yeq-shift, đường thẳng của B là đường thẳng của A được dời lên 2 đơn vị: hãng B đắt hơn 2 với mọi cuốc xe. Theo @prop:yeq-never-meet, hai đường thẳng không bao giờ gặp nhau, nên hai hãng không bao giờ tính cùng một tiền cước. Chương 5 gọi các đường thẳng như vậy là song song, và chứng minh điều ngược lại: hai đường thẳng không bao giờ gặp nhau thì có cùng hệ số góc.

::: example ex:yeq-moves (Dời một đường thẳng)
1. Đường thẳng $y = 3x - 2$ dời lên 5 đơn vị là $y = 3x - 2 + 5$, tức là $y = 3x + 3$.
2. Đường thẳng $y = 3x - 2$ dời xuống 2 đơn vị là $y = 3x - 4$.
3. Đường thẳng có hệ số góc của $y = -4x + 1$ và tung độ gốc 6 là $y = -4x + 6$. Nó là đường thẳng thứ nhất được dời lên 5 đơn vị.
4. Các đường thẳng $y = 2x + 1$ và $y = 1 + 2x$ là cùng một đường thẳng. Hai phương trình chỉ khác nhau ở thứ tự các hạng tử, nên chúng có cùng $m$ và cùng $b$.
:::

## Ý nghĩa của m và b trong một câu chuyện

Khi một đường thẳng mô tả một câu chuyện, mỗi số có ý nghĩa riêng. Tung độ gốc $b$ là giá trị ban đầu: đầu ra khi đầu vào bằng 0. Hệ số góc $m$ là tỉ suất: sự thay đổi của đầu ra ứng với mỗi đơn vị của đầu vào.

::: example ex:yeq-gym (Hai gói tập thể hình)
Phòng tập P thu 40 phí gia nhập và 15 cho mỗi tháng. Phòng tập Q không thu phí gia nhập và thu 20 cho mỗi tháng. Viết số tiền cho $x$ tháng ở mỗi phòng tập, và nói ý nghĩa của hệ số góc và tung độ gốc.

Bước 1. Phòng tập P: $y = 15x + 40$. Hệ số góc 15 là giá của một tháng. Tung độ gốc 40 là phí gia nhập.

Bước 2. Phòng tập Q: $y = 20x$. Hệ số góc 20 là giá của một tháng. Tung độ gốc 0 nghĩa là không có phí gia nhập.

Bước 3. Đường thẳng của Q dốc hơn, và đường thẳng của P bắt đầu cao hơn. Vậy lúc đầu Q rẻ hơn, và P rẻ hơn nếu tập lâu dài.

Bước 4. Tìm chỗ hai gói bằng nhau: $15x + 40 = 20x$ cho $40 = 5x$, nên $x = 8$. Cả hai gói đều tốn 160 cho 8 tháng.
:::

Chương 10 so sánh chi tiết các gói loại này, và các Chương 6 đến 8 giải cùng lúc hai phương trình.

::: pitfall pit:yeq-b-steep (b lớn hơn không có nghĩa là dốc hơn)
Mai nói rằng $y = 2x + 9$ dốc hơn $y = 2x + 1$, vì đường thẳng của nó cao hơn. Nhưng độ dốc là hệ số góc, và cả hai hệ số góc đều là 2. Đường thẳng thứ hai là đường thẳng thứ nhất được dời xuống 8 đơn vị, như trong @fig:yeq-same-m. Số $b$ dời một đường thẳng lên và xuống, và chỉ $m$ mới thay đổi độ dốc của nó.
:::

::: check chk:yeq-changing
1. Những đường thẳng nào sau đây đi qua cùng một điểm của trục thẳng đứng: $y = 4x - 1$, $y = -1 + x$, $y = x + 1$, $y = -1$?
2. Viết phương trình của đường thẳng $y = -2x + 7$ dời xuống 3 đơn vị.
3. Các đường thẳng $y = 5x - 3$ và $y = 5x + 2$ có gặp nhau không? Giải thích.
4. Một thợ sửa ống nước tính 30 tiền đến nhà và 25 cho mỗi giờ. Viết quy tắc, và nói ý nghĩa của hệ số góc và tung độ gốc.
:::
