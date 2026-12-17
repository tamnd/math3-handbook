---
title: Lời giải
source: content/S13-data-and-chance/09-trees-tables/solutions.md
source_hash: "3c853afb"
translator: agent
reviewed_by: ""
---

::: answer chk:tre-table
1. Các ô là HH, HT, TH và TT. Một mặt ngửa và một mặt sấp là HT hoặc TH, nên xác suất là $\tfrac{2}{4} = \tfrac{1}{2}$.
2. Các ô T5 và T6, nên $\tfrac{2}{12} = \tfrac{1}{6}$.
3. Các cặp (4, 6), (5, 5) và (6, 4), nên $\tfrac{3}{36} = \tfrac{1}{12}$. Theo @prop:tre-mirror, tổng $14 - 10 = 4$ có cùng xác suất.
4. Bảng có 9 ô, và 3 ô trong đó, (1, 1), (2, 2) và (3, 3), có hai số bằng nhau. Xác suất là $\tfrac{3}{9} = \tfrac{1}{3}$.
:::

::: answer chk:tre-tree
1. Các đường đi là GG, GB, BG và BB. Một bé gái và một bé trai là GB hoặc BG, nên xác suất là $\tfrac{1}{2}$.
2. 4 nhánh đầu và 3 nhánh sau mỗi nhánh đầu: 12 đường đi.
3. A đứng đầu trong 3 đường đi và đứng thứ hai trong 3 đường đi, nên xác suất là $\tfrac{6}{12} = \tfrac{1}{2}$.
4. Gọi tên các thẻ là R, $\text{W}_1$, $\text{W}_2$ và $\text{W}_3$. Khi lấy có hoàn lại, có 16 đường đi, và 9 đường đi có hai thẻ trắng: $\tfrac{9}{16}$. Khi lấy không hoàn lại, có 12 đường đi, và $3 \times 2 = 6$ đường đi có hai thẻ trắng: $\tfrac{6}{12} = \tfrac{1}{2}$.
:::

::: answer chk:tre-product
1. $4 \times 3 = 12$ cách chọn.
2. $\tfrac{1}{2} \times \tfrac{1}{6} = \tfrac{1}{12}$.
3. $0.3 \times 0.3 = 0.09$.
4. $\tfrac{2}{5} \times \tfrac{2}{5} = \tfrac{4}{25}$.
:::

::: answer chk:tre-three
1. $2 \times 6 \times 4 = 48$ kết quả.
2. Nhiều nhất một mặt ngửa là 0 hoặc 1 mặt ngửa: $\tfrac{1}{8} + \tfrac{3}{8} = \tfrac{1}{2}$.
3. Sơ đồ cây của ba con có 8 đường đi, và một trong số đó là GGG, nên xác suất là $\tfrac{1}{8}$.
4. Khoảng $\tfrac{3}{8} \times 800 = 300$ lần.
:::

::: solution exr:tre-two-coins
Các ô là HH, HT, TH và TT. $P(\text{hai mặt ngửa}) = \tfrac{1}{4}$. Ít nhất một mặt sấp là “không phải hai mặt ngửa”, nên xác suất của nó là $1 - \tfrac{1}{4} = \tfrac{3}{4}$.
:::

::: solution exr:tre-coin-spinner
Bảng có 2 hàng và 4 cột, nên có 8 ô: từ H1 đến H4 và từ T1 đến T4. $P(\text{T3}) = \tfrac{1}{8}$. Mặt ngửa và một số chẵn là H2 hoặc H4, nên xác suất của nó là $\tfrac{2}{8} = \tfrac{1}{4}$.
:::

::: solution exr:tre-dice-same
6 cặp từ (1, 1) đến (6, 6) ra cùng một số, nên xác suất là $\tfrac{6}{36} = \tfrac{1}{6}$. Tổng 10 đến từ (4, 6), (5, 5) và (6, 4), nên xác suất của nó là $\tfrac{3}{36} = \tfrac{1}{12}$.
:::

::: solution exr:tre-children
Sơ đồ cây có các đường đi GG, GB, BG và BB. $P(\text{hai bé trai}) = \tfrac{1}{4}$, và $P(\text{ít nhất một bé gái}) = 1 - \tfrac{1}{4} = \tfrac{3}{4}$.
:::

