---
title: "Các độ dài dựng được"
source: content/S16-euclidean-geometry/11-constructions/04-cns-lengths.md
source_hash: "7e89bf4a"
translator: agent
reviewed_by: ""
---

Một thước thẳng không có vạch chia thì không đo được. Để nói về độ dài, ta bắt đầu từ hai điểm $O$ và $I$ và gọi khoảng cách giữa chúng là 1. Đoạn thẳng $OI$ này là đơn vị.

::: definition def:cns-constructible (Độ dài dựng được)
Một số dương $a$ là một **độ dài dựng được** nếu, xuất phát từ hai điểm có khoảng cách 1, một phép dựng hình bằng thước thẳng và compa cho ra hai điểm có khoảng cách $a$.
:::

Chẳng hạn, 2 là một độ dài dựng được: sao chép đơn vị hai lần dọc theo một đường thẳng. $\sqrt2$ cũng vậy, đó là đường chéo của hình vuông cạnh 1, vì hình vuông dựng được nhờ các đường vuông góc. Trong mục này ta tìm thêm nhiều độ dài nữa, bằng bốn phép tính số học và phép khai căn bậc hai.

## Tổng, hiệu và các phần bằng nhau

Cho $a$ và $b$ là các độ dài dựng được. Sao chép một đoạn thẳng có độ dài $a$ lên một đường thẳng, từ điểm $X$ đến điểm $Y$. Sao chép $b$ từ $Y$ lên tia đối của tia $YX$, đến điểm $Z$. Khi đó $Y$ nằm giữa $X$ và $Z$, và $XZ = a + b$. Nếu $a > b$, thay vào đó ta sao chép $b$ từ $Y$ lên tia $YX$. Khi đó $XZ = a - b$. Vậy tổng và hiệu của các độ dài dựng được là dựng được.

::: proposition prop:cns-divide (Chia một đoạn thẳng thành các phần bằng nhau)
Cho $AB$ là một đoạn thẳng và $n \ge 2$ là một số tự nhiên. Vẽ một tia gốc $A$ không nằm trên đường thẳng $AB$, và lấy trên đó các điểm $A_1, A_2, \ldots, A_n$ với $A A_1 = A_1 A_2 = \cdots = A_{n-1} A_n$. Qua mỗi điểm $A_1, \ldots, A_{n-1}$, vẽ đường thẳng song song với $A_n B$, cắt $AB$ tại $B_1, \ldots, B_{n-1}$. Khi đó các điểm này chia $AB$ thành $n$ phần bằng nhau (@fig:cns-divide).
:::

::: figure fig:cns-divide {fig=s16-cns-divide width=0.6}
Năm bước bằng nhau trên một tia gốc $A$, và các đường song song với $A_5 B$. Chúng chia $AB$ thành năm phần bằng nhau.
:::

::: proof
Các đường song song tồn tại theo @prop:cns-parallel. Cố định $k$ với $1 \le k \le n - 1$. Theo @lem:smr-one-point, đoạn thẳng $AB$ có một điểm $B_k$ với $A B_k / AB = k / n$. Trong tam giác $A A_n B$ ta cũng có $A A_k / A A_n = k / n$, nên theo định lý Thales đảo (@thm:smr-intercept-converse), đường thẳng $A_k B_k$ song song với $A_n B$. Theo tiên đề song song, nó chính là đường song song đi qua $A_k$ mà ta đã vẽ. Vậy đường song song này cắt $AB$ tại điểm $B_k$ với $A B_k = \frac{k}{n} AB$. Khi đó mỗi phần $B_{k-1} B_k$ có độ dài $\frac1n AB$, với $B_0 = A$ và $B_n = B$.
:::

Các đường song song ở @fig:cns-divide chắn trên tia những đoạn bằng nhau, nên theo @thm:pgm-equal-intercepts chúng cũng chắn trên $AB$ những đoạn bằng nhau. Điều này cho một chứng minh thứ hai, không dùng định lý Thales.

## Tích và thương

