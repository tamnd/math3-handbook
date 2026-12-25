---
title: Săn biểu đồ
source: content/F6-category-theory/09-abelian-categories/06-abc-chase.md
source_hash: "6c2ba419"
translator: agent
reviewed_by: ""
---

Mục này chứng minh bổ đề năm, bổ đề con rắn và bổ đề chín cho môđun. Các chứng minh lần theo các phần tử quanh một biểu đồ giao hoán, và phương pháp này được gọi là săn biểu đồ. @sec:abc-embedding chỉ ra rằng các bổ đề đó đúng trong mọi phạm trù abel.

## Săn các phần tử

Một phép **săn biểu đồ** chứng minh một khẳng định về một biểu đồ giao hoán các môđun có các hàng khớp bằng cách lần theo các phần tử. Mỗi bước dùng một trong ba thao tác: áp dụng một ánh xạ và dùng một hình vuông giao hoán, dùng tính khớp để tìm một nghịch ảnh, hoặc dùng việc một ánh xạ là đơn cấu hay toàn cấu. Bổ đề năm là ví dụ đầu tiên.

::: theorem thm:abc-five (Bổ đề năm)
Cho $R$ là một vành, và xét một biểu đồ giao hoán các $R$-môđun
$$ \begin{array}{ccccccccc} A_1 & \xrightarrow{f_1} & A_2 & \xrightarrow{f_2} & A_3 & \xrightarrow{f_3} & A_4 & \xrightarrow{f_4} & A_5 \\ \downarrow a_1 & & \downarrow a_2 & & \downarrow a_3 & & \downarrow a_4 & & \downarrow a_5 \\ B_1 & \xrightarrow{g_1} & B_2 & \xrightarrow{g_2} & B_3 & \xrightarrow{g_3} & B_4 & \xrightarrow{g_4} & B_5 \end{array} $$
với các hàng khớp.

1. Nếu $a_2$ và $a_4$ là đơn cấu và $a_1$ là toàn cấu, thì $a_3$ là đơn cấu.
2. Nếu $a_2$ và $a_4$ là toàn cấu và $a_5$ là đơn cấu, thì $a_3$ là toàn cấu.
3. Nếu $a_1$ là toàn cấu, $a_2$ và $a_4$ là đẳng cấu và $a_5$ là đơn cấu, thì $a_3$ là một đẳng cấu.
:::

