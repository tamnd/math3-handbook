---
title: "Những gì giữ nguyên"
source: content/D11-olympiad-combinatorics/02-invariants/01-ivt-what-stays.md
source_hash: "d9d479f8"
translator: agent
reviewed_by: ""
---

Viết các số $1, 2, \dots, 10$ lên một tấm bảng. Một nước đi xóa hai trong các số đó, chẳng hạn $a$ và $b$, và viết $\lvert a - b \rvert$ vào chỗ của chúng. Mỗi nước đi để lại ít hơn một số, nên sau chín nước đi còn lại một số. Số đó có thể là 8 không?

Trước khi đọc tiếp, hãy thử chơi vài ván, như trong @fig:ivt-board. Số cuối cùng thay đổi từ ván này sang ván khác, và ta chưa biết những giá trị nào là có thể. Nhưng có một thứ không thay đổi. Tổng trên bảng giảm ở mỗi nước đi, và nó giảm một số chẵn: nước đi bỏ đi $a + b$ và thêm vào $\lvert a - b \rvert$, và
$$ a + b - \lvert a - b \rvert = 2 \min(a, b) . $$
Vậy tính chẵn lẻ của tổng không bao giờ thay đổi. Lúc đầu tổng là $1 + 2 + \dots + 10 = 55$, một số lẻ. Lúc cuối tổng chính là số cuối cùng, nên số cuối cùng là số lẻ, và nó không thể là 8.

::: figure fig:ivt-board {fig=d11-ivt-board}
Một ván trên các số từ 1 tới 10. Mỗi hàng là tấm bảng sau thêm một nước đi, và hai số được tô đậm sẽ bị xóa bởi nước đi tiếp theo. Tổng giảm từ 55 xuống 35, và nó luôn là số lẻ.
:::

Lập luận không đi theo một ván cụ thể nào. Nó tìm một đại lượng mà không nước đi nào làm thay đổi, và so sánh giá trị của nó lúc đầu với giá trị của nó ở đích. Chương này nói về những đại lượng như vậy.

## Trạng thái, nước đi và đồ thị trạng thái

Một câu đố hay một trò chơi một người chơi có các vị trí và các quy tắc để đi từ vị trí này sang vị trí khác. Ta mô tả nó theo một cách thống nhất.

::: definition def:ivt-state-graph (Đồ thị trạng thái)
Một quá trình là một tập $S$ các trạng thái cùng với một tập các nước đi: mỗi nước đi đưa một trạng thái $s$ tới một trạng thái $t$. **Đồ thị trạng thái** của quá trình là đồ thị có hướng với tập đỉnh $S$ và một cạnh từ $s$ tới $t$ cho mỗi nước đi từ $s$ tới $t$. Một trạng thái $t$ đạt tới được từ $s$ nếu một dãy hữu hạn các nước đi, có thể rỗng, đưa $s$ tới $t$, tức là nếu đồ thị trạng thái có một [[walk|hành trình]] có hướng từ $s$ tới $t$.
:::

::: lean def:ivt-state-graph
:::

Trong trò chơi trên bảng, các trạng thái là các danh sách số có thể nằm trên bảng, theo thứ tự bất kỳ, và một nước đi là một lần xóa. Trong trò chơi mười lăm ô, các trạng thái là các cách sắp xếp các quân và ô trống.

Thường thì mỗi nước đi có thể được hoàn tác bằng một nước đi khác. Trong trò chơi mười lăm ô, ta trượt quân trở lại. Khi đó mỗi cạnh của đồ thị trạng thái có một cạnh ngược, và ta có thể đọc đồ thị như một đồ thị vô hướng. Các trạng thái đạt tới được từ $s$ khi đó là [[connected-component|thành phần liên thông]] của $s$, và quan hệ đạt tới được là một [[equivalence-relation|quan hệ tương đương]]. Trò chơi trên bảng không thể hoàn tác, vì mỗi nước đi làm bảng ngắn đi.

::: definition def:ivt-invariant (Bất biến của quá trình)
Một hàm $f$ trên tập các trạng thái của một quá trình là một **bất biến của quá trình** nếu $f(t) = f(s)$ với mọi nước đi từ một trạng thái $s$ tới một trạng thái $t$.
:::

::: lean def:ivt-invariant
:::

Các giá trị của $f$ có thể là số, số dư, cặp số dư hay bất cứ thứ gì khác. Định nghĩa chỉ đòi hỏi một điều: không một nước đi đơn lẻ nào làm thay đổi $f$.

