---
title: Chia theo tỉ số
source: content/S9-ratio-and-rate/01-ratio/04-sharing-in-a-ratio.md
source_hash: "78cbe310"
translator: agent
reviewed_by: ""
---

Mai và Leo cùng sưu tầm hình dán. Mai trả 3 đồng xu và Leo trả 4 đồng xu cho một gói 35 hình dán. Hai bạn thỏa thuận chia các hình dán theo tỉ số số tiền mỗi bạn đã trả, $3 : 4$. Mỗi bạn được bao nhiêu hình dán? Chia mỗi bạn một nửa thì không công bằng, vì Leo trả nhiều hơn. Chia 3 hình dán và 4 hình dán thì chỉ dùng 7 trong 35 hình. Ta cần những phần chia dùng hết 35 hình dán và giữ đúng tỉ số $3 : 4$.

## Phương pháp các ô bằng nhau

Vẽ phần của Mai thành 3 ô và phần của Leo thành 4 ô cùng cỡ, như trong @fig:rat-share. Gộp lại, các thanh có 7 ô bằng nhau, và chúng chứa cả 35 hình dán. Vậy mỗi ô chứa $35 \div 7 = 5$ hình dán. Mai được 3 ô, tức là $3 \times 5 = 15$ hình dán, và Leo được 4 ô, tức là $4 \times 5 = 20$ hình dán.

::: figure fig:rat-share {fig=s9-rat-share width=0.85}
Chia 35 hình dán theo tỉ số $3 : 4$. Hai thanh có tất cả 7 ô bằng nhau, nên mỗi ô là $35 \div 7 = 5$. 3 ô của Mai là 15 và 4 ô của Leo là 20.
:::

Hãy kiểm tra đáp số theo hai cách. Các phần chia dùng hết các hình dán: $15 + 20 = 35$. Các phần chia theo tỉ số $3 : 4$: 15 là 5 nhóm 3, và 20 là 5 nhóm 4, nên cứ 3 hình dán cho Mai thì có 4 hình dán cho Leo.

::: definition def:rat-share (Chia theo tỉ số) {lean="none: the name of a method; the proposition below states what the method gives"}
**Chia theo tỉ số** $a : b$ nghĩa là chia một lượng thành hai phần sao cho các phần theo tỉ số $a : b$ và gộp lại thì được cả lượng đó.
:::

Cách nói này cũng dùng cho ba phần trở lên. Chia theo tỉ số $a : b : c$ nghĩa là chia lượng đó thành ba phần theo tỉ số này.

::: proposition prop:rat-share (Chia theo tỉ số)
Một lượng $T$ được chia theo tỉ số $a : b$. Đặt $u = T \div (a + b)$. Khi đó các phần là $a \times u$ và $b \times u$. Hai phần này theo tỉ số $a : b$, và tổng của chúng bằng $T$.
:::

::: proof
Vẽ phần thứ nhất thành $a$ ô và phần thứ hai thành $b$ ô, và đặt $u$ vào mỗi ô. Khi đó phần thứ nhất là $a \times u$ và phần thứ hai là $b \times u$. Mọi ô chứa cùng một lượng, và cứ $a$ ô ở phần thứ nhất thì có $b$ ô ở phần thứ hai. Vậy các phần theo tỉ số $a : b$. Tổng của chúng là $a$ ô chứa $u$ và $b$ ô chứa $u$, tức là $a + b$ ô chứa $u$. Mỗi ô là $T \div (a + b)$, nên $a + b$ ô là cả lượng $T$.
:::

Số $u$ là cỡ của một ô. Với các hình dán, $u = 35 \div 7 = 5$. Chứng minh cũng cho bạn biết vì sao phương pháp dùng được cho mọi lượng: các ô luôn cộng lại thành toàn thể, vì có $a + b$ ô và mỗi ô là $\tfrac{1}{a + b}$ của toàn thể. Đây lại là @prop:rat-part-to-whole.

::: example ex:rat-share-money (Chia một giải thưởng)
Ba người bạn giành một giải thưởng 120 đồng xu trong một cuộc thi đố vui. Họ chia giải thưởng theo tỉ số $1 : 2 : 3$, theo số câu trả lời mà mỗi người đã đưa ra. Mỗi người được bao nhiêu?

Bước 1. Đếm các ô. Tỉ số có tất cả $1 + 2 + 3 = 6$ ô.

Bước 2. Tìm cỡ của một ô. $120 \div 6 = 20$, nên một ô là 20 đồng xu.

Bước 3. Nhân mỗi số hạng với cỡ của một ô. Các phần là $1 \times 20 = 20$, $2 \times 20 = 40$ và $3 \times 20 = 60$ đồng xu.

