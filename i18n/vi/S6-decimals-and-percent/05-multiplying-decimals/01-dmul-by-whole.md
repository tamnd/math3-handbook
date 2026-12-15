---
title: "Số thập phân nhân với số tự nhiên"
source: content/S6-decimals-and-percent/05-multiplying-decimals/01-dmul-by-whole.md
source_hash: "f5b9440e"
translator: agent
reviewed_by: ""
---

Bạn biết rằng $4 \times 3$ là $3 + 3 + 3 + 3$. Phép nhân với một số tự nhiên là phép cộng lặp lại, và điều này cũng đúng khi số kia là một số thập phân.

## Các bước nhảy trên trục số

Ben đặt 4 viên gạch lát thành một hàng. Mỗi viên gạch dài 0.3 m. Hàng gạch dài bao nhiêu? Độ dài là $0.3 + 0.3 + 0.3 + 0.3$, ta viết là $4 \times 0.3$. Ở @fig:dmul-hops, 4 bước nhảy 0.3 kết thúc ở 1.2.

::: figure fig:dmul-hops {fig=s6-dmul-hops width=0.95}
Một trục số từ 0 đến 1.5 theo phần mười. Bốn bước nhảy 0.3 bắt đầu ở 0 và kết thúc ở 1.2.
:::

Bạn cũng có thể đếm theo phần mười. 0.3 là 3 phần mười, vậy $4 \times 0.3$ là $4 \times 3 = 12$ phần mười. 12 phần mười là 1 đơn vị và 2 phần mười, tức là 1.2. Hàng gạch dài 1.2 m.

Thứ tự của các số không làm thay đổi tích, vậy $0.3 \times 4$ cũng là 1.2.

## Theo cột

Với một số thập phân lớn hơn, hãy dùng cột. Hãy tìm $3 \times 2.35$. Viết 2.35, và viết 3 dưới chữ số cuối cùng của nó, như bạn làm với các số tự nhiên. Rồi nhân từ bên phải, có nhớ, như ở @fig:dmul-columns.

::: figure fig:dmul-columns {fig=s6-dmul-columns width=0.3}
2.35 nhân 3 theo cột. Các chữ số nhớ nằm trên chữ số 3 và chữ số 2. Tích là 7.05.
:::

- $3 \times 5 = 15$ phần trăm. Viết 5, và nhớ 1 phần mười.
- $3 \times 3 + 1 = 10$ phần mười. Viết 0, và nhớ 1 đơn vị.
- $3 \times 2 + 1 = 7$ đơn vị. Viết 7.

Vậy $3 \times 2.35 = 7.05$. Cách tính giống như $3 \times 235 = 705$. Bước mới duy nhất là dấu thập phân. 2.35 có 2 chữ số sau dấu thập phân, vậy tích cũng có 2 chữ số sau dấu thập phân.

::: proposition prop:dmul-by-whole (Số thập phân nhân với số tự nhiên)
Để nhân một số thập phân với một số tự nhiên, hãy nhân như thể không có dấu thập phân. Rồi đặt dấu thập phân sao cho tích có cùng số chữ số sau dấu thập phân như số thập phân đó.
:::

::: proof (Vì sao lại như vậy)
2.35 là 235 phần trăm. Vậy $3 \times 2.35$ là $3 \times 235 = 705$ phần trăm, và 705 phần trăm là 7.05. Một số thập phân có một chữ số sau dấu thập phân đếm phần mười, và khi đó tích cũng đếm phần mười theo cùng cách.
:::

::: example ex:dmul-boards (Các tấm gỗ làm giá sách)
Lan cần 6 tấm gỗ, và mỗi tấm dài 0.75 m. Bạn ấy cần bao nhiêu mét gỗ? Hãy tìm $6 \times 75 = 450$. 0.75 có 2 chữ số sau dấu thập phân, vậy $6 \times 0.75 = 4.50$. Một chữ số 0 ở cuối sau dấu thập phân không làm thay đổi số, vậy Lan cần 4.5 m gỗ.
:::

::: pitfall pit:dmul-point-under (Đừng đặt các dấu thập phân thẳng hàng)
Trong phép cộng, các dấu thập phân thẳng hàng với nhau. Trong phép nhân, số tự nhiên đặt dưới chữ số cuối cùng, và dấu thập phân của tích được tìm bằng cách đếm. Một số bạn đọc viết $3 \times 2.35$ với chữ số 3 dưới chữ số 2, rồi đặt dấu thập phân sai chỗ. Hãy ước lượng trước: 2.35 gần 2, vậy tích gần 6. Kết quả 70.5 quá lớn.
:::

::: check chk:dmul-by-whole
1. Hãy tìm $5 \times 0.4$ bằng các bước nhảy trên một trục số.
2. Hãy tìm $4 \times 1.25$ và $7 \times 0.06$.
3. Ben nói rằng $5 \times 0.8 = 0.40$. Bạn ấy có đúng không? Hãy giải thích bằng phần mười.
:::