::: proof
Với phần 1, cho $x \in A_3$ với $a_3(x) = 0$. Khi đó $a_4(f_3(x)) = g_3(a_3(x)) = 0$, nên $f_3(x) = 0$ vì $a_4$ là đơn cấu. Theo tính khớp tại $A_3$, $x = f_2(y)$ với một $y \in A_2$ nào đó. Khi đó $g_2(a_2(y)) = a_3(f_2(y)) = 0$, nên theo tính khớp tại $B_2$, $a_2(y) = g_1(z')$ với một $z' \in B_1$ nào đó. Vì $a_1$ là toàn cấu, $z' = a_1(z)$ với một $z \in A_1$ nào đó. Khi đó $a_2(f_1(z)) = g_1(a_1(z)) = a_2(y)$, nên $f_1(z) = y$ vì $a_2$ là đơn cấu. Vậy $x = f_2(f_1(z)) = 0$, và $a_3$ là đơn cấu.

Phần 2 là phép săn đối ngẫu, và @exr:abc-prove-five thực hiện nó. Phần 3 suy ra từ các phần 1 và 2, vì một đồng cấu môđun song ánh là một đẳng cấu.
:::

::: lean thm:abc-five
:::

@fig:abc-five cho thấy sáu bước của phép săn trong phần 1.

::: figure fig:abc-five {fig=f6-abc-five width=0.95}
Bổ đề năm, và phép săn biểu đồ chứng minh rằng ánh xạ ở giữa là một đơn cấu. Bên trái: hai hàng khớp gồm năm vật và bốn hình vuông giao hoán. Nếu $a_1$ là một toàn cấu, $a_2$ và $a_4$ là các đẳng cấu và $a_5$ là một đơn cấu, thì $a_3$ là một đẳng cấu. Bên phải: phép săn cho $a_3$ là đơn cấu, bắt đầu từ $x$ trong $A_3$ với $a_3(x) = 0$. Bước 1 là $a_3(x) = 0$. Bước 2: $a_4(f_3(x)) = g_3(a_3(x)) = 0$, nên $f_3(x) = 0$ vì $a_4$ là đơn cấu. Bước 3: $x = f_2(y)$ theo tính khớp tại $A_3$. Bước 4: $g_2(a_2(y)) = a_3(x) = 0$, nên $a_2(y) = g_1(z')$ theo tính khớp tại $B_2$. Bước 5: $z' = a_1(z)$ vì $a_1$ là toàn cấu. Bước 6: $a_2(f_1(z)) = g_1(z') = a_2(y)$, nên $y = f_1(z)$ vì $a_2$ là đơn cấu, và $x = f_2(f_1(z)) = 0$. Chương trình kiểm tra bổ đề trên tất cả $73728$ biểu đồ thỏa các giả thiết khi mỗi vật là $\mathbb{Z}/12$ và mỗi ánh xạ là phép nhân với một phần tử của $\mathbb{Z}/12$.
:::

Sau đây là ba ví dụ.

1. *Bổ đề năm ngắn.* Lấy $A_1 = A_5 = B_1 = B_5 = 0$. Với một ánh xạ giữa các dãy khớp ngắn $0 \to A \to B \to C \to 0$ mà các ánh xạ ở ngoài là đẳng cấu, ánh xạ ở giữa là một đẳng cấu.
2. *Sự chẻ ra.* Cho $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ là khớp ngắn, và cho $r \colon B \to A$ thỏa $r f = 1_A$. Khi đó $(r, g) \colon B \to A \oplus C$ là một ánh xạ vào dãy chẻ ra, với các ánh xạ đồng nhất trên $A$ và $C$. Theo bổ đề năm ngắn, nó là một đẳng cấu, và đó là một phần của bổ đề chẻ ra (@thm:modh-split).
3. *Nhóm hữu hạn.* Phép thử `TestFive` của gói tìm $72$ hàng khớp gồm bốn phép nhân trên $\mathbb{Z}/12$. Nó lấy ngẫu nhiên $40000$ biểu đồ từ hai hàng như vậy, với các phần tử khả nghịch của $\mathbb{Z}/12$ làm các ánh xạ dọc ở ngoài và một ánh xạ ngẫu nhiên ở giữa. $182$ biểu đồ giao hoán thỏa các giả thiết của phần 3, và trong mỗi biểu đồ đó $a_3$ là một trong các phần tử khả nghịch $1, 5, 7, 11$.

Bổ đề cũng cho thấy một số ánh xạ không tồn tại. Các dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ và $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ có cùng các số hạng ở ngoài. Một ánh xạ giao hoán giữa chúng với các ánh xạ đồng nhất ở hai đầu sẽ là một đẳng cấu theo bổ đề năm ngắn. Các nhóm ở giữa không đẳng cấu, nên không có ánh xạ như vậy.

## Bổ đề con rắn

Một ánh xạ giữa hai dãy khớp ngắn cho các ánh xạ giữa các hạt nhân và giữa các đối hạt nhân của ba ánh xạ dọc. Bổ đề con rắn nối hai dãy ngắn đó thành một dãy khớp sáu số hạng. Ánh xạ nối $\delta$ đi từ hạt nhân cuối cùng đến đối hạt nhân đầu tiên, và trong hình vẽ của biểu đồ, nó uốn lượn như một con rắn.

::: theorem thm:abc-snake (Bổ đề con rắn)
Cho $R$ là một vành, và xét một biểu đồ giao hoán các $R$-môđun
$$ \begin{array}{cccccccc} & & A & \xrightarrow{i} & B & \xrightarrow{p} & C & \to 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c \\ 0 \to & & A' & \xrightarrow{i'} & B' & \xrightarrow{p'} & C' \end{array} $$
với các hàng khớp. Khi đó có một đồng cấu $\delta \colon \ker c \to \operatorname{coker} a$ sao cho
$$ \ker a \to \ker b \to \ker c \xrightarrow{\delta} \operatorname{coker} a \to \operatorname{coker} b \to \operatorname{coker} c $$
là khớp, trong đó các ánh xạ còn lại đến từ $i$, $p$, $i'$ và $p'$. Nếu $i$ là đơn cấu, thì $\ker a \to \ker b$ là đơn cấu. Nếu $p'$ là toàn cấu, thì $\operatorname{coker} b \to \operatorname{coker} c$ là toàn cấu.
:::

::: proof
Ánh xạ $i$ gửi $\ker a$ vào $\ker b$, vì $b(i(x)) = i'(a(x))$. Tương tự, $p$ gửi $\ker b$ vào $\ker c$. Ánh xạ $i'$ gửi $\operatorname{im} a$ vào $\operatorname{im} b$, nên nó cảm sinh $\operatorname{coker} a \to \operatorname{coker} b$, và $p'$ cảm sinh $\operatorname{coker} b \to \operatorname{coker} c$.

Để định nghĩa $\delta$, cho $z \in \ker c$. Vì $p$ là toàn cấu, $z = p(y)$ với một $y \in B$ nào đó. Khi đó $p'(b(y)) = c(p(y)) = c(z) = 0$, nên $b(y) = i'(x)$ với một $x \in A'$ nào đó, theo tính khớp tại $B'$. Phần tử $x$ này là duy nhất, vì $i'$ là đơn cấu. Đặt $\delta(z) = x + \operatorname{im} a$. Nếu $y_1$ là một phần tử nâng khác của $z$, thì $p(y - y_1) = 0$, nên $y - y_1 = i(w)$ với một $w \in A$ nào đó. Khi đó $b(y - y_1) = b(i(w)) = i'(a(w))$, nên hai giá trị của $x$ sai khác nhau một lượng $a(w) \in \operatorname{im} a$. Vậy $\delta(z)$ không phụ thuộc vào phần tử nâng. Nếu $y$ nâng $z$ và $y_1$ nâng $z_1$, thì $y + y_1$ nâng $z + z_1$ và $r y$ nâng $r z$, nên $\delta$ là một đồng cấu.

Tính khớp tại $\ker c$: với $y \in \ker b$, ta có thể nâng $p(y)$ bằng $y$, và khi đó $b(y) = 0$ cho $x = 0$, nên $\delta(p(y)) = 0$. Ngược lại, cho $\delta(z) = 0$, nên $x = a(w)$ với một $w \in A$ nào đó. Khi đó $b(y - i(w)) = i'(x) - i'(a(w)) = 0$, nên $y - i(w) \in \ker b$, và $p(y - i(w)) = p(y) = z$.

Tính khớp tại $\operatorname{coker} a$: lớp của $\delta(z)$ được gửi đến lớp của $i'(x) = b(y)$ trong $\operatorname{coker} b$, và lớp này bằng $0$. Ngược lại, cho $x \in A'$ với $i'(x) = b(y)$ với một $y \in B$ nào đó. Khi đó $c(p(y)) = p'(b(y)) = p'(i'(x)) = 0$, nên $z = p(y) \in \ker c$, và $\delta(z) = x + \operatorname{im} a$ theo định nghĩa. Tính khớp tại $\ker b$ và tại $\operatorname{coker} b$, cùng hai khẳng định cuối, là các phép săn cùng loại, và @exr:abc-prove-snake thực hiện chúng.
:::

