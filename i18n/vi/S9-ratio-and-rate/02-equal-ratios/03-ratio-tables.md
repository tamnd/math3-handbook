---
title: Bảng tỉ số
source: content/S9-ratio-and-rate/02-equal-ratios/03-ratio-tables.md
source_hash: "dad3d4ad"
translator: agent
reviewed_by: ""
---

Bánh kếp của Chương 1 dùng 2 quả trứng cho mỗi 3 cốc bột mì. Mai muốn nấu cho 2 người, cho 8 người và cho cả một lớp 30 người. Bạn ấy cần một danh sách lượng trứng và bột mì giữ nguyên cách pha. Một bảng đặt tất cả các tỉ số bằng nhau này vào một chỗ, để bạn ấy có thể đọc từng lượng từ bảng.

## Hàng, cột và các bước chuyển

::: definition def:eqr-table (Bảng tỉ số) {lean="none: a layout of equivalent ratios; the propositions of this section give the content"}
Một **bảng tỉ số** là một bảng có hai hàng, mỗi hàng cho một đại lượng. Mỗi cột chứa một cặp số, và tất cả các cột đều theo cùng một tỉ số.
:::

@fig:eqr-table là một bảng tỉ số cho món bánh kếp. Cột được đánh dấu là công thức, $2 : 3$. Mỗi cột khác có được từ cột đó bằng một bước chuyển, mà các mũi tên vòng cho thấy. Ở phía trên, $\div 2$ cho 1 quả trứng và 1.5 cốc, và $\times 2$ cho 4 quả trứng và 6 cốc. Thêm một lần $\times 2$ cho 8 quả trứng và 12 cốc. Ở dưới bảng, $\times 5$ cho 10 quả trứng và 15 cốc.

::: figure fig:eqr-table {fig=s9-eqr-table width=1}
Một bảng tỉ số cho 2 quả trứng cho mỗi 3 cốc bột mì. Cột được đánh dấu là công thức. Mỗi mũi tên vòng nhân hoặc chia cả hai hàng với cùng một số, nên mọi cột đều theo tỉ số $2 : 3$.
:::

Một bước chuyển luôn tác động lên cả cột. Khi bạn nhân số trứng với 2, bạn cũng phải nhân số cốc với 2. Đó là @prop:eqr-same-mix, nên mỗi cột mới theo cùng tỉ số với cột cũ. Các cột không cần theo thứ tự, và bảng không cần bắt đầu từ công thức.

Còn một bước chuyển thứ ba. Hãy nhìn cột 4 quả trứng và cột 6 quả trứng. Cột thứ nhất là $4 : 6$ và cột thứ hai là $6 : 9$. Cộng chúng lại: $4 + 6 = 10$ quả trứng và $6 + 9 = 15$ cốc. Cột $10 : 15$ cũng có trong bảng. @fig:eqr-add-columns cho thấy tổng này.

::: figure fig:eqr-add-columns {fig=s9-eqr-add-columns width=0.7}
Cộng hai cột của một bảng tỉ số. $4 : 6$ và $6 : 9$ đều theo tỉ số $2 : 3$, và tổng $10 : 15$ của chúng cũng theo tỉ số $2 : 3$.
:::

::: proposition prop:eqr-add-columns (Cộng hai cột)
Nếu hai cột của một bảng tỉ số theo tỉ số $a : b$, thì cột mà bạn được khi cộng chúng lại cũng theo tỉ số $a : b$.
:::

::: proof
Cột thứ nhất theo tỉ số $a : b$, nên nó là một số $s$ nhóm $a : b$. Hai số của nó là $s \times a$ và $s \times b$. Tương tự, cột thứ hai là $t$ nhóm $a : b$, với các số $t \times a$ và $t \times b$. Gộp tất cả các nhóm lại. Có $s + t$ nhóm $a : b$, nên hàng trên có $(s + t) \times a$ và hàng dưới có $(s + t) \times b$. Đây là tổng của hai cột, và nó là $s + t$ nhóm $a : b$. Vậy nó theo tỉ số $a : b$.
:::

Với món bánh kếp, $4 : 6$ là 2 nhóm $2 : 3$ và $6 : 9$ là 3 nhóm. Tổng của chúng là 5 nhóm, tức là $10 : 15$. Hai mẻ bột bánh kếp đổ vào một cái âu tạo thành một mẻ lớn hơn có cùng cách pha. Tương tự, bạn có thể lấy một cột lớn trừ đi một cột nhỏ hơn: $10 : 15$ bớt đi $4 : 6$ là $6 : 9$.

Vậy một bảng tỉ số có ba bước chuyển:

