---
title: Cạnh và góc
source: content/S12-geometry-and-transformations/03-ruler-and-compass/03-ruc-sides-and-angles.md
source_hash: "6d080fe7"
translator: agent
reviewed_by: ""
---

Ba cạnh xác định một tam giác. Nhưng một bản vẽ thường cho cả các góc. Trong mục này, bạn sao chép một góc, rồi dựng tam giác từ các cạnh và các góc.

## Sao chép một góc

Bạn có một góc đỉnh $O$, và một tia xuất phát từ một điểm $P$. Bạn muốn có một góc cùng số đo tại $P$, nhận tia đó làm một cạnh. @fig:ruc-copy-angle cho thấy phép dựng.

::: figure fig:ruc-copy-angle {fig=s12-ruc-copy-angle width=0.85}
(a) Một cung tâm O cắt hai cạnh của góc cho trước tại A và B. (b) Cũng cung đó với tâm P cắt tia tại A'. Một cung tâm A' bán kính AB cắt cung thứ nhất tại B'. Tia từ P qua B' tạo thành bản sao.
:::

::: example ex:ruc-copy-angle (Sao chép một góc)
Bước 1. Vẽ một cung tâm $O$ cắt cả hai cạnh của góc cho trước. Gọi các giao điểm là $A$ và $B$.

Bước 2. Giữ nguyên độ mở. Vẽ cũng cung đó với tâm $P$, sao cho nó cắt tia. Gọi giao điểm là $A'$.

Bước 3. Mở compa theo độ dài $AB$. Đặt mũi nhọn tại $A'$, và vẽ cắt cung ở Bước 2. Gọi giao điểm là $B'$.

Bước 4. Vẽ tia từ $P$ qua $B'$. Góc $A'PB'$ là bản sao.
:::

Vì sao cách này đúng? Hãy xét hai tam giác $OAB$ và $PA'B'$. Các cạnh $OA$, $OB$, $PA'$ và $PB'$ đều bằng bán kính của cung thứ nhất. Các cạnh $AB$ và $A'B'$ có độ dài ở Bước 3. Vì vậy hai tam giác có cùng ba cạnh.

Trong @sec:ruc-three-sides, bạn đã thấy ba cạnh xác định một tam giác. Chương 5 chứng minh rằng hai tam giác có cùng ba cạnh thì cũng có cùng các góc (@thm:cng-sss). Vì vậy góc tại $P$ bằng góc tại $O$. Cho đến lúc đó, hãy kiểm tra bản sao của bạn bằng thước đo góc.

::: proposition prop:ruc-copy-angle (Bản sao có cùng số đo)
Trong phép dựng của @ex:ruc-copy-angle, góc $A'PB'$ bằng góc $AOB$.
:::

## Hai cạnh và góc xen giữa

Giả sử bạn biết hai cạnh của một tam giác và góc tại chỗ chúng gặp nhau. Chẳng hạn, $AB = 5$ cm, $AC = 4$ cm, và góc tại $A$ bằng $50^\circ$. Góc tại $A$ nằm xen giữa hai cạnh đã cho. @fig:ruc-sas-asa (a) cho thấy tam giác này.

::: figure fig:ruc-sas-asa {fig=s12-ruc-sas-asa width=0.95}
(a) Hai cạnh 5 cm và 4 cm với góc 50 độ xen giữa. (b) Một cạnh 6 cm với các góc 40 độ và 70 độ ở hai đầu. Trong mỗi trường hợp có một tam giác.
:::

::: example ex:ruc-sas (Hai cạnh và góc xen giữa)
Bước 1. Vẽ $AB = 5$ cm.

Bước 2. Tạo một góc $50^\circ$ tại $A$ nhận $AB$ làm một cạnh. Hãy sao chép một góc cho trước như trong @ex:ruc-copy-angle, hoặc dùng thước đo góc nếu góc được cho bằng một con số.

Bước 3. Trên cạnh mới, sao chép độ dài 4 cm từ $A$. Gọi đầu mút là $C$.

Bước 4. Vẽ $BC$.
:::

Mỗi bước chỉ có một kết quả, trừ việc chọn phía của $AB$ để vẽ góc. Vì vậy có một tam giác, nếu không kể phép lật. Cạnh thứ ba $BC$ dài khoảng 3.9 cm.

## Một cạnh và hai góc

Bây giờ giả sử bạn biết một cạnh và các góc ở cả hai đầu của nó. Chẳng hạn, $AB = 6$ cm, góc tại $A$ bằng $40^\circ$ và góc tại $B$ bằng $70^\circ$. Vẽ $AB$. Sao chép góc $40^\circ$ tại $A$ và góc $70^\circ$ tại $B$, cả hai ở cùng một phía của $AB$. Hai cạnh mới cắt nhau tại $C$, như trong @fig:ruc-sas-asa (b).

