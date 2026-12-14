---
title: Tổ hợp của hai vectơ
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/04-combinations.md
source_hash: "3eda5efe"
translator: agent
reviewed_by: ""
---

Trên bản đồ một thành phố có các phố chạy theo dạng lưới, bạn có thể đến mọi ngã tư bằng hai loại bước: đi một dãy nhà về phía đông và đi một dãy nhà về phía bắc. Có những bước đi lùi, về phía tây hoặc phía nam, và ta tính chúng là số âm. Trong toàn bộ mặt phẳng, hai vectơ không cùng phương đóng đúng vai trò đó. Với tổng và bội của hai vectơ như thế, bạn đến được mọi điểm, và đến mỗi điểm theo đúng một cách.

## Mọi vectơ đều tạo được từ hai hướng

Một tổng $a\mathbf{u} + b\mathbf{v}$, với $a$ và $b$ là các số thực, là một [[linear-combination>|tổ hợp tuyến tính]] của $\mathbf{u}$ và $\mathbf{v}$. @fig:combination-grid vẽ lưới xiên tạo bởi các bội của $\mathbf{u}$ và $\mathbf{v}$, và vectơ $\mathbf{w} = 2\mathbf{u} + 1.5\mathbf{v}$ trên lưới đó.

::: figure fig:combination-grid {fig=s23-combination-grid width=0.65}
Hai vectơ $\mathbf{u}$ và $\mathbf{v}$ không cùng phương tạo thành một lưới xiên. Vectơ $\mathbf{w} = 2\mathbf{u} + 1.5\,\mathbf{v}$ là đường chéo của hình bình hành có các cạnh $2\mathbf{u}$ và $1.5\,\mathbf{v}$.
:::

