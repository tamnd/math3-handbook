---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/11-poles-polars/06-plh-olympiad.md
source_hash: "d61be635"
translator: agent
reviewed_by: ""
---

Một điểm nằm bên ngoài một đường tròn, cùng với hai tiếp tuyến kẻ từ điểm đó, cho một đường đối cực. Hãy tự hỏi những điểm nào của hình là cực, và những đường thẳng nào là đường đối cực của chúng.

::: example ex:plh-imo1998 (IMO 1998, Bài 5)
Bài toán này lấy từ kỳ thi ở Đài Bắc [@imo1998]. Gọi $I$ là tâm đường tròn nội tiếp của tam giác $ABC$. Đường tròn nội tiếp của tam giác $ABC$ tiếp xúc với các cạnh $BC$, $CA$ và $AB$ lần lượt tại $K$, $L$ và $M$. Đường thẳng đi qua $B$ và song song với $MK$ cắt các đường thẳng $LM$ và $LK$ lần lượt tại $R$ và $S$. Chứng minh rằng góc $RIS$ nhọn.
:::

*Từ hình vẽ đến ý tưởng.* Các tiếp tuyến kẻ từ $B$ tiếp xúc với đường tròn nội tiếp $\omega$ tại $M$ và $K$. Vậy $MK$ là đường đối cực của $B$, và nó vuông góc với $IB$. Khi đó đường thẳng $\ell = RS$ vuông góc với $IB$ tại $B$. Khi lấy $I$ làm gốc tọa độ, tích vô hướng của vectơ vị trí của hai điểm trên $\ell$ tách thành $\lvert IB \rvert^2$ và một tích của các độ dài đại số tính từ $B$. Phương tích của $B$ là $\lvert BM \rvert^2$, nên ta thử chỉ ra $\lvert BR \rvert \lvert BS \rvert = \lvert BM \rvert^2$, với $B$ nằm giữa $R$ và $S$.

::: proof
Gọi $r$ là bán kính của $\omega$, và lấy $I$ làm gốc tọa độ. Theo định lý La Hire (c), $MK$ là đường đối cực của $B$, nên $MK \perp IB$, và $\ell \perp IB$. Mọi điểm của $\ell$ cách $I$ một khoảng ít nhất là $\lvert IB \rvert > r$, nên không có điểm nào của $\omega$ nằm trên $\ell$. Điểm $R$ không phải là $B$, vì nếu $R = B$ thì tiếp tuyến $BM$ còn gặp $\omega$ tại $L$. Tương tự, $S \ne B$.

*Độ dài.* Hai đường thẳng $MB$ và $KB$ là tiếp tuyến, và $\ell \parallel MK$. Vậy @prop:dan-tangent và các quy tắc của @prop:dan-laws cho
$$ \measuredangle BMR \equiv \measuredangle MKL \equiv \measuredangle BSK , \qquad \measuredangle BRM \equiv \measuredangle KML \equiv \measuredangle BKS . $$
Sin của một góc thông thường bằng giá trị tuyệt đối của sin của góc định hướng (@prop:dan-signed). Vậy định lý sin (@thm:law-sines) trong hai tam giác $BMR$ và $BKS$ cho $\lvert BR \rvert / \lvert BM \rvert = \lvert BK \rvert / \lvert BS \rvert$. Vì $\lvert BK \rvert = \lvert BM \rvert$ (@thm:cir-equal-tangents), ta được $\lvert BR \rvert \lvert BS \rvert = \lvert BM \rvert^2$.

*Thứ tự.* Các tiếp tuyến kẻ từ $B$ chỉ tiếp xúc với $\omega$ tại $M$ và $K$, nên đường thẳng $LB$ cắt lại $\omega$ tại một điểm $L_2 \ne L$. Điểm $B$ nằm bên ngoài $\omega$, nên $B$ không phải là trung điểm của $LL_2$. Theo @thm:plh-polar-harmonic, $LB$ cắt $MK$ tại một điểm $N$ với $(L, L_2; B, N) = -1$. Hơn nữa, $B$ không nằm giữa $L$ và $L_2$, nên $N$ nằm giữa hai điểm đó. Vậy $N$ nằm bên trong $\omega$, và nằm trên dây cung $MK$, giữa $M$ và $K$. Phép vị tự có tâm $L$ biến đường thẳng $MK$ thành đường thẳng song song $\ell$ thì biến $M$, $N$, $K$ lần lượt thành $R$, $B$, $S$ (@prop:hmt-image). Vậy $B$ nằm giữa $R$ và $S$.

*Góc.* Gọi $\mathbf{e}$ là một vectơ đơn vị cùng phương với $\ell$. Khi đó $B \cdot \mathbf{e} = 0$, $R = B + \overline{BR} \, \mathbf{e}$ và $S = B + \overline{BS} \, \mathbf{e}$. Áp dụng định lý Pythagoras trong tam giác $IMB$, ta được
$$ R \cdot S = \lvert IB \rvert^2 + \overline{BR} \cdot \overline{BS} = \lvert IB \rvert^2 - \lvert BM \rvert^2 = r^2 > 0 . $$
Theo @thm:dot-cosine, côsin của góc $RIS$ dương, nên góc này nhọn.
:::

::: check chk:plh-olympiad

1. Trong @ex:plh-imo1998, vì sao đường thẳng $MK$ vuông góc với $IB$?
2. Vì sao $R$ và $I$ là hai điểm khác nhau?
3. Góc nào của tam giác $RIS$ là góc trong bài toán, và côsin của góc đó là bao nhiêu, tính theo $r$, $\lvert IR \rvert$ và $\lvert IS \rvert$?
:::
