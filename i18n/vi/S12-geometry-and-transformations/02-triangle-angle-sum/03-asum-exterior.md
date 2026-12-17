---
title: Góc ngoài
source: content/S12-geometry-and-transformations/02-triangle-angle-sum/03-asum-exterior.md
source_hash: "288f39ce"
translator: agent
reviewed_by: ""
---

Vẽ một tam giác $ABC$ và kéo dài cạnh $BC$ về phía $C$. Một góc mới xuất hiện tại $C$, ở bên ngoài tam giác. Trong mục này, ta tìm số đo của nó từ các góc tại $A$ và $B$, rồi giải câu đố về ngôi sao.

## Góc ngoài của một tam giác

::: definition def:asum-exterior (Góc ngoài)
Cho $ABC$ là một tam giác, và $D$ là một điểm trên đường thẳng $BC$ nằm quá $C$, trên phần kéo dài của cạnh. Góc $\angle ACD$ giữa cạnh $CA$ và phần kéo dài $CD$ là một **góc ngoài** của tam giác tại $C$. Các góc tại $A$ và tại $B$ là hai góc trong không kề với nó.
:::

Góc ngoài tại $C$ và góc của tam giác tại $C$ nằm cạnh nhau trên đường thẳng $BD$. Vì vậy chúng bù nhau. Tại mỗi đỉnh có hai góc ngoài, mỗi góc ở một phía, vì ta có thể kéo dài cạnh nào cũng được. Chúng là hai góc đối đỉnh, nên chúng bằng nhau theo @thm:apl-vertically-opposite.

::: theorem thm:asum-exterior (Định lý góc ngoài)
Một góc ngoài của một tam giác bằng tổng hai góc trong không kề với nó.
:::

::: proof
Gọi các góc của tam giác là $a$, $b$ và $c$, và gọi $d$ là góc ngoài tại $C$, như trong @fig:asum-exterior (a). Các góc $c$ và $d$ lấp đầy một góc bẹt, nên $c + d = 180^\circ$. Theo @thm:asum-triangle-sum, $a + b + c = 180^\circ$. Vì vậy $c + d = a + b + c$, và $d = a + b$.
:::

::: figure fig:asum-exterior {fig=s12-asum-exterior width=0.9}
(a) Góc ngoài $d$ tại $C$ bằng $a + b$. (b) Chứng minh của Euclid: đường thẳng $CE$ song song với $BA$. Góc $a$ xuất hiện lại tại $C$ dưới dạng một góc so le trong, và góc $b$ dưới dạng một góc đồng vị.
:::

Euclid chứng minh định lý này cùng với định lý về tổng các góc, trong Quyển I, Mệnh đề 32 [@joyce1996c]. Ông vẽ đường thẳng $CE$ song song với $BA$ bên trong góc ngoài, như trong @fig:asum-exterior (b). Cát tuyến $AC$ cho $\angle ACE = a$, vì chúng là hai góc so le trong. Cát tuyến $BD$ cho $\angle ECD = b$, vì chúng là hai góc đồng vị. Vì vậy ngay lập tức $d = a + b$, và khi đó $a + b + c = d + c = 180^\circ$.

::: corollary cor:asum-exterior-larger (Góc ngoài lớn hơn)
Một góc ngoài của một tam giác lớn hơn mỗi góc trong không kề với nó.
:::

::: proof
Góc ngoài bằng $a + b$. Các góc $a$ và $b$ đều lớn hơn $0^\circ$, nên $a + b$ lớn hơn $a$ và lớn hơn $b$.
:::

::: example ex:asum-exterior-eq (Phương trình với một góc ngoài)
(a) Góc ngoài tại $C$ bằng $130^\circ$, và hai góc trong không kề với nó là $x$ và $x + 20^\circ$. Theo @thm:asum-exterior, $x + (x + 20) = 130$. Vì vậy $2x = 110$ và $x = 55$. Các góc là $55^\circ$ và $75^\circ$. Góc của tam giác tại $C$ bằng $180^\circ - 130^\circ = 50^\circ$. Kiểm tra: $55 + 75 + 50 = 180$.