::: theorem thm:two-directions (Hai hướng là đủ)
Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ khác vectơ không và không cùng phương. Với mọi vectơ $\mathbf{w}$, có các số thực $a$ và $b$ sao cho
$$ \mathbf{w} = a\mathbf{u} + b\mathbf{v}, $$ {#eq:two-directions}
và hai số này là duy nhất.
:::

::: proof
Hướng chứng minh: để tìm $a$ và $b$, ta vẽ ngược hình bình hành của @fig:combination-grid, bắt đầu từ đường chéo của nó. Để chứng minh tính duy nhất, ta chỉ ra rằng hai cặp số khác nhau sẽ làm cho $\mathbf{u}$ và $\mathbf{v}$ cùng phương.

Vẽ ba vectơ từ cùng một điểm $O$: $\mathbf{u} = \overrightarrow{OU}$, $\mathbf{v} = \overrightarrow{OV}$ và $\mathbf{w} = \overrightarrow{OW}$. Gọi $\ell$ là đường thẳng $OU$ và $m$ là đường thẳng $OV$. Hai đường thẳng này không song song, vì $\mathbf{u}$ và $\mathbf{v}$ không cùng phương. Do đó đường thẳng qua $W$ song song với $m$ cắt $\ell$ tại một điểm $P$. Vì $P$ nằm trên $\ell$ nên @prop:collinear-points cho một số $a$ sao cho $\overrightarrow{OP} = a\mathbf{u}$. Mũi tên từ $P$ đến $W$ nằm trên một đường thẳng song song với $m$, nên mũi tên của nó vẽ từ $O$ nằm trên $m$, và @prop:collinear-points cho một số $b$ sao cho $\overrightarrow{PW} = b\mathbf{v}$ (với $b = 0$ nếu $P = W$). Theo quy tắc ba điểm, $\mathbf{w} = \overrightarrow{OP} + \overrightarrow{PW} = a\mathbf{u} + b\mathbf{v}$.

Bây giờ giả sử cũng có $\mathbf{w} = a'\mathbf{u} + b'\mathbf{v}$. Trừ hai đẳng thức cho nhau: $(a - a')\mathbf{u} = (b' - b)\mathbf{v}$. Nếu $a \ne a'$ thì $\mathbf{u} = \frac{b' - b}{a - a'}\mathbf{v}$, và $\mathbf{u}$ sẽ cùng phương với $\mathbf{v}$ (hoặc bằng vectơ không), điều này không xảy ra. Vậy $a = a'$. Khi đó $(b' - b)\mathbf{v} = \mathbf{0}$, nên độ dài $|b' - b| \, \lVert \mathbf{v} \rVert$ của nó bằng $0$, và vì $\lVert \mathbf{v} \rVert > 0$ nên $b = b'$.
:::

::: lean thm:two-directions
:::

Các số $a$ và $b$ là tọa độ của $\mathbf{w}$ trên lưới xiên. Trong chương sau, hai vectơ là một bước về phía đông và một bước về phía bắc, và các số này trở thành các [[component>|thành phần]] của $\mathbf{w}$.

Tính duy nhất cho ta một phương pháp hay dùng: nếu $a\mathbf{u} + b\mathbf{v} = c\mathbf{u} + d\mathbf{v}$ với hai vectơ $\mathbf{u}$ và $\mathbf{v}$ không cùng phương thì $a = c$ và $b = d$. Bạn so sánh các số đứng trước $\mathbf{u}$ với nhau, và các số đứng trước $\mathbf{v}$ với nhau, giống như so sánh các hệ số của hai đa thức.

::: example ex:parallelogram-midpoint
Cho $OACB$ là một hình bình hành với $\overrightarrow{OA} = \mathbf{u}$ và $\overrightarrow{OB} = \mathbf{v}$, và gọi $M$ là trung điểm của $AC$. Khi đó $\overrightarrow{AC} = \overrightarrow{OB} = \mathbf{v}$ và $\overrightarrow{AM} = \tfrac{1}{2}\mathbf{v}$, nên
$$ \overrightarrow{OM} = \overrightarrow{OA} + \overrightarrow{AM} = \mathbf{u} + \tfrac{1}{2}\mathbf{v}. $$
Tương tự, $\overrightarrow{BM} = \overrightarrow{BO} + \overrightarrow{OM} = -\mathbf{v} + \mathbf{u} + \tfrac{1}{2}\mathbf{v} = \mathbf{u} - \tfrac{1}{2}\mathbf{v}$.
:::

::: pitfall pit:parallel-directions-fail (Hai hướng cùng phương thì không đủ)
@thm:two-directions cần $\mathbf{u}$ và $\mathbf{v}$ không cùng phương. Nếu $\mathbf{v} = 2\mathbf{u}$ thì mọi tổ hợp $a\mathbf{u} + b\mathbf{v} = (a + 2b)\mathbf{u}$ đều nằm dọc theo một đường thẳng, và một vectơ nằm ngoài đường thẳng đó hoàn toàn không phải là tổ hợp nào cả. Một vectơ nằm trên đường thẳng đó là tổ hợp theo nhiều cách: $2\mathbf{u} = 2\mathbf{u} + 0\mathbf{v} = 0\mathbf{u} + 1\mathbf{v}$. Trước khi so sánh các số, hãy kiểm tra rằng hai hướng không cùng phương.
:::

## Trung điểm và tâm của tam giác

Chọn một điểm $O$ làm điểm xuất phát cố định. Khi đó mỗi điểm $A$ có một mũi tên từ $O$, đó là vectơ $\overrightarrow{OA}$, và ta có thể tính toán với các điểm thông qua các mũi tên của chúng.

::: proposition prop:midpoint-vector (Trung điểm)
Cho $A$ và $B$ là hai điểm có trung điểm $M$, và $O$ là một điểm bất kỳ. Khi đó
$$ \overrightarrow{OM} = \tfrac{1}{2}\left(\overrightarrow{OA} + \overrightarrow{OB}\right). $$ {#eq:midpoint}
:::

::: proof
Vì $M$ là trung điểm nên $\overrightarrow{AM} = \overrightarrow{MB}$, do đó $\overrightarrow{BM} = -\overrightarrow{AM}$. Theo quy tắc ba điểm, $\overrightarrow{OM} = \overrightarrow{OA} + \overrightarrow{AM}$ và $\overrightarrow{OM} = \overrightarrow{OB} + \overrightarrow{BM} = \overrightarrow{OB} - \overrightarrow{AM}$. Cộng hai đẳng thức: $2\overrightarrow{OM} = \overrightarrow{OA} + \overrightarrow{OB}$. Nhân với $\tfrac{1}{2}$.
:::

::: lean prop:midpoint-vector
:::

Trên hình vẽ, @eq:midpoint nói rằng $\overrightarrow{OM}$ bằng một nửa đường chéo $\overrightarrow{OC}$ của hình bình hành dựng trên $\overrightarrow{OA}$ và $\overrightarrow{OB}$, vì hai đường chéo của hình bình hành cắt nhau tại trung điểm của mỗi đường (@fig:midpoint).

::: figure fig:midpoint {fig=s23-midpoint width=0.5}
Mũi tên từ $O$ đến trung điểm $M$ của $AB$ bằng một nửa đường chéo $\overrightarrow{OC} = \overrightarrow{OA} + \overrightarrow{OB}$ của hình bình hành $OACB$.
:::

Một [đường trung tuyến]{.idx} của tam giác nối một đỉnh với trung điểm của cạnh đối diện. Có thể bạn đã thấy trong hình học rằng ba đường trung tuyến cắt nhau tại một điểm. Với vectơ, chứng minh chỉ là một phép tính ngắn (@fig:centroid).

::: theorem thm:medians-meet (Ba đường trung tuyến đồng quy)
Cho tam giác $ABC$, và gọi $M_A$, $M_B$ và $M_C$ là trung điểm của $BC$, $CA$ và $AB$. Cho $O$ là một điểm bất kỳ và $G$ là điểm sao cho
$$ \overrightarrow{OG} = \tfrac{1}{3}\left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}\right). $$ {#eq:centroid}
Khi đó $\overrightarrow{AG} = \tfrac{2}{3}\overrightarrow{AM_A}$, $\overrightarrow{BG} = \tfrac{2}{3}\overrightarrow{BM_B}$ và $\overrightarrow{CG} = \tfrac{2}{3}\overrightarrow{CM_C}$. Vậy ba đường trung tuyến đi qua $G$, và $G$ nằm ở hai phần ba quãng đường từ mỗi đỉnh đến trung điểm của cạnh đối diện.
:::

::: proof
Đặt $\mathbf{a} = \overrightarrow{OA}$, $\mathbf{b} = \overrightarrow{OB}$ và $\mathbf{c} = \overrightarrow{OC}$. Theo @eq:midpoint, $\overrightarrow{OM_A} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c})$. Theo @eq:difference,
$$ \overrightarrow{AM_A} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c}) - \mathbf{a}, \qquad \overrightarrow{AG} = \tfrac{1}{3}(\mathbf{a} + \mathbf{b} + \mathbf{c}) - \mathbf{a} = \tfrac{1}{3}(\mathbf{b} + \mathbf{c}) - \tfrac{2}{3}\mathbf{a}. $$
Vectơ cuối cùng bằng $\tfrac{2}{3}\left(\tfrac{1}{2}(\mathbf{b} + \mathbf{c}) - \mathbf{a}\right) = \tfrac{2}{3}\overrightarrow{AM_A}$. Theo @prop:collinear-points, $G$ nằm trên đường thẳng $AM_A$, ở hai phần ba quãng đường tính từ $A$. Công thức @eq:centroid không thay đổi khi ta đổi chỗ các chữ $A$, $B$ và $C$, nên phép tính tương tự đúng cho $B$ và cho $C$.
:::

