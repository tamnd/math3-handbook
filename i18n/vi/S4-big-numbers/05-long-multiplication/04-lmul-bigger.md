---
title: Các số lớn hơn
source: content/S4-big-numbers/05-long-multiplication/04-lmul-bigger.md
source_hash: "f979197a"
translator: agent
reviewed_by: ""
---

Số thứ nhất có thể có ba chữ số, bốn chữ số hoặc nhiều hơn. Phép nhân nhiều chữ số vẫn có một dòng cho mỗi chữ số của số thứ hai. Chỉ có các dòng là dài hơn.

## Ba chữ số nhân hai chữ số

Một hộp đựng 128 cây bút sáp màu. 34 hộp có bao nhiêu cây bút sáp màu? Chúng ta cần tính $128 \times 34$. Trước hết hãy nhìn lưới trong @fig:s4-lmul-grid-six. Hãy tách 128 thành 100, 20 và 8, và tách 34 thành 30 và 4. Lưới có sáu phần.

::: figure fig:s4-lmul-grid-six {fig=s4-lmul-grid-six width=1}
Lưới cho $128 \times 34$. Lưới này không đúng tỉ lệ. Hàng 30 chứa $3000 + 600 + 240 = 3840$. Hàng 4 chứa $400 + 80 + 32 = 512$. Tích là $3840 + 512 = 4352$.
:::

Hàng 4 là $128 \times 4 = 512$. Hàng 30 là $128 \times 30 = 3840$. Đây là hai dòng của phép nhân nhiều chữ số.

1. *Nhân với hàng đơn vị.* $8 \times 4 = 32$, nên viết 2 và nhớ 3. Rồi $2 \times 4 = 8$, và $8 + 3 = 11$, nên viết 1 và nhớ 1. Rồi $1 \times 4 = 4$, và $4 + 1 = 5$. Dòng thứ nhất là 512.
2. *Viết chữ số 0* vào hàng đơn vị của dòng thứ hai.
3. *Nhân với hàng chục.* $128 \times 3 = 384$. Dòng thứ hai là 3840.
4. *Cộng các dòng.* $512 + 3840 = 4352$.

Vậy 34 hộp đựng 4352 cây bút sáp màu.

::: proposition prop:lmul-any-length (Số phía trên có bao nhiêu chữ số cũng được)
Nhân một số có bao nhiêu chữ số cũng được với một số có hai chữ số. Dòng thứ nhất là số đó nhân với chữ số hàng đơn vị. Dòng thứ hai là số đó nhân với chữ số hàng chục, với một chữ số 0 ở hàng đơn vị. Tích là tổng của hai dòng.
:::

::: proof (Vì sao lại như vậy)
Hãy tách số thứ hai thành các chục và các đơn vị của nó, nhưng không tách số thứ nhất. Khi đó lưới có hai hàng, như trong @fig:s4-lmul-grid-six: một hàng cho các đơn vị và một hàng cho các chục. Mỗi hàng là số thứ nhất nhân với một phần của số thứ hai. Hàng cho các chục gồm các chục, nên chữ số hàng đơn vị của nó là 0. Hai hàng tạo thành cả lưới, nên tổng của chúng là tích.
:::

## Bốn chữ số nhân hai chữ số

Các bước vẫn như vậy với bốn chữ số. Mỗi dòng dài thêm một chữ số.

::: example ex:lmul-4836x27 (Bốn chữ số nhân hai chữ số)
Một máy in in 4836 trang mỗi ngày. Trong 27 ngày máy in đó in được bao nhiêu trang? Tính $4836 \times 27$. Hãy nhìn @fig:s4-lmul-4836x27 (a).

- Dòng thứ nhất: $4836 \times 7$. Hàng đơn vị: $6 \times 7 = 42$, viết 2, nhớ 4. Hàng chục: $3 \times 7 = 21$, $21 + 4 = 25$, viết 5, nhớ 2. Hàng trăm: $8 \times 7 = 56$, $56 + 2 = 58$, viết 8, nhớ 5. Hàng nghìn: $4 \times 7 = 28$, $28 + 5 = 33$. Dòng thứ nhất là $33\,852$.
- Dòng thứ hai: viết 0. Rồi $4836 \times 2 = 9672$. Dòng thứ hai là $96\,720$.
- Cộng: $33\,852 + 96\,720 = 130\,572$.

Vậy máy in in được $130\,572$ trang trong 27 ngày.
:::

::: figure fig:s4-lmul-4836x27 {fig=s4-lmul-4836x27 width=0.85}
Hai phép nhân nhiều chữ số. (a) $4836 \times 27$: các dòng là $33\,852$ và $96\,720$, và tích là $130\,572$. (b) $305 \times 42$: các dòng là 610 và $12\,200$, và tích là $12\,810$. Các chữ số 0 giữ chỗ được đánh dấu.
:::

::: example ex:lmul-305x42 (Một chữ số 0 bên trong số phía trên)
Tính $305 \times 42$. Hãy nhìn @fig:s4-lmul-4836x27 (b). Dòng thứ nhất: $305 \times 2 = 610$. Dòng thứ hai: viết 0, rồi $305 \times 4 = 1220$, nên dòng đó là $12\,200$. Cộng: $610 + 12\,200 = 12\,810$. Chữ số 0 của 305 cho một chữ số 0 ở mỗi dòng: không có chục nào để nhân.
:::

::: pitfall pit:lmul-lost-zero (Giữ lại chữ số 0 của số phía trên)
Ben tính được $305 \times 2 = 61$. Bạn ấy đã bỏ qua 0 chục của 305. Nhưng 305 là 3 trăm và 5 đơn vị, nên $305 \times 2$ là 6 trăm và 10 đơn vị, tức là 610. Khi tính theo cột, 0 chục cho 0 chục, và bạn viết chữ số 0. Một phép thử ngắn tìm ra lỗi này: $305 \times 2$ lớn hơn $300 \times 2 = 600$, nên 61 là quá nhỏ.
:::

::: check chk:lmul-bigger
1. Đặt tính rồi tính $216 \times 34$. Hãy vẽ cả lưới sáu phần.
2. Tính $1205 \times 23$.
3. Một hộp đựng 144 chiếc bút chì. 36 hộp có bao nhiêu chiếc bút chì?
:::
