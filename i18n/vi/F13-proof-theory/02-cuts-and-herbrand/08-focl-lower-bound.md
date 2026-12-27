---
title: "Cái giá phải trả"
source: content/F13-proof-theory/02-cuts-and-herbrand/08-focl-lower-bound.md
source_hash: "3638c928"
translator: agent
reviewed_by: ""
---

Cận của @thm:focl-cut-elimination là một tháp lũy thừa có số tầng tăng theo hạng của các phép cắt. Phải chăng đây chỉ là một điểm yếu của phương pháp? Mục này chỉ ra rằng mọi phương pháp đều phải trả giá. Ta đưa ra một dãy các dãy suy diễn có những phép suy dẫn ngắn dùng một phép cắt. Một phép suy dẫn không có cắt của chúng cần ít nhất $2_k$ trường hợp riêng của một tiên đề, và bản thân số này cũng là một tháp.

## Các bước có độ dài hai mũ x

Ngôn ngữ có hằng $0$, một ký hiệu hàm $S$ và một ký hiệu quan hệ $R$. Hãy nghĩ tới các số tự nhiên, và đọc $R(y, x, z)$ là $z = y + 2^x$. Lấy hai tiên đề:
$$ \begin{aligned} \mathrm{Hyp}_1 &= \forall y \, R(y, 0, Sy), \\ \mathrm{Hyp}_2 &= \forall y \, \forall x \, \forall z \, \forall w \, \bigl( R(y, x, z) \wedge R(z, x, w) \to R(y, Sx, w) \bigr). \end{aligned} $$
Tiên đề thứ nhất nói rằng $y + 2^0 = y + 1$. Tiên đề thứ hai nói rằng hai bước có độ dài $2^x$ tạo thành một bước có độ dài $2^{x+1}$. Đặt
$$ C_k = \exists z_k \dots \exists z_0 \, \bigl( R(0, 0, z_k) \wedge R(0, z_k, z_{k-1}) \wedge \dots \wedge R(0, z_1, z_0) \bigr). $$
Với cách đọc ở trên, $z_k = 2^0 = 1$, $z_{k-1} = 2^1$, và mỗi số là lũy thừa của $2$ với số mũ là số đứng trước. Vì vậy $z_0 = 2_k$, và $C_k$ nói rằng số $2_k$ tồn tại. Công thức này suy ra được từ hai tiên đề. Gọi $G_k$ là dãy suy diễn $\neg \mathrm{Hyp}_1, \neg \mathrm{Hyp}_2, C_k$.

::: theorem thm:focl-lower-bound (Khử cắt cần các tháp) {lean="none: Mathlib chưa có phép tính này"}
Cho $k$ là một số tự nhiên.

1. Dãy suy diễn $G_k$ có một phép suy dẫn với chiều cao nhiều nhất là $8k + 11$ và với một phép cắt.
2. Trong mỗi phép suy dẫn không có cắt của $G_k$, các bước cho $\exists$ với công thức chính $\neg \mathrm{Hyp}_1$ dùng ít nhất $2_k$ hạng thức khác nhau. Vì vậy với $k \geq 1$, chiều cao của một phép suy dẫn như vậy lớn hơn $2_{k-1}$.
:::

## Khi không có cắt

Ta chứng minh phần 2 trước, vì chứng minh này giải thích các tiên đề. Theo định lý Herbrand, một phép suy dẫn không có cắt cho hữu hạn trường hợp riêng cùng nhau hằng đúng. Các trường hợp riêng của $\mathrm{Hyp}_1$ là các bước đơn từ $y$ tới $y + 1$. Để đi từ $0$ tới $2_k$, ta cần tất cả các bước đó, với $y = 0, 1, \dots, 2_k - 1$, như trong @fig:focl-lower-bound.

::: proof {of=thm:focl-lower-bound}
*Phần 2.* Cho một phép suy dẫn không có cắt của $G_k$. Các công thức $\neg \mathrm{Hyp}_1$, $\neg \mathrm{Hyp}_2$ và $C_k$ có dạng tiền tố và chỉ có lượng từ $\exists$. Theo @lem:focl-instances, các công thức phụ không có lượng từ trong các bước cho $\exists$ cùng nhau hằng đúng. Chúng là các trường hợp riêng của các ma trận của ba công thức này.