::: lean thm:abc-snake
:::

@fig:abc-snake cho thấy cách dựng $\delta$, và một ví dụ trong đó $\delta$ là một đẳng cấu.

::: figure fig:abc-snake {fig=f6-abc-snake width=0.95}
Bổ đề con rắn: một ánh xạ giữa các hàng khớp cho một dãy khớp sáu số hạng đi qua các hạt nhân và các đối hạt nhân của các ánh xạ dọc. Bên trái: các hàng $A \to B \to C \to 0$ và $0 \to A' \to B' \to C'$ với các ánh xạ dọc $a$, $b$, $c$. Ánh xạ nối $\delta \colon \ker c \to \operatorname{coker} a$ nâng $z$ lên $y$ trong $B$, gửi $y$ qua $b$ vào ảnh của $A'$, và lấy lớp của nghịch ảnh trong $\operatorname{coker} a$. Bên phải: cả hai hàng đều là $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, và các ánh xạ dọc là $0$, $2$ và $0$. Mỗi nhóm trong sáu nhóm có $2$ phần tử, và $\delta$ là một đẳng cấu. Chương trình kiểm tra rằng các hình vuông giao hoán và các hàng khớp, kiểm tra rằng $\delta$ không phụ thuộc vào phần tử nâng, và kiểm tra tính khớp tại bốn vị trí bên trong của dãy.
:::

