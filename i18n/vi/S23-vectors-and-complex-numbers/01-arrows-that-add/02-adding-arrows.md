---
title: Cộng các mũi tên
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/02-adding-arrows.md
source_hash: "bd215355"
translator: agent
reviewed_by: ""
---

Bạn đi bộ 300 m về phía đông rồi 400 m về phía bắc. Bạn dừng lại cách chỗ xuất phát 500 m, theo một hướng nằm giữa hướng đông và hướng bắc. Hai lần đi bộ gộp lại thành một dịch chuyển thứ ba, và theo tính chất 3 ở @sec:moves-and-arrows, dịch chuyển này lại là một phép tịnh tiến. Các vectơ cộng với nhau theo cách như vậy.

::: definition def:vector-sum (Tổng của hai vectơ)
Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ. Tổng $\mathbf{u} + \mathbf{v}$ là phép tịnh tiến “trước hết $\mathbf{u}$, sau đó $\mathbf{v}$”: nó dời mỗi điểm $P$ đến điểm mà $\mathbf{v}$ dời ảnh của $P$ qua $\mathbf{u}$ đến.
:::

::: lean def:vector-sum
:::

Định nghĩa này nói về các dịch chuyển. Định lý sau cho biết điều đó có nghĩa gì đối với các mũi tên, và đó là quy tắc bạn dùng trong mọi phép tính.