::: solution exr:tre-lunch
Theo @prop:tre-three, có $3 \times 4 \times 2 = 24$ bữa trưa.
:::

::: solution exr:tre-pin-code
Có $10 \times 10 \times 10 = 1000$ mã gồm ba chữ số, và $10 \times 10 \times 10 \times 10 = 10{,}000$ mã gồm bốn chữ số. Một lần đoán mở được ổ khóa với xác suất $\tfrac{1}{10000}$.
:::

::: solution exr:tre-head-six
$P(\text{mặt ngửa, rồi số 6}) = \tfrac{1}{2} \times \tfrac{1}{6} = \tfrac{1}{12}$. $P(\text{mặt sấp, rồi không phải số 6}) = \tfrac{1}{2} \times \tfrac{5}{6} = \tfrac{5}{12}$.
:::

::: solution exr:tre-mirror
Tổng 4 đến từ (1, 3), (2, 2) và (3, 1). Khi lật úp, chúng trở thành (6, 4), (5, 5) và (4, 6). Đây là ba cặp có tổng $14 - 4 = 10$.
:::

::: solution exr:tre-spinner-sum
Các hàng của bảng chứa các tổng 2, 3, 4, 5; rồi 3, 4, 5, 6; rồi 4, 5, 6, 7. Trong 12 ô, 2 và 7 xuất hiện một lần, 3 và 6 hai lần, còn 4 và 5 ba lần. Các tổng có khả năng xảy ra nhất là 4 và 5, mỗi tổng có xác suất $\tfrac{3}{12} = \tfrac{1}{4}$.
:::

::: solution exr:tre-bag-without
Theo @thm:tre-product, có $5 \times 4 = 20$ kết quả. Hai thẻ đỏ: $3 \times 2 = 6$ kết quả, nên $\tfrac{6}{20} = \tfrac{3}{10}$. Hai thẻ xanh lam: $2 \times 1 = 2$ kết quả, nên $\tfrac{2}{20} = \tfrac{1}{10}$. Mỗi màu một thẻ: $1 - \tfrac{6}{20} - \tfrac{2}{20} = \tfrac{12}{20} = \tfrac{3}{5}$.
:::

::: solution exr:tre-bag-with
Có $5 \times 5 = 25$ kết quả. Hai thẻ đỏ: $\tfrac{9}{25}$. Hai thẻ xanh lam: $\tfrac{4}{25}$. Mỗi màu một thẻ: $1 - \tfrac{13}{25} = \tfrac{12}{25}$. Khi lấy có hoàn lại, hai thẻ đỏ ($\tfrac{9}{25} = 0.36 > 0.3$) và hai thẻ xanh lam ($0.16 > 0.1$) có khả năng lớn hơn, còn mỗi màu một thẻ ($0.48 < 0.6$) có khả năng nhỏ hơn.
:::

::: solution exr:tre-three-children
8 đường đi là đồng khả năng. Đúng hai bé gái: GGB, GBG và BGG, nên $\tfrac{3}{8}$. Ít nhất một bé trai là “không phải ba bé gái”, nên $1 - \tfrac{1}{8} = \tfrac{7}{8}$.
:::

::: solution exr:tre-dice-max
Số lớn hơn nhiều nhất là 5 khi cả hai con xúc xắc ra từ 1 đến 5, ở $5 \times 5 = 25$ cặp. Vậy nó là 6 ở $36 - 25 = 11$ cặp, với xác suất $\tfrac{11}{36}$. Nó là 1, 2 hoặc 3 khi cả hai con xúc xắc ra từ 1 đến 3, ở $3 \times 3 = 9$ cặp, nên xác suất là $\tfrac{9}{36} = \tfrac{1}{4}$.
:::

::: solution exr:tre-two-of-three
Đúng hai bàn thắng là GGM, GMG hoặc MGG. Mỗi trường hợp đến từ $7 \times 7 \times 3 = 147$ trong 1,000 khối ba chữ số. Vậy xác suất là $\tfrac{3 \times 147}{1000} = 0.441$.
:::