Sau đây là ba ví dụ.

1. *Phép nhân.* Cho cả hai hàng là $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, và cho mỗi ánh xạ dọc là phép nhân với một số nguyên lẻ $n$. Trên $\mathbb{Z}/2$ ánh xạ này là $1$, và cả sáu nhóm đều triệt tiêu, trừ $\operatorname{coker} a = \operatorname{coker} b = \mathbb{Z}/n$. Dãy nói rằng $\mathbb{Z}/n \to \mathbb{Z}/n$ là một đẳng cấu, và ánh xạ đó là phép nhân với $2$, khả nghịch modulo $n$.
2. *Số nguyên modulo $6$.* Trong `TestSnakeZ6` cả hai hàng là $0 \to \mathbb{Z}/2 \to \mathbb{Z}/6 \to \mathbb{Z}/3 \to 0$, và mỗi ánh xạ dọc là phép nhân với $k$. Với $k = 2$, sáu nhóm có các cấp $2, 2, 1, 2, 2, 1$, và với $k = 3$, chúng có các cấp $1, 3, 3, 1, 3, 3$.
3. *Cấp.* Trong một dãy khớp các nhóm hữu hạn bắt đầu và kết thúc bằng $0$, tích đan dấu của các cấp bằng $1$. Với các hàng khớp ngắn của các nhóm hữu hạn, dãy sáu số hạng bắt đầu và kết thúc bằng $0$. Vậy tỉ số $|\operatorname{coker} b| / |\ker b|$ bằng tích của các tỉ số tương ứng cho $a$ và $c$.

Gói tính $\delta$ trên các nhóm hữu hạn bằng cách thử mọi phần tử nâng.

::: algorithm alg:abc-snake (Ánh xạ nối trên các nhóm hữu hạn)
1. lấy $z \in \ker c$, và đặt $d$ là rỗng
2. với mỗi $y \in B$ có $p(y) = z$
3. | tìm $x \in A'$ với $i'(x) = b(y)$; nếu không có, báo thất bại
4. | đặt $e$ là lớp của $x$ trong $A' / \operatorname{im} a$
5. | nếu $d$ khác rỗng và $d \ne e$, báo thất bại; nếu không, đặt $d = e$
6. trả về $d$
:::

::: lean alg:abc-snake
:::

Bước 3 tìm kiếm trong $A'$, nên chi phí là $O(|B| \, |A'|)$ lần tính giá trị, cộng thêm $O(|\operatorname{im} a|)$ phép cộng cho mỗi lớp ở bước 4. Một lần chạy không thất bại kiểm tra rằng $\delta(z)$ không phụ thuộc vào phần tử nâng. Đây là thân của vòng lặp.

