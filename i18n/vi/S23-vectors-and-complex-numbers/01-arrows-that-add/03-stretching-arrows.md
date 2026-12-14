---
title: Kéo dãn mũi tên
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/03-stretching-arrows.md
source_hash: "304c72c8"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô chạy về phía đông với tốc độ 50 km/h. Trong một giờ, nó thực hiện một dịch chuyển $\mathbf{v}$, 50 km về phía đông. Trong hai giờ, nó thực hiện dịch chuyển $\mathbf{v} + \mathbf{v}$, 100 km về phía đông: cùng hướng, độ dài gấp đôi. Ta viết $2\mathbf{v}$. Trong nửa giờ, nó thực hiện một dịch chuyển 25 km về phía đông, mà ta viết là $\tfrac{1}{2}\mathbf{v}$. Một chiếc ô tô chạy về phía tây với tốc độ 50 km/h thực hiện dịch chuyển $-\mathbf{v}$ trong một giờ, và $-2\mathbf{v}$ trong hai giờ. Nhân một số với một vectơ là kéo dãn mũi tên, và một số âm còn quay ngược mũi tên lại.

## Bội của một vectơ

::: definition def:multiple-of-vector (Bội của một vectơ)
Cho $\mathbf{v}$ là một vectơ và $t$ là một số thực. Nếu $t = 0$ hoặc $\mathbf{v} = \mathbf{0}$ thì $t\mathbf{v} = \mathbf{0}$. Trong các trường hợp còn lại, $t\mathbf{v}$ là vectơ có độ dài $|t| \, \lVert \mathbf{v} \rVert$, cùng hướng với $\mathbf{v}$ khi $t > 0$ và ngược hướng khi $t < 0$.
:::

::: lean def:multiple-of-vector
:::