::: solution exr:tre-check-dice
Với các con xúc xắc cân đối, ta chờ đợi khoảng $\tfrac{6}{36} \times 180 = 30$ lần tổng 7 và $\tfrac{1}{36} \times 180 = 5$ lần tổng 12. 33 lần tổng 7 khá phù hợp với 30. Nhưng 15 lần tổng 12 gấp ba lần dự đoán, tần số tương đối khoảng 0.083 so với 0.028. Phép kiểm tra cho một lý do để nghi ngờ rằng các con xúc xắc không cân đối, và Mai nên gieo thêm để kiểm tra điều đó.
:::

::: solution exr:tre-plates
$26 \times 26 \times 10 \times 10 \times 10 = 676 \times 1000 = 676{,}000$ biển số.
:::

::: solution exr:tre-at-least-six
Không có số 6 ở cả hai lần gieo xảy ra ở $5 \times 5 = 25$ trong 36 cặp. Vậy $P(\text{ít nhất một số 6}) = 1 - \tfrac{25}{36} = \tfrac{11}{36}$. Trong bảng, cột của số 6 thứ hai có 6 ô và hàng của số 6 thứ nhất có 6 ô. Leo đã đếm $6 + 6 = 12$ ô, nhưng ô (6, 6) nằm trong cả hai, nên chỉ có 11 ô.
:::

::: hint exr:tre-four-rolls
Đếm các kết quả của bốn lần gieo không có số 6, và dùng biến cố đối.
:::

::: solution exr:tre-four-rolls
Theo quy tắc nhân cho bốn giai đoạn, bốn lần gieo có $6 \times 6 \times 6 \times 6 = 1296$ kết quả đồng khả năng. Không có số 6 xảy ra ở $5 \times 5 \times 5 \times 5 = 625$ kết quả trong số đó. Vậy $P(\text{ít nhất một số 6}) = \tfrac{1296 - 625}{1296} = \tfrac{671}{1296}$. Một nửa của 1296 là 648, và $671 > 648$, nên xác suất lớn hơn $\tfrac{1}{2}$.
:::

::: hint exr:tre-n-coins
Thêm từng đồng xu một, và dùng @thm:tre-product ở mỗi bước.
:::

::: solution exr:tre-n-coins
1. Một đồng xu có 2 kết quả. Khi $k$ đồng xu có $2^k$ kết quả, đồng xu tiếp theo có 2 kết quả sau mỗi kết quả đó, nên theo @thm:tre-product, $k + 1$ đồng xu có $2^k \times 2 = 2^{k + 1}$ kết quả. Cứ từng bước như vậy, $n$ đồng xu có $2^n$ kết quả. Các kết quả là đồng khả năng, và chỉ một kết quả không có mặt ngửa nào, nên $P(\text{không có mặt ngửa}) = \tfrac{1}{2^n}$.
2. $P(\text{ít nhất một mặt ngửa}) = 1 - \tfrac{1}{2^n}$. Nó lớn hơn 0.99 khi và chỉ khi $\tfrac{1}{2^n} < \tfrac{1}{100}$, tức là khi $2^n > 100$. Vì $2^6 = 64$ và $2^7 = 128$, $n$ nhỏ nhất là 7.
:::

::: hint exr:tre-without-less
Tìm cả hai xác suất bằng quy tắc nhân. Rồi so sánh $\tfrac{r - 1}{n - 1}$ với $\tfrac{r}{n}$ bằng cách nhân chéo.
:::

::: solution exr:tre-without-less
Khi lấy có hoàn lại, có $n \times n$ cặp, và $r \times r$ cặp có hai thẻ đỏ, nên xác suất là $\tfrac{r}{n} \times \tfrac{r}{n}$. Khi lấy không hoàn lại, có $n \times (n - 1)$ cặp, và $r \times (r - 1)$ cặp có hai thẻ đỏ, nên xác suất là $\tfrac{r}{n} \times \tfrac{r - 1}{n - 1}$.

Cả hai đều có thừa số dương $\tfrac{r}{n}$, nên ta so sánh $\tfrac{r - 1}{n - 1}$ với $\tfrac{r}{n}$. Nhân cả hai với số dương $n \times (n - 1)$. Số thứ nhất cho $n \times (r - 1) = n \times r - n$, và số thứ hai cho $r \times (n - 1) = n \times r - r$. Vì $r < n$, ta có $n \times r - n < n \times r - r$. Vậy $\tfrac{r - 1}{n - 1} < \tfrac{r}{n}$, và khả năng được hai thẻ đỏ khi lấy không hoàn lại nhỏ hơn.
:::