Gọi $T$ là tập các hạng thức $t$ mà $\neg R(t, 0, St)$ có trong số các công thức phụ đó. Ta dựng một cấu trúc có miền là tập các số tự nhiên, với số $0$ thông thường và với $n + 1$ là giá trị của $Sn$, và ta cho mọi biến giá trị $0$. Gọi $Y$ là tập các giá trị của các hạng thức thuộc $T$. Cho $R(y, x, z)$ đúng nếu
$$ z = y + 2^x \quad \text{và} \quad y, y + 1, \dots, z - 1 \in Y. $$
Vậy một bước từ $y$ tới $z$ chỉ được phép khi nó đi qua các điểm của $Y$. Bây giờ ta xét ba loại trường hợp riêng.

- Công thức $\neg R(t, 0, St)$ với $t$ thuộc $T$ sai. Nếu $t$ có giá trị $n$ thì $n + 1 = n + 2^0$ và $n \in Y$.
- Một trường hợp riêng $R(y, x, z) \wedge R(z, x, w) \wedge \neg R(y, Sx, w)$ của ma trận của $\neg \mathrm{Hyp}_2$ sai. Nếu hai thành phần đầu đúng thì $w = y + 2^x + 2^x = y + 2^{x+1}$, và mọi điểm từ $y$ tới $w - 1$ thuộc $Y$. Vì vậy $R(y, Sx, w)$ đúng.
- Do đó một trường hợp riêng của ma trận của $C_k$ đúng, với các giá trị $z_k, \dots, z_0$. Khi đó $z_k = 2^0 = 1 = 2_0$, và $z_{i-1} = 2^{z_i}$ với $i = k, \dots, 1$. Từ đó $z_0 = 2_k$. Thành phần cuối của phép hội, là $R(0, z_1, z_0)$ hoặc là công thức $R(0, 0, z_0)$ khi $k = 0$, nói rằng $0, 1, \dots, 2_k - 1$ thuộc $Y$.

Vậy $Y$ có ít nhất $2_k$ phần tử, và $T$ có ít nhất bằng ấy phần tử. Một phép suy dẫn với chiều cao $h$ có ít hơn $2^h$ bước cho $\exists$. Với $k \geq 1$, ta được $2^{2_{k-1}} = 2_k < 2^h$, và $h > 2_{k-1}$.
:::

::: figure fig:focl-lower-bound {fig=f13-focl-lower-bound width=1.0}
Các điểm mà các trường hợp riêng của tiên đề thứ nhất phải phủ. Một trường hợp riêng cho $y$ phủ khoảng từ $y$ tới $y + 1$. Công thức $C_k$ cần toàn bộ khoảng từ $0$ tới $2_k$. Với $k = 3$ có 16 khoảng; với $k = 4$ sẽ có 65536 khoảng.
:::

## Với một phép cắt

Làm thế nào để tới được $2_k$ mà không đi từng bước một? Ta chứng minh một bổ đề tổng quát: “từ mỗi điểm có thể đi một bước có độ dài $2^x$”. Sau đó ta chứng minh rằng các số $x$ có tính chất này đóng với $S$, và số mới $2^x$ có một tính chất cùng loại. Mỗi tầng của lập luận này cần một công thức có nhiều lượng từ hơn:
$$ \begin{aligned} A_0(x) &= \forall y \, \exists z \, R(y, x, z), \\ A_{i+1}(x) &= \forall y \, \bigl( A_i(y) \to \exists z \, (A_i(z) \wedge R(y, x, z)) \bigr). \end{aligned} $$
Vậy $A_{i+1}(x)$ nói rằng: từ mỗi điểm có tính chất $A_i$, một bước có độ dài $2^x$ dẫn tới một điểm có tính chất $A_i$. Mỗi tầng thêm 4 vào hạng, nên $\operatorname{rk}(A_i(x)) = 4i + 2$. Phép cắt duy nhất sẽ là phép cắt trên $A_k(0)$.

::: example ex:focl-short (Phép suy dẫn ngắn với k = 2)
Ta chứng minh $\exists z_2 \, \exists z_1 \, \exists z_0 \, (R(0, 0, z_2) \wedge R(0, z_2, z_1) \wedge R(0, z_1, z_0))$ từ bổ đề $A_2(0)$, nếu ta cũng đã biết $A_1(0)$ và $A_0(0)$.