::: theorem thm:triangle-rule (Quy tắc ba điểm)
Cho $A$, $B$ và $C$ là ba điểm. Khi đó
$$ \overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}. $$ {#eq:triangle-rule}
:::

::: proof
Vectơ $\overrightarrow{AB}$ dời $A$ đến $B$, và $\overrightarrow{BC}$ dời $B$ đến $C$. Vậy tổng, trước hết $\overrightarrow{AB}$ rồi đến $\overrightarrow{BC}$, dời $A$ đến $C$. Tổng là một phép tịnh tiến, và phép tịnh tiến duy nhất dời $A$ đến $C$ là $\overrightarrow{AC}$.
:::

Ta gọi @eq:triangle-rule là **quy tắc ba điểm**. Để nhớ quy tắc này, hãy đọc các chữ cái: hai chữ cái ở giữa, $B$ và $B$, gặp nhau và bị lược đi. Để vẽ $\mathbf{u} + \mathbf{v}$, bạn vẽ một mũi tên của $\mathbf{u}$, rồi vẽ $\mathbf{v}$ từ điểm cuối của mũi tên đó. Tổng đi từ điểm đầu của mũi tên thứ nhất đến điểm cuối của mũi tên thứ hai (@fig:head-to-tail). Cách cộng này thường được gọi là cộng [nối đuôi]{.idx}.

::: figure fig:head-to-tail {fig=s23-head-to-tail width=0.95}
Quy tắc ba điểm qua ba bước. (a) Hai vectơ $\mathbf{u}$ và $\mathbf{v}$, vẽ ở chỗ bất kỳ. (b) Vẽ $\mathbf{v}$ từ điểm cuối $A$ của một mũi tên $\overrightarrow{OA}$ của $\mathbf{u}$. (c) Tổng $\mathbf{u} + \mathbf{v}$ đi từ $O$ đến $B$.
:::

::: lean thm:triangle-rule
:::

Khung ở trên trình bày quy tắc ba điểm đúng như trợ lý chứng minh Lean phát biểu nó, trong thư viện Lean của cuốn sách mà máy tính đã kiểm tra. Bạn không cần khung này để đọc tiếp; nếu bạn muốn thử, Mục 1.6 của F1 *Chứng minh* giải thích các phần của một phát biểu như vậy.

## Quy tắc hình bình hành

Thường thì cả hai vectơ cùng xuất phát từ một điểm: hai lực cùng kéo một chiếc vòng, hoặc hai dịch chuyển cùng bắt đầu từ một chỗ. Khi đó một hình bình hành cho ta tổng.

::: proposition prop:parallelogram-rule (Quy tắc hình bình hành)
Cho $O$, $A$ và $B$ là ba điểm không cùng nằm trên một đường thẳng, và gọi $C$ là điểm sao cho $OACB$ là một hình bình hành. Khi đó
$$ \overrightarrow{OA} + \overrightarrow{OB} = \overrightarrow{OC}. $$
:::

::: proof
Hai đường chéo của hình bình hành $OACB$ là $OC$ và $AB$, và chúng có cùng trung điểm. Theo @prop:equal-arrows-midpoint, áp dụng cho các điểm $O$, $B$, $A$, $C$, điều này cho $\overrightarrow{OB} = \overrightarrow{AC}$. Vậy theo quy tắc ba điểm,
$$ \overrightarrow{OA} + \overrightarrow{OB} = \overrightarrow{OA} + \overrightarrow{AC} = \overrightarrow{OC}. $$
:::

::: lean prop:parallelogram-rule
:::

Đây là **quy tắc hình bình hành**: tổng của hai mũi tên xuất phát từ $O$ là đường chéo xuất phát từ $O$ của hình bình hành dựng trên hai mũi tên đó (@fig:parallelogram). Hình vẽ còn cho thấy một điều nữa. Đi quanh hình bình hành theo chiều kia, trước hết $\mathbf{v}$ từ $O$ đến $B$ rồi $\mathbf{u}$ từ $B$ đến $C$, bạn cũng đến $C$. Vậy $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$: thứ tự của hai dịch chuyển không làm thay đổi chỗ bạn dừng lại.

::: figure fig:parallelogram {fig=s23-parallelogram width=0.6}
Quy tắc hình bình hành. Cả hai đường đi, $\mathbf{u}$ rồi $\mathbf{v}$ và $\mathbf{v}$ rồi $\mathbf{u}$, đều dẫn từ $O$ đến $C$, nên $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$ là đường chéo $\overrightarrow{OC}$.
:::

::: example ex:boat-speed
Trở lại tình huống ở đầu chương. Gọi $\mathbf{b}$ là dịch chuyển của thuyền trong một giờ khi nước đứng yên, 4 km sang bờ bên kia, và gọi $\mathbf{c}$ là dịch chuyển của dòng nước, 3 km xuôi dòng. Hai mũi tên xuất phát từ $P$ vuông góc với nhau, nên hình bình hành là một hình chữ nhật có các cạnh 4 và 3. Đường chéo $\mathbf{b} + \mathbf{c}$ của nó có độ dài $\sqrt{4^2 + 3^2} = 5$. Mỗi giờ thuyền đi được 5 km dọc theo đường chéo, tức là với tốc độ 5 km/h.
:::

## Các quy tắc của phép cộng

Các số tuân theo những quy tắc như $a + b = b + a$. Các vectơ cũng tuân theo đúng những quy tắc đó, và vì thế bạn có thể tính toán với vectơ như với số.

::: theorem thm:addition-rules (Các quy tắc của phép cộng)
Cho $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{w}$ là các vectơ. Khi đó

(a) $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$;

(b) $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$;

(c) $\mathbf{u} + \mathbf{0} = \mathbf{u}$.
:::

::: proof
(a) Vẽ $\mathbf{u}$ và $\mathbf{v}$ từ cùng một điểm $O$, thành $\overrightarrow{OA}$ và $\overrightarrow{OB}$. Nếu $O$, $A$ và $B$ không cùng nằm trên một đường thẳng, gọi $OACB$ là hình bình hành. Như trong chứng minh của @prop:parallelogram-rule, $\overrightarrow{AC} = \mathbf{v}$ và $\overrightarrow{BC} = \mathbf{u}$, nên theo quy tắc ba điểm $\mathbf{u} + \mathbf{v} = \overrightarrow{OA} + \overrightarrow{AC} = \overrightarrow{OC}$ và $\mathbf{v} + \mathbf{u} = \overrightarrow{OB} + \overrightarrow{BC} = \overrightarrow{OC}$. Nếu $O$, $A$ và $B$ cùng nằm trên một đường thẳng, ta đặt lên đó một trục số với $O$ ứng với $0$, $A$ ứng với $a$ và $B$ ứng với $b$. Khi đó $\mathbf{u}$ dời mỗi điểm $x$ của đường thẳng đến $x + a$, còn $\mathbf{v}$ dời nó đến $x + b$. Theo thứ tự nào thì $O$ cũng đi đến $a + b$, nên cả hai tổng đều là phép tịnh tiến dời $O$ đến điểm $a + b$.

(b) Vẽ $\mathbf{u}$ từ một điểm $P$ đến $P_1$, rồi $\mathbf{v}$ từ $P_1$ đến $P_2$, rồi $\mathbf{w}$ từ $P_2$ đến $Q$ (@fig:three-arrows). Theo quy tắc ba điểm, $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \overrightarrow{PP_2} + \overrightarrow{P_2Q} = \overrightarrow{PQ}$, và $\mathbf{u} + (\mathbf{v} + \mathbf{w}) = \overrightarrow{PP_1} + \overrightarrow{P_1Q} = \overrightarrow{PQ}$.

(c) Trước hết $\mathbf{u}$, sau đó là dịch chuyển không dời điểm nào: kết quả là $\mathbf{u}$.
:::

::: lean thm:addition-rules
:::

::: figure fig:three-arrows {fig=s23-three-arrows width=0.75}
Ba mũi tên nối đuôi nhau. (a) Gộp hai mũi tên đầu: mũi tên nét đứt là $\mathbf{u} + \mathbf{v}$. (b) Gộp hai mũi tên cuối: mũi tên nét đứt là $\mathbf{v} + \mathbf{w}$. Trong cả hai hình, tổng đi từ $P$ đến $Q$.
:::

Nhờ (b), ta có thể bỏ dấu ngoặc và viết $\mathbf{u} + \mathbf{v} + \mathbf{w}$. Nhờ (a) và (b) cùng nhau, tổng của nhiều vectơ không phụ thuộc vào thứ tự các số hạng. Với một đường đi gồm nhiều mũi tên, quy tắc ba điểm mở rộng thành $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} = \overrightarrow{AD}$, và cứ thế với số bước bất kỳ.

