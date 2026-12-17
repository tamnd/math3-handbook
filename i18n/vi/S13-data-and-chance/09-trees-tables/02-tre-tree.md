---
title: Sơ đồ cây
source: content/S13-data-and-chance/09-trees-tables/02-tre-tree.md
source_hash: "59dd51b6"
translator: agent
reviewed_by: ""
---

Một bảng có hai cạnh, nên nó phù hợp với hai giai đoạn. Với ba giai đoạn, hoặc với một giai đoạn thứ hai phụ thuộc vào giai đoạn thứ nhất, một sơ đồ cây tốt hơn. Mai lấy hai thẻ từ một túi có hai thẻ đỏ và một thẻ xanh lam. Việc bạn ấy có bỏ thẻ thứ nhất lại vào túi hay không có quan trọng không?

## Các nhánh và các đường đi

::: definition def:tre-tree (Sơ đồ cây) {lean="none: the school name for the drawing of a staged experiment as a rooted tree whose root-to-leaf paths are the outcomes"}
Một **sơ đồ cây** của một phép thử gồm nhiều giai đoạn bắt đầu tại một điểm. Từ điểm đó, một nhánh đi tới mỗi kết quả của giai đoạn thứ nhất. Từ cuối mỗi nhánh này, một nhánh đi tới mỗi kết quả của giai đoạn thứ hai có thể theo sau nó, và cứ thế. Một đường đi từ điểm bắt đầu đến cuối một nhánh cuối cùng là một kết quả của phép thử.
:::

Ở @fig:tre-opening, sơ đồ cây của một đồng xu và một vòng quay có 2 nhánh đầu và 3 nhánh sau mỗi nhánh đầu, nên có 6 đường đi. Sơ đồ cây của hai đồng xu ở phần mở đầu có 4 đường đi. Khi một giai đoạn thứ hai phụ thuộc vào kết quả của giai đoạn thứ nhất, các nhánh sau mỗi kết quả đầu có thể khác nhau.

::: definition def:tre-replacement (Có hoàn lại và không hoàn lại) {lean="none: the school names for drawing twice from a finite set with or without returning the first item"}
Ta lấy hai vật từ một túi, lần lượt từng vật một. Ta lấy chúng **có hoàn lại** khi ta bỏ vật thứ nhất lại vào túi trước khi lấy vật thứ hai, và **không hoàn lại** khi ta giữ vật thứ nhất ở ngoài.
:::

@fig:tre-bag cho thấy hai sơ đồ cây cho túi của Mai, với các thẻ $\text{R}_1$, $\text{R}_2$ và B.

::: figure fig:tre-bag {fig=s13-tre-bag width=0.95}
Hai thẻ từ một túi có $\text{R}_1$, $\text{R}_2$ và B. (a) Có hoàn lại, mỗi nhánh đầu có ba nhánh thứ hai: 9 đường đi. (b) Không hoàn lại, mỗi nhánh đầu có hai nhánh thứ hai: 6 đường đi. Các chấm đánh dấu các đường đi có hai thẻ đỏ.
:::

::: example ex:tre-bag (Hai thẻ đỏ)
Có hoàn lại, 9 đường đi là đồng khả năng, và 4 trong số đó có hai thẻ đỏ, nên $P(\text{hai thẻ đỏ}) = \tfrac{4}{9}$. Không hoàn lại, 6 đường đi là đồng khả năng, và 2 trong số đó có hai thẻ đỏ, nên $P(\text{hai thẻ đỏ}) = \tfrac{2}{6} = \tfrac{1}{3}$. Giữ thẻ đỏ thứ nhất ở ngoài làm cho một thẻ đỏ thứ hai ít có khả năng hơn.
:::

Một bảng cũng có thể cho thấy các lần lấy không hoàn lại, nhưng ba trong chín ô của nó, chẳng hạn $\text{R}_1 \text{R}_1$, phải bị gạch bỏ. Sơ đồ cây bỏ qua các nhánh này.

::: example ex:tre-green (Thẻ xanh lá có được lấy không?)
Một túi có một thẻ đỏ, một thẻ xanh lam và một thẻ xanh lá. Leo lấy hai thẻ không hoàn lại. Tìm xác suất để một trong hai thẻ là thẻ xanh lá.

Bước 1. Vẽ sơ đồ cây. Giai đoạn thứ nhất có các nhánh R, B và G. Sau mỗi nhánh đó, hai nhánh đi tới hai thẻ còn lại.

Bước 2. Liệt kê 6 đường đi: RB, RG, BR, BG, GR và GB. Chúng đồng khả năng.

Bước 3. Thẻ xanh lá có trong RG, BG, GR và GB, tức là trong 4 đường đi.

Bước 4. Xác suất là $\tfrac{4}{6} = \tfrac{2}{3}$. Kiểm tra: chỉ có thẻ còn lại trong túi là không được lấy, và nó là thẻ xanh lá với xác suất $\tfrac{1}{3}$.
:::

::: example ex:tre-not-tree (Một phản ví dụ: các nhánh không phải là các giai đoạn)
Với hai đồng xu, Leo vẽ một điểm có ba nhánh: “0 mặt ngửa”, “1 mặt ngửa” và “2 mặt ngửa”. Đây không phải sơ đồ cây của hai giai đoạn, vì các nhánh của nó không phải là các kết quả của đồng xu thứ nhất rồi của đồng xu thứ hai. Ba điểm cuối của nó cũng không đồng khả năng. Sơ đồ cây của hai giai đoạn có 4 đường đi, và 2 trong số đó cho 1 mặt ngửa.
:::

::: pitfall pit:tre-gone (Thẻ đã được lấy ra)
Khi lấy không hoàn lại, Leo vẽ cùng ba nhánh R, B và G sau mỗi nhánh đầu. Khi đó sơ đồ cây của bạn ấy có 9 đường đi, và nó cho phép đường đi GG, tức là hai thẻ xanh lá từ một túi chỉ có một thẻ xanh lá. Sau khi một thẻ được lấy ra, các nhánh của giai đoạn thứ hai chỉ đi tới các thẻ còn lại.
:::

::: check chk:tre-tree
1. Vẽ một sơ đồ cây cho một gia đình có hai con, mỗi con là một bé gái G hoặc một bé trai B. Tìm xác suất có một bé gái và một bé trai.
2. Một túi có các chữ cái A, B, C và D. Lấy hai chữ cái không hoàn lại. Sơ đồ cây có bao nhiêu đường đi?
3. Ở câu 2, tìm xác suất để chữ A được lấy.
4. Một túi có 1 thẻ đỏ và 3 thẻ trắng. Tìm xác suất được hai thẻ trắng, khi lấy có hoàn lại và khi lấy không hoàn lại.
:::
