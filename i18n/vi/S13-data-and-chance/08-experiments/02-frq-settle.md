---
title: Khi nào tần số ổn định?
source: content/S13-data-and-chance/08-experiments/02-frq-settle.md
source_hash: "400b246c"
translator: agent
reviewed_by: ""
---

Mai và Leo mỗi bạn tung một đồng xu 200 lần. Sau mỗi lần tung, các bạn tìm tần số tương đối của mặt ngửa cho đến lúc đó. Hai danh sách tần số tương đối có giống nhau không? Và chuyện gì xảy ra với chúng khi số lần tung tăng lên?

## Đồ thị tần số tương đối

::: definition def:frq-graph (Đồ thị tần số tương đối) {lean="none: the school name for the plot of the running share of an event against the number of trials"}
Hãy lặp lại một phép thử, và sau mỗi lần thử, hãy tìm tần số tương đối của một biến cố A trong tất cả các lần thử cho đến lúc đó. Các điểm (số lần thử, tần số tương đối) tạo thành **đồ thị tần số tương đối** của A.
:::

@fig:frq-settle cho thấy các đồ thị tần số tương đối của mặt ngửa của Mai và của Leo.

::: figure fig:frq-settle {fig=s13-frq-settle width=0.95}
Tần số tương đối của mặt ngửa sau mỗi lần tung, với 200 lần tung của Mai (nét liền) và 200 lần tung của Leo (nét đứt). Đường nét đứt nằm ở $\tfrac{1}{2}$.
:::

::: example ex:frq-table (Hai loạt 200 lần tung)
Đây là số lần mặt ngửa và các tần số tương đối tại năm thời điểm của hai loạt tung.

| Số lần tung | Mai, mặt ngửa | Mai, tần số tương đối | Leo, mặt ngửa | Leo, tần số tương đối |
|---:|---:|---:|---:|---:|
| 10 | 7 | 0.7 | 3 | 0.3 |
| 20 | 12 | 0.6 | 8 | 0.4 |
| 50 | 24 | 0.48 | 21 | 0.42 |
| 100 | 54 | 0.54 | 41 | 0.41 |
| 200 | 102 | 0.51 | 98 | 0.49 |

Sau 10 lần tung, hai tần số tương đối cách xa nhau, 0.7 và 0.3. Sau 200 lần tung, cả hai đều gần $\tfrac{1}{2}$, xác suất ra mặt ngửa.
:::

Lúc đầu các đồ thị nhảy lên nhảy xuống, và về sau chúng yên hơn nhiều. Mệnh đề tiếp theo giải thích phần này của bức tranh.

::: proposition prop:frq-jump (Mỗi lần thử mới làm tần số tương đối thay đổi ít hơn)
Giả sử A đã xảy ra trong $f$ của $n$ lần thử đầu tiên. Khi đó lần thử thứ $n + 1$ làm tần số tương đối của A thay đổi nhiều nhất là $\tfrac{1}{n + 1}$.
:::

::: proof
Trước lần thử đó, tần số tương đối là $\tfrac{f}{n}$. Giả sử A xảy ra ở lần thử thứ $n + 1$. Khi đó tần số tương đối mới là $\tfrac{f + 1}{n + 1}$, và với mẫu số chung $n \times (n + 1)$, độ thay đổi là
$$\frac{f + 1}{n + 1} - \frac{f}{n} = \frac{n \times (f + 1) - (n + 1) \times f}{n \times (n + 1)} = \frac{n - f}{n \times (n + 1)}.$$
Vì $0 \leq n - f \leq n$, độ thay đổi này từ 0 đến $\tfrac{n}{n \times (n + 1)} = \tfrac{1}{n + 1}$.

Giả sử A không xảy ra ở lần thử thứ $n + 1$. Khi đó tần số tương đối mới là $\tfrac{f}{n + 1}$, và độ thay đổi là $\tfrac{f}{n + 1} - \tfrac{f}{n} = \tfrac{n \times f - (n + 1) \times f}{n \times (n + 1)} = -\tfrac{f}{n \times (n + 1)}$. Vì $0 \leq f \leq n$, độ thay đổi này từ $-\tfrac{1}{n + 1}$ đến 0. Trong cả hai trường hợp, độ lớn của độ thay đổi nhiều nhất là $\tfrac{1}{n + 1}$.
:::