```go file=examples/F6/abelian/abelian.go region=snake
y := s.B.Src.Element(i)
if s.C.Src.Index(s.P.Apply(y)) != s.C.Src.Index(z) {
    continue // y is not a lift of z
}
by := s.B.Apply(y) // P2(b(y)) = c(P(y)) = c(z) = 0
x := -1            // the unique x in A2 with I2(x) = b(y)
for j := 0; j < s.I2.Src.Order(); j++ {
    if s.I2.Dst.Index(s.I2.Apply(s.I2.Src.Element(j))) == s.B.Dst.Index(by) {
        x = j
    }
}
if x < 0 {
    return 0, fmt.Errorf("abelian: b(y) is not in the image of I2")
}
cls := coset(s.A.Dst, imA, s.A.Dst.Element(x)) // δ(z) = x + im a
```

## Bổ đề chín

::: lemma lem:abc-three-by-three (Bổ đề chín) {lean="none: chứng minh gồm ba phép săn biểu đồ trên môđun với chín vật và mười hai ánh xạ, hoặc bổ đề con rắn chuyển sang từ môđun, tổng cộng hơn 150 dòng"}
Xét một biểu đồ giao hoán các $R$-môđun có ba hàng $0 \to A_1 \to A_2 \to A_3 \to 0$, $0 \to B_1 \to B_2 \to B_3 \to 0$ và $0 \to C_1 \to C_2 \to C_3 \to 0$, và có các cột khớp $0 \to A_j \to B_j \to C_j \to 0$ với $j = 1, 2, 3$. Nếu hai hàng đầu khớp, thì hàng thứ ba khớp.
:::

::: proof
Áp dụng @thm:abc-snake cho ánh xạ từ hàng thứ nhất vào hàng thứ hai, với các ánh xạ dọc $\alpha_j \colon A_j \to B_j$. Mỗi $\alpha_j$ là đơn cấu, nên hạt nhân của nó là $0$, và đối hạt nhân của nó là $B_j \to C_j$. Các ánh xạ giữa các đối hạt nhân là các ánh xạ $C_1 \to C_2 \to C_3$ của hàng thứ ba, vì biểu đồ giao hoán và $B_j \to C_j$ là toàn cấu. Dãy sáu số hạng là $0 \to 0 \to 0 \to C_1 \to C_2 \to C_3$, và nó khớp tại $C_2$. Tính khớp tại $C_1$ nói rằng $C_1 \to C_2$ là đơn cấu, vì hạt nhân của nó là ảnh của $\ker \alpha_3 = 0$. Ánh xạ $B_2 \to B_3$ là toàn cấu, nên $C_2 \to C_3$ là toàn cấu. Vậy $0 \to C_1 \to C_2 \to C_3 \to 0$ là khớp.
:::

Chẳng hạn, cho hai hàng đầu đều là $0 \to \mathbb{Z} \xrightarrow{i_1} \mathbb{Z}^2 \xrightarrow{p_2} \mathbb{Z} \to 0$, và cho mỗi ánh xạ $\alpha_j$ là phép nhân với $2$. Các cột là $0 \to \mathbb{Z}^{n} \xrightarrow{2} \mathbb{Z}^{n} \to (\mathbb{Z}/2)^{n} \to 0$ với $n = 1, 2, 1$, và bổ đề cho thấy $0 \to \mathbb{Z}/2 \to (\mathbb{Z}/2)^2 \to \mathbb{Z}/2 \to 0$ là khớp.

::: check chk:abc-chase
1. Trong bổ đề năm, phần 1 không dùng giả thiết nào?
2. Tính $\delta$ cho biểu đồ con rắn có cả hai hàng là $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ và các ánh xạ dọc $0$, $0$, $0$.
3. Với các hàng $0 \to \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0 \to 0$ và các ánh xạ dọc $3$, $3$, $0$, hãy viết dãy sáu số hạng.
:::
