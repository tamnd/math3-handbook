---
title: "Các phép đối hợp"
source: content/A15-finite-group-theory/11-cfsg-classification/04-cfsg-involutions.md
source_hash: "c5f620ba"
translator: agent
reviewed_by: ""
---

Năm 1954, Richard Brauer nói về các nhóm cấp chẵn tại Đại hội Toán học Quốc tế. Ông thông báo một định lý mà ông đã tìm ra cùng học trò của mình là Fowler, và định lý ấy trở thành điểm xuất phát của sự phân loại [@solomon2001]. Nó nói rằng một nhóm con nhỏ kiểm soát cỡ của cả một nhóm đơn.

## Các cặp phép đối hợp

Một *phép đối hợp* là một phần tử cấp 2. Nhóm thay phiên $A_5$ có 15 phép đối hợp, đó là các tích như $(1\ 2)(3\ 4)$. Ta lấy tất cả $15 \cdot 15 = 225$ cặp $(u, v)$ các phép đối hợp và tính các tích $uv$.

| cấp của $uv$ | 1 | 2 | 3 | 5 |
| --- | --- | --- | --- | --- |
| số cặp | 15 | 30 | 60 | 120 |

Trong @fig:cfsg-involutions, mỗi cặp là một ô.

::: figure fig:cfsg-involutions {fig=a15-cfsg-involutions width=0.7}
Các cặp phép đối hợp của $A_5$. Các hàng và các cột là 15 phép đối hợp, chia thành năm khối, mỗi khối ba phép. Hai phép đối hợp trong cùng một khối giao hoán với nhau. Màu của một ô cho biết cấp của tích: 1 trên đường chéo, 2 trong phần còn lại của các khối trên đường chéo, 3 hoặc 5 ở bên ngoài. Mỗi hàng có một ô cấp 1, hai ô cấp 2, bốn ô cấp 3 và tám ô cấp 5.
:::

