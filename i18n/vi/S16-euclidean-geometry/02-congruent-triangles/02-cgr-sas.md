---
title: Tiên đề c.g.c
source: content/S16-euclidean-geometry/02-congruent-triangles/02-cgr-sas.md
source_hash: "bb24ba65"
translator: agent
reviewed_by: ""
---

Hai cạnh của một tam giác gặp nhau tại một đỉnh, và tạo thành một góc ở đó. Trong tam giác $ABC$, hai cạnh $AB$ và $AC$ gặp nhau tại $A$, và góc $\angle BAC$ nằm giữa chúng. Ta gọi nó là **góc xen giữa** hai cạnh $AB$ và $AC$. Góc $\angle B$ không xen giữa $AB$ và $AC$: nó chỉ nằm ở một đầu của $AB$.

Giả sử bạn biết hai cạnh của một tam giác và góc giữa chúng. Vẽ góc đó, và đánh dấu hai độ dài trên hai cạnh của góc. Hai điểm đánh dấu là hai đỉnh còn lại, và đoạn thẳng nối chúng là cạnh thứ ba. Như vậy có vẻ hai cạnh và góc xen giữa xác định tam giác. Trường hợp đầu tiên của chúng ta nói đúng điều này, và ta lấy nó làm tiên đề.

::: definition def:cgr-axiom-sas (Tiên đề 5: c.g.c)
Cho $ABC$ và $DEF$ là hai tam giác có
$$ AB = DE, \qquad \angle A = \angle D, \qquad AC = DF. $$
Khi đó $\triangle ABC \cong \triangle DEF$.
:::

Tên c.g.c liệt kê các yếu tố theo thứ tự của chúng quanh tam giác: một cạnh, góc ở đầu mút của nó, và cạnh tiếp theo. @fig:cgr-sas cho thấy các dấu.

::: figure fig:cgr-sas {fig=s16-cgr-sas width=0.83}
Dữ kiện của c.g.c: $AB = DE$ (một vạch), $AC = DF$ (hai vạch), và các góc xen giữa tại $A$ và $D$ bằng nhau. Tiên đề nói rằng hai tam giác bằng nhau, nên cũng có $BC = EF$, $\angle B = \angle E$ và $\angle C = \angle F$.
:::

## Vì sao là một tiên đề?

Euclid đã chứng minh c.g.c. Chứng minh của ông, mệnh đề thứ tư trong quyển thứ nhất, đặt tam giác $ABC$ lên tam giác $DEF$, với $A$ trùng $D$ và $AB$ nằm dọc theo $DE$, rồi nói rằng phần còn lại phải khớp [@heath1908]. Phương pháp này gọi là phương pháp chồng hình. Nó di chuyển một tam giác và giả định rằng tam giác giữ nguyên các độ dài và các góc trong khi di chuyển. Không có tiên đề nào của Euclid nói rằng những phép di chuyển như vậy tồn tại, và bốn tiên đề của chúng ta ở Chương 1 cũng không nói điều đó.

Thật ra, Tiên đề 1 đến 4 không thể chứng minh c.g.c. Nhận xét tiếp theo đưa ra một thế giới trong đó Tiên đề 1 đến 4 đúng còn c.g.c sai. Vì vậy ta phải thêm c.g.c, hoặc một tiên đề về phép dời hình, vào danh sách. Phần lớn các hệ tiên đề hiện đại, từ hệ của Hilbert [@hilbert1902] trở đi, chọn c.g.c hoặc một phần của nó.

::: remark rem:cgr-taxicab
Trong mặt phẳng tọa độ, đo khoảng cách từ $(x_1, y_1)$ đến $(x_2, y_2)$ bằng $|x_1 - x_2| + |y_1 - y_2|$, theo cách một chiếc taxi chạy trên một lưới đường phố. Giữ nguyên các đường thẳng và số đo góc thông thường. Có thể kiểm tra rằng Tiên đề 1 đến 4 vẫn đúng. Bây giờ lấy $A = (0, 0)$, $B = (2, 0)$, $C = (0, 2)$ và $D = (0, 0)$, $E = (1, 1)$, $F = (-1, 1)$. Theo khoảng cách taxi, $AB = 2 = DE$ và $AC = 2 = DF$, và các góc tại $A$ và $D$ đều là góc vuông. Nhưng $BC = 2 + 2 = 4$, còn $EF = 2 + 0 = 2$. Vậy c.g.c sai trong thế giới này.
:::

## Lần dùng c.g.c đầu tiên

Tiên đề là một công cụ để chứng minh. Đây là chứng minh đầu tiên dùng nó, theo hai cột như trong @def:prf-two-column. Hãy xem @fig:cgr-bisect.

::: figure fig:cgr-bisect {fig=s16-cgr-bisect width=0.45}
Hai đoạn thẳng $AB$ và $CD$ có cùng trung điểm $M$. Hai tam giác $AMC$ và $BMD$ bằng nhau theo c.g.c.
:::

::: example ex:cgr-bisect
Hai đoạn thẳng $AB$ và $CD$ cắt nhau tại một điểm $M$ là trung điểm của cả hai, như trong @fig:cgr-bisect. Ta chứng minh rằng $AC = BD$.

Trước hết ta chọn phép tương ứng. Các cạnh bằng nhau tại $M$ là $AM$ với $BM$, và $CM$ với $DM$. Vậy $A \to B$, $M \to M$ và $C \to D$, và ta so sánh $\triangle AMC$ với $\triangle BMD$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $AM = BM$ | $M$ là trung điểm của $AB$ |
| 2. $\angle AMC = \angle BMD$ | hai góc đối đỉnh, @thm:prf-vertical-angles |
| 3. $CM = DM$ | $M$ là trung điểm của $CD$ |
| 4. $\triangle AMC \cong \triangle BMD$ | c.g.c, @def:cgr-axiom-sas, với 1, 2 và 3 |
| 5. $AC = BD$ | các yếu tố tương ứng của 4 |

Cũng từ hai tam giác bằng nhau này, ta được thêm $\angle MAC = \angle MBD$ và $\angle MCA = \angle MDB$ mà không mất công gì.
:::

Hãy xem hàng 2. Góc $\angle AMC$ nằm giữa hai cạnh $AM$ và $CM$ của hàng 1 và hàng 3, nên nó là góc xen giữa, như c.g.c đòi hỏi. Trước khi dùng c.g.c, hãy kiểm tra rằng góc nằm giữa hai cạnh, tại đỉnh nơi chúng gặp nhau. @sec:cgr-using cho thấy điều gì có thể sai khi góc không nằm ở đó.

::: check chk:cgr-sas
1. Trong tam giác $PQR$, góc nào xen giữa hai cạnh $PQ$ và $QR$?
2. Trong hai tam giác $ABC$ và $XYZ$, ta biết $AB = XY$, $BC = YZ$ và $\angle B = \angle Y$. c.g.c có cho hai tam giác bằng nhau không? Nếu có, hãy viết nó với các chữ cái theo đúng thứ tự.
3. Trong cùng hai tam giác đó, ta biết $AB = XY$, $BC = YZ$ và $\angle A = \angle X$. c.g.c có cho hai tam giác bằng nhau không?
:::
