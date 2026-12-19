---
title: "Điểm nguyên và định lý Mazur"
source: content/T4-elliptic-curves/03-torsion/06-tors-mazur.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Định lý Nagell-Lutz nói rằng các điểm xoắn có tọa độ nguyên. Chiều ngược lại sai, và mục này bắt đầu với một đường cong mà trên đó nó sai tới tám lần. Sau đó mục này phát biểu hai định lý hữu hạn làm khung cho chủ đề: định lý của Siegel cho các điểm nguyên và định lý của Mazur cho phần xoắn.

## Các điểm nguyên có cấp vô hạn

Phép tìm kiếm của @alg:dio-search, chạy trên $y^2 = x^3 + 17$ với $-2 \leq x \leq 10^6$, tìm được các điểm nguyên với
$$ x = -2, \ -1, \ 2, \ 4, \ 8, \ 43, \ 52, \ 5234 , $$
và $y = \pm 3, \pm 4, \pm 5, \pm 9, \pm 23, \pm 282, \pm 375, \pm 378661$. Chúng được vẽ trong @fig:tors-integer-points. Theo @ex:tors-x3-plus-17, phần xoắn của đường cong này tầm thường. Vậy cả mười sáu điểm đều có cấp vô hạn. Tọa độ nguyên là cần cho cấp hữu hạn, nhưng còn xa mới đủ.

::: figure fig:tors-integer-points {fig=t4-tors-integer-points width=0.9}
Các điểm nguyên của $y^2 = x^3 + 17$. Bên trái: mười điểm với $x \leq 8$. Bên phải: một khung rộng hơn với các điểm tại $x = 43$ và $x = 52$. Cặp điểm tại $x = 5234$, với $y = \pm 378661$, nằm xa bên ngoài cả hai khung.
:::

Vì sao danh sách dừng lại? Các bội của một điểm có cấp vô hạn có mẫu số tăng dần, như @fig:tors-filtration cho thấy với $y^2 = x^3 - 2$. Các điểm nguyên hiếm hoi giữa chúng, và một định lý của Siegel nói rằng chỉ có hữu hạn điểm nguyên.

::: theorem thm:tors-siegel (Định lý Siegel, chỉ phát biểu)
Cho $E$ được cho bởi một phương trình Weierstrass với hệ số nguyên và $\Delta \neq 0$. Khi đó $E$ chỉ có hữu hạn điểm $(x, y)$ với $x, y \in \mathbb{Z}$.
:::

Siegel chứng minh định lý này năm 1929 cho mọi đường cong afin có giống ít nhất 1 [@siegel1929]. Ta không đưa ra chứng minh, vốn dựa trên xấp xỉ Diophantus [@silverman2009, Section IX.3]. Nó không cho chặn nào về độ lớn của các điểm, nên nó không cho ta biết khi nào một phép tìm kiếm có thể dừng.

## Định lý Mazur

Các nhóm xoắn bị ràng buộc chặt hơn nhiều so với các điểm nguyên. Trên mọi đường cong, chỉ có mười lăm nhóm xuất hiện.

::: theorem thm:tors-mazur (Mazur, chỉ phát biểu)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$. Khi đó $E(\mathbb{Q})_{\mathrm{tors}}$ đẳng cấu với một trong mười lăm nhóm sau:
$$ \mathbb{Z}/N\mathbb{Z} \ \ (1 \leq N \leq 10 \text{ or } N = 12) , \qquad \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2N\mathbb{Z} \ \ (1 \leq N \leq 4) . $$
Mỗi nhóm trong mười lăm nhóm đều xuất hiện.
:::

Đây là **định lý xoắn của Mazur** [@mazur1977]. Ta không chứng minh nó. Chứng minh chỉ ra rằng một số đường cong modular, mà các điểm của chúng đại diện cho các đường cong có một điểm có cấp cho trước, không có điểm hữu tỉ nào ngoài một vài điểm đặc biệt. Nó dùng những phương pháp vượt xa cuốn sách này [@silverman2009, Section VIII.7]. Nói riêng, không đường cong nào trên $\mathbb{Q}$ có một điểm hữu tỉ cấp 11 hoặc cấp ít nhất 13. Phần xoắn có nhiều nhất 16 điểm (@fig:tors-mazur).

::: figure fig:tors-mazur {fig=t4-tors-mazur width=0.85}
Mười lăm nhóm của @thm:tors-mazur, xếp theo cấp. Các nhóm cyclic có cấp từ 1 tới 10 và 12, với một khoảng trống tại 11. Bốn nhóm $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2N\mathbb{Z}$ có cấp 4, 8, 12 và 16.
:::