Nhóm $A_5$ có 15 phần tử cấp 2, 20 phần tử cấp 3 và 24 phần tử cấp 5. Vậy mỗi phép đối hợp là tích của hai phép đối hợp theo $30/15 = 2$ cách, mỗi phần tử cấp 3 theo $60/20 = 3$ cách, và mỗi phần tử cấp 5 theo $120/24 = 5$ cách. Các số này nhỏ. Lý do là một phép tính ngắn. Nếu $x = uv$ với các phép đối hợp $u$ và $v$, thì
$$
uxu^{-1} = u\,uv\,u = vu = x^{-1} .
$$ {#eq:cfsg-invert}
Vậy $u$ biến $x$ thành nghịch đảo của nó. Nếu ta biết $x$, thì không có nhiều lựa chọn cho $u$, và khi đó $v = ux$ được xác định.

::: definition def:cfsg-centralizer (Tâm hóa tử của một phép đối hợp) {lean="none: Subgroup.centralizer của một phần tử"}
Cho $u$ là một phần tử cấp 2 trong một nhóm $G$. **Tâm hóa tử của một phép đối hợp** $u$ là nhóm con $C_G(u)$ gồm các phần tử giao hoán với $u$.
:::

Số các liên hợp của $u$ là $|G|/|C_G(u)|$ (@prop:act-class-size). Vậy một tâm hóa tử nhỏ nghĩa là có nhiều phép đối hợp. Nếu $G$ có $t$ phép đối hợp, thì $t^2$ cặp phải chia nhau $|G|$ tích. Chứng minh làm cho điều này trở nên chính xác.

::: lemma lem:cfsg-pairs (Đếm các cặp) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm có đúng $t \ge 1$ phép đối hợp. Với $x \in G$, cho $b(x)$ là số các cặp $(u, v)$ các phép đối hợp với $uv = x$.

1. $b(1) = t$, và $b(x) \le |C_G(x)|$ với mỗi $x \ne 1$.
2. Nếu $x$ là một phép đối hợp, thì $b(x) \le |C_G(x)| - 2$.
3. Cho $k$ là số các lớp liên hợp gồm những phần tử $x \ne 1$ là phép đối hợp hoặc là tích của hai phép đối hợp. Khi đó $t(t + 1) \le k\,|G|$.
:::

::: proof
*Phần 1.* Nếu $uv = 1$, thì $v = u^{-1} = u$. Vậy $b(1) = t$. Cho $x \ne 1$. Nếu $b(x) = 0$, thì không có gì để chứng minh. Nếu không, hãy cố định một cặp $(u_0, v_0)$ với $u_0v_0 = x$. Với mỗi cặp $(u, v)$ mà $uv = x$, cả $u$ và $u_0$ đều biến $x$ thành $x^{-1}$ theo @eq:cfsg-invert. Vậy $u_0^{-1}u$ giao hoán với $x$, và $u \in u_0C_G(x)$. Lớp kề này có $|C_G(x)|$ phần tử, và $u$ xác định $v = ux$. Do đó $b(x) \le |C_G(x)|$.

*Phần 2.* Cho $x$ là một phép đối hợp và $uv = x$. Khi đó $u$ biến $x$ thành $x^{-1}$, và $x^{-1} = x$, nên $u \in C_G(x)$. Ngoài ra $u \ne 1$. Nếu $u = x$, thì $v = 1$, và đây không phải là một phép đối hợp. Vậy $u$ là một trong $|C_G(x)| - 2$ phần tử khác của $C_G(x)$.

*Phần 3.* Có $t^2$ cặp. Các tích của chúng là $1$ hoặc nằm trong $k$ lớp $K_1, \dots, K_k$ của phát biểu. Số $b(x)$ như nhau với mọi $x$ trong một lớp, vì phép liên hợp biến các cặp thành các cặp. Với $x \in K_i$, ta có $|K_i|\,|C_G(x)| = |G|$. Vậy lớp $K_i$ nhận nhiều nhất $|G|$ cặp. Nếu $K_i$ gồm các phép đối hợp, nó nhận nhiều nhất $|K_i|(|C_G(x)| - 2) = |G| - 2|K_i|$ cặp. Các lớp phép đối hợp có tổng cộng $t$ phần tử, và tất cả các lớp ấy đều có mặt trong các $K_i$. Ta cộng lại:
$$
t^2 \le t + k\,|G| - 2t = k\,|G| - t .
$$
Đây là phần 3.
:::

Trong $A_5$, bốn lớp là lớp các phép đối hợp, lớp các phần tử cấp 3, và hai lớp các phần tử cấp 5. Ở đó $t(t + 1) = 240 = 4 \cdot 60$, nên cận này đạt dấu bằng.

## Định lý

::: theorem thm:cfsg-brauer-fowler (Brauer và Fowler) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm đơn hữu hạn cấp chẵn, cho $u \in G$ là một phép đối hợp, và cho $m = |C_G(u)|$. Khi đó $G$ có một nhóm con thực sự với chỉ số nhỏ hơn $m^2$, và
$$
|G| \le (m^2 - 1)! .
$$ {#eq:cfsg-brauer-fowler}
:::

Đây là **định lý Brauer-Fowler** ở dạng đơn giản nhất của nó.

::: proof
Kế hoạch có ba bước. Phép đếm các cặp cho thấy một lớp nào đó của $G$ là nhỏ. Vậy một tâm hóa tử nào đó có chỉ số nhỏ. Khi đó $G$ tác động lên các lớp kề của tâm hóa tử này, và một nhóm đơn thì nhúng vào nhóm đối xứng.

*Nhóm cấp 2.* Trước hết giả sử $G$ abel. Vì $G$ là nhóm đơn cấp chẵn, $|G| = 2$. Khi đó $u$ là phép đối hợp duy nhất và $m = 2$. Nhóm con tầm thường có chỉ số $2 < 4$, và $2 \le 3! = 6$. Từ đây, $G$ không abel. Tâm của nó là một nhóm con chuẩn tắc khác $G$, nên tâm là tầm thường.

*Một lớp nhỏ.* Cho $t$ là số phép đối hợp của $G$, và cho $K_1, \dots, K_k$ là các lớp của @lem:cfsg-pairs. Vì $u$ là một phép đối hợp, $k \ge 1$. Cho $d$ là số nhỏ nhất trong các số $|K_1|, \dots, |K_k|$. Các lớp rời nhau và không chứa $1$, nên $kd \le |G| - 1 < |G|$. Theo bổ đề,
$$
t^2 < t(t + 1) \le k\,|G| < \frac{|G|^2}{d}, \qquad \text{nên} \qquad d < \Bigl(\frac{|G|}{t}\Bigr)^{2} .
$$ {#eq:cfsg-small-class}
Mọi liên hợp của $u$ đều là phép đối hợp, nên $t \ge |G|/m$. Điều này cho $|G|/t \le m$ và $d < m^2$.

*Một nhóm con có chỉ số nhỏ.* Lấy $x$ trong một lớp có $d$ phần tử. Khi đó $C_G(x)$ có chỉ số $d$. Vì $x \ne 1$ không nằm trong tâm, $C_G(x)$ là một nhóm con thực sự. Điều này chứng minh khẳng định thứ nhất.

*Phép nhúng.* Nhóm $G$ tác động lên $d$ lớp kề của $C_G(x)$. Hạt nhân là một nhóm con chuẩn tắc của $G$ nằm trong $C_G(x)$ (@prop:act-coset-action), nên nó không phải là $G$. Vì $G$ là nhóm đơn, hạt nhân là $1$. Do đó $G$ đẳng cấu với một nhóm con của $S_d$. Vậy $|G| \le d! \le (m^2 - 1)!$.
:::

Chứng minh không giả thiết rằng mọi phép đối hợp đều liên hợp với nhau. Nếu có nhiều lớp phép đối hợp hơn, thì $t$ lớn hơn $|G|/m$, và điều này chỉ có lợi. Nó dùng việc $G$ là nhóm đơn ở hai chỗ: có một phần tử không nằm trong tâm, và hạt nhân là tầm thường.

::: example ex:cfsg-bound-a5 (Cận cho $A_5$)
Phép đối hợp $u = (1\ 2)(3\ 4)$ của $A_5$ có 15 liên hợp. Vậy $m = 60/15 = 4$, và tâm hóa tử là nhóm $V_4$ cấp 4. Định lý cho $|G| \le 15! = 1307674368000$ với mỗi nhóm đơn có một tâm hóa tử như thế. Câu trả lời thật là 60: theo định lý phân loại, chỉ $A_5$ có một phép đối hợp mà tâm hóa tử có cấp 4. Số $15!$ là vô dụng với tư cách một cận, nhưng nó là một con số. Chứng minh cho nhiều hơn những gì giai thừa cho thấy. Trong $A_5$, lớp nhỏ nhất trong bốn lớp có $d = 12$ phần tử.
:::

::: example ex:cfsg-psl28 (Các phép đối hợp của $\mathrm{PSL}_2(8)$)
Trong đặc số 2, ta có $\mathrm{PSL}_2(8) = \mathrm{SL}_2(8)$, có cấp $504$. Một ma trận $A \ne 1$ với $A^2 = 1$ thỏa mãn $(A - 1)^2 = 0$, nên vết của nó là $1 + 1 = 0$. Ngược lại, vết 0 và định thức 1 cho $A^2 = 1$ theo định lý Cayley-Hamilton. Vậy các phép đối hợp là các ma trận
$$
\begin{pmatrix} a & b \\ c & a \end{pmatrix} \ne 1, \qquad a^2 + bc = 1 .
$$ {#eq:cfsg-involution-matrix}
Với mỗi cặp $(b, c)$ trong 64 cặp có đúng một $a$, vì mỗi phần tử của $\mathbb{F}_8$ có đúng một căn bậc hai. Cặp $(0, 0)$ cho phép đồng nhất. Vậy có $t = 63$ phép đối hợp. Ma trận với $a = b = 1$ và $c = 0$ giao hoán đúng với các ma trận có dạng
$$
\begin{pmatrix} 1 & s \\ 0 & 1 \end{pmatrix}, \qquad s \in \mathbb{F}_8 .
$$ {#eq:cfsg-centralizer-eight}
Vậy $m = 8$, và phép đối hợp này có $504/8 = 63$ liên hợp. Mọi phép đối hợp đều liên hợp với nhau. Đây là phép đếm cho $63^2 = 3969$ cặp:

| cấp của $uv$ | 1 | 2 | 3 | 7 | 9 |
| --- | --- | --- | --- | --- | --- |
| số cặp | 63 | 378 | 504 | 1512 | 1512 |

Có tám lớp gồm các phần tử khác 1, và $63 \cdot 64 = 4032 = 8 \cdot 504$. Cận ở phần 3 của @lem:cfsg-pairs lại đạt dấu bằng.
:::

`TestPairs` đếm các cặp cho cả hai nhóm. Hàm này là một vòng lặp kép.

```go file=examples/A15/cfsg/pairs.go region=pairs
    for _, u := range us {
        for _, v := range us {
            count[perm.Mul(u, v).Order()]++
        }
    }
```

::: remark rem:cfsg-characters (Cùng phép đếm với các đặc trưng) {lean="none: một nhận xét"}
Trong A8, số nghiệm của $y^2 = 1$ trong $G$ được viết thành một tổng trên các đặc trưng bất khả quy (@thm:fsi-square-roots). Điều này cho $1 + t = \sum_\chi \nu(\chi)\chi(1)$ với $\nu(\chi) \in \{1, 0, -1\}$. Theo @cor:chor-sum-squares, các bình phương $\chi(1)^2$ có tổng $|G|$, và số đặc trưng là số $k(G)$ của tất cả các lớp. Bất đẳng thức Cauchy-Schwarz cho $(1 + t)^2 \le k(G)\,|G|$. Đây là một con đường khác đến một lớp nhỏ.
:::

## Kế hoạch suy ra từ đó

::: corollary cor:cfsg-finitely-many (Hữu hạn nhóm cho một tâm hóa tử) {lean="none: không có trong Mathlib"}
Cho $H$ là một nhóm hữu hạn. Sai khác một đẳng cấu, chỉ có hữu hạn nhóm đơn hữu hạn $G$ có một phép đối hợp $u$ với $C_G(u) \cong H$.
:::

::: proof
Cho $m = |H|$. Một nhóm $G$ như thế có cấp chẵn, vì nó chứa $u$. Theo @thm:cfsg-brauer-fowler, cấp của nó nhiều nhất là $(m^2 - 1)!$. Với mỗi số $n$, chỉ có hữu hạn bảng nhân trên một tập gồm $n$ phần tử, nên chỉ có hữu hạn nhóm cấp $n$ sai khác một đẳng cấu. Do đó chỉ có hữu hạn nhóm $G$.
:::

Vậy "tìm mọi nhóm đơn có tâm hóa tử này" là một bài toán hữu hạn với mỗi $H$. Không ai có thể tìm qua tất cả các nhóm có cấp không quá $15!$. Nhưng hệ quả này gợi ra một kế hoạch gồm hai bước [@solomon2001].

1. Tìm mọi nhóm $H$ có thể là tâm hóa tử của một phép đối hợp trong một nhóm đơn.
2. Với mỗi $H$ như thế, tìm mọi nhóm đơn có tâm hóa tử này.

Bước thứ hai có thể có nhiều hơn một câu trả lời. Cho $H = \mathrm{GL}_2(3)$, một nhóm cấp 48. Nhóm $\mathrm{PSL}_3(3)$ có $5616/48 = 117$ phép đối hợp, tất cả liên hợp với nhau, với tâm hóa tử đẳng cấu với $H$. Nhóm $M_{11}$ có $7920/48 = 165$ phép đối hợp có cùng tính chất. Chương trình kiểm tra cả hai nhóm trong `TestSameCentralizer`. Năm 1954, Brauer thông báo một kết quả như thế: một đặc trưng hóa của các nhóm $\mathrm{PSL}_3(q)$ và của $M_{11}$ bằng tâm hóa tử của một phép đối hợp [@solomon2001].

Kế hoạch này chỉ có thể thành công nếu một nhóm đơn không abel có ít nhất một phép đối hợp. Nói cách khác, cấp của nó phải chẵn. Miller và Burnside đã dự đoán điều này vào khoảng năm 1900 [@solomon2001]. Đó là định lý cấp lẻ của Feit và Thompson, mà Mục 6.8 phát biểu không kèm chứng minh.

::: check chk:cfsg-involutions
1. Những phần tử $u$ và $v$ nào của $A_5$ cho thấy tích của hai phép đối hợp có thể có cấp 5? Hãy cho một cặp.
2. Một nhóm đơn có một phép đối hợp mà tâm hóa tử có cấp 8. @thm:cfsg-brauer-fowler cho cận nào đối với cấp của nhóm?
3. Chứng minh của @thm:cfsg-brauer-fowler dùng ở chỗ nào việc $u$ là một phép đối hợp, chứ không phải một phần tử cấp 3?
:::