::: lean thm:medians-meet
:::

::: figure fig:centroid {fig=s23-centroid width=0.55}
Ba đường trung tuyến của một tam giác cắt nhau tại điểm $G$. Trên mỗi đường trung tuyến, $G$ nằm ở hai phần ba quãng đường từ đỉnh đến trung điểm của cạnh đối diện.
:::

Điểm $G$ trong @fig:centroid là [trọng tâm]{.idx} của tam giác. Một tam giác cắt từ bìa cứng sẽ thăng bằng trên một đầu ghim đặt tại $G$. Chứng minh còn cho thấy thêm một điều: điểm $G$ không phụ thuộc vào cách chọn $O$. Đó là điểm nằm ở hai phần ba quãng đường dọc theo đường trung tuyến $AM_A$, và cách mô tả này không nhắc đến $O$.

## Chiếc thuyền cập bờ ngay đối diện

Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Thuyền đi với tốc độ 4 km/h khi nước đứng yên, và dòng sông chảy với tốc độ 3 km/h. Thuyền phải hướng mũi theo hướng nào để cập bờ ngay đối diện $P$?

::: example ex:river-heading
Gọi $\mathbf{c}$ là dịch chuyển của dòng nước trong một giờ, 3 km xuôi dòng. Gọi $\mathbf{h}$ là dịch chuyển của thuyền trong một giờ khi nước đứng yên, theo hướng mũi thuyền, nên $\lVert \mathbf{h} \rVert = 4$. Thực tế thuyền dịch chuyển theo $\mathbf{h} + \mathbf{c}$, và vectơ này phải chỉ thẳng sang bờ bên kia. Vậy $\mathbf{h} + \mathbf{c}$ vuông góc với $\mathbf{c}$, và ba mũi tên $\mathbf{h}$, $\mathbf{c}$ và $\mathbf{h} + \mathbf{c}$ nối đuôi nhau tạo thành một tam giác vuông có cạnh huyền $\mathbf{h}$ (@fig:river-upstream). Theo định lý Pythagoras,
$$ \lVert \mathbf{h} + \mathbf{c} \rVert = \sqrt{4^2 - 3^2} = \sqrt{7} \approx 2.65. $$
Góc $\theta$ giữa $\mathbf{h}$ và bờ sông, về phía thượng nguồn, có $\cos\theta = \tfrac{3}{4}$, nên $\theta \approx 41.4^\circ$. Thuyền phải hướng mũi ngược dòng, hợp với bờ một góc khoảng $41^\circ$. Khi đó nó sang sông với tốc độ khoảng 2.65 km/h, chậm hơn 5 km/h trong @ex:boat-speed, nhưng nó cập bờ ngay đối diện $P$.
:::