1. Dùng $A_2(0)$ với $y = 0$. Vì $A_1(0)$ đúng, có $z_2$ với $A_1(z_2)$ và $R(0, 0, z_2)$.
2. Dùng $A_1(z_2)$ với $y = 0$. Vì $A_0(0)$ đúng, có $z_1$ với $A_0(z_1)$ và $R(0, z_2, z_1)$.
3. Dùng $A_0(z_1)$ với $y = 0$. Có $z_0$ với $R(0, z_1, z_0)$.

Điểm $z_1$ đến cùng với tính chất mà bước tiếp theo cần. Trong phép tính, toàn bộ phép suy dẫn, kể cả các chứng minh của $A_0(0)$, $A_1(0)$ và $A_2(0)$, có chiều cao 27 và có 93 dãy suy diễn. Phép suy dẫn không có cắt phải dùng các trường hợp riêng $R(0, 0, S0)$, $R(S0, 0, SS0)$, $R(SS0, 0, SSS0)$ và $R(SSS0, 0, SSSS0)$ của tiên đề thứ nhất.
:::

::: proof {of=thm:focl-lower-bound}
*Phần 1.* Ta dựng ba loại phép suy dẫn không có cắt và đếm chiều cao của chúng. Sau đó một phép cắt nối chúng lại.

*Tiến lên.* Gọi $p_i$ là chiều cao của một phép suy dẫn của $\neg \mathrm{Hyp}_2, \neg A_i(a), A_i(Sa)$ với một biến $a$. Ta khẳng định rằng có thể đạt được $p_i \leq 8i + 13$. Lập luận bằng lời như sau: cho $b$ là một điểm, với $A_{i-1}(b)$ nếu $i > 0$. Theo $A_i(a)$, có $c$ với $R(b, a, c)$, rồi có $d$ với $R(c, a, d)$, và khi $i > 0$ thì có thêm $A_{i-1}(c)$ và $A_{i-1}(d)$. Theo $\mathrm{Hyp}_2$, ta có $R(b, Sa, d)$. Bây giờ ta đếm.

- Việc dùng $\mathrm{Hyp}_2$ cần 6 bước, bốn bước cho $\exists$ và hai bước cho $\wedge$.
- Với $i = 0$, có một bước cho $\exists$ với $d$, hai bước cho mỗi lần trong hai lần dùng $A_0(a)$, và một bước cho $\forall$ với $b$. Vậy $p_0 = 6 + 1 + 4 + 1 = 12$.
- Với $i > 0$, đặt $q = 2 \operatorname{rk}(A_{i-1}) = 8i - 4$. Đây là chiều cao của $A_{i-1}(t), \neg A_{i-1}(t)$ theo @lem:focl-identity. Công thức đích $\exists z \, (A_{i-1}(z) \wedge R(b, Sa, z))$ với $z = d$ tốn chiều cao $\max(q, 6) + 2$. Một lần dùng $A_i(a)$ tại một điểm biến chiều cao $h$ thành $\max(q, h + 3) + 2$: ở trên có hai bước cho $\vee$ và một bước cho $\forall$, sau đó là các bước cho $\wedge$ và $\exists$. Có hai lần dùng như vậy. Cuối cùng là hai bước cho $\vee$ và một bước cho $\forall$. Với $i = 1$, các chiều cao là 8, 13, 18 và sau cùng là 21. Với $i \geq 2$, chúng là $8i - 2$, $8i + 3$, $8i + 8$ và sau cùng là $8i + 11$.

*Số không.* Gọi $e_i$ là chiều cao của một phép suy dẫn của $\neg \mathrm{Hyp}_1, \neg \mathrm{Hyp}_2, A_i(0)$. Với $i = 0$, dãy suy diễn $\neg \mathrm{Hyp}_1, R(b, 0, Sb)$ có chiều cao 1, và các bước cho $\exists$ và $\forall$ dẫn tới $e_0 = 3$. Với $i > 0$, cho $b$ là một điểm với $A_{i-1}(b)$. Lấy $z = Sb$. Phần tiến lên cho $i - 1$ dẫn tới $A_{i-1}(Sb)$, và $\mathrm{Hyp}_1$ dẫn tới $R(b, 0, Sb)$. Tiếp theo là các bước cho $\wedge$ và $\exists$, hai bước cho $\vee$ và một bước cho $\forall$. Vậy $e_i = p_{i-1} + 5 \leq 8i + 10$, và cũng có $e_0 \leq 10$.

