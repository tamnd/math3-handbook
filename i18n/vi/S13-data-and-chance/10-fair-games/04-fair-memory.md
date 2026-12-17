---
title: Đồng xu không có trí nhớ
source: content/S13-data-and-chance/10-fair-games/04-fair-memory.md
source_hash: "e5c2de66"
translator: agent
reviewed_by: ""
---

Leo tung một đồng xu năm lần và được năm mặt ngửa. Bạn ấy đặt cược vào mặt sấp cho lần tung tiếp theo, vì bạn ấy nghĩ rằng đã đến lượt mặt sấp. Ở @sec:frq-settle, ta đã thấy từ các thực nghiệm rằng lập luận này sai. Bây giờ ta có thể chứng minh điều đó bằng quy tắc nhân.

## Lần tung tiếp theo

::: proposition prop:fair-memory (Lần tung tiếp theo)
Tung một đồng xu cân đối $n + 1$ lần, và gọi L là một danh sách bất kỳ gồm $n$ kết quả. Khi đó các kết quả “L, rồi một mặt ngửa” và “L, rồi một mặt sấp” mỗi kết quả có xác suất $\tfrac{1}{2^{n + 1}}$.
:::

::: proof
Theo quy tắc nhân, $n + 1$ lần tung có $2 \times 2 \times \ldots \times 2 = 2^{n + 1}$ kết quả, và chúng đồng khả năng. Mỗi danh sách gồm $n + 1$ kết quả là đúng một trong các kết quả này. Vậy “L, rồi một mặt ngửa” và “L, rồi một mặt sấp” mỗi kết quả có xác suất $\tfrac{1}{2^{n + 1}}$.
:::

Với Leo, $n = 5$ và L là HHHHH. Các kết quả HHHHHH và HHHHHT đều có xác suất $\tfrac{1}{64}$. Hãy nghĩ về nhiều bộ sáu lần tung. Về lâu dài, các bộ bắt đầu bằng năm mặt ngửa kết thúc bằng mặt ngửa thường như kết thúc bằng mặt sấp. Đồng xu không nhớ năm mặt ngửa. Mỗi lần tung cho mặt ngửa với xác suất $\tfrac{1}{2}$, bất kể trước đó là gì. Vậy cược của Leo vào mặt sấp tốt ngang với một cược vào mặt ngửa, và không tốt hơn. Điều tương tự cũng đúng với con xúc xắc và vòng quay.

::: example ex:fair-lists (Một ví dụ: hai danh sách sáu kết quả)
Mai nghĩ rằng HTTHTH có khả năng xảy ra hơn HHHHHH, vì nó trông lẫn lộn. Nhưng mỗi danh sách là một trong 64 kết quả đồng khả năng, nên mỗi danh sách có xác suất $\tfrac{1}{64}$. Nói chung, một danh sách lẫn lộn có khả năng xảy ra hơn sáu mặt ngửa, vì có nhiều danh sách lẫn lộn và chỉ có một danh sách sáu mặt ngửa.
:::

::: example ex:fair-bag-memory (Một phản ví dụ: cái túi có nhớ)
Một túi có 2 thẻ đỏ và 2 thẻ xanh lam. Mai lấy các thẻ không hoàn lại. Sau hai thẻ đỏ, thẻ tiếp theo chắc chắn là xanh lam. Ở đây các kết quả trước làm thay đổi xác suất tiếp theo, vì chúng làm thay đổi những gì có trong túi. Một đồng xu vẫn giữ nguyên sau mỗi lần tung.
:::

## Chuỗi kết quả liên tiếp

::: definition def:fair-streak (Chuỗi kết quả liên tiếp) {lean="none: the school name for a maximal block of equal consecutive terms in a finite sequence"}
Trong một danh sách kết quả, một **chuỗi kết quả liên tiếp** là một khối các kết quả giống nhau nằm cạnh nhau, với một kết quả khác hoặc đầu mút của danh sách ở mỗi bên. Độ dài của chuỗi là số kết quả trong nó.
:::