Bước 4. Thử lại. $20 + 40 + 60 = 120$, và $20 : 40 : 60$ là 20 nhóm $1 : 2 : 3$.
:::

Bê tông trong @fig:rat-concrete là cùng một loại bài toán: 12 xô được chia theo tỉ số $1 : 2 : 3$. Một ô là $12 \div 6 = 2$ xô.

::: pitfall pit:rat-divide-by-terms (Đừng chia cho từng số hạng)
Để chia 35 theo tỉ số $3 : 4$, Leo chia 35 cho 3 và 35 cho 4. Bạn ấy được khoảng 11.7 và 8.75. Hai số này cộng lại không bằng 35. Hơn nữa, phần của Leo lại nhỏ hơn phần của Mai, nhưng Leo trả nhiều hơn, nên phần của Leo phải lớn hơn. Hãy chia lượng đó cho tổng số ô, $3 + 4 = 7$, rồi nhân với từng số hạng.
:::

## Khi biết một hiệu

Đôi khi bài toán cho hiệu của các phần chứ không cho tổng. Số vỏ sò của Mai và của Leo theo tỉ số $5 : 3$, và Mai có nhiều hơn Leo 12 vỏ sò. Mỗi bạn có bao nhiêu vỏ sò? Hãy vẽ các thanh như ở @fig:rat-share-known (a). Thanh của Mai nhiều hơn thanh của Leo 2 ô, và 2 ô này là 12 vỏ sò nhiều hơn.

::: figure fig:rat-share-known {fig=s9-rat-share-known width=1}
Các bài toán không cho tổng. (a) Vỏ sò theo tỉ số $5 : 3$, Mai có nhiều hơn 12: 2 ô nhiều hơn là 12, nên một ô là 6. (b) Tiền theo tỉ số $2 : 5$, Leo có 14: 2 ô của Leo là 14, nên một ô là 7.
:::

::: example ex:rat-share-difference (Vỏ sò)
Bước 1. Tìm những ô mà lượng đã biết lấp đầy. Mai có 5 ô và Leo có 3 ô, nên Mai có nhiều hơn $5 - 3 = 2$ ô. 2 ô này là 12 vỏ sò.

Bước 2. Tìm cỡ của một ô. $12 \div 2 = 6$ vỏ sò.

Bước 3. Nhân mỗi số hạng với cỡ của một ô. Mai có $5 \times 6 = 30$ vỏ sò và Leo có $3 \times 6 = 18$ vỏ sò.

Bước 4. Thử lại. $30 - 18 = 12$, và 30 và 18 là 6 nhóm 5 và 6 nhóm 3.
:::

## Khi biết một phần

Đôi khi bài toán cho một phần. Tỉ số của số tiền của Leo với số tiền của Mai là $2 : 5$, và Leo có 14 đồng xu. Mai có bao nhiêu, và cả hai bạn có tất cả bao nhiêu? Trong @fig:rat-share-known (b), 2 ô của Leo chứa 14 đồng xu, nên một ô là $14 \div 2 = 7$ đồng xu. Mai có 5 ô, tức là $5 \times 7 = 35$ đồng xu. Cả hai bạn có 7 ô, tức là $7 \times 7 = 49$ đồng xu.

Ba bài toán của mục này có chung một phương pháp. Hãy tìm xem số đã biết lấp đầy những ô nào: tất cả các ô, các ô nhiều hơn, hay các ô của một phần. Chia để tìm một ô. Rồi nhân để tìm điều câu hỏi cần.

::: example ex:rat-share-recipe (Trở lại với bánh kếp)
Công thức của Mai dùng 3 cốc bột mì cho mỗi 2 quả trứng, và bạn ấy có 10 quả trứng. Vẽ bột mì thành 3 ô và trứng thành 2 ô, như trong @fig:rat-bars. Số đã biết lấp đầy các ô của một đại lượng: 2 ô trứng chứa 10 quả trứng. Vậy một ô là $10 \div 2 = 5$, và lượng bột mì là $3 \times 5 = 15$ cốc. Đây là đáp số của @ex:rat-scale-batches, tìm theo một cách khác.
:::

::: check chk:rat-share
1. Chia 45 đồng xu theo tỉ số $4 : 5$.
2. Chia 60 m dây theo tỉ số $1 : 2 : 3$.
3. Hoa hồng đỏ và hoa hồng trắng trong một khu vườn theo tỉ số $3 : 1$. Số hoa hồng đỏ nhiều hơn số hoa hồng trắng 24 bông. Có bao nhiêu bông hoa hồng mỗi màu?
4. Tuổi của Mai và tuổi của bà Mai theo tỉ số $1 : 6$. Mai 11 tuổi. Bà của Mai bao nhiêu tuổi?
:::