Định lý Thales giúp ta nhân và chia. Phép dựng cơ bản của nó có tên riêng.

::: proposition prop:cns-fourth (Đoạn tỉ lệ thứ tư)
Cho $a$, $b$ và $c$ là các độ dài. Như ở @fig:cns-arithmetic (a), vẽ hai tia chung gốc $O$ không nằm trên một đường thẳng. Trên tia thứ nhất lấy $A$ và $B$ với $OA = a$ và $OB = b$. Trên tia thứ hai lấy $C$ với $OC = c$. Đường thẳng đi qua $B$ song song với $AC$ cắt tia thứ hai tại một điểm $X$, và
$$ OX = \frac{bc}{a} . $$
Độ dài $OX$ là **đoạn tỉ lệ thứ tư** của $a$, $b$ và $c$, vì $a : b = c : OX$.
:::

::: figure fig:cns-arithmetic {fig=s16-cns-arithmetic width=0.85}
(a) Đường thẳng đi qua $B$ song song với $AC$ chắn ra $OX = bc / a$. (b) Trên nửa đường tròn đường kính $a + 1$, đường vuông góc tại $H$ có độ dài $\sqrt a$.
:::

::: proof
Nếu $b = a$ thì $B = A$ và $X = C$, nên $OX = c = bc / a$. Nếu $b > a$, tam giác $OBX$ có điểm $A$ trên cạnh $OB$ và điểm $C$ trên cạnh $OX$, với $AC$ song song với $BX$ (@fig:cns-arithmetic (a)). Theo @thm:smr-intercept, $OA / OB = OC / OX$, nên $a / b = c / OX$ và $OX = bc / a$. Nếu $b < a$, cùng định lý đó trong tam giác $OAC$, với đường song song $BX$, cho $OB / OA = OX / OC$, và lại có $OX = bc / a$.
:::

Với $a = 1$, phép dựng cho tích $bc$. Với $c = 1$, nó cho thương $b / a$. Vậy tích và thương của các độ dài dựng được là dựng được.

## Căn bậc hai

::: proposition prop:cns-root (Căn bậc hai của một độ dài)
Cho $a$ là một độ dài. Trên một đường thẳng, lấy $A$, $H$ và $B$ với $H$ nằm giữa $A$ và $B$, $AH = a$ và $HB = 1$. Vẽ đường tròn đường kính $AB$, và đường vuông góc với $AB$ tại $H$. Đường vuông góc này cắt đường tròn tại một điểm $C$, và
$$ HC = \sqrt a . $$
:::

::: proof
Trung điểm của $AB$ được dựng theo @prop:cns-perp-bisector, và nó là tâm của đường tròn. Điểm $H$ nằm giữa $A$ và $B$, nên nó nằm trong đường tròn theo @lem:cir-inside. Vậy đường vuông góc tại $H$ là một đường thẳng đi qua một điểm nằm trong đường tròn, và nó cắt đường tròn tại hai điểm (@prop:cir-line-distance). Gọi $C$ là một trong hai điểm đó (@fig:cns-arithmetic (b)). Theo @cor:cir-semicircle (a), $\angle ACB = 90^\circ$, và $CH$ là đường cao ứng với cạnh huyền của tam giác vuông $ABC$. Theo @thm:pyt-altitude, $HC^2 = AH \cdot HB = a \cdot 1 = a$. Vậy $HC = \sqrt a$.
:::

Cùng hình đó với $AH = a$ và $HB = b$ cho $HC = \sqrt{ab}$, là trung bình nhân của $a$ và $b$ (@exr:cns-mean).

## Các phép toán cho ta những gì

Bốn mệnh đề trên gộp lại cho kết quả chính của mục này.

::: theorem thm:cns-field (Các độ dài dựng được)
Bắt đầu từ số 1, ta lập một dãy hữu hạn các số. Mỗi số mới của dãy là tổng, hiệu, tích hoặc thương của hai số đứng trước nó, hoặc là căn bậc hai của một số đứng trước nó. Nếu mọi số của dãy đều dương thì mọi số của dãy đều là độ dài dựng được.
:::

