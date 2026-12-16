---
title: "Trọng số và thế năng"
source: content/D11-olympiad-combinatorics/03-monovariants/03-mono-weights.md
source_hash: "0cad5c5c"
translator: agent
reviewed_by: ""
---

Một đơn biến cũng có thể chứng minh rằng một trạng thái không thể đạt tới. Nếu $f$ không bao giờ tăng, và $f$ lúc đầu nhỏ hơn tại đích, không có dãy nước đi nào tới được đó. Đây là phép thử của @prop:ivt-unreachable với một bất đẳng thức thay cho một đẳng thức. Ứng dụng nổi tiếng nhất của nó là một câu đố mà J. H. Conway tìm ra năm 1961.

## Những người lính của Conway

Vẽ một đường nằm ngang cắt ngang một bàn cờ vô hạn gồm các ô vuông. Những người lính đứng trên một số ô bên dưới đường đó, nhiều nhất một người trên mỗi ô, và tổng cộng có hữu hạn người. Một người lính di chuyển như trong trò chơi nhảy quân một người (peg solitaire): nó nhảy qua một người lính trên một ô kề bên, bên trái, bên phải, bên trên hoặc bên dưới, và đáp xuống ô trống ở phía bên kia. Người lính bị nhảy qua rời khỏi bàn cờ. Mục tiêu là đưa một người lính lên càng cao phía trên đường đó càng tốt.

Gọi hàng đầu tiên phía trên đường là hàng 1, hàng tiếp theo là hàng 2, và cứ thế. Hai người lính đạt tới hàng 1: một người đứng dưới người kia, và người ở dưới nhảy lên qua người ở trên. Bốn người lính đạt tới hàng 2, tám người đạt tới hàng 3, và hai mươi người đạt tới hàng 4 [@berlekamp2004, Chapter 23]. Các số đếm này là nhỏ nhất có thể. Không đội quân nào, dù lớn tới đâu, đạt tới hàng 5.

::: proposition prop:mono-conway (Những người lính của Conway)
Không tập hữu hạn nào gồm những người lính bên dưới đường có thể đưa một người lính lên hàng 5.
:::

Kế hoạch là gán cho mỗi ô một trọng số, sao cho tổng trọng số của các ô có lính không bao giờ tăng, rồi chỉ ra rằng đội quân bắt đầu với quá ít trọng số.

## Trọng số của một ô

Cố định một ô đích $T$ ở hàng 5. Với một ô $Q$, cho $d(Q)$ là số bước từ $Q$ tới $T$, mỗi bước di chuyển một ô sang trái, sang phải, lên hoặc xuống. Vậy $d(Q)$ là khoảng cách theo chiều ngang cộng với khoảng cách theo chiều dọc. Chọn một số $x$ với $0 < x < 1$, và cho ô $Q$ trọng số $x^{d(Q)}$. Ô đích có trọng số $x^0 = 1$, và các ô ở xa $T$ có trọng số nhỏ. @fig:mono-conway cho thấy các khoảng cách gần $T$.

::: figure fig:mono-conway {fig=d11-mono-conway}
Những người lính của Conway. Những người lính lấp đầy các ô được tô màu bên dưới đường đậm, và ô đích $T$ nằm ở hàng 5. Mỗi ô ghi khoảng cách $d$ của nó tới $T$, và trọng số của nó là $x^d$ với $x = (\sqrt5 - 1)/2$. Các ô ngay dưới đường có $d \ge 5$.
:::

Cho $W$ là tổng trọng số của các ô có một người lính. Một cú nhảy di chuyển một người lính hai ô theo một đường thẳng và loại bỏ người lính ở giữa. Dọc theo một đường, khoảng cách tới $T$ thay đổi 1 ở mỗi ô, nên một cú nhảy có một trong ba dạng, theo khoảng cách của ba ô liên quan.

- Hướng về $T$: người nhảy ở khoảng cách $d$, người lính bị nhảy qua ở $d - 1$, và nó đáp xuống ở $d - 2$. Trọng số $x^d + x^{d-1}$ rời đi và $x^{d-2}$ tới.
- Ra xa $T$: các khoảng cách là $d$, $d + 1$ và $d + 2$. Trọng số $x^d + x^{d+1}$ rời đi và $x^{d+2}$ tới.
- Băng qua cột hoặc hàng của $T$: các khoảng cách là $d$, $d - 1$ và $d$. Trọng số $x^d + x^{d-1}$ rời đi và $x^d$ tới, nên $W$ giảm $x^{d-1}$.

