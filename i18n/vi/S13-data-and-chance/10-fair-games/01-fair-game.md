---
title: Trò chơi công bằng
source: content/S13-data-and-chance/10-fair-games/01-fair-game.md
source_hash: "9ad381ab"
translator: agent
reviewed_by: ""
---

Mai và Leo tung hai đồng xu. Mai được một điểm khi hai đồng xu ra cùng một mặt, và Leo được một điểm khi chúng ra hai mặt khác nhau. Leo không vui. Bạn ấy thấy ba kết quả, hai mặt ngửa, hai mặt sấp và mỗi loại một mặt, và hai trong số đó có lợi cho Mai. Trò chơi có công bằng với Leo không?

## Cơ hội thắng bằng nhau

::: definition def:fair-game (Trò chơi công bằng) {lean="none: the school name for a game in which the players have equal probabilities of winning"}
Một **trò chơi công bằng** là một trò chơi trong đó mọi người chơi có cùng xác suất thắng. Một trò chơi không có tính chất này được gọi là không công bằng.
:::

Một ván cũng có thể kết thúc với kết quả hòa, khi không ai thắng. Định nghĩa chỉ so sánh các xác suất thắng.

Bảng của hai đồng xu có bốn kết quả đồng khả năng: HH, HT, TH và TT. Mai thắng với HH và TT, còn Leo thắng với HT và TH. Mỗi người chơi thắng với xác suất $\tfrac{2}{4} = \tfrac{1}{2}$, nên trò chơi là công bằng. Ba kết quả của Leo không đồng khả năng, vì “mỗi loại một mặt” chứa hai kết quả.

::: proposition prop:fair-half (Hai người chơi và một người thắng)
Giả sử mỗi ván của hai người chơi có đúng một người thắng. Khi đó trò chơi là công bằng khi và chỉ khi mỗi người chơi thắng với xác suất $\tfrac{1}{2}$.
:::

::: proof
Leo thắng khi và chỉ khi Mai không thắng, nên “Leo thắng” là biến cố đối của “Mai thắng”. Theo @sec:prb-not, $P(\text{Leo thắng}) = 1 - P(\text{Mai thắng})$. Nếu trò chơi là công bằng, hai xác suất bằng nhau; gọi chúng là $p$. Khi đó $p = 1 - p$, nên $2 \times p = 1$ và $p = \tfrac{1}{2}$. Ngược lại, nếu Mai thắng với xác suất $\tfrac{1}{2}$, thì Leo thắng với xác suất $1 - \tfrac{1}{2} = \tfrac{1}{2}$, và trò chơi là công bằng.
:::

::: example ex:fair-sum (Một ví dụ: tổng chẵn và tổng lẻ)
Gieo hai con xúc xắc. Mai thắng khi tổng là số chẵn, và Leo thắng khi tổng là số lẻ. Trong mỗi hàng của bảng hai con xúc xắc, con xúc xắc thứ hai chạy từ 1 đến 6, nên các tổng lần lượt chẵn rồi lẻ xen kẽ. Mỗi hàng có 3 tổng chẵn và 3 tổng lẻ. Vậy 18 trong 36 cặp cho tổng chẵn, và Mai thắng với xác suất $\tfrac{18}{36} = \tfrac{1}{2}$. Theo @prop:fair-half, trò chơi là công bằng.
:::

::: example ex:fair-product (Một phản ví dụ: tích chẵn và tích lẻ)
Bây giờ Mai thắng khi tích của hai con xúc xắc là số chẵn, và Leo thắng khi tích là số lẻ. Một tích là số lẻ chỉ khi cả hai số đều lẻ. Theo quy tắc nhân, có $3 \times 3 = 9$ cặp như vậy, nên 27 cặp cho tích chẵn, như @fig:fair-opening cho thấy. Mai thắng với xác suất $\tfrac{27}{36} = \tfrac{3}{4}$, và Leo với xác suất $\tfrac{1}{4}$. Trò chơi không công bằng.
:::

## Trò chơi có kết quả hòa

Mai và Leo tìm một trò chơi công bằng với hai vòng quay của @fig:fair-spin-sums. Mỗi vòng quay có bốn phần bằng nhau với các số từ 1 đến 4.

::: figure fig:fair-spin-sums {fig=s13-fair-spin-sums width=0.9}
Hai vòng quay có bốn phần bằng nhau, và bảng của 16 tổng. Mai thắng với tổng từ 6 trở lên (tô màu), và Leo thắng với tổng từ 4 trở xuống (để trắng). Tổng 5 là hòa (khoanh tròn).
:::

::: example ex:fair-spinners (Một trò chơi có kết quả hòa)
Mỗi người chơi quay một vòng quay, và họ cộng hai số với nhau. Mai thắng với tổng từ 6 trở lên, Leo thắng với tổng từ 4 trở xuống, và tổng 5 là hòa. Trò chơi có công bằng không?

Bước 1. Theo quy tắc nhân, bảng kết quả có $4 \times 4 = 16$ cặp đồng khả năng.

Bước 2. Đếm các ô của mỗi người chơi. Các tổng 6, 7 và 8 chiếm $3 + 2 + 1 = 6$ ô, và các tổng 2, 3 và 4 chiếm $1 + 2 + 3 = 6$ ô. Tổng 5 chiếm 4 ô còn lại.

Bước 3. Mai và Leo mỗi người thắng với xác suất $\tfrac{6}{16} = \tfrac{3}{8}$, nên trò chơi là công bằng. Kết quả hòa xảy ra với xác suất $\tfrac{4}{16} = \tfrac{1}{4}$.
:::

Ở đây mỗi người chơi thắng với xác suất $\tfrac{3}{8}$, không phải $\tfrac{1}{2}$. @prop:fair-half không áp dụng được, vì một ván có thể kết thúc mà không có người thắng. Nếu kết quả hòa được tính là Leo thắng, bạn ấy sẽ thắng với xác suất $\tfrac{10}{16}$ và trò chơi sẽ không công bằng.

::: pitfall pit:fair-kinds (Các loại kết quả không phải là các kết quả)
Leo đã đếm ba loại kết quả cho hai đồng xu, và Mai đã đếm hai loại tích. Các loại kết quả không phải lúc nào cũng đồng khả năng. Để quyết định một trò chơi có công bằng hay không, hãy liệt kê các kết quả đồng khả năng trong một bảng hoặc một sơ đồ cây, và đếm các kết quả của mỗi người chơi.
:::

::: check chk:fair-game
1. Mai và Leo gieo một con xúc xắc. Mai thắng với 1, 2 hoặc 3, và Leo với 4, 5 hoặc 6. Trò chơi có công bằng không?
2. Mai và Leo gieo một con xúc xắc. Mai thắng với 1 hoặc 2, Leo thắng với 6, và các số còn lại là hòa. Trò chơi có công bằng không?
3. Tung ba đồng xu. Mai thắng khi có nhiều mặt ngửa hơn mặt sấp, và Leo khi có nhiều mặt sấp hơn mặt ngửa. Trò chơi có công bằng không?
4. Gieo hai con xúc xắc. Mai thắng khi chúng ra cùng một số, và Leo khi chúng ra hai số khác nhau. Tìm xác suất để Mai thắng. Trò chơi có công bằng không?
:::
