---
title: "Đồ thị của tỉ lệ nghịch"
source: content/S9-ratio-and-rate/11-inverse-proportion/03-inverse-graphs.md
source_hash: "0aaa88b2"
translator: agent
reviewed_by: ""
---

Ở Chương 9 đồ thị của một quan hệ tỉ lệ thuận là một đường thẳng đi qua điểm $(0, 0)$. Đồ thị của những người thợ sơn trông như thế nào? Trước hết hãy lập một bảng. Hàng rào cần 24 giờ công sơn, nên với mỗi số thợ sơn, số giờ là $24 \div$ (số thợ sơn).

| Số thợ sơn $x$ | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số giờ $y$ | 24 | 12 | 8 | 6 | 4 | 3 | 2 | 1 |

Mỗi cột là một điểm $(x, y)$ trên một lưới: số thợ sơn trên trục ngang và số giờ trên trục đứng. @fig:ivp-graph cho thấy tám điểm.

::: figure fig:ivp-graph {fig=s9-ivp-graph width=0.85}
Các điểm của bảng những người thợ sơn, với $x \times y = 24$ ở mỗi điểm. Một đường cong trơn đi qua chúng. Nó đi xuống dốc ở bên trái và thoải dần ở bên phải, và nó không chạm trục nào.
:::

## Vẽ từ một bảng

::: example ex:ivp-plot-steps (Vẽ đồ thị một quan hệ tỉ lệ nghịch)
Các đại lượng $x$ và $y$ tỉ lệ nghịch với $x \times y = 12$. Hãy vẽ đồ thị với $x$ từ 1 đến 12.

Bước 1. Chọn các giá trị của $x$ là ước của 12: 1, 2, 3, 4, 6 và 12.

Bước 2. Tìm mỗi $y$ bằng $y = 12 \div x$: 12, 6, 4, 3, 2 và 1.

Bước 3. Kiểm tra mỗi cặp: $1 \times 12$, $2 \times 6$, $3 \times 4$, $4 \times 3$, $6 \times 2$ và $12 \times 1$ đều bằng 12.

Bước 4. Vẽ các trục. Giá trị lớn nhất trên mỗi trục là 12, nên hãy chia cả hai trục từ 0 đến 12.

Bước 5. Biểu diễn sáu điểm $(1, 12)$, $(2, 6)$, $(3, 4)$, $(4, 3)$, $(6, 2)$ và $(12, 1)$.

Bước 6. Nếu các đại lượng có thể nhận các giá trị nằm giữa các điểm, hãy nối các điểm bằng một đường cong trơn. Đừng dùng thước kẻ.
:::

Ở Bước 6, hãy nghĩ về câu chuyện. Một thời gian hay một vận tốc có thể là 2.5 hay 7.2, nên đường cong có nghĩa ở giữa các điểm. Số thợ sơn phải là một số tự nhiên. Với những người thợ sơn, các điểm kể câu chuyện, còn đường cong chỉ giúp mắt nhìn.

## Các hình chữ nhật dưới đường cong

Mỗi điểm $(x, y)$ của đồ thị là một đỉnh của một hình chữ nhật có một đỉnh ở $(0, 0)$. Chiều rộng của nó là $x$ và chiều cao của nó là $y$. Vậy diện tích của nó là $x \times y$, chính là tích không đổi. @fig:ivp-rects cho thấy ba hình chữ nhật như vậy cho những người thợ sơn.

::: figure fig:ivp-rects {fig=s9-ivp-rects width=1}
Ba điểm trên đường cong $x \times y = 24$, mỗi điểm với hình chữ nhật của nó từ $(0, 0)$. (a) 2 và 12. (b) 4 và 6. (c) 8 và 3. Các hình chữ nhật có hình dạng khác nhau và cùng diện tích, 24.
:::

Đây lại là mô hình diện tích của @sec:constant-product, vẽ trên lưới. Một hình chữ nhật cao và hẹp và một hình chữ nhật rộng và dẹt có thể có cùng diện tích. Khi đỉnh di chuyển sang phải dọc theo đường cong, hình chữ nhật rộng hơn và dẹt hơn, và diện tích của nó vẫn là 24.

## Đường cong không bao giờ chạm các trục

::: proposition prop:ivp-no-axis (Đồ thị không chạm các trục)
Giả sử $x$ và $y$ tỉ lệ nghịch với tích không đổi $c$. Khi đó không có điểm nào của đồ thị nằm trên một trục, và đồ thị không phải là một đường thẳng.
:::

