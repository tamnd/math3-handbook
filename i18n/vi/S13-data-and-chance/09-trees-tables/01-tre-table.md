---
title: Bảng kết quả
source: content/S13-data-and-chance/09-trees-tables/01-tre-table.md
source_hash: "13a48b9d"
translator: agent
reviewed_by: ""
---

Ở Chương 7, ta đã liệt kê 36 cặp của hai con xúc xắc trong một bảng. Cùng ý tưởng đó dùng được cho hai giai đoạn bất kỳ: một đồng xu và một con xúc xắc, hai vòng quay, hoặc hai quả phạt đền.

## Hai giai đoạn trong một bảng

::: definition def:tre-table (Phép thử hai giai đoạn và bảng kết quả) {lean="none: the school names for an experiment whose outcomes are pairs, and the grid that lists the pairs"}
Một phép thử được thực hiện qua hai bước, một giai đoạn thứ nhất rồi một giai đoạn thứ hai, là một **phép thử hai giai đoạn**. Các kết quả của nó là các cặp: kết quả của giai đoạn thứ nhất và kết quả của giai đoạn thứ hai. Một **bảng kết quả** liệt kê các cặp này, với các kết quả của giai đoạn thứ nhất ghi dọc bên trái, các kết quả của giai đoạn thứ hai ghi ngang phía trên, và một cặp trong mỗi ô.
:::

Khi mỗi giai đoạn có các kết quả đồng khả năng, và giai đoạn thứ nhất không làm thay đổi giai đoạn thứ hai, các ô của bảng là các kết quả đồng khả năng. Điều này đúng với hai con xúc xắc, với một đồng xu và một con xúc xắc, và với hai vòng quay. Các thực nghiệm, như ở Chương 8, đều phù hợp với điều đó.

@fig:tre-coin-die cho thấy bảng của một đồng xu và một con xúc xắc.

::: figure fig:tre-coin-die {fig=s13-tre-coin-die width=0.8}
Bảng của một đồng xu và một con xúc xắc: 2 hàng và 6 cột, nên có 12 kết quả. Các ô được tô màu H2, H4 và H6 tạo thành biến cố “mặt ngửa và một số chẵn”.
:::

::: example ex:tre-coin-die (Một đồng xu và một con xúc xắc)
12 ô là đồng khả năng. Biến cố “mặt ngửa và một số chẵn” có 3 ô, nên xác suất của nó là $\tfrac{3}{12} = \tfrac{1}{4}$. Biến cố “mặt sấp hoặc số 6” có 6 ô của hàng T và ô H6, nên xác suất của nó là $\tfrac{7}{12}$.
:::

::: example ex:tre-two-colours (Một phản ví dụ: một bảng các màu)
Một túi có 2 thẻ đỏ và 1 thẻ xanh lam. Leo lấy một thẻ, bỏ lại vào túi, rồi lấy thẻ thứ hai. Bạn ấy vẽ một bảng với các hàng R và B và các cột R và B, và cho mỗi ô trong 4 ô của bảng xác suất $\tfrac{1}{4}$. Nhưng màu đỏ và màu xanh lam không đồng khả năng ở mỗi giai đoạn. Bảng phải liệt kê các thẻ, $\text{R}_1$, $\text{R}_2$ và B, và khi đó nó có $3 \times 3 = 9$ ô đồng khả năng.
:::

## Một tính đối xứng của hai con xúc xắc

Trong biểu đồ cột của tổng hai con xúc xắc ở Chương 7, các cột đi lên từ 2 đến 7 rồi đi xuống từ 7 đến 12, như trong gương. Bảng giải thích vì sao.

::: proposition prop:tre-mirror (Các tổng $s$ và $14 - s$)
Với hai con xúc xắc, các tổng $s$ và $14 - s$ có cùng xác suất.
:::

::: proof
Lật úp mỗi con xúc xắc. Trên một con xúc xắc tiêu chuẩn, hai mặt đối diện cộng lại bằng 7. Mặt trên $a$ chuyển xuống dưới, và mặt đối diện $7 - a$ lên trên. Vậy cặp $(a, b)$ chuyển thành cặp $(7 - a, 7 - b)$, có tổng $14 - (a + b)$. Mỗi ô có tổng $s$ chuyển thành một ô có tổng $14 - s$, và lật lại một lần nữa thì đưa nó trở về. Vậy hai tổng có cùng số ô, và cùng xác suất.
:::

Vậy 2 và 12 có cùng xác suất, $\tfrac{1}{36}$, và 5 và 9 cũng vậy, với $\tfrac{4}{36}$.

::: example ex:tre-spinners (Tích của hai vòng quay)
Vòng quay 1 có ba phần bằng nhau với các số 1, 2 và 3. Vòng quay 2 có bốn phần bằng nhau với các số 1, 2, 3 và 4. Mai quay cả hai và nhân hai số với nhau. Tìm xác suất để tích là số chẵn.

Bước 1. Vẽ bảng có 3 hàng và 4 cột. Nó có 12 ô đồng khả năng.

Bước 2. Điền các tích. Hàng 1 chứa 1, 2, 3, 4; hàng 2 chứa 2, 4, 6, 8; hàng 3 chứa 3, 6, 9, 12.

Bước 3. Đếm các tích chẵn: 2 ở hàng 1, 4 ở hàng 2 và 2 ở hàng 3, nên có 8 ô.

Bước 4. Xác suất là $\tfrac{8}{12} = \tfrac{2}{3}$. Kiểm tra bằng “không chẵn”: 4 tích lẻ 1, 3, 3 và 9 cho $1 - \tfrac{4}{12} = \tfrac{2}{3}$.
:::

::: pitfall pit:tre-order (Các cặp (1, 2) và (2, 1) là hai kết quả)
Leo muốn tìm xác suất của “một số 1 và một số 2” với hai con xúc xắc. Bạn ấy đếm một ô, và được $\tfrac{1}{36}$. Nhưng con xúc xắc thứ nhất có thể ra 1 và con thứ hai ra 2, hoặc ngược lại. Đây là hai ô khác nhau, nên xác suất là $\tfrac{2}{36} = \tfrac{1}{18}$. Hãy sơn đỏ một con xúc xắc, và sẽ dễ phân biệt hai kết quả này.
:::

::: check chk:tre-table
1. Vẽ bảng của hai đồng xu. Tìm xác suất được một mặt ngửa và một mặt sấp.
2. Dùng @fig:tre-coin-die. Tìm xác suất được mặt sấp và một số lớn hơn 4.
3. Với hai con xúc xắc, tìm xác suất được tổng 10. Tổng nào khác có cùng xác suất?
4. Hai vòng quay, mỗi vòng có các số 1, 2 và 3 trên các phần bằng nhau. Tìm xác suất để hai số bằng nhau.
:::