(b) Một góc ngoài của một tam giác cân tại đỉnh nằm giữa hai cạnh bằng nhau bằng $110^\circ$. Hai góc ở đáy bằng nhau và có tổng bằng $110^\circ$, nên mỗi góc bằng $55^\circ$.
:::

::: pitfall pit:asum-wrong-pair (Nhầm góc trong)
Góc ngoài tại $C$ là tổng của các góc tại $A$ và $B$, không phải tổng của góc tại $C$ và một góc khác. Góc tại $C$ nằm kề góc ngoài, và nó là góc bù của góc ngoài. Trước khi cộng, hãy đặt một ngón tay lên góc ngoài, rồi cộng hai góc nằm xa nó.
:::

## Câu đố về ngôi sao

Bây giờ ta trở lại với ngôi sao trong @fig:asum-opening.

::: proposition prop:asum-star (Các đỉnh của một ngôi sao)
Vẽ một ngôi sao năm cánh bằng một nét liền, sao cho mỗi đường trong năm đường của nó cắt hai đường khác. Khi đó các góc ở năm đỉnh của nó có tổng bằng $180^\circ$.
:::

::: proof
Gọi tên các đỉnh là $A$, $B$, $C$, $D$ và $E$ theo thứ tự quanh ngôi sao, như trong @fig:asum-star. Ngòi bút đi từ $A$ đến $C$, đến $E$, đến $B$, đến $D$ và trở lại $A$. Gọi các góc ở đỉnh là $a$, $b$, $c$, $d$ và $e$. Đường thẳng $EB$ cắt đường thẳng $AD$ tại $X$ và đường thẳng $AC$ tại $Y$.

Xét tam giác $DXB$. Các góc của nó tại $D$ và $B$ là các góc ở đỉnh $d$ và $b$. Góc $\angle AXY$ nằm giữa phần kéo dài $XA$ của cạnh $DX$ và cạnh $XB$. Vì vậy nó là một góc ngoài của tam giác này, và $\angle AXY = b + d$ theo @thm:asum-exterior.

Tương tự, $\angle AYX$ là một góc ngoài của tam giác $CYE$, với hai góc ở đỉnh $c$ và $e$ không kề với nó. Vì vậy $\angle AYX = c + e$.

Bây giờ tam giác $AXY$ có các góc $a$, $b + d$ và $c + e$. Theo @thm:asum-triangle-sum, $a + b + c + d + e = 180^\circ$.
:::

::: figure fig:asum-star {fig=s12-asum-star width=0.55}
Trong tam giác tô màu $AXY$, góc $x$ là một góc ngoài của tam giác $DXB$, nên $x = b + d$. Góc $y$ là một góc ngoài của tam giác $CYE$, nên $y = c + e$.
:::

Vì vậy Ben không thể vẽ một ngôi sao có các góc ở đỉnh với tổng bằng $200^\circ$. Các phép đo của Mai cho $180^\circ$, và bây giờ ta biết vì sao. Một phép đo cho $181^\circ$ có sai số một độ.

::: check chk:asum-exterior
1. Hai góc trong không kề với một góc ngoài là $48^\circ$ và $67^\circ$. Hãy tìm góc ngoài và góc thứ ba của tam giác.
2. Một góc ngoài của một tam giác bằng $90^\circ$. Đó là loại tam giác nào?
3. Một góc ngoài của một tam giác có thể bằng $20^\circ$ không, nếu một góc trong không kề với nó bằng $35^\circ$? Kết quả nào cho bạn biết?
4. Bốn góc ở đỉnh của một ngôi sao năm cánh là $40^\circ$, $32^\circ$, $28^\circ$ và $45^\circ$. Hãy tìm góc ở đỉnh thứ năm.
:::
