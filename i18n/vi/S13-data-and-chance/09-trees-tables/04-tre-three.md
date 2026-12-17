---
title: Ba giai đoạn, và một phép kiểm tra bằng thực nghiệm
source: content/S13-data-and-chance/09-trees-tables/04-tre-three.md
source_hash: "98c1b503"
translator: agent
reviewed_by: ""
---

Mai tung ba đồng xu. Leo nói: “Có thể có 0, 1, 2 hoặc 3 mặt ngửa, nên mỗi trường hợp có xác suất $\tfrac{1}{4}$.” Mai vẽ một sơ đồ cây, và cả lớp tung ba đồng xu 400 lần để kiểm tra.

## Ba giai đoạn

::: proposition prop:tre-three (Quy tắc nhân cho ba giai đoạn)
Giả sử giai đoạn thứ nhất của một phép thử có $m$ kết quả, và sau mỗi kết quả đó, giai đoạn thứ hai có $n$ kết quả. Giả sử thêm rằng sau mỗi cặp kết quả, giai đoạn thứ ba có $k$ kết quả. Khi đó phép thử có $m \times n \times k$ kết quả.
:::

::: proof
Gộp hai giai đoạn đầu thành một giai đoạn. Theo @thm:tre-product, nó có $m \times n$ kết quả. Sau mỗi kết quả đó, giai đoạn thứ ba có $k$ kết quả, nên @thm:tre-product, dùng lần thứ hai, cho $(m \times n) \times k$ kết quả.
:::

Tương tự, bốn giai đoạn cho $m \times n \times k \times l$ kết quả, và cứ thế. @fig:tre-three-coins cho thấy $2 \times 2 \times 2 = 8$ đường đi của ba đồng xu.

::: figure fig:tre-three-coins {fig=s13-tre-three-coins width=0.8}
Sơ đồ cây của ba đồng xu có 8 đường đi. Số mặt ngửa là 3 với một đường đi, 2 với ba đường đi, 1 với ba đường đi và 0 với một đường đi.
:::

::: example ex:tre-three-coins (Số mặt ngửa)
8 đường đi là đồng khả năng. Vậy $P(\text{0 mặt ngửa}) = \tfrac{1}{8}$, $P(\text{1 mặt ngửa}) = \tfrac{3}{8}$, $P(\text{2 mặt ngửa}) = \tfrac{3}{8}$ và $P(\text{3 mặt ngửa}) = \tfrac{1}{8}$. Bốn kết quả của Leo không đồng khả năng. Xác suất được ít nhất một mặt ngửa là $1 - \tfrac{1}{8} = \tfrac{7}{8}$.
:::

::: example ex:tre-three-goals (Ba quả phạt đền của Leo)
Ở Chương 8, một phép mô phỏng cho 0.35 với ba bàn thắng trong ba quả phạt đền. Bây giờ ta đếm. Một khối ba chữ số ngẫu nhiên có $10 \times 10 \times 10 = 1000$ kết quả đồng khả năng, theo @prop:tre-three. Ba bàn thắng nghĩa là ba chữ số từ 0 đến 6, điều này xảy ra ở $7 \times 7 \times 7 = 343$ khối. Vậy xác suất là $\tfrac{343}{1000} = 0.343$. Ba lần sút trượt xảy ra ở $3 \times 3 \times 3 = 27$ khối, với xác suất 0.027.
:::

## Một phép kiểm tra bằng thực nghiệm

Một sơ đồ cây cho các xác suất, và một thực nghiệm cho các tần số tương đối. Nếu sơ đồ cây đúng, các tần số tương đối của nhiều lần thử phải gần với các xác suất của nó, như ở Chương 8.

::: example ex:tre-check (Kiểm tra sơ đồ cây của ba đồng xu)
Hãy kiểm tra các xác suất của @ex:tre-three-coins bằng một thực nghiệm.

Bước 1. Dự đoán. Trong 400 lần tung ba đồng xu, ta chờ đợi khoảng $\tfrac{1}{8} \times 400 = 50$ lần có 0 mặt ngửa, 150 lần có 1 mặt ngửa, 150 lần có 2 mặt ngửa và 50 lần có 3 mặt ngửa.

Bước 2. Làm thực nghiệm. Mỗi bạn trong 20 học sinh tung ba đồng xu 20 lần. Cả lớp được 0 mặt ngửa 52 lần, 1 mặt ngửa 148 lần, 2 mặt ngửa 152 lần và 3 mặt ngửa 48 lần.

Bước 3. Tìm các tần số tương đối: $\tfrac{52}{400} = 0.13$, $\tfrac{148}{400} = 0.37$, $\tfrac{152}{400} = 0.38$ và $\tfrac{48}{400} = 0.12$.

Bước 4. So sánh chúng với 0.125, 0.375, 0.375 và 0.125, như ở @fig:tre-check. Mỗi tần số tương đối cách xác suất của nó không quá 0.01, nên thực nghiệm phù hợp với sơ đồ cây.
:::

::: figure fig:tre-check {fig=s13-tre-check width=0.85}
400 lần tung ba đồng xu của cả lớp. Các cột là các tần số tương đối của 0, 1, 2 và 3 mặt ngửa; các vạch nét đứt là các xác suất $\tfrac{1}{8}$, $\tfrac{3}{8}$, $\tfrac{3}{8}$ và $\tfrac{1}{8}$ từ sơ đồ cây.
:::

::: example ex:tre-reject (Một phản ví dụ: mô hình của Leo không qua được phép kiểm tra)
Mô hình của Leo cho mỗi số mặt ngửa xác suất 0.25, nên nó dự đoán khoảng 100 lần có 0 mặt ngửa trong 400 lần. Cả lớp được 52 lần, tần số tương đối 0.13. Con số này cách xa 0.25, và điều tương tự đúng với 3 mặt ngửa. Thực nghiệm không phù hợp với mô hình của Leo, và nó phù hợp với sơ đồ cây.
:::

Một thực nghiệm không thể chứng minh rằng một xác suất là chính xác. Nhưng một chênh lệch lớn giữa nhiều lần thử và một dự đoán cho thấy mô hình sai, hoặc các đồng xu không cân đối.

::: pitfall pit:tre-small-check (Một phép kiểm tra cần nhiều lần thử)
Leo tung ba đồng xu 8 lần và được 3 mặt ngửa hai lần. Bạn ấy nói rằng sơ đồ cây, với $\tfrac{1}{8}$, là sai. Nhưng 8 lần thử là quá ít: theo Chương 8, các tần số tương đối của một vài lần thử dao động rất nhiều. Một phép kiểm tra cần nhiều lần thử, chẳng hạn 400 lần của cả lớp.
:::

::: check chk:tre-three
1. Phép thử “tung một đồng xu, gieo một con xúc xắc và quay một vòng quay có 4 phần bằng nhau” có bao nhiêu kết quả?
2. Với ba đồng xu, tìm xác suất được nhiều nhất một mặt ngửa.
3. Một gia đình có ba con. Tìm xác suất để cả ba đều là bé gái.
4. Cả lớp tung ba đồng xu 800 lần. Họ nên chờ đợi khoảng bao nhiêu lần có đúng 2 mặt ngửa?
:::