Với vai trò này, một số thực được gọi là một **số vô hướng**, vì nó thay đổi tỉ lệ của mũi tên. Vectơ $t\mathbf{v}$ là [[scalar-multiple>|tích của vectơ]] $\mathbf{v}$ với một số. @fig:multiples vẽ một vài bội của một vectơ. Định nghĩa cho ta quy tắc về độ dài
$$ \lVert t\mathbf{v} \rVert = |t| \, \lVert \mathbf{v} \rVert, $$ {#eq:length-of-multiple}
đúng trong mọi trường hợp, kể cả khi $t = 0$ hoặc $\mathbf{v} = \mathbf{0}$.

::: figure fig:multiples {fig=s23-multiples width=0.5}
Các bội của một vectơ $\mathbf{v}$, mỗi bội được vẽ từ một chấm trên đường chấm chấm. Một số vô hướng dương giữ nguyên hướng của $\mathbf{v}$, một số vô hướng âm quay ngược nó lại, và độ dài được nhân với $|t|$.
:::

Hai bội sau gắn với những điều bạn đã biết. Bội $2\mathbf{v}$ chính là $\mathbf{v} + \mathbf{v}$: hai mũi tên của $\mathbf{v}$ nối đuôi nhau nằm trên một đường thẳng, cùng hướng, và gộp lại dài gấp đôi. Bội $(-1)\mathbf{v}$ có độ dài bằng độ dài của $\mathbf{v}$ và chỉ theo hướng ngược lại, nên nó là vectơ đối $-\mathbf{v}$ trong @def:opposite-vector.

Bội của $\mathbf{v}$ có độ dài 1 rất có ích: nếu $\mathbf{v} \ne \mathbf{0}$ thì $\frac{1}{\lVert \mathbf{v} \rVert}\mathbf{v}$ cùng hướng với $\mathbf{v}$ và có độ dài $\frac{1}{\lVert \mathbf{v} \rVert} \lVert \mathbf{v} \rVert = 1$. Một vectơ có độ dài 1 là một [[unit-vector>|vectơ đơn vị]]. Một vectơ đơn vị cho biết một hướng, và chỉ thế thôi.

::: definition def:parallel-vectors (Hai vectơ cùng phương)
Hai vectơ khác vectơ không $\mathbf{u}$ và $\mathbf{v}$ là **cùng phương** nếu $\mathbf{v} = t\mathbf{u}$ với một số thực $t$ nào đó.
:::

::: lean def:parallel-vectors
:::

Số $t$ khác $0$ vì $\mathbf{v} \ne \mathbf{0}$, nên khi đó cũng có $\mathbf{u} = \frac{1}{t}\mathbf{v}$. Các mũi tên của hai vectơ cùng phương nằm trên hai đường thẳng song song, hoặc trên cùng một đường thẳng. Ta không nói vectơ không cùng phương với vectơ nào; một số sách nói vectơ không cùng phương với mọi vectơ.

## Các quy tắc của bội

Các quy tắc sau cho phép bạn tính toán với bội như với số.

::: proposition prop:multiple-rules (Các quy tắc của bội)
Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ, $s$ và $t$ là hai số thực. Khi đó

(a) $(s + t)\mathbf{v} = s\mathbf{v} + t\mathbf{v}$;

(b) $s(t\mathbf{v}) = (st)\mathbf{v}$;

(c) $t(\mathbf{u} + \mathbf{v}) = t\mathbf{u} + t\mathbf{v}$;

(d) $1\mathbf{v} = \mathbf{v}$, $(-1)\mathbf{v} = -\mathbf{v}$ và $0\mathbf{v} = \mathbf{0}$.
:::

::: proof
Hướng chứng minh: trong (a) và (b), mọi vectơ đều là bội của $\mathbf{v}$, nên chúng tác động trên một đường thẳng, và một trục số biến chúng thành tổng và tích của các số. Với (c), ta dùng tam giác đồng dạng.

Phần (d) đúng theo định nghĩa và theo nhận xét ngay trước định nghĩa đó. Với (a) và (b), giả sử $\mathbf{v} \ne \mathbf{0}$ (nếu $\mathbf{v} = \mathbf{0}$ thì cả hai vế đều bằng $\mathbf{0}$). Vẽ $\mathbf{v}$ từ một điểm $O$, và đặt một trục số lên đường thẳng chứa mũi tên này, với $O$ ứng với $0$, điểm cuối của mũi tên ứng với $1$, và đơn vị độ dài là $\lVert \mathbf{v} \rVert$. Theo định nghĩa, $t\mathbf{v}$ dời $O$ đến điểm $t$ và dời mỗi điểm $x$ của đường thẳng đến $x + t$. Khi đó $s\mathbf{v} + t\mathbf{v}$ dời $O$ trước hết đến $s$ rồi đến $s + t$, giống như $(s + t)\mathbf{v}$. Điều này chứng minh (a). Trong (b), $t\mathbf{v}$ là mũi tên từ $0$ đến $t$; kéo dãn nó $s$ lần cho mũi tên từ $0$ đến $st$, tức là $(st)\mathbf{v}$.

Với (c), trước hết giả sử $t > 0$. Vẽ $\mathbf{u} = \overrightarrow{OA}$ và $\mathbf{v} = \overrightarrow{AB}$, để $\mathbf{u} + \mathbf{v} = \overrightarrow{OB}$. Gọi $A'$ và $B'$ là các điểm sao cho $\overrightarrow{OA'} = t\mathbf{u}$ và $\overrightarrow{OB'} = t\overrightarrow{OB}$. Nếu $O$, $A$ và $B$ không cùng nằm trên một đường thẳng thì hai tam giác $OAB$ và $OA'B'$ có chung góc tại $O$, và các cạnh kề góc $O$ tỉ lệ theo tỉ số $t$. Vậy hai tam giác đồng dạng, $A'B'$ song song với $AB$, cùng hướng và dài gấp $t$ lần. Điều này nói rằng $\overrightarrow{A'B'} = t\mathbf{v}$, và do đó $t\mathbf{u} + t\mathbf{v} = \overrightarrow{OA'} + \overrightarrow{A'B'} = \overrightarrow{OB'} = t(\mathbf{u} + \mathbf{v})$. Nếu $O$, $A$ và $B$ cùng nằm trên một đường thẳng, ta dùng một trục số trên đó như trong (a): phép kéo dãn $t$ lần từ $O$ nhân mọi số với $t$, và $t(a + b) = ta + tb$. Với $t = 0$, cả hai vế đều bằng $\mathbf{0}$. Với $t < 0$, viết $t = -r$ với $r > 0$. Theo (b) và (d), $t\mathbf{w} = -(r\mathbf{w})$ với mọi vectơ $\mathbf{w}$, nên $t(\mathbf{u} + \mathbf{v}) = -(r\mathbf{u} + r\mathbf{v})$. Cộng vectơ $-(r\mathbf{u}) - (r\mathbf{v})$ với $r\mathbf{u} + r\mathbf{v}$ thì được $\mathbf{0}$, nên nó là vectơ đối $-(r\mathbf{u} + r\mathbf{v})$, và nó bằng $t\mathbf{u} + t\mathbf{v}$.
:::

::: lean prop:multiple-rules
:::

Với các quy tắc này và các quy tắc của phép cộng, bạn có thể giải phương trình có ẩn là một vectơ như giải phương trình có ẩn là một số.

::: example ex:solve-for-vector
Tìm vectơ $\mathbf{x}$ sao cho $3(\mathbf{x} - \mathbf{u}) = \mathbf{x} + \mathbf{v}$. Khai triển vế trái theo (c): $3\mathbf{x} - 3\mathbf{u} = \mathbf{x} + \mathbf{v}$. Cộng $3\mathbf{u} - \mathbf{x}$ vào cả hai vế: $2\mathbf{x} = 3\mathbf{u} + \mathbf{v}$. Nhân với $\tfrac{1}{2}$ và dùng (b): $\mathbf{x} = \tfrac{3}{2}\mathbf{u} + \tfrac{1}{2}\mathbf{v}$. Thử lại: $3(\tfrac{1}{2}\mathbf{u} + \tfrac{1}{2}\mathbf{v}) = \tfrac{3}{2}\mathbf{u} + \tfrac{3}{2}\mathbf{v}$, và $\mathbf{x} + \mathbf{v} = \tfrac{3}{2}\mathbf{u} + \tfrac{3}{2}\mathbf{v}$ cũng vậy.
:::

## Các điểm thẳng hàng

Bội của vectơ mô tả các điểm của một đường thẳng. @fig:collinear cho thấy ý tưởng: các mũi tên từ $A$ dọc theo đường thẳng $AB$ là các bội của $\overrightarrow{AB}$, còn mũi tên từ $A$ đến một điểm nằm ngoài đường thẳng thì không phải.

::: proposition prop:collinear-points (Các điểm trên một đường thẳng)
Cho $A$ và $B$ là hai điểm phân biệt. Một điểm $C$ nằm trên đường thẳng $AB$ khi và chỉ khi $\overrightarrow{AC} = t\overrightarrow{AB}$ với một số thực $t$ nào đó. Khi đó số $t$ là duy nhất.
:::

::: proof
Đặt một trục số lên đường thẳng $AB$ với $A$ ứng với $0$ và $B$ ứng với $1$; khi đó $\overrightarrow{AB}$ là mũi tên từ $0$ đến $1$. Nếu $C$ nằm trên đường thẳng, gọi $t$ là số ứng với nó. Mũi tên từ $0$ đến $t$ có độ dài $|t|$ đơn vị, tức là $|t| \, \lVert \overrightarrow{AB} \rVert$, và nó cùng hướng với $\overrightarrow{AB}$ khi $t > 0$, ngược hướng khi $t < 0$. Vậy $\overrightarrow{AC} = t\overrightarrow{AB}$. Ngược lại, nếu $\overrightarrow{AC} = t\overrightarrow{AB}$ thì mũi tên của $t\overrightarrow{AB}$ vẽ từ $A$ kết thúc tại điểm $t$ của trục số, và theo @prop:arrow-from-any-point điểm cuối này là $C$. Vậy $C$ nằm trên đường thẳng. Số $t$ là duy nhất vì hai số khác nhau cho hai điểm khác nhau của đường thẳng.
:::

::: lean prop:collinear-points
:::

::: figure fig:collinear {fig=s23-collinear width=0.6}
Các điểm của đường thẳng $AB$: $\overrightarrow{AC} = 2.5\,\overrightarrow{AB}$ và $\overrightarrow{AD} = -\overrightarrow{AB}$. Điểm $P$ nằm ngoài đường thẳng, và $\overrightarrow{AP}$ không phải là bội của $\overrightarrow{AB}$.
:::

Số $t$ cho biết $C$ nằm ở đâu. Với $0 < t < 1$, điểm $C$ nằm giữa $A$ và $B$; với $t > 1$, nó nằm ở phía bên kia của $B$; còn với $t < 0$, nó nằm ở phía bên kia của $A$.

::: example ex:three-points-on-a-line
Cho $\overrightarrow{AB} = \mathbf{u} + 2\mathbf{v}$ và $\overrightarrow{AC} = 3\mathbf{u} + 6\mathbf{v}$. Theo các quy tắc của bội, $3\mathbf{u} + 6\mathbf{v} = 3(\mathbf{u} + 2\mathbf{v})$, nên $\overrightarrow{AC} = 3\overrightarrow{AB}$ và $A$, $B$, $C$ thẳng hàng. Vì $t = 3 > 1$ nên điểm $B$ nằm giữa $A$ và $C$. Từ $\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB} = 2\overrightarrow{AB}$ ta được $BC = 2AB$, nên $B$ chia $AC$ theo tỉ số $1 : 2$.
:::