## Vectơ đối và hiệu

Đi từ $A$ đến $B$ rồi quay lại, bạn vẫn đứng yên tại chỗ. Dịch chuyển quay lại có một cái tên.

::: definition def:opposite-vector (Vectơ đối)
Cho $\mathbf{v} = \overrightarrow{AB}$ là một vectơ. **Vectơ đối** của $\mathbf{v}$ là $-\mathbf{v} = \overrightarrow{BA}$. Với hai vectơ $\mathbf{u}$ và $\mathbf{v}$, [hiệu]{.idx sub="của hai vectơ"} là $\mathbf{u} - \mathbf{v} = \mathbf{u} + (-\mathbf{v})$.
:::

::: lean def:opposite-vector
:::

Vectơ đối không phụ thuộc vào mũi tên bạn chọn. Nếu $\overrightarrow{AB} = \overrightarrow{CD}$ thì theo @prop:equal-arrows-midpoint, $AD$ và $BC$ có cùng trung điểm, và cũng mệnh đề đó, đọc cho các điểm $B$, $A$, $D$, $C$, cho $\overrightarrow{BA} = \overrightarrow{DC}$. Theo quy tắc ba điểm, $\mathbf{v} + (-\mathbf{v}) = \overrightarrow{AB} + \overrightarrow{BA} = \overrightarrow{AA} = \mathbf{0}$.

Khi hai vectơ cùng xuất phát từ một điểm, hiệu của chúng có một hình vẽ riêng.

