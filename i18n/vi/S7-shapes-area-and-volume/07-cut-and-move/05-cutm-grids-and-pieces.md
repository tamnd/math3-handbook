---
title: Hình trên giấy kẻ ô vuông và hình ghép từ các mảnh
source: content/S7-shapes-area-and-volume/07-cut-and-move/05-cutm-grids-and-pieces.md
source_hash: "f42eff00"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có quy tắc cho bốn hình: hình chữ nhật, hình bình hành, hình tam giác và hình thang. Trong mục này, bạn dùng chúng cho những hình khác. Bạn cắt một hình thành các mảnh mà bạn biết diện tích, hoặc bạn đặt một hình chữ nhật bao quanh nó và bớt đi các mảnh.

## Đặt một hình chữ nhật bao quanh

Trên giấy kẻ ô vuông, một hình có các đỉnh nằm trên các góc của ô vuông thì dễ đo, nếu các cạnh của nó chạy dọc theo các đường kẻ. Nhưng hình tam giác ở @fig:cutm-grid-surround (a) không có cạnh nào chạy dọc theo các đường kẻ, nên đáy và chiều cao của nó khó đo. Đây là một mẹo. Vẽ hình chữ nhật nhỏ nhất bao quanh hình, với các cạnh chạy dọc theo các đường kẻ. Ở đây nó là một hình vuông 4 nhân 4, nên nó có 16 ô vuông.

::: figure fig:cutm-grid-surround {fig=s7-cutm-grid-surround width=0.9}
Đặt một hình chữ nhật bao quanh hình và bớt đi các góc. (a) Một hình tam giác: $16 - 2 - 2 - 4.5 = 7.5$ ô vuông. (b) Một tứ giác: $20 - 2 - 1.5 - 2 - 1.5 = 13$ ô vuông.
:::

Giữa hình tam giác và hình vuông có ba tam giác vuông màu nhạt. Các cạnh của chúng chạy dọc theo các đường kẻ, nên đáy và chiều cao của chúng dễ đếm. Hình ở dưới có đáy 4 và chiều cao 1, nên nó là $4 \times 1 \div 2 = 2$ ô vuông. Hình bên phải là $1 \times 4 \div 2 = 2$ ô vuông, và hình ở trên bên trái là $3 \times 3 \div 2 = 4.5$ ô vuông. Cộng lại chúng là 8.5 ô vuông. Vậy hình tam giác là $16 - 8.5 = 7.5$ ô vuông.

Ở (b), hình chữ nhật bao quanh hình là 5 nhân 4, nên có 20 ô vuông. Bốn hình tam giác ở các góc là 2, 1.5, 2 và 1.5 ô vuông, cộng lại là 7 ô vuông. Hình có $20 - 7 = 13$ ô vuông.

::: example ex:cutm-grid-check (Kiểm tra bằng một quy tắc)
Ở (b), mỗi cạnh của hình đi ngang 4 ô và lên 1 ô, hoặc ngang 1 ô và lên 3 ô. Nó là một hình bình hành, vì các cạnh đối diện đi theo cùng một hướng (Chương 1). Nhưng đáy và chiều cao của nó không chạy dọc theo các đường kẻ, nên quy tắc đáy nhân chiều cao khó dùng. Hình chữ nhật bao quanh nó cho diện tích mà không cần đo gì cả.
:::

## Cắt thành các mảnh

Nhiều hình được ghép từ các hình chữ nhật, hình tam giác và hình thang. Hãy tìm diện tích của mỗi mảnh rồi cộng chúng lại, như bạn đã làm với các hình chữ nhật ở Chương 6. Hãy nhìn @fig:cutm-composite (a). Nó cho thấy bức tường đầu hồi của một nhà kho. Đó là một hình chữ nhật rộng 6 m và cao 3 m, với một hình tam giác cao 2 m ở trên. Có một cánh cửa rộng 1 m và cao 2 m.

