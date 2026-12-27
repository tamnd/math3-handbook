---
title: "Hai màu cho các hàng"
source: content/C7-combinatorial-optimization/07-total-unimodularity/04-tuni-two-colors.md
source_hash: "3d111631"
translator: agent
reviewed_by: ""
---

Hãy lấy một vài giờ của cửa hàng, chẳng hạn các giờ 1, 3, 4, 6 và 7. Bạn có thể chia chúng thành một lớp tô đậm và một lớp để trắng sao cho mỗi ca có số giờ đậm gần bằng số giờ trắng không? “Gần bằng” nghĩa là hai số hơn kém nhau nhiều nhất 1. Trong @fig:tuni-two-colors, các màu xen kẽ nhau: đậm cho 1, 4, 7 và trắng cho 3, 6. Ca A có các giờ đậm 1 và 4 và giờ trắng 3. Hiệu là 1. Với các ca từ A đến F, các hiệu là $1, -1, 0, 1, 1, 0$.

::: figure fig:tuni-two-colors {fig=c7-tuni-two-colors width=0.8}
Năm giờ của cửa hàng với các dấu xen kẽ, và sáu ca làm việc. Các hàng có dấu cộng được tô đậm. Con số ở mỗi ca là tổng các dấu của những giờ đã chọn thuộc ca đó. Nó luôn là 0, 1 hoặc $-1$.
:::

Chọn các giờ thế nào thì cách này cũng dùng được. Một ca gồm các giờ liền nhau, nên trong dãy các giờ đã chọn, nó gặp một đoạn liền nhau, và trong một đoạn có màu xen kẽ, hai số hơn kém nhau nhiều nhất 1.

Bây giờ hãy lấy tam giác của @ex:tuni-triangle-matrix với ba đỉnh của nó là các hàng. Mỗi cạnh nối hai đỉnh, nên hai đầu của nó phải có màu khác nhau. Với hai màu cho ba đỉnh, điều này không thể được. Vậy tam giác không qua được phép thử tô màu, và ma trận của nó có định thức $-2$. Định lý Ghouila-Houri nói rằng đây không phải là sự tình cờ [@ghouilahouri1962].

## Định lý

::: theorem thm:tuni-ghouila-houri (Ghouila-Houri) {lean="none: không có trong Mathlib; chứng minh cần các tập đa diện nguyên"}
Cho $A$ là một ma trận $m \times n$ với các phần tử $0$, $1$, $-1$. Khi đó $A$ unimodular hoàn toàn khi và chỉ khi mỗi tập $R$ các hàng là hợp của hai tập rời nhau $R_1$ và $R_2$ sao cho hàng
$$ \sum_{i \in R_1} a_i - \sum_{i \in R_2} a_i $$
chỉ có các phần tử $0$, $1$ và $-1$.
:::

Một trong hai lớp có thể rỗng. Với $R = \emptyset$, hàng này là 0. Ta gọi một cặp lớp như thế là một *cách tô màu tốt* của $R$. Ta viết nó thành một vectơ hàng $y$ với $y_i = 1$ khi $i \in R_1$, $y_i = -1$ khi $i \in R_2$ và $y_i = 0$ khi $i \notin R$. Điều kiện là $yA$ chỉ có các phần tử $0, 1, -1$.

Ý tưởng là gì? Với chiều thứ nhất, một nửa của mỗi hàng trong $R$ là một “cách tô màu phân số” có hiệu bằng 0: ta đặt một nửa của mỗi hàng vào mỗi lớp. Tính unimodular hoàn toàn biến các số một nửa thành các số nguyên. Với chiều thứ hai, một cách tô màu cho một tổ hợp các hàng trong đó gần như mọi thứ triệt tiêu nhau, và điều này làm cho định thức nhỏ.

