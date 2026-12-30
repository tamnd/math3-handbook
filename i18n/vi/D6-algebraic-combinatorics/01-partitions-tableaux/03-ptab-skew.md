---
title: "Bảng Young lệch"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/03-ptab-skew.md
source_hash: "0739bfbc"
translator: agent
reviewed_by: ""
---

Các xích từ $\mu$ đến $\lambda$ chỉ thấy các ô của $\lambda$ không nằm trong $\mu$. Ta đặt tên cho các tập ô như vậy và điền vào chúng các số có thể lặp lại. Sau đó ta chứng minh một tính đối xứng của số cách điền, một tính chất mà thoạt nhìn ta không thấy.

## Biểu đồ lệch

::: definition def:ptab-skew-diagram (Biểu đồ lệch, dải ngang và dải dọc) {lean="none: Mathlib có YoungDiagram nhưng không có biểu đồ lệch"}
Cho $\mu \subseteq \lambda$. **Biểu đồ lệch** $\lambda/\mu$ là tập các ô của $\lambda$ không nằm trong $\mu$, và $\lvert \lambda/\mu \rvert = \lvert \lambda \rvert - \lvert \mu \rvert$ là cỡ của nó. Một biểu đồ lệch là một **dải ngang** nếu không có hai ô nào của nó nằm trong cùng một cột. Nó là một **dải dọc** nếu không có hai ô nào của nó nằm trong cùng một hàng.
:::

Một biểu đồ lệch là một tập ô, không phải một cặp phân hoạch. Các cặp khác nhau có thể cho cùng một tập: cả $(2, 1)/(2)$ và $(1, 1)/(1)$ đều chỉ gồm ô $(2, 1)$. Biểu đồ của $\lambda$ là biểu đồ lệch $\lambda/\emptyset$; ta gọi nó là một hình dạng thẳng. Hàng $i$ của $\lambda/\mu$ gồm các ô $(i, j)$ với $\mu_i < j \leq \lambda_i$, nên hàng không có chỗ hở. Theo phép đối xứng, các cột cũng không có chỗ hở.

Các dải có một mô tả bằng bất đẳng thức. Biểu đồ lệch $\lambda/\mu$ là một dải ngang khi và chỉ khi