Việc mỗi nhóm đều xuất hiện suy ra từ các họ đường cong trong bảng của Kubert [@kubert1976], được dựng trên dạng chuẩn tắc dưới đây. Nửa khó của định lý là không có nhóm nào khác xuất hiện.

## Dạng chuẩn tắc Tate

Phần lớn trong mười lăm nhóm cần các phương trình Weierstrass dạng đầy đủ. Một điểm có cấp ít nhất 4 có thể được đưa về một vị trí chuẩn, điều này biến “$P$ có cấp $N$” thành một phương trình đa thức.

::: proposition prop:tors-tate-normal-form (Dạng chuẩn tắc Tate)
Cho $K$ là một trường, $E$ là một đường cong eliptic trên $K$, và $P \in E(K)$ với $2P \neq O$ và $3P \neq O$. Khi đó một phép đổi biến chấp nhận được trên $K$ đưa $P$ về $(0, 0)$ và $E$ về
$$ E(b, c) : y^2 + (1 - c)xy - by = x^3 - bx^2 $$ {#eq:tors-tate-normal}
với $b, c \in K$ và $b \neq 0$. Trên $E(b, c)$, với $P = (0, 0)$,
$$ -P = (0, b) , \quad 2P = (b, bc) , \quad -2P = (b, 0) , \quad 3P = (c, b - c) , \quad -3P = (c, c^2) . $$
Vậy $P$ có cấp 4 khi $c = 0$, cấp 5 khi $b = c$, và cấp 6 khi $b = c + c^2$.
:::

::: proof
Tịnh tiến $x$ và $y$ để $P = (0, 0)$, điều này làm cho $a_6 = 0$. Tiếp tuyến tại $(0, 0)$ là phần tuyến tính $a_3y - a_4x = 0$. Nếu $a_3 = 0$, nó là đường thẳng đứng $x = 0$, đường này cắt $E$ hai lần tại $P$ và một lần tại $O$. Khi đó $P * P = O$, và $2P = -(P * P) = O$ theo @exr:glaw-collinear-sum, trái với $2P \neq O$. Do đó $a_3 \neq 0$. Phép đổi biến $y \mapsto y + (a_4/a_3)x$ biến tiếp tuyến thành $y = 0$, nên $a_4 = 0$.

Bây giờ tiếp tuyến $y = 0$ cắt $E$ tại nơi $x^3 + a_2x^2 = 0$, nên $P * P = (-a_2, 0)$. Nếu $a_2 = 0$ thì $P * P = P$, nên $P$ là một điểm uốn và $3P = O$ (@prop:tors-order-three-flex). Vậy $a_2 \neq 0$. Phép co giãn $x = u^2x'$, $y = u^3y'$ với $u = a_3/a_2$ cho $a_2' = a_2^3/a_3^2 = a_3'$. Đặt $b = -a_2'$ và $c = 1 - a_1'$, ta được @eq:tors-tate-normal với $b \neq 0$.

Trên $E(b, c)$, phần tử đối của $(x, y)$ là $(x, -y - (1 - c)x + b)$. Tiếp tuyến $y = 0$ cắt $E$ tại $-2P = (b, 0)$, nên $2P = (b, bc)$. Đường thẳng $y = cx$ qua $P$ và $2P$ cắt $E$ tại nơi $x^3 - (b + c)x^2 + bcx = 0$, tức là tại $x = 0, b, c$. Vậy $-3P = (c, c^2)$ và $3P = (c, b - c)$. Cuối cùng, $4P = O$ nghĩa là $2P = -2P$, tức là $bc = 0$, nên $c = 0$. Tiếp theo, $5P = O$ nghĩa là $3P = -2P$, tức là $b = c$. Sau cùng, $6P = O$ nghĩa là $3P = -3P$, tức là $b - c = c^2$.
:::

Không bước nào chia cho 2 hay 3, nên mệnh đề đúng trong mọi đặc số. Cấp 7 đòi hỏi $4P = -3P$. Một họ nghiệm là $b = d^3 - d^2$, $c = d^2 - d$ với $d \in K$. Kubert liệt kê họ này, cùng với các họ cho những nhóm khác trong danh sách của Mazur [@kubert1976]. Với $d = 2$, ta được $y^2 - xy - 4y = x^3 - 4x^2$, được vẽ trong @fig:tors-tate-normal.

::: figure fig:tors-tate-normal {fig=t4-tors-tate-normal width=0.7}
Đường cong $E(4, 2) : y^2 - xy - 4y = x^3 - 4x^2$ cùng các bội của $P = (0, 0)$: $2P = (4, 8)$, $3P = (2, 2)$, $4P = (2, 4)$, $5P = (4, 0)$, $6P = (0, 4)$ và $7P = O$.
:::

## Một đường cong cho mỗi nhóm

Bảng cho một đường cong ứng với mỗi nhóm của @thm:tors-mazur. Các hàng của các nhóm cyclic có cấp ít nhất 4 là các dạng chuẩn tắc Tate, được co giãn để có hệ số nguyên với $\mathbb{Z}/8\mathbb{Z}$.

| Nhóm | $[a_1, a_2, a_3, a_4, a_6]$ | $\Delta$ |
| --- | --- | --- |
| $\mathbb{Z}/1\mathbb{Z}$ | $[0, 0, 0, 0, -2]$ | $-1728$ |
| $\mathbb{Z}/2\mathbb{Z}$ | $[0, 0, 0, 0, 8]$ | $-27648$ |
| $\mathbb{Z}/3\mathbb{Z}$ | $[0, 0, 0, 0, 4]$ | $-6912$ |
| $\mathbb{Z}/4\mathbb{Z}$ | $[1, -2, -2, 0, 0]$ | $528$ |
| $\mathbb{Z}/5\mathbb{Z}$ | $[-1, -2, -2, 0, 0]$ | $-608$ |
| $\mathbb{Z}/6\mathbb{Z}$ | $[-1, -6, -6, 0, 0]$ | $32832$ |
| $\mathbb{Z}/7\mathbb{Z}$ | $[-1, -4, -4, 0, 0]$ | $-1664$ |
| $\mathbb{Z}/8\mathbb{Z}$ | $[-1, -12, -24, 0, 0]$ | $352512$ |
| $\mathbb{Z}/9\mathbb{Z}$ | $[-3, -12, -12, 0, 0]$ | $-124416$ |
| $\mathbb{Z}/10\mathbb{Z}$ | $[-5, -24, -24, 0, 0]$ | $2737152$ |
| $\mathbb{Z}/12\mathbb{Z}$ | $[43, -210, -210, 0, 0]$ | $11650189824000$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ | $[0, 0, 0, -1, 0]$ | $64$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$ | $[1, -3, -3, 0, 0]$ | $3969$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ | $[5, -3, -6, 0, 0]$ | $72900$ |
| $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$ | $[-7, -90, -270, 0, 0]$ | $51438240000$ |

Ba hàng đầu là $y^2 = x^3 - 2$, $x^3 + 8$ và $x^3 + 4$ từ các mục trước, với các điểm $(-2, 0)$ và $(0, 2)$ có cấp 2 và 3. Hàng $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ là $y^2 = x^3 - x$. Trong các hàng còn lại, $(0, 0)$ có cấp lớn nhất trong nhóm.

Phần xoắn được xác định thế nào trong mỗi hàng? Hai chặn gặp nhau. Từ dưới, cấp của $(0, 0)$ được tính bằng cách cộng nó với chính nó. Trong bốn hàng cuối, đa thức chia bậc 2 $4x^3 + b_2x^2 + 2b_4x + b_6$ còn có ba nghiệm hữu tỉ, nên toàn bộ $E[2]$ là hữu tỉ. Từ trên, với mỗi số nguyên tố tốt $p$, phần xoắn có cấp nguyên tố cùng nhau với $p$ được nhúng vào $\tilde{E}(\mathbb{F}_p)$, theo dạng được trích dẫn của @thm:tors-reduction-injective. Trong mọi hàng, gcd của $\#\tilde{E}(\mathbb{F}_p)$ trên các số nguyên tố tốt lẻ $p < 30$ bằng cấp của nhóm được nêu, và gcd trên các số nguyên tố tốt với $30 < p < 60$ cũng vậy. Mỗi số nguyên tố $\ell$ vắng mặt trong một trong hai khoảng, nên phần $\ell$ của cấp phần xoắn chia hết cấp của nhóm được nêu. Phép thử `TestTateNormalForms` kiểm tra theo cách này mười một hàng có $a_4 = a_6 = 0$.

::: check chk:tors-mazur
1. Một đường cong trên $\mathbb{Q}$ có thể có một điểm hữu tỉ cấp 11 không? Cấp 12 thì sao?
2. Trên $E(b, c)$, hãy chứng tỏ rằng $c = 0$ cho $2P = (b, 0) = -2P$.
3. Vì sao điểm nguyên $(2, 5)$ của $y^2 = x^3 + 17$ không mâu thuẫn với @thm:tors-nagell-lutz?
:::