::: proof
*Một ma trận unimodular hoàn toàn có các cách tô màu tốt.* Gọi $R$ là một tập các hàng, $\chi$ là vectơ liên thuộc của nó viết thành hàng (@def:pldy-incidence-vector), và $v = \chi A$ là tổng các hàng của $R$. Xét tập đa diện
$$ Q = \Bigl\{ y : 0 \le y \le \chi, \ \Bigl\lfloor \frac{v_j}{2} \Bigr\rfloor \le yA_j \le \Bigl\lceil \frac{v_j}{2} \Bigr\rceil \text{ với mọi } j \Bigr\} . $$
Điểm $\frac12 \chi$ thuộc $Q$, nên $Q$ khác rỗng. Các hàng của hệ là các vectơ đơn vị, các cột của $A$ và các vectơ đối của chúng, nên ma trận của hệ unimodular hoàn toàn theo @lem:tuni-operations. Các vế phải là số nguyên. Vậy $Q$ là nguyên theo @lem:tuni-integral, và nó chứa một điểm nguyên $p$, vì nó có một mặt cực tiểu. Các phần tử của $p$ là 0 hoặc 1, và $p_i = 0$ với $i \notin R$. Đặt $y = \chi - 2p$. Khi đó $y_i = \pm 1$ với $i \in R$ và $y_i = 0$ trong trường hợp còn lại. Hơn nữa $yA_j = v_j - 2pA_j$. Nếu $v_j$ chẵn, thì $pA_j = v_j / 2$, và $yA_j = 0$. Nếu $v_j$ lẻ, thì $pA_j = (v_j \pm 1) / 2$, và $yA_j = \mp 1$. Vậy $y$ là một cách tô màu tốt của $R$.

*Một ma trận có các cách tô màu tốt thì unimodular hoàn toàn.* Ta chứng minh bằng quy nạp theo $k$ rằng mỗi ma trận con $k \times k$ có định thức $0$, $1$ hoặc $-1$. Với $k = 1$, đây là điều kiện về các phần tử. Giả sử $k \ge 2$, và gọi $B$ là một ma trận con $k \times k$ với $\det B \ne 0$. Đặt $d = \lvert \det B \rvert$, vậy $d \ge 1$ là một số nguyên. Ta phải chứng minh rằng $d = 1$.

Theo @prop:adjugate, sai khác dấu, các phần tử của $dB^{-1}$ là định thức của các ma trận con $(k-1) \times (k-1)$ của $B$. Theo giả thiết quy nạp, chúng là $0$, $1$ hoặc $-1$. Gọi $q$ là hàng thứ nhất của $dB^{-1}$. Nó khác 0, vì $B^{-1}$ khả nghịch, và
$$ qB = d\, e_1 = (d, 0, \dots, 0) . $$
Gọi $R$ là tập các hàng $i$ của $B$ với $q_i \neq 0$. Các hàng của $A$ ứng với $R$ có một cách tô màu tốt. Gọi $y$ là phần của cách tô màu này trên các hàng của $B$. Khi đó $yB$ chỉ có các phần tử $0, 1, -1$. Các vectơ $y$ và $q$ có phần tử $\pm 1$ ở cùng những vị trí và 0 ở các vị trí khác. Vậy $y - q$ chỉ có các phần tử chẵn, và $yB - qB$ cũng thế. Với $j \ge 2$, phần tử $(qB)_j$ là 0, nên $(yB)_j$ chẵn, và do đó bằng 0. Vậy $yB = \varepsilon e_1$ với $\varepsilon \in \{0, 1, -1\}$. Vì $y \neq 0$ và $B$ khả nghịch, $\varepsilon \neq 0$. Bây giờ
$$ y = \varepsilon e_1 B^{-1} = \frac{\varepsilon}{d}\, q . $$
Cả $y$ và $q$ đều có một phần tử $\pm 1$ ở cùng một vị trí, nên $d = 1$.
:::

::: example ex:tuni-coloring-triangle (Thử chứng minh trên với tam giác)
Với ma trận $B$ của tam giác, ta có $d = 2$, và $2B^{-1}$ có hàng thứ nhất $q = (1, 1, -1)$. Quả vậy, $qB = (2, 0, 0)$. Cả ba hàng đều thuộc $R$. Nếu có một cách tô màu tốt $y$ của các hàng này, thì chứng minh trên dẫn đến $y = \pm \frac12 q$, và đó không phải là một cách tô màu. Vậy không cách tô màu nào của $R$ là tốt, như ta đã thấy.
:::

## Các khoảng