Danh sách HHTHHHT có các chuỗi HH, T, HHH và T, với các độ dài 2, 1, 3 và 1. Một lần đổi là một vị trí mà ở đó một kết quả khác với kết quả ngay trước nó. Danh sách này có 3 lần đổi và $3 + 1 = 4$ chuỗi.

::: proposition prop:fair-change (Một lần đổi ở mỗi vị trí)
Trong các lần tung một đồng xu cân đối, hai lần tung cạnh nhau khác nhau với xác suất $\tfrac{1}{2}$.
:::

::: proof
Hai lần tung có 4 kết quả đồng khả năng: HH, HT, TH và TT. Hai lần tung khác nhau ở HT và TH, nên xác suất là $\tfrac{2}{4} = \tfrac{1}{2}$.
:::

Một danh sách 40 lần tung có 39 cặp cạnh nhau. Theo @prop:fair-change, trong một danh sách thật, khoảng một nửa số cặp đó là lần đổi, tức là khoảng 20. Những người bịa ra một danh sách lần tung thường đổi kết quả quá thường xuyên, và họ tránh các chuỗi dài. @fig:fair-streaks cho thấy một danh sách thật và một danh sách bịa ra.

::: figure fig:fair-streaks {fig=s13-fair-streaks width=0.95}
Một ô vuông tô màu là mặt ngửa và một ô vuông trắng là mặt sấp. (a) 40 lần tung thật của Mai. (b) 40 kết quả của Leo, bịa ra mà không dùng đồng xu. Các dấu ngoặc nhọn đánh dấu chuỗi dài nhất của mỗi danh sách.
:::

::: example ex:fair-fake (Danh sách nào được bịa ra?)
Cả hai danh sách của @fig:fair-streaks đều có 21 mặt ngửa và 19 mặt sấp. Danh sách nào được bịa ra?

Bước 1. Đếm số lần đổi. Danh sách của Mai có 20 lần đổi, và danh sách của Leo có 30 lần đổi.

Bước 2. So sánh với @prop:fair-change. Một danh sách thật gồm 40 lần tung có khoảng $39 \div 2 = 19.5$ lần đổi. Danh sách của Mai gần với số này, còn danh sách của Leo vượt xa nó.

Bước 3. Tìm các chuỗi dài nhất. Danh sách của Mai có một chuỗi 6 mặt sấp, còn danh sách của Leo không có chuỗi nào dài hơn 2. Trong khoảng 3 trên 4 danh sách thật gồm 40 lần tung, có một chuỗi dài từ 5 trở lên. Vậy danh sách của Leo là danh sách được bịa ra.
:::

::: pitfall pit:fair-streak-unfair (Một chuỗi kết quả liên tiếp không chứng tỏ đồng xu không cân đối)
Sau một chuỗi năm mặt ngửa, Mai nghĩ rằng đồng xu chắc hẳn không cân đối. Nhưng năm lần tung cho trước đều giống nhau với xác suất $\tfrac{2}{32} = \tfrac{1}{16}$, và một danh sách 40 lần tung có 36 vị trí mà một khối như vậy có thể bắt đầu. Các chuỗi dài thường gặp với một đồng xu cân đối. Để kiểm tra một đồng xu, hãy dùng tần số tương đối của nhiều lần tung.
:::

::: check chk:fair-memory
1. Một con xúc xắc ra số 6 ba lần liên tiếp. Tìm xác suất để lần gieo tiếp theo ra số 6.
2. Tung một đồng xu bốn lần. Kết quả nào có khả năng xảy ra hơn, HHHH hay HTHT?
3. Viết các chuỗi của danh sách TTHTTTHH. Danh sách này có bao nhiêu lần đổi?
4. Tung một đồng xu 21 lần. Bạn chờ đợi khoảng bao nhiêu lần đổi?
:::