::: pitfall pit:parallel-both-ways (Cùng phương gồm cả ngược hướng)
Hai vectơ cùng phương có thể ngược hướng nhau: $\mathbf{v}$ và $-3\mathbf{v}$ cùng phương. Để kiểm tra hai vectơ, hãy tìm một số $t$ sao cho $\mathbf{v} = t\mathbf{u}$; dấu của $t$ không quan trọng. Hai vectơ bằng nhau thì cùng phương, nhưng hai vectơ cùng phương chỉ bằng nhau khi $t = 1$.
:::

::: pitfall pit:length-of-multiple (Độ dài của một bội với số âm)
Độ dài của $t\mathbf{v}$ là $|t| \, \lVert \mathbf{v} \rVert$, không phải $t \lVert \mathbf{v} \rVert$. Nếu $\lVert \mathbf{v} \rVert = 3$ thì $\lVert -2\mathbf{v} \rVert = 6$, không phải $-6$. Độ dài không bao giờ âm; dấu trừ nằm ở hướng.
:::

::: check chk:stretching-arrows
1. Cho $\lVert \mathbf{v} \rVert = 2$. Tìm $\lVert -3\mathbf{v} \rVert$ và $\lVert \tfrac{1}{4}\mathbf{v} \rVert$.
2. Hai vectơ $2\mathbf{u} - 6\mathbf{v}$ và $-\mathbf{u} + 3\mathbf{v}$ có cùng phương không (với $\mathbf{u}$, $\mathbf{v}$ không cùng phương)?
3. Rút gọn $2(\mathbf{u} + 3\mathbf{v}) - 3(\mathbf{u} - \mathbf{v})$.
4. $\overrightarrow{AC} = -2\overrightarrow{AB}$. Điểm $C$ nằm ở đâu?
:::
