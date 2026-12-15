---
title: "Lớn hơn hay nhỏ hơn? Ước lượng và kiểm tra"
source: content/S6-decimals-and-percent/06-dividing-decimals/05-ddiv-more-or-less.md
source_hash: "efd73dc2"
translator: agent
reviewed_by: ""
---

Máy tính bỏ túi chia rất nhanh. Nhưng nếu bạn bấm nhầm một nút, nó cũng cho một kết quả sai nhanh như vậy. Trong mục này, bạn học cách nói kết quả lớn khoảng bao nhiêu trước khi chia.

## Kết quả lớn hơn hay nhỏ hơn?

Hãy nhìn @fig:ddiv-shrink. Hình cho thấy 3 chia cho năm số.

::: figure fig:ddiv-shrink {fig=s6-ddiv-shrink width=0.85}
Kết quả của $3 \div 3$, $3 \div 1.5$, $3 \div 1$, $3 \div 0.5$ và $3 \div 0.25$ dưới dạng các thanh. Đường nét đứt ở 3. Hai thanh cuối dài hơn 3.
:::

Khi ta chia 3 cho 1, kết quả là 3. Khi ta chia cho một số lớn hơn 1, kết quả nhỏ hơn 3. Khi ta chia cho một số nhỏ hơn 1, kết quả lớn hơn 3.

::: proposition prop:ddiv-more-or-less (Lớn hơn hay nhỏ hơn)
Cho $a$ và $b$ là các số lớn hơn 0.

- Nếu $b$ lớn hơn 1, thì $a \div b$ nhỏ hơn $a$.
- Nếu $b$ bằng 1, thì $a \div b$ bằng $a$.
- Nếu $b$ nhỏ hơn 1, thì $a \div b$ lớn hơn $a$.
:::

::: proof (Vì sao lại như vậy)
Đặt $q = a \div b$, vậy $q \times b = a$. Nếu $q$ không nhỏ hơn $a$ và $b$ lớn hơn 1, thì $q \times b$ sẽ lớn hơn $a \times 1 = a$. Điều đó không thể xảy ra, vậy $q$ nhỏ hơn $a$. Trường hợp $b$ nhỏ hơn 1 cũng như vậy, chỉ đổi chỗ hai chữ “lớn hơn” và “nhỏ hơn”. Ở @fig:ddiv-shrink, trong 3 có nhiều hơn 3 lần một bước nhảy dài $b$ ngắn hơn 1.
:::

## Ước lượng trước

Để ước lượng một phép chia, hãy làm tròn các số thành những số dễ chia. Rồi so sánh kết quả của bạn với số ước lượng.

::: example ex:ddiv-estimate (Ước lượng một thương)
Hãy ước lượng $38.4 \div 7.8$. Làm tròn thành $40 \div 8 = 5$. Kết quả chính xác là $384 \div 78 = 4.923\ldots$, gần 5. Nếu bạn được 0.49 hoặc 49, dấu thập phân đặt sai chỗ.
:::

::: example ex:ddiv-estimate-small (Một số chia nhỏ)
Hãy ước lượng $6.3 \div 0.29$. Làm tròn 0.29 thành 0.3. Rồi $6.3 \div 0.3 = 63 \div 3 = 21$. Số chia nhỏ hơn 1, vậy kết quả lớn hơn 6.3. Kết quả chính xác là $630 \div 29$, khoảng 21.7.
:::

Luôn luôn kiểm tra một phép chia bằng một phép nhân nữa. Nếu $a \div b = q$, thì $q \times b$ phải bằng $a$.

::: pitfall pit:ddiv-wrong-question (Phép chia nào?)
Một bài toán có thể hỏi $a \div b$ hoặc $b \div a$. “1.5 L nước quả rót vào các cốc 0.25 L” hỏi trong 1.5 có bao nhiêu lần 0.25, vậy nó là $1.5 \div 0.25 = 6$. Một số bạn tính $0.25 \div 1.5$ vì các bạn ấy muốn chia số lớn hơn thành các phần bằng số nhỏ hơn. Hãy hỏi: một nhóm là gì, và ta chia cái gì thành các nhóm?
:::

## Trò chơi: Lớn hơn hay nhỏ hơn?

Một trò chơi cho hai người chơi. Hãy làm 12 tấm thẻ. Trên mỗi tấm thẻ, viết một phép chia có một số thập phân, chẳng hạn $8 \div 0.5$ hoặc $0.9 \div 3$. @fig:ddiv-game-cards cho thấy sáu tấm thẻ.

::: figure fig:ddiv-game-cards {fig=s6-ddiv-game-cards width=1}
Sáu tấm thẻ cho trò chơi. Trên các tấm thẻ tô màu, kết quả lớn hơn số thứ nhất. Trên các tấm thẻ màu trắng, kết quả nhỏ hơn hoặc bằng số thứ nhất.
:::

1. Úp các tấm thẻ xuống thành một chồng.
2. Đến lượt mình, bạn lấy một tấm thẻ. Nói “lớn hơn” nếu kết quả lớn hơn số thứ nhất, hoặc “nhỏ hơn” nếu kết quả nhỏ hơn hoặc bằng số thứ nhất. Nói vì sao: “0.5 nhỏ hơn 1, vậy kết quả lớn hơn.”
3. Rồi tìm kết quả. Bạn cùng chơi kiểm tra nó bằng một phép nhân.
4. Bạn được 1 điểm khi nói “lớn hơn” hay “nhỏ hơn” với lí do đúng, và 1 điểm khi có kết quả đúng.
5. Sau khi mỗi người chơi 6 lượt, người có nhiều điểm hơn thắng.

Để trò chơi khó hơn, hãy dùng các số chia có hai chữ số sau dấu thập phân, chẳng hạn $1.2 \div 0.04$.

::: check chk:ddiv-more-or-less
1. Hãy nói “lớn hơn 12” hoặc “nhỏ hơn 12” cho mỗi kết quả, rồi tìm kết quả: $12 \div 0.4$, $12 \div 1.5$, $12 \div 0.75$.
2. Hãy ước lượng $47.6 \div 6.8$. Rồi tìm kết quả chính xác.
3. Một gói bột mì 2.4 kg được chia vào các túi 0.3 kg. Hãy viết phép chia và tìm xem được bao nhiêu túi.
:::
