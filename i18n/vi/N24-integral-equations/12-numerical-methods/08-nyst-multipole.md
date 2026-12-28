---
title: "Phương pháp đa cực nhanh"
source: content/N24-integral-equations/12-numerical-methods/08-nyst-multipole.md
source_hash: "c7478d78"
translator: agent
reviewed_by: ""
---

Một đường cong với $N$ nút cho một ma trận gồm $N^2$ số. Mỗi phép nhân ma trận này với một vectơ cần $N^2$ phép nhân số, và một phép khử cần khoảng $\frac{2N^3}{3}$ phép toán. Với $N = 10^5$, ma trận cần 80 gigabyte. Nhưng các phần tử của ma trận là các giá trị của một hàm đơn giản duy nhất, lôgarit của khoảng cách hoặc một đạo hàm của nó. Bây giờ ta tính các tích ấy đến một độ chính xác cho trước mà không bao giờ lập ma trận. Số phép toán chỉ tăng tỉ lệ với $N$.

Bài toán là như sau. Cho $z_1, \dots, z_N$ là các điểm của mặt phẳng, viết dưới dạng số phức, với các điện tích $q_1, \dots, q_N$. Ta cần $N$ tổng
$$ V_i = \sum_{j \ne i} q_j \log |z_i - z_j| , \qquad 1 \le i \le N . $$ {#eq:nyst-sums}
Với các điện tích thực, $V_i$ là phần thực của $\sum_j q_j \log(z_i - z_j)$. Lôgarit phức có nhiều giá trị, và chúng khác nhau những bội của $2\pi i$. Trong mỗi công thức, ta nói rõ là lấy giá trị nào. Cách chọn này làm tổng thay đổi một lượng bằng $2\pi i$ nhân với một số thực, và phần thực giữ nguyên.

## Một đám điện tích nhìn từ xa

::: theorem thm:nyst-multipole (Khai triển đa cực) {lean="none: thư viện không có phép cộng nhanh các thế vị"}
Cho các điện tích $q_j \in \mathbb{C}$ nằm tại các điểm với $|z_j| \le R$, cho $A = \sum_j |q_j|$, và đặt
$$ Q = \sum_j q_j , \qquad a_k = -\frac1k \sum_j q_j z_j^k \quad (k \ge 1) . $$ {#eq:nyst-multipole-coefficients}
Cho $c > 1$ và $|z| \ge cR$. Với một giá trị cố định của $\log z$, cho $\log(z - z_j)$ là giá trị $\log z + \operatorname{Log} \big( 1 - \frac{z_j}{z} \big)$ với lôgarit chính. Khi đó với mỗi $p \ge 0$,
$$ \Big| \sum_j q_j \log(z - z_j) - Q \log z - \sum_{k=1}^p \frac{a_k}{z^k} \Big| \le \frac{A}{(p + 1)(c - 1)} \, c^{-p} . $$ {#eq:nyst-multipole-error}
:::

::: proof
Với $|w| < 1$, ta có $\operatorname{Log}(1 - w) = -\sum_{k \ge 1} \frac{w^k}{k}$. Ta dùng công thức này với $w = \frac{z_j}{z}$, trong đó $|w| \le \frac1c$. Tổng theo $j$ là $Q \log z + \sum_{k \ge 1} a_k z^{-k}$. Phần còn lại sau $p$ số hạng không vượt quá
$$ \sum_{k > p} \frac{A c^{-k}}{k} \le \frac{A}{p + 1} \cdot \frac{c^{-p-1}}{1 - \frac1c} = \frac{A \, c^{-p}}{(p + 1)(c - 1)} . $$
:::

Đây là một **khai triển đa cực**. Số hạng $Q \log z$ là thế vị của toàn bộ điện tích đặt tại tâm, $\frac{a_1}{z}$ là thế vị của một lưỡng cực, và các số hạng tiếp theo ứng với các chi tiết nhỏ hơn của đám. Mỗi số hạng thêm vào chia cận cho $c$, và số điện tích không có mặt trong cận. Vậy $p + 1$ số thay được cho cả đám, cùng một lúc đối với mọi điểm ở ngoài hình tròn bán kính $cR$. Các hệ số cần $Np$ phép nhân.

::: example ex:nyst-charges (Một trăm điện tích)
Một bộ sinh số ngẫu nhiên cho 100 điểm trong hình tròn đơn vị và các điện tích giữa $-1$ và 1. Ở đây $A = 48.86$ và $Q = -2.67$. Bảng cho sai số lớn nhất của phần thực tại 360 điểm của đường tròn $|z| = 2$, và cận của @thm:nyst-multipole với $c = 2$.

| $p$ | 2 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- |
| sai số lớn nhất | $.19$ | $4.3 \cdot 10^{-3}$ | $1.4 \cdot 10^{-4}$ | $5.1 \cdot 10^{-8}$ |
| cận | $4.1$ | $.25$ | $4.3 \cdot 10^{-3}$ | $2.2 \cdot 10^{-6}$ |

Sai số nhỏ hơn cận, vì các điện tích có dấu khác nhau và ít điện tích nằm gần mép hình tròn. Tốc độ thì như nhau. @fig:nyst-multipole cho thấy sai số ở xung quanh hình tròn.
:::

::: figure fig:nyst-multipole {fig=n24-nyst-multipole width=0.62}
Một trăm điện tích của @ex:nyst-charges trong hình tròn đơn vị (chấm đặc cho điện tích dương và chấm rỗng cho điện tích âm). Độ đậm nhạt cho thấy sai số của khai triển đa cực với $p = 10$ ở ngoài hình tròn: phần tối nhất có sai số trên $10^{-2}$, và mỗi bậc sáng hơn ứng với một hệ số 100. Trên đường tròn nét đứt $|z| = 2$, sai số không vượt quá $1.4 \cdot 10^{-4}$.
:::

## Ba phép dời tâm

Một đám là không đủ. Các điểm $z_i$ cũng là vị trí của các điện tích, và không có tâm nào mà tất cả chúng đều ở xa. Phương pháp dùng nhiều đám nhỏ với các tâm riêng, và chuyển từ tâm này sang tâm khác mà không quay lại các điện tích.

::: lemma lem:nyst-translations (Ba phép dời tâm) {lean="none: thư viện không có phép cộng nhanh các thế vị"}
Cho $p \ge 1$.

1. *Từ đa cực sang đa cực.* Cho $Q, a_1, \dots, a_p$ là các hệ số @eq:nyst-multipole-coefficients của một đám đối với tâm $z_0$, tức là với $(z_j - z_0)^k$ thay cho $z_j^k$. Các hệ số của cùng đám này đối với tâm 0 là $Q$ và
$$ b_l = -\frac{Q z_0^l}{l} + \sum_{k=1}^l \binom{l-1}{k-1} a_k z_0^{l-k} , \qquad 1 \le l \le p . $$ {#eq:nyst-shift}
2. *Từ đa cực sang địa phương.* Cho đám nằm trong hình tròn $|z - z_0| \le R$ với $|z_0| \ge (c + 1)R$ và $c > 1$, và cho $Q, a_1, \dots, a_p$ như trong phần 1. Đặt
$$ b_0 = Q \log(-z_0) + \sum_{k=1}^p (-1)^k \frac{a_k}{z_0^k} , \qquad b_l = \frac{1}{z_0^l} \Big( -\frac Ql + \sum_{k=1}^p (-1)^k \binom{l+k-1}{k-1} \frac{a_k}{z_0^k} \Big) \quad (l \ge 1) . $$ {#eq:nyst-to-local}
Ở đây $\log(-z_0)$ là một giá trị tùy ý, và $\log(z - z_j) = \log(-z_0) + \operatorname{Log} \big( 1 - \frac{z - (z_j - z_0)}{z_0} \big)$. Khi đó với $|z| \le R$,
$$ \Big| \sum_j q_j \log(z - z_j) - \sum_{l=0}^p b_l z^l \Big| \le \frac{2A}{(p + 1)(c - 1)} \, c^{-p} . $$ {#eq:nyst-local-error}
3. *Từ địa phương sang địa phương.* Với mỗi $z_1$, ta có $\sum_{l=0}^p b_l z^l = \sum_{l=0}^p b'_l (z - z_1)^l$ với
$$ b'_l = \sum_{k=l}^p \binom kl b_k z_1^{k-l} . $$ {#eq:nyst-shift-local}
:::

::: proof
Đặt $s_j = z_j - z_0$.

1. Theo định lý nhị thức, $-\frac1l \sum_j q_j (z_0 + s_j)^l = -\frac1l Q z_0^l - \sum_{k=1}^l \frac1l \binom lk z_0^{l-k} \sum_j q_j s_j^k$. Vì $\frac1l \binom lk = \frac1k \binom{l-1}{k-1}$, đây là @eq:nyst-shift.

2. Số $b_l$ là một tổng theo các điện tích. Ta xét một điện tích $q$ tại $z_0 + s$ với $|s| \le R$, và cộng các kết quả lại ở cuối. Khai triển đa cực của điện tích này với $p$ số hạng quanh $z_0$ là
$$ m(z) = q \Big( \log(z - z_0) - \sum_{k=1}^p \frac{s^k}{k \, (z - z_0)^k} \Big) , \qquad \log(z - z_0) = \log(-z_0) + \operatorname{Log} \Big( 1 - \frac{z}{z_0} \Big) . $$
Với $|z| \le R$, ta có $|z - z_0| \ge |z_0| - R \ge cR$. Vậy @thm:nyst-multipole cho $|q \log(z - z_j) - m(z)| \le \frac{|q| c^{-p}}{(p+1)(c-1)}$. Lôgarit của định lý chính là lôgarit của bổ đề: hai vế liên tục theo $s$ và bằng nhau với $s = 0$.

   Hàm $m$ chỉnh hình với $|z| < |z_0|$. Từ $(z - z_0)^{-k} = (-1)^k z_0^{-k} \sum_{l \ge 0} \binom{l+k-1}{k-1} \big( \frac{z}{z_0} \big)^l$ và chuỗi của lôgarit, ta được các hệ số Taylor của hàm này, và chúng là phần của $b_l$ ứng với $q$, với mọi $l \ge 0$. Còn phải chặn các số hạng với $l > p$. Với $l \ge 1$, ta dùng $\frac1k \binom{l+k-1}{k-1} = \frac1l \binom{l+k-1}{k}$. Vậy giá trị tuyệt đối của hệ số của $z^l$ trong $m$ không vượt quá
$$ \frac{|q|}{|z_0|^l} \cdot \frac1l \sum_{k=0}^\infty \binom{l+k-1}{k} \Big( \frac{R}{|z_0|} \Big)^k = \frac{|q|}{l \, |z_0|^l} \Big( 1 - \frac{R}{|z_0|} \Big)^{-l} = \frac{|q|}{l \, (|z_0| - R)^l} \le \frac{|q|}{l \, (cR)^l} . $$
   Với $|z| \le R$, các số hạng với $l > p$ có tổng không vượt quá $|q| \sum_{l > p} \frac{c^{-l}}{l} \le \frac{|q| c^{-p}}{(p+1)(c-1)}$. Hai sai số này và tổng theo các điện tích cho @eq:nyst-local-error.

3. Đây là định lý nhị thức cho $z^k = (z_1 + (z - z_1))^k$.
:::

Phép dời tâm thứ nhất và phép dời tâm thứ ba hoàn toàn không có sai số. Nếu biết $p$ hệ số đầu, thì các hệ số mới là các hệ số đúng của cùng đám đó. Chỉ phép dời tâm thứ hai cắt cụt một chuỗi. Nhờ vậy việc phân tích sai số trở nên ngắn gọn.

## Một cây các hình vuông

Giả sử mọi điểm nằm trong một hình vuông cạnh $s_0$. Ta chia hình vuông này thành bốn hình vuông bằng nhau, mỗi hình lại chia thành bốn, và cứ thế tiếp tục cho đến một tầng $L$ với $4^L$ hình vuông. Một hình vuông của tầng $l$ có cạnh $s = 2^{-l} s_0$ và nằm trong hình tròn bán kính $R = \frac{s}{\sqrt2}$ quanh tâm của nó.

Hai hình vuông của cùng một tầng là *gần nhau* nếu chúng chạm nhau hoặc trùng nhau. Mỗi hình vuông có nhiều nhất 9 hình vuông gần. *Danh sách xa* của một hình vuông $T$ gồm các hình vuông cùng tầng không gần $T$ nhưng có hình vuông cha gần hình vuông cha của $T$. Các hình vuông con của những hình vuông gần hình vuông cha gồm nhiều nhất 36 hình vuông, và các hình vuông gần $T$ nằm trong số đó. Vậy danh sách xa có nhiều nhất $36 - 9 = 27$ hình vuông. Ở mép của hình vuông lớn, số hình ít hơn. @fig:nyst-tree cho thấy cả hai danh sách của một hình vuông.

::: figure fig:nyst-tree {fig=n24-nyst-tree width=0.62}
Các danh sách của hình vuông đen ở tầng 4. Chín hình vuông gần là hình vuông đen và 8 hình vuông sẫm, còn 27 hình vuông của danh sách xa có màu nhạt. Các đường đậm là các hình vuông của tầng 3. Mọi hình vuông trắng đã được xét ở các tầng 2 và 3.
:::

Cho $T$ và $S$ là hai hình vuông của cùng một tầng và không gần nhau. Khoảng cách giữa hai tâm ít nhất là $2s = 2\sqrt2 R$. Vậy ta áp dụng được @lem:nyst-translations với $c + 1 = 2\sqrt2$, tức là với
$$ c = 2\sqrt2 - 1 = 1.828\ldots . $$ {#eq:nyst-ratio}

::: algorithm alg:nyst-multipole (Phương pháp đa cực nhanh)
Đầu vào: các điểm $z_j$ trong một hình vuông, các điện tích $q_j$, số số hạng $p$ và tầng cuối cùng $L \ge 2$. Đầu ra: các giá trị xấp xỉ của các tổng $V_i$.

1. Xếp các điểm vào $4^L$ hình vuông nhỏ nhất. Với mỗi hình vuông này, tính khai triển đa cực của các điện tích trong hình vuông quanh tâm của nó.
2. *Lượt đi lên.* Với $l = L - 1, \dots, 2$ và mỗi hình vuông của tầng $l$, cộng các khai triển đa cực của bốn hình vuông con, sau khi dời tâm về tâm của hình vuông này.
3. *Lượt đi xuống.* Với $l = 2, \dots, L$ và mỗi hình vuông $T$ của tầng $l$, bắt đầu với khai triển địa phương của hình vuông cha, đã dời về tâm của $T$ (hoặc với 0 nếu $l = 2$). Cộng thêm các khai triển địa phương có được từ các khai triển đa cực của mọi hình vuông trong danh sách xa của $T$.
4. Với mỗi điểm $z_i$ trong một hình vuông nhỏ nhất $T$, lấy giá trị của khai triển địa phương của $T$ tại $z_i$, và cộng thêm $q_j \log(z_i - z_j)$ với mọi điểm khác $z_j$ trong các hình vuông gần $T$. Trả về phần thực.

Gói `examples/N24/multipole` chứa toàn bộ phương pháp. Dưới đây là hàm lập hai danh sách.

```go file=examples/N24/multipole/tree.go region=lists
s, side := square{x, y}, 1<<l
px, py := x/2, y/2
for u := max(0, 2*px-2); u < min(side, 2*px+4); u++ {
    for v := max(0, 2*py-2); v < min(side, 2*py+4); v++ {
        if s.near(square{u, v}) {
            near = append(near, [2]int{u, v})
        } else {
            far = append(far, [2]int{u, v})
        }
    }
}
return near, far
```
:::

::: theorem thm:nyst-cost (Sai số và chi phí) {lean="none: thư viện không có mô hình cho số phép toán"}
Cho $c = 2\sqrt2 - 1$ và $p \ge 2$, và cho các điện tích là số thực với $A = \sum_j |q_j|$.

1. Với mỗi $L \ge 2$, các số $V'_i$ của @alg:nyst-multipole, khi không làm tròn, thỏa mãn
$$ |V'_i - V_i| \le \frac{2A}{(p + 1)(c - 1)} \, c^{-p} \le A c^{-p} \qquad \text{với mọi } i . $$ {#eq:nyst-fast-error}
2. Cho $N \ge 16p$, và cho $L$ là số lớn nhất với $4^L \le \frac Np$. Giả sử các điểm được rải đều: mỗi hình vuông trong $4^L$ hình vuông nhỏ nhất có nhiều nhất $\kappa N 4^{-L}$ điểm. Khi đó các tổng trong thuật toán có tất cả nhiều nhất $(90 + 36\kappa) N p$ số hạng, và số phép toán là $O(Np)$.

Cho $\varepsilon \in (0, 1)$ và $p = \max \big( 2, \lceil \frac{\log(1/\varepsilon)}{\log c} \rceil \big)$. Nếu $N < 16p$, hoặc nếu các điểm được rải đều như trong phần 2, thì ta có thể tính mọi tổng @eq:nyst-sums với sai số không vượt quá $\varepsilon A$ trong $O \big( N (1 + \log \frac1\varepsilon) \big)$ phép toán. Hằng số chỉ phụ thuộc vào $\kappa$.
:::

::: proof
*Kế hoạch.* Ta chỉ ra rằng mỗi điện tích tác động lên mỗi điểm theo đúng một cách, hoặc trực tiếp, hoặc qua đúng một phép dời tâm thứ hai. Khi đó các sai số cộng lại thành một cận cho mọi điện tích. Để tính chi phí, ta đếm các hình vuông.

*Phần 1.* Cho $z_i$ nằm trong hình vuông nhỏ nhất $T_L$ và $z_j$ trong hình vuông nhỏ nhất $S_L$. Cho $T_l$ và $S_l$ là các hình vuông của tầng $l$ chứa chúng. Nếu $T_l$ và $S_l$ gần nhau, thì $T_{l-1}$ và $S_{l-1}$ cũng vậy. Các hình vuông $T_1$ và $S_1$ gần nhau, vì cả bốn hình vuông của tầng 1 chạm nhau tại một điểm. Vậy có hai trường hợp. Nếu $T_L$ và $S_L$ gần nhau, thì bước 4 cộng trực tiếp số hạng của $z_j$, và không có $S_l$ nào thuộc danh sách xa của $T_l$. Trong trường hợp còn lại, có một tầng đầu tiên $l \ge 2$ mà tại đó $T_l$ và $S_l$ không gần nhau. Khi đó $S_l$ thuộc danh sách xa của $T_l$. Ở các tầng khác, $S_m$ không thuộc danh sách xa của $T_m$, vì hoặc $T_m$ và $S_m$ gần nhau, hoặc hai hình vuông cha của chúng không gần nhau.

Theo phần 1 của @lem:nyst-translations, các khai triển của bước 2 là các hệ số đầu tiên, tính đúng, của các điện tích trong mỗi hình vuông. Phần 3 của bổ đề là một đẳng thức giữa các đa thức. Vậy giá trị của khai triển địa phương của $T_L$ tại $z_i$ là tổng các giá trị tại $z_i$ của mọi đa thức mà phép dời tâm thứ hai đã tạo ra cho các hình vuông $T_2, \dots, T_L$ và các danh sách xa của chúng. Theo phần 2 của bổ đề, sai số của đa thức ứng với một hình vuông $S$ không vượt quá $\frac{2 A_S c^{-p}}{(p+1)(c-1)}$, trong đó $A_S$ là tổng các $|q_j|$ trong $S$. Mỗi điện tích thuộc nhiều nhất một trong các hình vuông $S$ này, nên $\sum_S A_S \le A$. Lôgarit của bổ đề và các giá trị khác của lôgarit chênh nhau những bội của $2\pi i$, và các điện tích là số thực, nên phần thực là đúng. Đây là cận thứ nhất của @eq:nyst-fast-error. Cận thứ hai đúng vì $(p + 1)(c - 1) \ge 3 \cdot .828 > 2$.

*Phần 2.* Ta đếm số hạng của mọi tổng. Bước 1 và các giá trị trong bước 4 có nhiều nhất $2N(p + 1)$ số hạng. Các tầng từ 2 đến $L$ có nhiều nhất $\sum_{l \le L} 4^l \le \frac43 4^L$ hình vuông. Mỗi hình vuông có nhiều nhất một phép dời tâm thứ nhất, một phép dời tâm thứ ba và 27 phép dời tâm thứ hai, và mỗi phép có nhiều nhất $(p + 1)^2$ số hạng. Từ đó ta được nhiều nhất $29 \cdot \frac43 \cdot 4^L (p + 1)^2$ số hạng. Vì $4^L \le \frac Np$ và $(p + 1)^2 \le \frac94 p^2$ với $p \ge 2$, số này không vượt quá $87 Np$. Theo cách chọn $L$, ta có $4^{-L} < \frac{4p}{N}$, nên một hình vuông nhỏ nhất có nhiều nhất $4\kappa p$ điểm. Các tổng trực tiếp có nhiều nhất $N \cdot 9 \cdot 4\kappa p$ số hạng. Tổng của ba số này không vượt quá $(3 + 87 + 36\kappa)Np$. Các hệ số nhị thức và các danh sách cần một số phép toán bị chặn cho mỗi số hạng và mỗi hình vuông.

*Khẳng định cuối.* Theo cách chọn $p$, ta có $c^{-p} \le \varepsilon$, nên phần 1 cho sai số. Vì $p \le 2 + 2 \log \frac1\varepsilon$, phần 2 cho số phép toán. Nếu $N < 16p$, thì vòng lặp kép có nhiều nhất $16Np$ số hạng.
:::

Đây là **phương pháp đa cực nhanh** của L. Greengard và V. Rokhlin [@greengardrokhlin1987]. Trước đó, Rokhlin đã dùng các khai triển loại này cho phương trình tích phân [@rokhlin1985]. Vì $\log c = .603$, theo cận này, mỗi chữ số thập phân cần $3.8$ số hạng.

::: example ex:nyst-fast (Phương pháp nhanh so với vòng lặp kép)
Các điểm có phân phối đều trong hình vuông đơn vị, các điện tích có phân phối đều trong $(-1, 1)$, và $L$ được chọn như trong định lý, nhưng ít nhất là 2. Sai số là sai số lớn nhất trên cả $N$ điểm, chia cho $A$. Cận @eq:nyst-fast-error là $5.3 \cdot 10^{-4}$ với $p = 10$ và $6.6 \cdot 10^{-7}$ với $p = 20$. Thời gian tính bằng giây trên một lõi của máy thử của ta, và chỉ mức tăng của thời gian là đáng quan tâm.

| $N$ | $p$ | $L$ | cặp trực tiếp | phép dời sang địa phương | sai số / $A$ | nhanh | vòng lặp kép |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1000 | 10 | 3 | 121 352 | 1272 | $5.8 \cdot 10^{-8}$ | .008 | .049 |
| 4000 | 10 | 4 | 518 778 | 6900 | $4.2 \cdot 10^{-8}$ | .045 | .82 |
| 16000 | 10 | 5 | 2 151 796 | 31 920 | $3.8 \cdot 10^{-8}$ | .22 | 13.8 |
| 1000 | 20 | 2 | 395 008 | 156 | $8.7 \cdot 10^{-12}$ | .025 | .061 |
| 4000 | 20 | 3 | 1 913 116 | 1272 | $5.0 \cdot 10^{-12}$ | .11 | .99 |
| 16000 | 20 | 4 | 8 252 388 | 6900 | $3.8 \cdot 10^{-12}$ | .48 | 14.3 |

Khi số điểm tăng gấp bốn, vòng lặp kép chạy lâu gấp khoảng 16 lần, còn phương pháp nhanh chạy lâu gấp 4 đến 6 lần (@fig:nyst-cost). Vòng lặp kép với 16000 điểm có 256 triệu cặp. Các sai số nhỏ hơn cận rất nhiều, vì cận được lập cho vị trí xấu nhất của mọi điện tích cùng một lúc.
:::

::: figure fig:nyst-cost {fig=n24-nyst-cost width=0.62}
Thời gian của @ex:nyst-fast với $p = 20$ và $N = 1000$, 4000, 16000 trong một hình với các thang lôgarit, và một lần chạy nữa của phương pháp nhanh với $N = 64000$. Các đường nét đứt có hệ số góc 2 và 1.
:::

## Ma trận của một phương trình tích phân

Với lớp kép, ta cần các tổng của $\frac{m_j}{z - z_j}$ với các số phức $m_j = \frac{n_j w_j \varphi_j}{2\pi}$ theo @eq:nyst-double-cauchy. Đây là đạo hàm của $\sum_j m_j \log(z - z_j)$, và đạo hàm này là một hàm đơn trị. Vậy cũng thuật toán ấy dùng được cho các điện tích phức nếu ta lấy đạo hàm của các khai triển địa phương trong bước 4 và lấy các tổng trực tiếp của $\frac{m_j}{z_i - z_j}$. Chứng minh của @lem:nyst-translations cũng chặn được đạo hàm của các số hạng bị cắt. Trong một hình vuông nhỏ nhất với bán kính $R$, sai số không vượt quá $\frac{2 A c^{-p}}{(c - 1)R}$ với $A = \sum_j |m_j|$ (@exr:nyst-fast-ellipse). Khi đó tích của ma trận của @alg:layr-dirichlet với một vectơ `x` là hàm sau đây.

```go file=examples/N24/multipole/multipole_test.go region=apply
apply := func(x []float64) []float64 {
    m := make([]complex128, N)
    for j := range m {
        m[j] = complex(c.NX[j], c.NY[j]) * complex(x[j]*c.W[j]/(2*math.Pi), 0)
    }
    _, s, _ := Sum(z, m, complex(-2.1, -2.1), 4.2, p, L)
    y := make([]float64, N)
    for i := range y {
        y[i] = real(s[i]) + (c.Kernel(i, i)*c.W[i]-0.5)*x[i]
    }
    return y
}
phi, res := nystrom.GMRES(apply, b, 1e-12, 50)
```

Hàm `GMRES` giải hệ chỉ bằng các tích như vậy. Mục tiếp theo cho thấy vì sao hàm này cần ít tích đến thế.

::: pitfall pit:nyst-curve-squares (Các điểm trên một đường cong)
Các điểm của một đường cong không được rải đều trong một hình vuông. Phần lớn các hình vuông nhỏ nhất là rỗng, và các hình vuông còn lại có nhiều điểm. Với $L$ của @thm:nyst-cost, một lần chạy với $N = 10000$ nút trên elip và $p = 30$ mất $3.8$ giây, còn với $L = 8$ mất $.57$ giây. Trên một đường cong trơn, có khoảng $2^L$ hình vuông chứa điểm, nên ta chọn $L$ sao cho $2^L$ tỉ lệ với $\frac Np$.
:::

Với các điểm nằm theo cách bất kỳ, ta chỉ chia những hình vuông có số điểm lớn hơn một số cố định. Khi đó các hình vuông trong các danh sách có kích thước khác nhau, và cần thêm hai loại danh sách nữa. J. Carrier, L. Greengard và V. Rokhlin đã đưa ra phương pháp thích nghi này, và số phép toán lại tỉ lệ với $N$ [@carrier1988]. Ta không chứng minh điều này.

Phương pháp chỉ cần một tính chất của nhân. Với $z$ trong một hình tròn và $\zeta$ trong một hình tròn khác ở xa, $\log(z - \zeta)$ là một tổng của một vài tích, mỗi tích gồm một hàm của $z$ và một hàm của $\zeta$, sai kém một sai số nhỏ. Nói theo ngôn ngữ của đại số tuyến tính, khối của ma trận ứng với hai hình vuông xa nhau gần với một ma trận hạng $p + 1$.

::: check chk:nyst-multipole
1. Hai điện tích $+1$ và $-1$ nằm tại $\frac12$ và $-\frac12$. Tìm $Q$, $a_1$, $a_2$ và $a_3$.
2. Danh sách xa của một hình vuông ở góc có bao nhiêu hình vuông, ở tầng 2 và ở tầng 3?
3. Vì sao thuật toán không bao giờ dùng các tầng 0 và 1?
4. Cần bao nhiêu số hạng $p$ để cận @eq:nyst-fast-error nhỏ hơn $10^{-6} A$?
:::
