---
title: Thử lại bằng phép nhân
source: content/S4-big-numbers/06-long-division/04-ldiv-check.md
source_hash: "bdc97cfa"
translator: agent
reviewed_by: ""
---

Phép chia và phép nhân làm ngược lại nhau. Ở S3 bạn đã thử lại $12 \div 3 = 4$ bằng $4 \times 3 = 12$. Cách thử lại này cũng dùng được cho một phép chia nhiều chữ số, và nó dùng phép nhân nhiều chữ số của Chương 5.

## Thương nhân với số chia, cộng với số dư

Lan tìm được $757 \div 4 = 189 \text{ r } 1$. Bạn ấy thử lại. Bốn khay, mỗi khay có 189, và còn lại 1 trên bàn, như trong @fig:s4-ldiv-check-bar. Vậy cả 757 phải bằng $4 \times 189$ và thêm 1.

::: figure fig:s4-ldiv-check-bar {fig=s4-ldiv-check-bar width=1}
757 là 4 phần bằng nhau, mỗi phần 189, và số dư 1. Các phần không được vẽ theo đúng tỉ lệ.
:::

Bạn ấy nhân: $189 \times 4 = 756$. Rồi bạn ấy cộng thêm số dư: $756 + 1 = 757$. Đây là số bị chia, nên phép chia là đúng.

::: proposition prop:ldiv-check (Thử lại bằng phép nhân)
Trong một phép chia có dư, thương nhân với số chia, cộng với số dư, bằng số bị chia. Số dư nhỏ hơn số chia. Khi cả hai điều này đều đúng, phép chia là đúng.
:::

::: proof (Vì sao lại như vậy)
Chia đều số bị chia vào số khay bằng số chia, và để phần còn lại trên bàn, như trong @fig:s4-ldiv-check-bar. Mỗi khay có số lượng bằng thương, nên các khay có tất cả thương nhân với số chia. Trên bàn là số dư. Gộp lại, đó là toàn bộ số bị chia. Nếu số dư bằng số chia hoặc lớn hơn, mỗi khay còn có thể nhận thêm một nữa, nên số dư nhỏ hơn số chia.
:::

::: example ex:ldiv-check-935 (Một lần thử lại cho thấy phép chia đúng)
Ben tìm được $935 \div 4 = 233 \text{ r } 3$. Thử lại: $233 \times 4 = 932$, và $932 + 3 = 935$. Số dư 3 nhỏ hơn 4. Vậy Ben làm đúng.
:::

::: example ex:ldiv-check-wrong (Một lần thử lại tìm ra lỗi sai)
Kim tìm được $1236 \div 4 = 39$. Thử lại: $39 \times 4 = 156$, và 156 không phải là 1236. Vậy thương sai. Kim làm lại phép chia và tìm ra chữ số 0 bị thiếu: $1236 \div 4 = 309$. Thử lại: $309 \times 4 = 1236$.
:::

## Cả hai phần của phép thử lại

::: pitfall pit:ldiv-big-remainder (Số dư quá lớn)
Lan tìm được $757 \div 4 = 188 \text{ r } 5$. Bạn ấy thử lại: $188 \times 4 = 752$, và $752 + 5 = 757$. Tổng là đúng. Nhưng số dư 5 lớn hơn số chia 4, nên mỗi khay còn có thể nhận thêm một nữa. Đáp số đúng là $189 \text{ r } 1$. Hãy luôn kiểm tra cả hai phần.
:::

Phép thử lại cũng cho một phép thử nhanh trước khi bắt đầu. Thương nhân với số chia thì gần bằng số bị chia. Vậy $816 \div 8$ lớn hơn 100 một chút, vì $100 \times 8 = 800$. Đáp số 12 thì nhỏ hơn rất nhiều so với đáp số đúng.

::: check chk:ldiv-check
1. Thử lại $695 \div 4 = 173 \text{ r } 3$ bằng phép nhân.
2. Ben nói $852 \div 6 = 141 \text{ r } 6$. Phép thử lại của bạn ấy có khớp không? Đáp số của bạn ấy có đúng không?
3. Một số chia cho 7 được 48 và có số dư là 5. Số đó là số nào?
:::