::: figure fig:cutm-composite {fig=s7-cutm-composite width=0.95}
(a) Bức tường đầu hồi của một nhà kho có một cánh cửa. (b) Một thửa ruộng ABCD, được lối đi AC cắt thành hai hình tam giác.
:::

::: example ex:cutm-wall (Sơn cho bức tường)
Hình chữ nhật có diện tích $6 \times 3 = 18\ \text{m}^2$. Hình tam giác có đáy 6 m và chiều cao 2 m, nên diện tích của nó là $6 \times 2 \div 2 = 6\ \text{m}^2$. Bức tường có diện tích $18 + 6 = 24\ \text{m}^2$. Ta không sơn cánh cửa, nên hãy bớt nó đi: $24 - 1 \times 2 = 22\ \text{m}^2$. Một thùng sơn phủ được $5\ \text{m}^2$, nên ta cần 5 thùng: 4 thùng chỉ phủ được $20\ \text{m}^2$.
:::

Một thửa ruộng có bốn cạnh thẳng thường không phải là hình bình hành hay hình thang. Khi đó hãy cắt nó theo một đường chéo thành hai hình tam giác. Ở @fig:cutm-composite (b), một lối đi AC chạy ngang qua thửa ruộng ABCD. Nó dài 10 m. Chiều cao từ B xuống lối đi là 4 m, và chiều cao từ D xuống lối đi là 3 m. Cả hai hình tam giác đều có đáy là AC. Vậy thửa ruộng có diện tích $10 \times 4 \div 2 + 10 \times 3 \div 2 = 20 + 15 = 35\ \text{m}^2$. Những người đo đạc đất đai đo đất theo cách này: họ cắt nó thành các hình tam giác và đo một đáy và một chiều cao cho mỗi hình.

::: pitfall pit:cutm-pieces (Các mảnh phải khít nhau, không hở và không chồng lên nhau)
Khi bạn cắt một hình thành các mảnh, các mảnh phải phủ kín cả hình. Không có hai mảnh nào được chồng lên nhau. Hãy vẽ các đường cắt lên hình, và tô màu mỗi mảnh một lần. Nếu một mảnh được tô hai lần, bạn đếm diện tích của nó hai lần.
:::

## Trò chơi: Sáu ô vuông

Một trò chơi cho hai người, với giấy chấm điểm và mỗi người một cây bút chì. Hai người lần lượt chơi. Ở mỗi lượt, một người vẽ một hình có diện tích đúng 6 ô vuông, với các đỉnh nằm trên các chấm. Người kia kiểm tra diện tích. Một hình chỉ được tính nếu nó mới: nó không được trùng khít với một hình trước đó sau khi quay hay lật. Người nào không vẽ được hình mới, hoặc vẽ sai diện tích, thì thua. @fig:cutm-game cho thấy bốn lượt đầu của một ván chơi giữa Lan và Ben.

::: figure fig:cutm-game {fig=s7-cutm-game width=0.95}
Bốn lượt đầu của trò chơi: một hình chữ nhật, một hình bình hành, một hình tam giác và một hình thang, mỗi hình có diện tích 6 ô vuông.
:::

Sau vài ván, hãy trao đổi về trò chơi. Bạn vẽ được bao nhiêu hình chữ nhật có diện tích 6? Bao nhiêu hình tam giác có đáy 4 và diện tích 6? Loại hình nào hết trước?

::: check chk:cutm-grids
1. Vẽ hình tam giác có các đỉnh (0, 0), (5, 1) và (2, 4) trên giấy kẻ ô vuông. Đặt một hình chữ nhật bao quanh nó và tìm diện tích của nó.
2. Một hình gồm một hình vuông 4 m nhân 4 m với một hình tam giác ở trên. Hình tam giác có đáy 4 m và chiều cao 3 m. Tìm diện tích của hình.
3. Ở @fig:cutm-composite (b), người nông dân dựng một hàng rào dọc theo lối đi AC. Một bên hàng rào được gieo hạt cỏ, và bên kia được trồng lúa mì. Bên nào có diện tích lớn hơn, và lớn hơn bao nhiêu?
:::
