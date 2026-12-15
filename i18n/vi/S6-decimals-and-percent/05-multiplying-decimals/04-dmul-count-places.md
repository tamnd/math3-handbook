---
title: "Đếm các chữ số sau dấu thập phân"
source: content/S6-decimals-and-percent/05-multiplying-decimals/04-dmul-count-places.md
source_hash: "15f99f22"
translator: agent
reviewed_by: ""
---

Vẽ các hình vuông nhỏ mất thời gian. Một quy tắc cho ta tích của hai số thập phân bất kỳ một cách nhanh chóng, và mô hình diện tích cho thấy vì sao quy tắc đó đúng.

## Nhân, rồi đếm

Hãy nhìn các tích sau. Ở mỗi dòng, các chữ số là các chữ số của $23 \times 14 = 322$. Chỉ có vị trí của dấu thập phân thay đổi.

| Phép nhân | Số chữ số sau dấu thập phân ở các thừa số | Tích | Số chữ số sau dấu thập phân ở tích |
|---|---|---|---|
| $23 \times 14$ | $0 + 0$ | 322 | 0 |
| $2.3 \times 14$ | $1 + 0$ | 32.2 | 1 |
| $2.3 \times 1.4$ | $1 + 1$ | 3.22 | 2 |
| $0.23 \times 1.4$ | $2 + 1$ | 0.322 | 3 |

Mỗi chữ số sau dấu thập phân ở một thừa số làm tích nhỏ đi 10 lần, vậy tích có thêm một chữ số sau dấu thập phân.

::: proposition prop:dmul-count-places (Đếm các chữ số sau dấu thập phân)
Để nhân hai số thập phân, hãy nhân chúng như các số tự nhiên, không có dấu thập phân. Rồi đếm tất cả các chữ số sau dấu thập phân ở cả hai thừa số. Tích có đúng từng ấy chữ số sau dấu thập phân.
:::

::: proof (Vì sao lại như vậy)
2.3 là 23 phần mười, và 1.4 là 14 phần mười. Một phần mười nhân một phần mười là một phần trăm, như các hình vuông nhỏ ở @fig:dmul-area-tenths cho thấy. Vậy $2.3 \times 1.4$ là $23 \times 14 = 322$ phần trăm, tức là 3.22. Cũng như vậy, phần trăm nhân phần mười cho phần nghìn. Mỗi chữ số sau dấu thập phân ở một thừa số cho thêm một chữ số sau dấu thập phân ở tích.
:::

Bạn có thể kiểm tra tích này bằng một mô hình diện tích. Ở @fig:dmul-split, một hình chữ nhật 2.3 nhân 1.4 được chia thành bốn phần: 2 nhân 1, 0.3 nhân 1, 2 nhân 0.4, và 0.3 nhân 0.4.

::: figure fig:dmul-split {fig=s6-dmul-split width=0.7}
Một hình chữ nhật 2.3 nhân 1.4. Chiều rộng của nó được chia thành 2 và 0.3, và chiều cao thành 1 và 0.4. Bốn phần là 2, 0.3, 0.8 và 0.12.
:::

Bốn phần cộng lại là $2 + 0.3 + 0.8 + 0.12 = 3.22$. Đây là tích mà quy tắc cho.

## Các chữ số 0 ở tích

Đôi khi tích của các số tự nhiên có quá ít chữ số. Khi đó hãy viết các chữ số 0 ở bên trái nó trước khi đặt dấu thập phân.

@fig:dmul-zeros biểu diễn $0.2 \times 0.4$ trên hình vuông một trăm ô. Hình chữ nhật có $2 \times 4 = 8$ hình vuông nhỏ, tức là 8 phần trăm, 0.08.

::: figure fig:dmul-zeros {fig=s6-dmul-zeros width=0.4}
Một hình vuông một trăm ô. 2 cột đầu tiên được tô màu nhạt và 4 hàng dưới cùng được gạch chéo. 8 hình vuông nhỏ nằm trong cả hai được tô màu: $0.2 \times 0.4 = 0.08$.
:::

::: example ex:dmul-zeros (Điền chữ số 0)
Hãy tìm $0.2 \times 0.4$ bằng quy tắc. Với các số tự nhiên, $2 \times 4 = 8$. Tích cần $1 + 1 = 2$ chữ số sau dấu thập phân, nhưng 8 chỉ có một chữ số. Hãy viết 8 thành 08, và đặt dấu thập phân: 0.08. Cũng như vậy với $0.05 \times 0.3$: $5 \times 3 = 15$, và tích cần $2 + 1 = 3$ chữ số sau dấu thập phân, vậy nó là 0.015.
:::

::: example ex:dmul-end-zero (Đếm trước khi bỏ chữ số 0)
Hãy tìm $2.5 \times 0.4$. Với các số tự nhiên, $25 \times 4 = 100$. Tích cần 2 chữ số sau dấu thập phân, vậy nó là 1.00. Bây giờ hãy bỏ các chữ số 0 ở cuối: $2.5 \times 0.4 = 1$. Nếu bạn bỏ các chữ số 0 của 100 trước, bạn sẽ được một kết quả sai.
:::

::: pitfall pit:dmul-addition-rule (Quy tắc của phép cộng không phải là quy tắc của phép nhân)
Trong phép cộng, tổng có số chữ số sau dấu thập phân bằng số dài hơn: $0.2 + 0.4 = 0.6$. Trong phép nhân, bạn cộng các số đếm lại: $0.2 \times 0.4 = 0.08$. Một số bạn đọc viết $0.2 \times 0.4 = 0.8$. Nhưng 0.8 là 2 lần 0.4, và 0.2 nhỏ hơn 2 rất nhiều.
:::

::: check chk:dmul-count-places
1. Bạn biết rằng $36 \times 7 = 252$. Hãy tìm $3.6 \times 0.7$ và $0.36 \times 0.7$.
2. Hãy tìm $0.3 \times 0.3$ và $0.04 \times 0.2$.
3. Hãy tìm $1.5 \times 0.6$. Viết tích không có các chữ số 0 ở cuối.
:::