Hai cạnh này chỉ cắt nhau nếu hai góc có tổng nhỏ hơn $180^\circ$. Theo Chương 2, góc thứ ba bằng $180^\circ - 40^\circ - 70^\circ = 70^\circ$. Nếu hai góc đã cho có tổng bằng $180^\circ$ hoặc lớn hơn, hai cạnh không gặp nhau ở phía đó, và không có tam giác nào.

::: example ex:ruc-asa (Một cạnh và hai góc)
Dựng một tam giác với $AB = 6$ cm, một góc $40^\circ$ tại $A$ và một góc $70^\circ$ tại $B$. Đo $AC$.

Hai cạnh cắt nhau tại $C$. Các góc tại $B$ và $C$ đều bằng $70^\circ$, và thước cho $AC = 6$ cm, bằng độ dài của $AB$. Chương 5 chứng minh rằng hai góc bằng nhau luôn cho hai cạnh bằng nhau (@thm:cng-base-angles-converse).
:::

## Hai cạnh và một góc không xen giữa

Trường hợp cuối cùng trông giống trường hợp hai cạnh và một góc, nhưng nó diễn ra khác hẳn. Giả sử góc tại $A$ bằng $30^\circ$, $AB = 6$ cm, và $BC$ có một độ dài cho trước. Góc tại $A$ không xen giữa hai cạnh $AB$ và $BC$.

Vẽ góc $30^\circ$ tại $A$, và sao chép $AB = 6$ cm lên một cạnh của góc. Điểm $C$ phải nằm trên cạnh kia, và khoảng cách từ nó đến $B$ phải bằng độ dài đã cho. Vì vậy $C$ là một giao điểm của cạnh kia với một đường tròn tâm $B$. @fig:ruc-ssa cho thấy những gì có thể xảy ra.

::: figure fig:ruc-ssa {fig=s12-ruc-ssa width=0.95}
Góc tại A bằng 30 độ và AB = 6 cm. (a) Khi BC = 4 cm, đường tròn tâm B cắt cạnh của góc hai lần, tại C và C'. (b) Khi BC = 3 cm, nó tiếp xúc với cạnh của góc một lần, tạo thành một góc vuông. (c) Khi BC = 2 cm, nó không chạm tới cạnh của góc.
:::

- Nếu $BC = 4$ cm, đường tròn cắt cạnh của góc hai lần. Các tam giác $ABC$ và $ABC'$ đều có góc $30^\circ$ tại $A$, $AB = 6$ cm và một cạnh thứ ba dài 4 cm. Nhưng chúng có hình dạng khác nhau: góc tại $C$ là góc tù, và góc tại $C'$ là góc nhọn.
- Nếu $BC = 3$ cm, đường tròn tiếp xúc với cạnh của góc một lần, và góc tại $C$ là góc vuông. Có một tam giác.
- Nếu $BC = 2$ cm, đường tròn không chạm tới cạnh của góc. Không có tam giác nào.
- Nếu $BC$ bằng 6 cm hoặc lớn hơn, đường tròn cắt cạnh của góc một lần, ở phía bên kia chân của góc vuông. Giao điểm còn lại của nó với đường thẳng nằm tại $A$ hoặc phía sau $A$, nên nó không phải là một đỉnh của tam giác. Có một tam giác.

::: pitfall pit:ruc-ssa (Hai cạnh và một góc khác không xác định một tam giác)
Một học sinh nói: “Mình biết hai cạnh và một góc, nên mình biết tam giác.” Điều đó chỉ đúng khi góc xen giữa hai cạnh. Khi góc nằm đối diện với một trong hai cạnh đã cho, có thể có hai tam giác, một tam giác hoặc không có tam giác nào. Hãy luôn vẽ đường tròn, và đếm các giao điểm trên cạnh của góc.
:::

Bảng dưới đây tóm tắt bốn trường hợp của chương này.

| Các yếu tố đã cho | Số tam giác |
| --- | --- |
| ba cạnh | một, nếu cạnh dài nhất nhỏ hơn tổng hai cạnh kia; nếu không thì không có |
| hai cạnh và góc xen giữa | một |
| một cạnh và các góc ở hai đầu của nó | một, nếu hai góc có tổng nhỏ hơn $180^\circ$; nếu không thì không có |
| hai cạnh và một góc không xen giữa | hai, một hoặc không có |

Ở đây “một” nghĩa là một hình dạng và kích thước. Bạn vẫn có thể vẽ nó ở phía này hoặc phía kia của đoạn thẳng đầu tiên.

::: check chk:ruc-sides-angles
1. Trong phép sao chép một góc, hai tam giác nào có cùng ba cạnh?
2. Bạn có thể dựng một tam giác với một cạnh 5 cm và các góc $100^\circ$ và $85^\circ$ ở hai đầu của nó không? Vì sao?
3. Góc tại $A$ bằng $30^\circ$ và $AB = 6$ cm. Có bao nhiêu tam giác $ABC$ có $BC = 5$ cm?
:::