- nhân cả hai số của một cột với cùng một số;
- chia cả hai số của một cột cho cùng một số;
- cộng hai cột, hoặc lấy một cột lớn trừ đi một cột nhỏ hơn.

## Phương pháp xây dần

Bạn có thể dùng các bước chuyển để tìm một giá trị còn thiếu. Hãy bắt đầu từ cột mà bạn biết, và xây dần đến số mà bạn muốn.

::: example ex:eqr-build-up (Bút)
4 cái bút giá 10 đồng. 14 cái bút giá bao nhiêu?

Bước 1. Viết cột đã biết: 4 cái bút và 10 đồng. @fig:eqr-build-up cho thấy cả bảng.

Bước 2. Lập những cột dễ cộng. $\times 2$ cho 8 cái bút và 20 đồng. Chia cột đó cho 4 để được 2 cái bút và 5 đồng.

Bước 3. Tìm những cột có số bút cộng lại bằng 14. $14 = 8 + 4 + 2$.

Bước 4. Cộng các cột đó. $20 + 10 + 5 = 35$, nên 14 cái bút giá 35 đồng.
:::

::: figure fig:eqr-build-up {fig=s9-eqr-build-up width=1}
Phương pháp xây dần. Từ 4 cái bút giá 10 đồng, lập 8 cái bút giá 20 đồng và 2 cái bút giá 5 đồng. 14 cái bút là $8 + 4 + 2$, nên chúng giá $20 + 10 + 5 = 35$ đồng.
:::

Có những cách khác để đến 14. Bạn có thể chia $4 : 10$ cho 2 để được 2 cái bút giá 5 đồng, rồi nhân với 7 để được 14 cái bút giá 35 đồng. Một cách tốt thường là đi về 1 trước: 1 cái bút giá $10 \div 4 = 2.5$ đồng, nên 14 cái bút giá $14 \times 2.5 = 35$ đồng. Mọi cách đều cho cùng một đáp số, vì mỗi bước chuyển đều giữ nguyên tỉ số.

::: example ex:eqr-table-flour (Bánh kếp cho cả lớp)
30 quả trứng cần bao nhiêu bột mì, với 2 quả trứng cho mỗi 3 cốc?

Bước 1. Tìm một cột có số trứng dễ tính. Bảng của @fig:eqr-table có 10 quả trứng và 15 cốc.

Bước 2. Nhân cột đó với 3. $10 \times 3 = 30$ quả trứng và $15 \times 3 = 45$ cốc.

Bước 3. Kiểm tra tỉ số. $30 \div 2 = 15$ và $45 \div 3 = 15$, nên cột này là 15 nhóm $2 : 3$. Cả lớp cần 45 cốc bột mì.
:::

## Một bảng không phải là bảng tỉ số

Không phải mọi bảng có hai hàng đều là bảng tỉ số. Hãy nhìn bảng này.

| hàng thứ nhất | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- |
| hàng thứ hai | 3 | 5 | 7 | 9 |

Mỗi cột cộng thêm 2 vào cả hai số. Cột thứ nhất là $2 : 3$, nhưng cột thứ hai $4 : 5$ không bằng $2 : 3$, như @sec:same-mix đã chỉ ra. Vậy đây không phải là một bảng tỉ số. Để kiểm tra một bảng, hãy chia mỗi số ở hàng thứ hai cho số ở phía trên nó. Trong một bảng tỉ số, các thương này đều bằng nhau.

::: pitfall pit:eqr-table-add (Các bước chuyển tác động lên cả hai hàng)
Mai có một cột 4 quả trứng và 6 cốc. Bạn ấy muốn có 5 quả trứng, nên bạn ấy cộng thêm 1 quả trứng và 1 cốc và viết 5 và 7. Đó là lỗi cộng của @pit:eqr-add-same. Phép cộng chỉ là một bước chuyển khi bạn cộng cả một cột của bảng. Ở đây Mai có thể cộng cột 1 quả trứng và 1.5 cốc, và được 5 quả trứng và 7.5 cốc.
:::

::: check chk:eqr-ratio-tables
1. Chép lại và điền vào bảng tỉ số cho 3 cốc gạo với 5 cốc nước: gạo 3, 6, 9, 1.5, 30; nước 5, ?, ?, ?, ?.
2. Một bảng tỉ số có các cột $6 : 4$ và $9 : 6$. Dùng một bước chuyển để lập một cột có số 15 ở hàng trên.
3. 6 chai nước ép giá 15 đồng. Dùng phương pháp xây dần để tìm giá của 10 chai.
4. Đây có phải là một bảng tỉ số không? Hàng trên 2, 3, 4; hàng dưới 6, 9, 13.
:::