::: proof
Một điểm trên trục đứng có $x = 0$. Khi đó $x \times y = 0 \times y = 0$, dù $y$ là bao nhiêu. Nhưng tích phải bằng $c$, và $c$ lớn hơn 0, vì $x$ và $y$ lớn hơn 0. Vậy không có điểm nào của đồ thị có $x = 0$. Tương tự, một điểm có $y = 0$ có tích bằng 0, nên không có điểm nào của đồ thị nằm trên trục ngang.

Bây giờ hãy lấy ba điểm $(1, c)$, $(2, c \div 2)$ và $(4, c \div 4)$ của đồ thị. Từ điểm thứ nhất đến điểm thứ hai, $x$ tăng 1 và $y$ giảm $c \div 2$. Từ điểm thứ hai đến điểm thứ ba, $x$ tăng 2, gấp đôi, nên trên một đường thẳng $y$ sẽ giảm $2 \times (c \div 2) = c$. Nhưng $y$ chỉ giảm $c \div 2 - c \div 4 = c \div 4$. Vậy ba điểm không nằm trên một đường thẳng.
:::

Bạn cũng có thể thấy phần đầu trong câu chuyện. Không có thợ sơn nào thì hàng rào không bao giờ được sơn, nên không có điểm nào với $x = 0$. Và không nhóm thợ sơn nào làm xong trong 0 giờ. Khi số thợ sơn tăng, thời gian càng ngày càng nhỏ, nhưng không bao giờ bằng 0. Đường cong đến càng ngày càng gần trục ngang và không bao giờ chạm nó.

## Tỉ lệ thuận và tỉ lệ nghịch đặt cạnh nhau

@fig:ivp-two-graphs cho thấy hai loại đồ thị cạnh nhau. Bảng dưới đây cho các điểm khác nhau.

::: figure fig:ivp-two-graphs {fig=s9-ivp-two-graphs width=1}
Hai đồ thị. (a) Một quan hệ tỉ lệ thuận, $y = 2 \times x$: một đường thẳng đi qua $(0, 0)$ và đi lên. (b) Một quan hệ tỉ lệ nghịch, $y = 12 \div x$: một đường cong đi xuống và không chạm các trục.
:::

| | Tỉ lệ thuận | Tỉ lệ nghịch |
| --- | --- | --- |
| Cái không đổi | $y \div x$ | $x \times y$ |
| Khi $x$ tăng, $y$ | tăng | nhỏ đi |
| Hình dạng của đồ thị | một đường thẳng | một đường cong |
| Đi qua $(0, 0)$? | có | không, nó không bao giờ chạm một trục |

::: example ex:ivp-line-down (Một phản ví dụ: một đường thẳng đi xuống)
Lượng nước còn lại trong bể ở @fig:ivp-tank cũng giảm khi thời gian tăng. Nhưng các điểm của nó nằm trên một đường thẳng, và đường thẳng cắt cả hai trục: tại $(0, 60)$ khi vòi mở, và tại $(6, 0)$ khi bể cạn. Một đồ thị đi xuống không phải lúc nào cũng là một quan hệ tỉ lệ nghịch. Nếu các điểm nằm trên một đường thẳng, hoặc nếu đồ thị chạm một trục, thì các đại lượng không tỉ lệ nghịch.
:::

::: pitfall pit:ivp-ruler (Nối các điểm bằng thước kẻ)
Kim biểu diễn các điểm $(1, 12)$, $(2, 6)$ và $(4, 3)$ và nối $(1, 12)$ với $(4, 3)$ bằng một đường thẳng. Rồi bạn ấy đọc giá trị tại $x = 2$ từ đường thẳng của mình và được 9, không phải 6. Đồ thị của một quan hệ tỉ lệ nghịch bị cong. Giữa hai điểm xa nhau, đường cong nằm dưới đường thẳng. Hãy biểu diễn thêm điểm và vẽ một đường cong trơn.
:::

::: check chk:ivp-graphs
1. Các đại lượng $x$ và $y$ tỉ lệ nghịch với $x \times y = 36$. Hãy lập một bảng với $x = 1, 2, 3, 4, 6, 9, 12, 18$ và $36$, và biểu diễn các điểm.
2. Sam nói: “Đồ thị tỉ lệ nghịch của tôi đi qua $(0, 10)$.” Hãy giải thích vì sao điều này không thể đúng.
3. Những điểm nào sau đây nằm trên đường cong $x \times y = 18$: $(2, 9)$, $(3, 5)$, $(6, 3)$, $(9, 2)$, $(18, 0)$?
:::