*Đi xuống.* Gọi $d_i$ là chiều cao của một phép suy dẫn của $G_k$ cùng với $\neg A_i(x)$ và một số literal $\neg R(0, z_{j+1}, z_j)$ đã tìm được trước đó, như trong @ex:focl-short. Với $i = 0$, ta dùng $A_0(x)$ bằng hai bước, rồi dùng $C_k$ bằng $k + 1$ bước cho $\exists$ và $k$ bước cho $\wedge$. Vậy $d_0 = 2k + 3$. Với $i > 0$, ta dùng $A_i(x)$ tại điểm $0$. Một nhánh cần $A_{i-1}(0)$, với chiều cao $e_{i-1}$. Nhánh kia có một biến mới $z$ với $\neg A_{i-1}(z)$, và đi tiếp với chiều cao $d_{i-1}$. Vậy
$$ d_i = \max(e_{i-1}, \, d_{i-1} + 3) + 2. $$
Bằng quy nạp, $d_i \leq \max(8i + 4, \, 2k + 3 + 5i)$. Với $i = k$, ta được $d_k \leq 8k + 4$.

*Phép cắt.* Một phép cắt trên $A_k(0)$ nối phép suy dẫn với chiều cao $e_k$ và phép suy dẫn với chiều cao $d_k$ cho $x = 0$. Chiều cao nhiều nhất là $\max(8k + 10, 8k + 4) + 1 = 8k + 11$.
:::

::: corollary cor:focl-no-fixed-tower (Không có số hàm mũ cố định nào là đủ) {lean="none: Mathlib chưa có phép tính này"}
Không có số $m$ cố định nào sao cho mỗi dãy suy diễn có một phép suy dẫn với chiều cao $h$ đều có một phép suy dẫn không có cắt với chiều cao nhiều nhất là $2_m(h)$.
:::

::: proof
Nếu có một số $m$ như vậy thì theo phần 1 của @thm:focl-lower-bound, có một phép suy dẫn không có cắt của $G_k$ với chiều cao nhiều nhất là $2_m(8k + 11)$, và theo phần 2, chiều cao này lớn hơn $2_{k-1}$. Lấy lôgarit cơ số 2 ở hai vế $m$ lần. Với $k > m$, ta được $2_{k-1-m} < 8k + 11$. Điều này sai khi $k$ lớn.
:::

## Các chương trình tìm thấy gì

Chương trình của @sec:focl-computing dựng phép suy dẫn ngắn, kiểm tra từng bước và khử phép cắt.

| $k$ | Chiều cao khi có phép cắt | Số dãy suy diễn khi có phép cắt | $2_k$ | Số trường hợp riêng của $\mathrm{Hyp}_1$ sau khi khử cắt | Chiều cao sau khi khử | Số dãy suy diễn sau khi khử |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 4 | 9 | 1 | 1 | 2 | 3 |
| 1 | 18 | 39 | 2 | 2 | 11 | 16 |
| 2 | 27 | 93 | 4 | 4 | 26 | 47 |
| 3 | 33 | 195 | 16 | 16 | 104 | 186 |
| 4 | 41 | 393 | 65536 | không chạy | không chạy | không chạy |

Phép khử tìm được đúng $2_k$ trường hợp riêng mà định lý đòi hỏi. Với $k \leq 2$, phép suy dẫn không có cắt nhỏ hơn phép suy dẫn có phép cắt. Với $k = 3$, nó có ít dãy suy diễn hơn, nhưng lại cao hơn. Với $k = 4$, nó có ít nhất 65536 bước cho $\exists$, trong khi phép suy dẫn có phép cắt có 393 dãy suy diễn. Cận trên của @thm:focl-cut-elimination có nhiều tầng hơn, vì công thức cắt có hạng $4k + 2$: cận này là một tháp gồm $4k + 3$ hàm mũ.

::: check chk:focl-lower-bound

1. Theo cách đọc $z = y + 2^x$, các số $z_2, z_1, z_0$ trong $C_2$ phải là gì?
2. Trong chứng minh của phần 2, vì sao ta không cho $R(y, x, z)$ đúng với mọi số mà $z = y + 2^x$?
3. Công thức cắt có hạng nào khi $k = 3$? @thm:focl-cut-elimination cho cận nào đối với chiều cao khi không có cắt, và chương trình đã tìm được chiều cao nào?
:::