$$
\lambda_1 \geq \mu_1 \geq \lambda_2 \geq \mu_2 \geq \lambda_3 \geq \cdots .
$$ {#eq:ptab-interlace}

Thật vậy, các cột không có chỗ hở, nên hai ô trong một cột cho hai ô $(i, j)$ và $(i + 1, j)$ của $\lambda/\mu$, và khi đó $\mu_i < j \leq \lambda_{i+1}$. Ngược lại, nếu $\mu_i < \lambda_{i+1}$ với một $i$ nào đó, thì cả hai ô $(i, \lambda_{i+1})$ và $(i + 1, \lambda_{i+1})$ đều nằm trong $\lambda/\mu$. Chẳng hạn, $(4, 2, 1)/(2, 1)$ là một dải ngang với các ô $(1, 3), (1, 4), (2, 2), (3, 1)$.

## Bảng Young lệch

::: definition def:ptab-skew-tableau (Bảng Young lệch, trọng số) {lean="none: Mathlib chỉ có SemistandardYoungTableau cho các hình dạng thẳng"}
Cho $\lambda/\mu$ là một biểu đồ lệch. Một **bảng Young lệch** có hình dạng $\lambda/\mu$ là một cách điền $T$ các ô của nó bằng các số nguyên dương, không giảm dọc theo mỗi hàng và tăng ngặt xuống dưới theo mỗi cột. Nó cũng được gọi là một bảng Young nửa chuẩn có hình dạng này. Trọng số của nó là dãy $\alpha = (\alpha_1, \alpha_2, \dots)$, trong đó $\alpha_i$ là số các ô chứa số $i$. Gọi $K_{\lambda/\mu, \alpha}$ là số các bảng Young lệch có hình dạng $\lambda/\mu$ và trọng số $\alpha$. Một bảng Young lệch là chuẩn nếu các số trong nó là $1, 2, \dots, \lvert \lambda/\mu \rvert$, mỗi số một lần. Số các bảng Young lệch chuẩn là $f^{\lambda/\mu}$.
:::

Một trọng số là một dãy bất kỳ các số nguyên $\geq 0$ chỉ có hữu hạn số hạng khác không. Các số không có thể đứng giữa các số hạng khác: một bảng Young chứa các số $1, 1, 3$ có trọng số $(2, 0, 1)$, và ta bỏ các số không ở cuối. Nếu tổng của $\alpha$ khác $\lvert \lambda/\mu \rvert$ thì $K_{\lambda/\mu, \alpha} = 0$. Với $\mu = \emptyset$, đây là các [[semistandard-tableau|bảng Young nửa chuẩn]] của D2 (@def:lgv-semistandard-tableau). Nếu thêm nữa $\alpha$ là một phân hoạch thì $K_{\lambda/\emptyset, \alpha}$ là [[kostka-number|số Kostka]] $K_{\lambda\alpha}$ của A8 (@def:ytab-kostka).

Trong bài, ta viết một bảng Young lệch theo các hàng của nó và đặt một dấu chấm cho mỗi ô của $\mu$. Bảng Young lệch $\cdot\, 1\, 2 \,|\, 1\, 3$ có hình dạng $(3, 2)/(1)$ và trọng số $(2, 1, 1)$. Cùng với $\mu$, các ô chứa số không quá $1$, không quá $2$ và không quá $3$ lấp đầy các biểu đồ ngày càng lớn:

$$ (1) \subseteq (2, 1) \subseteq (3, 1) \subseteq (3, 2) . $$

::: lemma lem:ptab-strips (Một bảng Young như một xích các dải) {lean="none: Mathlib không có bảng Young lệch"}
Cho $\mu \subseteq \lambda$ và $m \geq 0$. Các bảng Young lệch có hình dạng $\lambda/\mu$ với các số không quá $m$ tương ứng song ánh với các dãy phân hoạch $\mu = \lambda^{(0)} \subseteq \lambda^{(1)} \subseteq \cdots \subseteq \lambda^{(m)} = \lambda$ trong đó mỗi $\lambda^{(i)}/\lambda^{(i-1)}$ là một dải ngang. Các ô của dải này là các ô chứa số $i$. Vậy trọng số là $\alpha_i = \lvert \lambda^{(i)} \rvert - \lvert \lambda^{(i-1)} \rvert$.
:::

::: proof
Cho $T$ là một bảng Young lệch, và gọi $\lambda^{(i)}$ là $\mu$ cùng với các ô chứa số không quá $i$. Các số không giảm sang phải và xuống dưới, nên $\lambda^{(i)}$ là một biểu đồ. Các ô chứa số $i$ nằm trong các cột khác nhau, vì các cột tăng ngặt. Vậy chúng lập thành một dải ngang. Ngược lại, cho một dãy các dải, và viết $i$ vào các ô của $\lambda^{(i)}/\lambda^{(i-1)}$. Một ô nằm bên trái một ô khác trong cùng hàng, hoặc nằm trên ô đó trong cùng cột, đi vào dãy ở cùng bước hoặc ở một bước trước đó. Vậy các hàng và các cột không giảm. Không có hai số bằng nhau nào nằm trong cùng một cột, nên các cột tăng ngặt.
:::

Với trọng số $(1, 1, \dots, 1)$, các dải là các ô đơn, và bổ đề nói rằng $f^{\lambda/\mu}$ là số các xích bão hòa từ $\mu$ đến $\lambda$. Với $\mu = \emptyset$, đây là phần 3 của @prop:ptab-chains.

## Thứ tự của trọng số không quan trọng

Ta hãy đếm các bảng Young lệch có hình dạng $(3, 2)/(1)$ cho ba trọng số chỉ khác nhau về thứ tự.

| Trọng số | Bảng Young lệch |
| --- | --- |
| $(2, 1, 1)$ | hàng $1\,1$, $2\,3$; hàng $1\,2$, $1\,3$; hàng $1\,3$, $1\,2$ |
| $(1, 2, 1)$ | hàng $1\,2$, $2\,3$; hàng $1\,3$, $2\,2$; hàng $2\,2$, $1\,3$ |
| $(1, 1, 2)$ | hàng $1\,2$, $3\,3$; hàng $1\,3$, $2\,3$; hàng $2\,3$, $1\,3$ |

Mỗi lần số đó đều là 3, dù không có quy tắc nào cho các bảng Young đối xử với các số 1, 2 và 3 như nhau. Đây là một sự kiện tổng quát. Đó là lý do các tổng theo bảng Young trong Chương 4 đối xứng theo các biến của chúng.

::: theorem thm:ptab-bender-knuth (Trọng số theo thứ tự bất kỳ) {lean="none: Mathlib không có bảng Young lệch và không có phép đối hợp Bender-Knuth"}
Cho $\lambda/\mu$ là một biểu đồ lệch, và giả sử trọng số $\beta$ nhận được từ trọng số $\alpha$ bằng một hoán vị các số hạng của nó, kể cả các số không. Khi đó

$$ K_{\lambda/\mu, \alpha} = K_{\lambda/\mu, \beta} . $$
:::

Chỉ cần đổi chỗ hai số hạng kề nhau $\alpha_i$ và $\alpha_{i+1}$. Ta tìm một ánh xạ giữa các bảng Young đổi chỗ số các ô chứa $i$ và số các ô chứa $i + 1$. Nếu đổi mỗi $i$ thành $i + 1$ và ngược lại, ta sẽ phá vỡ các cột chứa cả hai số. Kế hoạch của chứng minh có bốn bước:

1. Không chạm vào các cột chứa cả $i$ và $i + 1$, và gọi các số $i$ và $i + 1$ còn lại là tự do.
2. Chỉ ra rằng các số tự do của một hàng đứng liền nhau.
3. Trong mỗi hàng có $a$ số $i$ tự do và $b$ số $i + 1$ tự do, viết $b$ số $i$ rồi đến $a$ số $i + 1$.
4. Kiểm tra rằng kết quả là một bảng Young lệch có cùng các ô tự do, để ánh xạ tự đảo ngược chính nó.

@fig:ptab-bender-knuth cho thấy một trường hợp.

::: figure fig:ptab-bender-knuth {fig=d6-ptab-bender-knuth width=1.0}
Phép đối hợp với $i = 2$ trên một bảng Young lệch có hình dạng $(7, 4, 2)/(2)$. Một đường màu xám nối số 2 và số 3 của một cột chứa cả hai số. Các ô tô màu là tự do. Trong hàng 1, hai số 2 tự do và một số 3 tự do trở thành một số 2 và hai số 3. Trong hàng 3, một số 2 tự do trở thành một số 3. Trọng số $(1, 6, 4)$ trở thành $(1, 4, 6)$.
:::

::: proof
Cho $T$ là một bảng Young lệch có hình dạng $\lambda/\mu$, và cố định $i \geq 1$. Mỗi cột chứa nhiều nhất một số $i$ và nhiều nhất một số $i + 1$. Nếu cột chứa cả hai, thì $i + 1$ đứng ngay dưới $i$, vì cột không có chỗ hở và không có số nguyên nào nằm giữa hai số đó. Trong trường hợp này ta gọi hai số đó là ghép. Một số $i$ hoặc $i + 1$ không ghép là tự do.

*Các số tự do đứng liền nhau.* Các số $i$ và $i + 1$ của hàng $r$ lập thành một khối. Ta khẳng định rằng khối này, đọc từ trái sang phải, là: $i$ ghép, $i$ tự do, $i + 1$ tự do, $i + 1$ ghép. Giả sử số $i$ trong ô $(r, j)$ là ghép, và ô $(r, j')$ với $j' < j$ cũng chứa $i$. Khi đó $(r + 1, j)$ chứa $i + 1$. Ô $(r + 1, j')$ nằm trong $\lambda/\mu$, vì $\mu_{r+1} \leq \mu_r < j' < j \leq \lambda_{r+1}$. Số trong ô này lớn hơn $i$ và không quá $i + 1$, nên nó là $i + 1$, và số $i$ trong $(r, j')$ là ghép. Bây giờ giả sử số $i + 1$ trong $(r, j)$ là ghép, và ô $(r, j')$ với $j' > j$ cũng chứa $i + 1$. Khi đó $(r - 1, j)$ chứa $i$. Ô $(r - 1, j')$ nằm trong $\lambda/\mu$, vì $\mu_{r-1} < j < j' \leq \lambda_r \leq \lambda_{r-1}$. Số trong ô này nhỏ hơn $i + 1$ và ít nhất bằng $i$, nên nó là $i$, và số $i + 1$ trong $(r, j')$ là ghép. Điều này chứng minh khẳng định.

*Ánh xạ.* Trong mỗi hàng, gọi $a$ là số các số $i$ tự do và $b$ là số các số $i + 1$ tự do. Vào $a + b$ ô tự do của hàng, viết $b$ số $i$ và bên phải chúng viết $a$ số $i + 1$. Mọi số khác giữ nguyên. Gọi kết quả là $T^*$.

*$T^*$ là một bảng Young lệch.* Theo khẳng định, các hàng của $T^*$ không giảm. Một cột của $T$ có một số tự do thì có đúng một số thuộc $\{i, i + 1\}$. Mọi số phía trên số này nhỏ hơn $i$, và mọi số phía dưới nó lớn hơn $i + 1$. Vậy cột vẫn tăng ngặt khi số này đổi giữa $i$ và $i + 1$. Các cột không có số tự do không thay đổi.

*Ánh xạ tự đảo ngược chính nó.* Một cột của $T^*$ chứa cả $i$ và $i + 1$ khi và chỉ khi cùng cột đó của $T$ chứa cả hai số. Vậy $T^*$ có cùng các ô tự do như $T$. Trong mỗi hàng của $T^*$ có $b$ số $i$ tự do và $a$ số $i + 1$ tự do. Ánh xạ lại viết $a$ số $i$ và $b$ số $i + 1$, nên $(T^*)^* = T$.

*Trọng số.* Gọi $p$ là số các cột chứa cả $i$ và $i + 1$. Gọi $A$ là tổng số các số $i$ tự do trong $T$, và $B$ là tổng số các số $i + 1$ tự do. Khi đó $\alpha_i = p + A$ và $\alpha_{i+1} = p + B$. Trọng số của $T^*$ có $p + B$ ở vị trí $i$ và $p + A$ ở vị trí $i + 1$, và không có gì khác thay đổi. Vậy $T \mapsto T^*$ là một song ánh giữa các bảng Young lệch có trọng số $\alpha$ và các bảng Young lệch có trọng số nhận được từ $\alpha$ khi đổi chỗ $\alpha_i$ và $\alpha_{i+1}$.

*Hoán vị bất kỳ.* Chọn $N$ sao cho $\alpha_i = \beta_i = 0$ với mọi $i > N$. $N$ số hạng đầu của $\alpha$ và của $\beta$ là cùng các số theo một thứ tự khác, vì các số hạng khác không của chúng trùng nhau, kể cả số lần xuất hiện. Một danh sách hữu hạn có thể được đưa về thứ tự bất kỳ bằng các phép đổi chỗ hai phần tử kề nhau. Mỗi phép đổi chỗ giữ nguyên số các bảng Young lệch.
:::

Ánh xạ $T \mapsto T^*$ là **phép đối hợp Bender-Knuth** với $i$. Nó là một [[involution|phép đối hợp]] trên mọi bảng Young lệch có một hình dạng cho trước, chứ không phải một phép đối hợp [[sign-reversing-involution|đổi dấu]] như trong D2. Các điểm bất động của nó là các bảng Young có $a = b$ trong mọi hàng.

::: example ex:ptab-bk-two-rows (Hai hàng có số tự do) {lean="none: một ví dụ tính cụ thể"}
Lấy bảng Young của @fig:ptab-bender-knuth, với $i = 2$ và các hàng

$$ \cdot\, \cdot\, 2\, 2\, 2\, 2\, 3 , \qquad 1\, 2\, 3\, 3 , \qquad 2\, 3 . $$

Các cột 2, 3 và 4 chứa cả một số 2 và một số 3. Trong hàng 1, hai số 2 đầu tiên là ghép, nên còn lại hai số 2 tự do và một số 3 tự do, trong các cột 5, 6 và 7. Hàng 2 không có số tự do: số 2 của nó ghép với số 3 bên dưới, và các số 3 của nó ghép với các số 2 bên trên. Hàng 3 có một số 2 tự do ở cột 1. Phép đối hợp cho các hàng

$$ \cdot\, \cdot\, 2\, 2\, 2\, 3\, 3 , \qquad 1\, 2\, 3\, 3 , \qquad 3\, 3 . $$

Bây giờ cột 1 chứa 1 và 3. Một bước thứ hai đưa bảng Young đầu tiên trở lại.
:::

Với các hình dạng thẳng, A8 cho một mối liên hệ: theo [[young-rule|quy tắc Young]], khi $\alpha$ là một phân hoạch, $K_{\lambda\alpha}$ là bội của $\chi^\lambda$ trong một môđun hoán vị. Chứng minh trên không cần môđun nào, và đúng cho các hình dạng lệch và cho mọi trọng số.

Các phép đối hợp với $i$ và với $j$ giao hoán với nhau nếu $\lvert i - j \rvert \geq 2$. Với $i$ và $i + 1$, chúng không thỏa mãn hệ thức $(1\ 2)(2\ 3)(1\ 2) = (2\ 3)(1\ 2)(2\ 3)$ của các chuyển vị trong $S_3$: bảng Young với các hàng $1\,2$ và $3$ cho thấy điều này với $i = 1$. Vậy chúng không cho một tác động của một nhóm đối xứng lên các bảng Young. Định lý chỉ cần các con số, nên điều này không gây hại gì.

::: check chk:ptab-skew
1. Biểu đồ lệch nào trong các biểu đồ $(4, 2)/(2)$, $(3, 3)/(2)$ và $(3, 2, 1)/(2, 1)$ là dải ngang? Biểu đồ nào là dải dọc?
2. Áp dụng phép đối hợp Bender-Knuth với $i = 1$ cho bảng Young với các hàng $1\,1\,1\,2$ và $2\,3$.
3. Vì sao $K_{\lambda/\mu, (0, 2, 1)} = K_{\lambda/\mu, (2, 1)}$ với mỗi biểu đồ lệch $\lambda/\mu$?
:::