Vậy lần tung thứ 11 làm tần số tương đối thay đổi nhiều nhất là $\tfrac{1}{11}$, khoảng 0.09, còn lần tung thứ 101 thì nhiều nhất là $\tfrac{1}{101}$, khoảng 0.01. Mệnh đề không nói đồ thị sẽ kết thúc ở đâu. Kinh nghiệm với đồng xu, con xúc xắc và đinh ghim cho thấy một sự thật thứ hai: khi số lần thử tăng lên, tần số tương đối có xu hướng tiến gần đến xác suất. Sự thật này được gọi là luật số lớn. Jacob Bernoulli đã chứng minh một dạng của nó, và một cuốn sách sau sẽ chứng minh nó.

::: example ex:frq-swamp (Đồng xu không cần đuổi kịp)
Sau 100 lần tung, Leo có 41 lần mặt ngửa, ít hơn một nửa 9 lần. Giả sử 100 lần tung tiếp theo cho đúng 50 lần mặt ngửa. Hãy tìm tần số tương đối sau 200 lần tung, và sau 1,000 lần tung nữa với 500 lần mặt ngửa.

Bước 1. Sau 200 lần tung: $41 + 50 = 91$ lần mặt ngửa, nên $\tfrac{91}{200} = 0.455$.

Bước 2. Sau 1,200 lần tung: $91 + 500 = 591$ lần mặt ngửa, nên $\tfrac{591}{1200} \approx 0.49$.

Bước 3. So sánh với 0.41. Các lần tung mới không bù lại 9 lần mặt ngửa còn thiếu. Nhưng phần thiếu 9 lần đó được chia ra cho ngày càng nhiều lần tung, nên tần số tương đối dịch dần về phía $\tfrac{1}{2}$.
:::

::: example ex:frq-not-exact (Một phản ví dụ: ổn định không phải là chạm đúng xác suất)
Tần số tương đối của Mai sau 200 lần tung là 0.51, không phải 0.5. Bạn ấy có 102 lần mặt ngửa và 98 lần mặt sấp. Tần số tương đối tiến gần đến xác suất, nhưng thường không chạm đúng nó, và số lần mặt ngửa thường khác một nửa số lần tung. Trong phần Ghi chú, bạn sẽ gặp một loạt 10,000 lần tung trong đó số lần mặt ngửa nhiều hơn số lần mặt sấp 134 lần.
:::

::: pitfall pit:frq-owed (Đồng xu nợ ta mặt ngửa)
Leo đã tung được năm lần mặt sấp liên tiếp. Bạn ấy nói: “Bây giờ mặt ngửa có nhiều khả năng hơn, vì tần số tương đối phải quay về $\tfrac{1}{2}$.” Điều này sai. Đồng xu không nhớ các lần tung trước, và lần tung tiếp theo có xác suất ra mặt ngửa là $\tfrac{1}{2}$, như trước. Tần số tương đối quay về như ở @ex:frq-swamp: các lần tung mới pha loãng các lần tung cũ. Chương 10 sẽ quay lại lỗi này.
:::

::: check chk:frq-settle
1. Hãy dùng bảng của @ex:frq-table. Sau 50 lần tung, loạt nào trong hai loạt gần $\tfrac{1}{2}$ hơn?
2. Sau 24 lần thử, A đã xảy ra 9 lần. Hai tần số tương đối có thể có sau lần thử thứ 25 là gì? Chúng khác $\tfrac{9}{24}$ bao nhiêu?
3. Sau 1,000 lần thử, một lần thử nữa có thể làm tần số tương đối thay đổi từ 0.3 thành 0.35 không? Hãy dùng @prop:frq-jump.
4. Một con xúc xắc không ra mặt 6 trong 12 lần gieo gần nhất. Ở lần gieo tiếp theo, mặt 6 có nhiều khả năng hơn $\tfrac{1}{6}$ không?
:::