::: proposition prop:difference-from-one-point (Hiệu của hai mũi tên cùng điểm đầu)
Cho $O$, $A$ và $B$ là ba điểm. Khi đó
$$ \overrightarrow{OA} - \overrightarrow{OB} = \overrightarrow{BA}. $$ {#eq:difference}
:::

::: proof
Theo quy tắc ba điểm và các quy tắc của phép cộng, $\overrightarrow{BA} = \overrightarrow{BO} + \overrightarrow{OA} = \overrightarrow{OA} + \overrightarrow{BO} = \overrightarrow{OA} + (-\overrightarrow{OB}) = \overrightarrow{OA} - \overrightarrow{OB}$.
:::

::: lean prop:difference-from-one-point
:::

Vậy khi cả hai cùng xuất phát từ $O$, $\mathbf{u} - \mathbf{v}$ đi từ điểm cuối của $\mathbf{v}$ đến điểm cuối của $\mathbf{u}$ (@fig:difference). Hãy hiểu như sau: $\mathbf{u} - \mathbf{v}$ là dịch chuyển bạn còn cần sau $\mathbf{v}$ để đến điểm cuối của $\mathbf{u}$, vì $\mathbf{v} + (\mathbf{u} - \mathbf{v}) = \mathbf{u}$.

::: figure fig:difference {fig=s23-difference width=0.5}
Khi $\mathbf{u}$ và $\mathbf{v}$ được vẽ từ $O$, hiệu $\mathbf{u} - \mathbf{v}$ đi từ điểm cuối $B$ của $\mathbf{v}$ đến điểm cuối $A$ của $\mathbf{u}$.
:::

::: example ex:closed-path
Cho $A$, $B$, $C$ và $D$ là bốn điểm bất kỳ. Khi đó
$$ \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DA} = \overrightarrow{AA} = \mathbf{0}. $$
Một đường đi quay về điểm xuất phát có tổng bằng vectơ không. Sau đây là một phép tính thứ hai, làm từng bước. Để rút gọn $\overrightarrow{AB} - \overrightarrow{CB} + \overrightarrow{CD}$, trước hết thay $-\overrightarrow{CB}$ bằng $\overrightarrow{BC}$. Khi đó tổng là $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} = \overrightarrow{AD}$.
:::

::: pitfall pit:sum-of-lengths (Các độ dài không cộng được)
Nói chung, độ dài của $\mathbf{u} + \mathbf{v}$ không bằng tổng các độ dài. Trong @ex:boat-speed, các độ dài là 4 và 3, còn tổng có độ dài 5, không phải 7. Ba mũi tên của quy tắc ba điểm tạo thành một tam giác, và một cạnh của tam giác ngắn hơn tổng hai cạnh kia. Vậy $\lVert \mathbf{u} + \mathbf{v} \rVert \le \lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert$, và dấu bằng chỉ xảy ra khi $\mathbf{u}$ và $\mathbf{v}$ cùng hướng (hoặc một trong hai vectơ là $\mathbf{0}$).
:::

::: pitfall pit:difference-direction (Hướng của một hiệu)
Với $\mathbf{u} = \overrightarrow{OA}$ và $\mathbf{v} = \overrightarrow{OB}$, hiệu $\mathbf{u} - \mathbf{v}$ chỉ từ $B$ đến $A$, về phía điểm cuối của vectơ thứ nhất. Một sơ suất thường gặp là vẽ nó từ $A$ đến $B$; mũi tên đó là $\mathbf{v} - \mathbf{u}$. Hãy kiểm tra bằng @eq:difference: hai chữ $O$ triệt tiêu nhau và còn lại $\overrightarrow{BA}$.
:::

::: check chk:adding-arrows
1. Rút gọn $\overrightarrow{PQ} + \overrightarrow{QR} + \overrightarrow{RP}$.
2. Rút gọn $\overrightarrow{OB} - \overrightarrow{OA}$.
3. Hai lực 6 N và 8 N cùng kéo một chiếc vòng, theo hai hướng vuông góc với nhau. Tổng của chúng mạnh bao nhiêu?
4. Hai vectơ có độ dài 2 và 5 có thể có tổng với độ dài 2 không?
:::