Ta muốn $W$ không bao giờ tăng. Một cú nhảy hướng về $T$ là cú nguy hiểm, vì nó đưa một người lính lại gần hơn. Chọn $x$ sao cho cú nhảy đó giữ nguyên $W$: $x^{d-2} = x^d + x^{d-1}$, tức là
$$ x^2 + x = 1 . $$
Nghiệm dương là $x = (\sqrt5 - 1)/2 \approx 0.618$. Đây là $1/\varphi = \varphi - 1$, trong đó $\varphi = (1 + \sqrt5)/2$ là [[golden-ratio|tỉ số vàng]] của D1. Với $x$ này, một cú nhảy ra xa $T$ thay đổi $W$ một lượng $x^{d+2} - x^d - x^{d+1} = x^{d+2} - x^{d-1} < 0$, vì $x^d + x^{d+1} = x^{d-1}(x + x^2) = x^{d-1}$. Vậy không cú nhảy nào làm tăng $W$, và $W$ là một đơn biến.

## Trọng số của nửa mặt phẳng

Nếu một người lính đạt tới $T$, thì $W \ge 1$ tại thời điểm đó, vì ô $T$ có trọng số 1. Vậy lúc đầu $W \ge 1$. Bây giờ ta chỉ ra rằng lúc đầu $W < 1$, với mọi đội quân hữu hạn.

Cộng trọng số của mọi ô bên dưới đường. Lấy cột của $T$ làm cột 0. Trong hàng trên cùng bên dưới đường, ô ở cột 0 có khoảng cách 5, và ô ở cột $c$ có khoảng cách $5 + \lvert c \rvert$. Hàng đó có trọng số
$$ x^5 \left(1 + 2x + 2x^2 + 2x^3 + \cdots\right) = x^5 \left(1 + \frac{2x}{1 - x}\right) = x^5 \cdot \frac{1 + x}{1 - x} , $$
theo tổng của một chuỗi hình học. Mỗi hàng thấp hơn cộng 1 vào mọi khoảng cách, nên nó có trọng số bằng $x$ lần trọng số của hàng phía trên. Toàn bộ nửa mặt phẳng bên dưới đường có trọng số
$$ x^5 \cdot \frac{1 + x}{1 - x} \cdot \left(1 + x + x^2 + \cdots\right) = \frac{x^5 (1 + x)}{(1 - x)^2} . $$
Bây giờ dùng $x^2 + x = 1$ hai lần: $1 - x = x^2$, và $x(1 + x) = 1$, nên $1 + x = 1/x$. Trọng số của nửa mặt phẳng là
$$ \frac{x^5 \cdot x^{-1}}{x^4} = 1 . $$

::: proof
(Của @prop:mono-conway.) Một đội quân hữu hạn chỉ lấp đầy hữu hạn ô của nửa mặt phẳng, và các ô trống có trọng số dương. Vậy trọng số $W_0$ của nó nhỏ hơn 1, trọng số của toàn bộ nửa mặt phẳng. Một cú nhảy không bao giờ làm tăng $W$, nên $W \le W_0 < 1$ tại mọi thời điểm. Một người lính trên $T$ sẽ cho $W \ge 1$. Vậy không người lính nào đạt tới $T$. Mọi ô của hàng 5 đều có thể là đích, nên không người lính nào đạt tới hàng 5.
:::

Lập luận dừng ở hàng 5 là có lý do. Với một đích ở hàng 4, nửa mặt phẳng có trọng số $1/x > 1$, và chứng minh không còn đúng, như nó phải vậy, vì hai mươi người lính đạt tới được hàng 4. Ngay cả một đội quân vô hạn lấp đầy toàn bộ nửa mặt phẳng cũng có trọng số đúng bằng 1, và nó vẫn không thể đạt tới hàng 5 sau hữu hạn cú nhảy. Khi một người lính đứng trên $T$, những người lính còn lại trên bàn cờ cũng mang một trọng số dương, nên $W$ sẽ lớn hơn 1.

## Trọng số và thế năng

Trọng số $W$ là một tổng trên những người lính của một giá trị chỉ phụ thuộc vào ô. Một đơn biến như vậy thường được gọi là một thế năng, theo sự tương tự với thế năng trong vật lý. Khuôn mẫu này thường gặp trong các bài toán về các quân trên một bàn cờ. Gán cho mỗi ô một trọng số, viết ra lượng thay đổi của tổng cho mỗi loại nước đi, và chọn các trọng số sao cho không nước đi nào làm tăng tổng. Các trọng số tốt nhất làm cho nước đi nguy hiểm nhất giữ nguyên tổng. Ở đây nước đi đó là cú nhảy hướng về đích, và lựa chọn đó cho tỉ số vàng.

::: check chk:mono-weights
1. Chỉ ra rằng hai người lính đạt tới hàng 1, và bốn người lính đạt tới hàng 2. Vẽ những người lính và các cú nhảy.
2. Tính trọng số của nửa mặt phẳng khi đích ở hàng 1. Chứng minh của @prop:mono-conway có loại trừ được hàng 1 không?
3. Một người lính nhảy dọc theo hàng của $T$, từ khoảng cách 2 qua khoảng cách 1 tới khoảng cách 0. Kiểm tra lượng thay đổi của $W$ với $x^2 + x = 1$.
:::