::: proposition prop:ivt-unreachable (Phép thử bất biến)
Cho $f$ là một bất biến của một quá trình. Nếu $t$ đạt tới được từ $s$, thì $f(t) = f(s)$. Vậy nếu $f(t) \ne f(s)$, thì không thể đạt tới $t$ từ $s$.
:::

::: proof
Cho $s = s_0, s_1, \dots, s_k = t$ là các trạng thái dọc theo một dãy nước đi từ $s$ tới $t$. Ta chứng minh $f(s_i) = f(s)$ bằng [[proof-by-induction|quy nạp]] theo $i$. Với $i = 0$ điều này đúng vì $s_0 = s$. Nếu $f(s_i) = f(s)$, thì $f(s_{i+1}) = f(s_i) = f(s)$, vì một nước đi đưa $s_i$ tới $s_{i+1}$. Với $i = k$ ta được $f(t) = f(s)$.
:::

::: lean prop:ivt-unreachable
:::

Chứng minh này chính là chứng minh rằng một [[loop-invariant|bất biến vòng lặp]] đúng khi vòng lặp dừng, như trong D1 Chương 16: hãy nghĩ tới một chương trình có vòng lặp thực hiện một nước đi mỗi lượt.

Với một quá trình nhỏ, ta có thể vẽ toàn bộ đồ thị trạng thái. Đặt ba đồng xu lên bàn, và cho một nước đi lật hai đồng bất kỳ trong số đó. Tám trạng thái là các xâu gồm H và T, và @fig:ivt-state-graph cho thấy đồ thị. Một nước đi thay đổi số mặt ngửa một lượng $-2$, $0$ hoặc $+2$, nên tính chẵn lẻ của số mặt ngửa là một bất biến. Nó chia các trạng thái thành hai nhóm bốn trạng thái, và hình vẽ cho thấy bên trong mỗi nhóm mọi trạng thái đều đạt tới được mọi trạng thái khác.

::: figure fig:ivt-state-graph {fig=d11-ivt-state-graph}
Đồ thị trạng thái của ba đồng xu khi một nước đi lật hai đồng trong số đó. Mỗi trạng thái có ba láng giềng. Đồ thị tách thành hai thành phần, các trạng thái có số mặt ngửa chẵn (bên trái) và các trạng thái có số mặt ngửa lẻ (bên phải).
:::

## Cách tìm một bất biến

Không có quy tắc nào sinh ra một bất biến, nhưng có những chỗ tốt để tìm. Viết ra bằng ký hiệu xem một nước đi làm gì với trạng thái, và hỏi nó không làm thay đổi điều gì. Các ứng viên của chương này là như sau.

- Một tổng hay một số đếm, lấy theo môđun 2: Mục 2.
- Một tổng, một số đếm hay một tổng có trọng số, lấy theo môđun một số $n$ nào đó: Mục 3.
- Một tổng bình phương, một tích hay một biểu thức đối xứng khác của các số trong trạng thái: Mục 4.
- Tính chẵn lẻ của một hoán vị: Mục 5.

Thường thì ứng viên đầu tiên thất bại, và cách nó thất bại chỉ tới ứng viên tiếp theo. Trên tấm bảng, bản thân tổng thay đổi, nhưng chỉ thay đổi những lượng chẵn, và điều đó dẫn tới tổng theo môđun 2.

Một bất biến chỉ có thể chứng minh rằng một điều gì đó không thể xảy ra. Nó không bao giờ chứng minh rằng một điều gì đó có thể xảy ra: hai trạng thái có cùng giá trị vẫn có thể nằm trong các thành phần khác nhau. Mục 6 quay lại vấn đề này.

::: check chk:ivt-what-stays
1. Trên bảng $1, 2, \dots, 10$, cho một nước đi xóa $a$ và $b$ và viết $a + b$ thay vào. Số cuối cùng là gì, và vì sao?
2. Vẽ đồ thị trạng thái của hai đồng xu khi một nước đi lật một đồng xu. Sau đó vẽ nó khi một nước đi lật cả hai đồng xu. Mỗi đồ thị có bao nhiêu thành phần?
3. Quay lại các nước đi $a, b \mapsto \lvert a - b \rvert$. Chứng minh rằng số lớn nhất trên bảng không bao giờ tăng. Điều này cho biết gì về số cuối cùng?
:::