::: proof
Ta đi dọc theo dãy theo thứ tự. Số đầu tiên, 1, là đơn vị. Mỗi số sau được tạo ra từ những độ dài ta đã dựng, bằng một trong các phép dựng ở trên. Tổng hoặc hiệu có được nhờ sao chép đoạn thẳng, tích hoặc thương nhờ @prop:cns-fourth, và căn bậc hai nhờ @prop:cns-root. Vậy sau một số hữu hạn phép dựng, ta có một đoạn thẳng cho mỗi số của dãy.
:::

Điều kiện mọi số của dãy đều dương thật ra không phải là một hạn chế. Một dãy như $1 - 2 + 5$ có thể sắp xếp lại thành $(1 + 5) - 2$, và theo cách tương tự, mỗi dãy đều có thể đổi để chỉ dùng các số dương và cho cùng kết quả dương. Vì vậy ta nói gọn: mỗi số dương được tạo từ 1 bằng bốn phép tính và phép khai căn bậc hai là một độ dài dựng được.

::: example ex:cns-golden (Tỉ số vàng)
Số $\varphi = \frac{1 + \sqrt5}{2}$ là một độ dài dựng được. Thật vậy, $5 = 1 + 1 + 1 + 1 + 1$, rồi $\sqrt5$, rồi $1 + \sqrt5$, rồi chia cho 2. Một cách ngắn hơn: theo định lý Pythagore, tam giác vuông có hai cạnh góc vuông 1 và 2 có cạnh huyền $\sqrt5$. Kéo dài cạnh huyền thêm 1, rồi chia đôi kết quả. Số $\varphi$ là tỉ số giữa đường chéo và cạnh của ngũ giác đều (@exr:cns-pentagon), và nhờ nó ta dựng được ngũ giác đều.
:::

Thêm vài ví dụ: $\sqrt3$, $\sqrt{2 + \sqrt3}$, $\frac{3}{7}$ và $\sqrt[4]{2} = \sqrt{\sqrt2}$ là các độ dài dựng được. Có phải mọi độ dài đều dựng được không? Câu trả lời là không, và lý do là một mệnh đề đảo của @thm:cns-field.

::: remark rem:cns-only-these (Chỉ có những độ dài này)
Mệnh đề đảo của @thm:cns-field cũng đúng: mỗi độ dài dựng được đều nhận được từ 1 bằng năm phép toán. Đây là ý tưởng. Đặt hệ tọa độ trên mặt phẳng, với $O = (0, 0)$ và $I = (1, 0)$. Một đường thẳng đi qua hai điểm có phương trình $px + qy = s$, và một đường tròn có phương trình $(x - u)^2 + (y - v)^2 = t^2$, với các số $p, q, s, u, v, t$ được tính từ tọa độ của các điểm trước đó bằng bốn phép tính và phép khai căn bậc hai. Một điểm mới là nghiệm của hai phương trình như vậy cùng lúc. Hai đường thẳng cho một điểm nhờ bốn phép tính. Một đường thẳng và một đường tròn, hoặc hai đường tròn, cho một phương trình bậc hai, và các nghiệm của nó chỉ cần thêm một phép khai căn bậc hai. Vậy tọa độ của mỗi điểm mới, và các khoảng cách của nó, được tạo từ 1 bằng năm phép toán. Chương 12 đặt hệ tọa độ trên mặt phẳng, và một tập sau (A5, Chương 3) viết đầy đủ chứng minh này.
:::

::: check chk:cns-lengths
1. Những phép dựng nào cho ra $\frac{2}{3}$ từ đơn vị?
2. Trong @prop:cns-root, lấy $AH = 9$ và $HB = 1$. Độ dài $HC$ bằng bao nhiêu?
3. $\sqrt{1 + \sqrt{2}}$ có phải là một độ dài dựng được không? $\sqrt{\pi}$ có nhận được từ 1 bằng năm phép toán không?
:::