::: corollary cor:tuni-interval (Ma trận khoảng) {lean="none: một hệ quả ngắn của định lý"}
Cho $A$ là một ma trận với các phần tử 0 và 1, trong đó các số 1 của mỗi cột đứng ở những hàng liên tiếp. Khi đó $A$ unimodular hoàn toàn.
:::

::: proof
Gọi $R$ là một tập các hàng, theo thứ tự của ma trận. Cho hàng thứ nhất của $R$ dấu 1, hàng thứ hai dấu $-1$, hàng thứ ba dấu 1, và cứ thế tiếp tục. Các số 1 của một cột trong các hàng của $R$ đứng ở những hàng liên tiếp của $R$. Tổng của các dấu xen kẽ liên tiếp là $0$, $1$ hoặc $-1$. Vậy cách tô màu này là tốt, và ta dùng @thm:tuni-ghouila-houri.
:::

Điều này giải thích cửa hàng của Mục 7.1. Với số người cần nguyên và tiền công $c \ge 0$ bất kỳ, bài toán @eq:tuni-staff có một kế hoạch tối ưu nguyên. Nếu tiền công cũng nguyên, thì nó có các giá nguyên (@cor:tuni-both-integer).

Với ma trận của một đồ thị có hướng, có $-1$ ở đuôi và $1$ ở đầu của mỗi cung, *một* màu là đủ. Mỗi cột có nhiều nhất một phần tử $1$ và một phần tử $-1$ trong $R$. Mục 7.5 tìm ra nguồn gốc chung của các họ này.

## Dùng định lý làm phép thử

Phép thử tô màu cho một tập $R$ lần lượt thử các dấu:

```go file=examples/C7/integer/matrix.go region=coloring
for s := uint(0); s < 1<<len(R); s++ {
    sum, good := make([]int, len(a[0])), true
    sign := make([]int, len(R))
    for i, r := range R {
        sign[i] = 1 - 2*int(s>>i&1) // 1 for the first class, −1 for the second class
        for j, x := range a[r] {
            sum[j] += sign[i] * x
        }
    }
    for _, x := range sum {
        good = good && -1 <= x && x <= 1
    }
    if good {
        return sign
    }
}
return nil
```

Có $2^m$ tập các hàng và nhiều nhất $2^{\lvert R \rvert}$ cách tô màu cho mỗi tập. Theo định lý nhị thức, tất cả là nhiều nhất $3^m$ cách tô màu, và mỗi cách tốn nhiều nhất $mn$ phép cộng. Vậy đây cũng không phải là một phép thử nhanh. Sức mạnh của nó là ở các chứng minh: một quy tắc tô màu giải quyết cả một họ ma trận.

Chúng tôi so sánh hai phép thử trên 1000 ma trận $4 \times 4$ ngẫu nhiên với các phần tử $0, 1, -1$. Chúng cho cùng câu trả lời trên mọi ma trận, và 117 ma trận trong số đó unimodular hoàn toàn.

::: pitfall pit:tuni-one-coloring (Mỗi tập các hàng cần cách tô màu riêng)
Một cách tô màu tốt của tất cả các hàng là chưa đủ. Ba hàng của tam giác cùng với một hàng thứ tư bằng $(1, 1, 1)$ có một cách tô màu tốt: $(1, 1, 0) + (0, 1, 1) - (1, 0, 1) - (1, 1, 1) = (-1, 1, -1)$. Nhưng ba hàng đầu không có cách nào, nên ma trận không unimodular hoàn toàn.
:::

Theo @lem:tuni-operations, ma trận chuyển vị cũng có tính chất này. Vậy ta có thể tô màu các cột thay vì các hàng.

::: check chk:tuni-two-colors
1. Tìm một cách tô màu tốt của các hàng 1, 2, 5, 8 của ma trận @eq:tuni-shifts.
2. Cho $G$ là một đồ thị hai phía. Cách tô màu nào là tốt cho mỗi tập các hàng của ma trận có một hàng cho mỗi đỉnh và hai số 1 trong cột của mỗi cạnh?
3. Các hàng của một ma trận là $(1, 1, 0, 0)$, $(0, 1, 1, 0)$, $(0, 0, 1, 1)$, $(1, 0, 0, 1)$. Nó có unimodular hoàn toàn không?
4. Phần thứ hai của chứng minh dùng tính khả nghịch của $B$ ở chỗ nào?
:::