::: figure fig:river-upstream {fig=s23-river-upstream width=0.6}
Để cập bờ ngay đối diện, thuyền hướng mũi ngược dòng. Hướng mũi $\mathbf{h}$ và dòng nước $\mathbf{c}$ cộng lại thành dịch chuyển $\mathbf{h} + \mathbf{c}$ thẳng sang bờ bên kia, có độ dài $\sqrt{7}$.
:::

Nếu dòng nước chảy nhanh hơn thuyền thì không có hướng mũi nào đạt được điều đó: $\lVert \mathbf{c} \rVert > \lVert \mathbf{h} \rVert$ có nghĩa là không tồn tại tam giác vuông có cạnh huyền $\mathbf{h}$ và cạnh góc vuông $\mathbf{c}$. @exr:swimmer-drift hỏi khi đó hướng tốt nhất là hướng nào.

::: check chk:combinations
1. Trong @fig:combination-grid, hãy viết vectơ đi từ điểm cuối của $\mathbf{u}$ đến điểm cuối của $\mathbf{w}$ thành tổ hợp của $\mathbf{u}$ và $\mathbf{v}$.
2. Hai vectơ $\mathbf{u}$ và $\mathbf{v}$ không cùng phương và $(a - 1)\mathbf{u} + 2\mathbf{v} = 3\mathbf{u} + b\mathbf{v}$. Tìm $a$ và $b$.
3. Các điểm $A$, $B$ và $C$ có các mũi tên từ $O$ là $\mathbf{a}$, $\mathbf{b}$ và $\mathbf{c}$. Tìm $\overrightarrow{OM}$ với $M$ là trung điểm của $BC$.
4. Một chiếc thuyền đi với tốc độ 5 km/h khi nước đứng yên, trên một dòng sông chảy với tốc độ 3 km/h. Khi thuyền hướng mũi sao cho cập bờ ngay đối diện điểm xuất phát, nó sang sông với tốc độ bao nhiêu?
:::
