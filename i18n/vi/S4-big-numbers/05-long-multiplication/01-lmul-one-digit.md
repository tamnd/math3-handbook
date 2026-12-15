---
title: Một số lớn nhân với một số có một chữ số
source: content/S4-big-numbers/05-long-multiplication/01-lmul-one-digit.md
source_hash: "dd4f5ebd"
translator: agent
reviewed_by: ""
---

Ở S3 bạn đã tính $4 \times 23$ bằng một lưới. Bạn tách 23 thành 20 và 3, nhân mỗi phần với 4, rồi cộng các phần lại: $80 + 12 = 92$. Cùng ý tưởng đó dùng được cho các số có ba và bốn chữ số. Có nhiều phần hơn, nhưng mỗi phần đều dễ.

## Tách số theo các hàng của nó

Một cửa hàng xếp 246 chiếc bút chì vào một hộp. 3 hộp có bao nhiêu chiếc bút chì? Chúng ta cần tính $3 \times 246$.

Số 246 là 2 trăm, 4 chục và 6 đơn vị, nên $246 = 200 + 40 + 6$. Hãy vẽ một lưới có một phần cho mỗi hàng, như trong @fig:s4-lmul-grid-three (a). Rồi nhân mỗi phần với 3.

- 3 lần 2 trăm là 6 trăm: $3 \times 200 = 600$.
- 3 lần 4 chục là 12 chục: $3 \times 40 = 120$.
- 3 lần 6 đơn vị là 18 đơn vị: $3 \times 6 = 18$.

Cộng các phần lại: $600 + 120 + 18 = 738$. Vậy 3 hộp đựng 738 chiếc bút chì.

::: figure fig:s4-lmul-grid-three {fig=s4-lmul-grid-three width=1}
$3 \times 246$ theo hai cách. (a) Lưới có một phần cho mỗi hàng của 246. Các phần chứa 600, 120 và 18. (b) Cùng tích đó theo cột. Các chữ số nhỏ là các chục và các trăm mà chúng ta nhớ.
:::

## Cùng các bước đó theo cột

Khi tính theo cột, chúng ta làm cùng các bước đó một cách ngắn gọn, và bắt đầu với hàng đơn vị. Hãy nhìn @fig:s4-lmul-grid-three (b).

1. *Hàng đơn vị.* $3 \times 6 = 18$. Đó là 1 chục và 8 đơn vị. Viết 8 vào cột đơn vị, và nhớ 1 chục: viết một chữ số 1 nhỏ lên đầu cột chục.
2. *Hàng chục.* $3 \times 4 = 12$ chục, thêm 1 chục đã nhớ là 13 chục. Đó là 1 trăm và 3 chục. Viết 3 vào cột chục, và nhớ 1 trăm.
3. *Hàng trăm.* $3 \times 2 = 6$ trăm, thêm 1 trăm đã nhớ là 7 trăm. Viết 7.

Đáp án là 738, giống như với lưới. Các số nhớ chứa cùng các số như lưới: số 18 của lưới cho 8 đơn vị và 1 chục, và số 120 cho 2 chục và 1 trăm.

::: proposition prop:lmul-one-digit (Nhân từng hàng)
Muốn nhân một số với một số có một chữ số, hãy nhân từng hàng của số đó, rồi cộng các phần lại. Khi tính theo cột, hãy bắt đầu với hàng đơn vị. Ở mỗi cột, hãy nhân, rồi cộng số nhớ. Viết chữ số hàng đơn vị của kết quả vào cột đó, và nhớ phần còn lại sang cột tiếp theo bên trái.
:::

::: proof (Vì sao lại như vậy)
Một số là tổng các hàng của nó, như $246 = 200 + 40 + 6$. Trong lưới của @fig:s4-lmul-grid-three, 3 hàng 246 là 3 hàng 200, 3 hàng 40 và 3 hàng 6. Vậy tích là tổng của ba phần. Khi tính theo cột, một phần bằng 10 hoặc lớn hơn ở hàng của nó thì quá lớn để viết bằng một chữ số. Mười đơn vị của một hàng là 1 đơn vị của hàng tiếp theo, nên chúng ta nhớ chúng sang bên trái. Không phần nào bị mất, và không phần nào bị đếm hai lần.
:::

## Bốn chữ số

Các bước không thay đổi khi số có bốn chữ số. Chỉ có thêm một hàng, hàng nghìn.

::: example ex:lmul-1475 (Nhớ ở ba hàng)
Tính $6 \times 1475$. Hãy nhìn @fig:s4-lmul-col-four (a).

- Hàng đơn vị: $6 \times 5 = 30$. Viết 0, nhớ 3 chục.
- Hàng chục: $6 \times 7 = 42$, và $42 + 3 = 45$. Viết 5, nhớ 4 trăm.
- Hàng trăm: $6 \times 4 = 24$, và $24 + 4 = 28$. Viết 8, nhớ 2 nghìn.
- Hàng nghìn: $6 \times 1 = 6$, và $6 + 2 = 8$. Viết 8.

Vậy $6 \times 1475 = 8850$.
:::

::: figure fig:s4-lmul-col-four {fig=s4-lmul-col-four width=0.85}
Hai tích theo cột. (a) $6 \times 1475 = 8850$, có nhớ ở ba hàng. (b) $4 \times 307 = 1228$. 0 chục của 307 cho 0 chục, và 2 chục đã nhớ là tất cả các chục.
:::

::: example ex:lmul-307 (Một chữ số 0 ở số phía trên)
Tính $4 \times 307$. Hãy nhìn @fig:s4-lmul-col-four (b).

- Hàng đơn vị: $4 \times 7 = 28$. Viết 8, nhớ 2 chục.
- Hàng chục: $4 \times 0 = 0$, và $0 + 2 = 2$. Viết 2. Không có gì để nhớ.
- Hàng trăm: $4 \times 3 = 12$. Viết 12.

Vậy $4 \times 307 = 1228$. Thử lại bằng các hàng: $4 \times 300 = 1200$ và $4 \times 7 = 28$, và $1200 + 28 = 1228$.
:::

::: pitfall pit:lmul-lost-carry (Chữ số 0 không làm mất số nhớ)
Ben tính được $4 \times 307 = 1208$. Ở hàng chục, bạn ấy nói “4 nhân 0 bằng 0”, và bạn ấy viết 0. Nhưng bạn ấy quên 2 chục đã nhớ từ $4 \times 7 = 28$. Hãy nhân trước, rồi luôn cộng số nhớ: $0 + 2 = 2$. Một lỗi khác là cộng số nhớ trước: $0 + 2 = 2$, rồi $4 \times 2 = 8$. Số nhớ đã là một tích rồi, nên hãy cộng nó sau khi nhân.
:::

::: check chk:lmul-one-digit
1. Tính $5 \times 342$ bằng lưới và theo cột.
2. Tính $7 \times 1268$ theo cột. Hãy viết các số nhớ.
3. Ben tính được $4 \times 509 = 2006$. Hãy tìm lỗi của bạn ấy, và tìm đáp án đúng.
:::
