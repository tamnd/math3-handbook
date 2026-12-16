---
title: "Quy tắc cộng"
source: content/S21-counting-and-probability/01-multiplication-principle/03-mpr-addition.md
source_hash: "c5d45b0c"
translator: agent
reviewed_by: ""
---

Quy tắc nhân đếm các lựa chọn thực hiện lần lượt: cái này, rồi cái kia. Nhiều phép đếm lại hỏi cái này hoặc cái kia. Khi đó ta chia các đối tượng thành các nhóm, đếm từng nhóm rồi cộng lại.

## Các trường hợp không chồng lên nhau

::: theorem thm:mpr-addition (Quy tắc cộng)
Một tập đối tượng được chia thành các nhóm sao cho mỗi đối tượng thuộc đúng một nhóm. Nếu các nhóm có $a_1, a_2, \dots, a_k$ đối tượng, thì tập đó có $a_1 + a_2 + \dots + a_k$ đối tượng.
:::

::: proof
Đếm các đối tượng theo từng nhóm. Mỗi đối tượng được đếm trong nhóm của nó và không được đếm trong nhóm nào khác, nên mỗi đối tượng được đếm đúng một lần.
:::

Quy tắc này là **quy tắc cộng**. Điều kiện của nó là mỗi đối tượng thuộc đúng một nhóm. Các nhóm không được chồng lên nhau, và gộp lại chúng phải chứa mọi đối tượng. Ta gọi các nhóm như vậy là các trường hợp của phép đếm.

::: example ex:mpr-even (Các số chẵn có ba chữ số khác nhau)
Ta hoàn tất phép đếm của @pit:mpr-depends. Chia các số chẵn từ 100 đến 999 có ba chữ số khác nhau thành hai trường hợp theo chữ số cuối.

- Chữ số cuối là 0. Chữ số đầu có 9 phương án, từ 1 đến 9, và chữ số giữa có 8 phương án. Trường hợp này có $9 \cdot 8 = 72$ số.
- Chữ số cuối là 2, 4, 6 hoặc 8. Bước này có 4 phương án. Chữ số đầu khác 0 và khác chữ số cuối, nên có 8 phương án. Chữ số giữa khác cả hai, nên có 8 phương án. Trường hợp này có $4 \cdot 8 \cdot 8 = 256$ số.

Mỗi số chẵn thuộc đúng một trường hợp, nên theo quy tắc cộng có $72 + 256 = 328$ số.
:::

Trong mỗi trường hợp của @ex:mpr-even, quy tắc nhân áp dụng được, vì bên trong một trường hợp, số phương án không phụ thuộc vào các bước trước. Đây là cách làm thường gặp: chia thành các trường hợp, nhân bên trong mỗi trường hợp, rồi cộng các trường hợp.

## Đường đi trên bản đồ

Một bản đồ đường đi, như ở @fig:mpr-roads, thường cần cả hai quy tắc.

::: figure fig:mpr-roads {fig=s21-mpr-roads width=0.8}
Ba con đường đi từ thị trấn $A$ đến thị trấn $B$, và hai con đường đi từ $B$ đến $C$. Hai con đường nữa đi thẳng từ $A$ đến $C$.
:::

::: example ex:mpr-roads (Các lộ trình từ A đến C)
Trong @fig:mpr-roads, có bao nhiêu lộ trình đi từ $A$ đến $C$ mà không quay lại một thị trấn nào?

Một lộ trình hoặc đi qua $B$, hoặc đi thẳng. Qua $B$, quy tắc nhân cho $3 \cdot 2 = 6$ lộ trình. Đi thẳng, có 2 lộ trình. Không lộ trình nào thuộc cả hai loại, nên có $6 + 2 = 8$ lộ trình.
:::

::: example ex:mpr-plates (Biển số xe)
Ở một nước, một biển số xe hoặc gồm 2 chữ cái rồi 3 chữ số, như AB 123, hoặc gồm 3 chữ cái rồi 2 chữ số, như ABC 12. Có 26 chữ cái. Có bao nhiêu biển số?

Loại thứ nhất có $26^2 \cdot 10^3 = 676\,000$ biển số. Loại thứ hai có $26^3 \cdot 10^2 = 1\,757\,600$ biển số. Một biển số loại thứ nhất có một chữ số ở vị trí thứ ba, còn một biển số loại thứ hai có một chữ cái ở đó, nên không biển số nào thuộc cả hai loại. Tổng số là $676\,000 + 1\,757\,600 = 2\,433\,600$.
:::

::: pitfall pit:mpr-overlap (Các nhóm chồng lên nhau)
“Có bao nhiêu số từ 1 đến 20 là số chẵn hoặc chia hết cho 3? Có 10 số chẵn và 6 bội của 3, nên có 16 số.” Nhưng 6, 12 và 18 thuộc cả hai nhóm, và chúng bị đếm hai lần. Số đếm đúng là $16 - 3 = 13$. Quy tắc cộng cần các nhóm không chồng lên nhau. Chương 6 đếm các nhóm chồng lên nhau.
:::

::: check chk:mpr-addition
1. Một học sinh chọn một cuốn sách trong 6 cuốn tiểu thuyết, 4 cuốn thơ và 5 cuốn sách lịch sử. Bạn ấy có bao nhiêu cách chọn?
2. Trong @fig:mpr-roads, người ta làm thêm một con đường từ $B$ đến $C$. Bây giờ có bao nhiêu lộ trình đi từ $A$ đến $C$?
3. Có bao nhiêu số từ 10 đến 99 có hai chữ số khác nhau? Hãy đếm bằng quy tắc nhân, và đếm lại bằng cách lấy mọi số có hai chữ số trừ đi các số có hai chữ số bằng nhau.
4. Có bao nhiêu số lẻ từ 100 đến 999 có ba chữ số khác nhau?
:::
