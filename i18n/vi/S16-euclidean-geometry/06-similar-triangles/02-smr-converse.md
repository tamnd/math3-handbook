---
title: "Định lý đảo và chia một đoạn thẳng"
source: content/S16-euclidean-geometry/06-similar-triangles/02-smr-converse.md
source_hash: "d52bb0cf"
translator: agent
reviewed_by: ""
---

Chương 1 đã hứa sẽ phát biểu mệnh đề đảo của mỗi định lý chính và cho biết nó có đúng không. Định lý Thales đảo nói rằng các tỉ số bằng nhau trên hai cạnh tạo ra một đường song song. Nó đúng, và chứng minh của nó dùng thêm một sự kiện về tỉ số trên một đoạn thẳng.

## Mỗi tỉ số ứng với một điểm

::: lemma lem:smr-one-point (Mỗi tỉ số ứng với một điểm)
Cho $r$ là một số với $0 < r < 1$. Trên đoạn thẳng $AC$ có đúng một điểm $E$ sao cho $AE / AC = r$.
:::

::: proof
Điều kiện có nghĩa là $AE = r \cdot AC$, một độ dài nằm giữa 0 và $AC$. Theo tiên đề thước thẳng (@def:prf-axiom-ruler), trên tia $AC$ có đúng một điểm ở mỗi khoảng cách cho trước tính từ $A$, và điểm ở khoảng cách $r \cdot AC$ nằm giữa $A$ và $C$ vì $r \cdot AC < AC$.
:::

## Định lý đảo

::: theorem thm:smr-intercept-converse (Định lý Thales đảo)
Cho tam giác $ABC$, cho $D$ là một điểm của cạnh $AB$ và $E$ là một điểm của cạnh $AC$, khác các đỉnh. Nếu
$$ \frac{AD}{AB} = \frac{AE}{AC} , $$
thì $DE$ song song với $BC$.
:::

::: proof
Đặt $r = AD / AB$, nên $0 < r < 1$. Qua $D$ có một đường thẳng song song với $BC$ (@cor:pll-parallel-exists). Đường thẳng này không đi qua $B$ hay $C$, vì nó song song với $BC$, và không đi qua $A$, vì đường thẳng duy nhất đi qua $A$ và $D$ là đường thẳng $AB$, mà đường thẳng này cắt $BC$. Nó cắt cạnh $AB$ tại $D$, nên theo định lý Pasch (@exr:prf-pasch), nó cắt cạnh $AC$ hoặc cạnh $BC$. Nó không thể cắt $BC$, vì nó song song với $BC$, nên nó cắt cạnh $AC$ tại một điểm $E'$. Bây giờ $DE'$ song song với $BC$, và @thm:smr-intercept cho $AE' / AC = AD / AB = r$. Theo giả thiết, ta cũng có $AE / AC = r$. Theo @lem:smr-one-point, trên $AC$ chỉ có một điểm như vậy, nên $E' = E$, và $DE = DE'$ song song với $BC$.
:::

Chứng minh này có một khuôn mẫu sẽ trở lại ở Mục 4. Ta không chứng minh trực tiếp đường song song. Ta vẽ đường song song mà ta biết là tồn tại, chỉ ra rằng nó kết thúc tại một điểm có cùng tính chất với $E$, rồi chỉ ra rằng chỉ có một điểm có tính chất đó.

Định lý đảo cũng đúng ở dạng $AD / DB = AE / EC$, vì mỗi dạng suy ra được từ dạng kia bằng phép biến đổi đại số ở cuối chứng minh của @thm:smr-intercept.

::: example ex:smr-converse-test
Trong tam giác $ABC$, $AB = 12$, $AC = 9$, $AD = 8$ trên $AB$ và $AE = 6$ trên $AC$. Khi đó $AD / AB = 8/12 = 2/3$ và $AE / AC = 6/9 = 2/3$, nên $DE$ song song với $BC$ theo @thm:smr-intercept-converse. Nếu thay vào đó $AE = 5$ thì $5/9 \ne 2/3$, và $DE$ không song song với $BC$: nếu nó song song thì @thm:smr-intercept sẽ cho $AE / AC = 2/3$.
:::

::: pitfall pit:smr-converse-sides (Một tỉ số với cạnh thứ ba là chưa đủ)
Giả sử $AD / AB = DE / BC$. Khi đó $DE$ có song song với $BC$ không? Không phải lúc nào cũng vậy. Ở @fig:smr-converse-fail, đường tròn tâm $D$ đi qua $E$ cắt $AC$ tại một điểm thứ hai $E'$, và $DE' = DE$. Vậy cũng có $AD / AB = DE' / BC$, nhưng $DE'$ không song song với $BC$. Định lý đảo cần các tỉ số trên hai cạnh mà đường thẳng cắt, chứ không phải tỉ số của chính đoạn thẳng đó.
:::

::: figure fig:smr-converse-fail {fig=s16-smr-converse-fail width=0.53}
Đoạn thẳng $DE$ song song với $BC$, và $DE' = DE$. Cả hai đều cho $AD / AB = DE / BC$, nhưng chỉ một trong hai đoạn song song với $BC$.
:::

## Chia một đoạn thẳng theo một tỉ số cho trước

Định lý Thales cho một phép dựng hình bằng thước thẳng và compa mà không cần vạch chia trên thước. Ta chia đoạn thẳng $AB$ tại một điểm $X$ sao cho $AX : XB = 2 : 3$ (@fig:smr-divide).

1. Vẽ một tia bất kỳ xuất phát từ $A$ và không nằm trên đường thẳng $AB$.
2. Dùng compa, đánh dấu 5 bước bằng nhau trên tia đó tính từ $A$: các điểm $P_1, P_2, \dots, P_5$.
3. Vẽ đoạn thẳng $P_5 B$.
4. Qua $P_2$ vẽ đường thẳng song song với $P_5 B$. Nó cắt $AB$ tại $X$.

::: figure fig:smr-divide {fig=s16-smr-divide width=0.64}
Năm bước bằng nhau trên một tia xuất phát từ $A$ và các đường song song với $P_5 B$ chia $AB$ thành năm phần bằng nhau. Điểm $X$ chia $AB$ theo tỉ số $2 : 3$.
:::

Vì sao $X$ là điểm cần tìm? Trong tam giác $A P_5 B$, đường thẳng $P_2 X$ song song với cạnh $P_5 B$, nên theo @thm:smr-intercept, $AX / XB = A P_2 / P_2 P_5 = 2 / 3$. Đường song song đi qua một điểm có thể vẽ bằng thước thẳng và compa bằng cách sao chép một góc, như ở S12, Chương 3; Chương 11 nói thêm về các phép dựng hình này.

Làm các bước tương tự với $m + n$ bước bằng nhau, ta chia được một đoạn thẳng theo tỉ số $m : n$ bất kỳ của hai số tự nhiên. Vẽ tất cả các đường song song, và đoạn thẳng $AB$ được chia thành $m + n$ phần bằng nhau.

::: example ex:smr-divide-numbers
Một tấm ván dài 1,2 m cần được cắt theo tỉ số $3 : 5$. Các mảnh dài $\tfrac{3}{8} \cdot 1.2 = 0.45$ m và $\tfrac{5}{8} \cdot 1.2 = 0.75$ m. Với phép dựng ở trên, bạn đánh dấu 8 bước bằng nhau và vẽ đường song song qua bước thứ ba, và bạn không cần tính toán gì. Điều này có ích khi độ dài không phải là một số tròn trên thước của bạn.
:::

::: check chk:smr-converse
1. Trong tam giác $ABC$, $AB = 10$, $AD = 4$, $AC = 15$ và $AE = 6$. $DE$ có song song với $BC$ không?
2. Cũng trong tam giác đó, độ dài $AE$ nào làm cho $DE$ song song với $BC$ khi $AD = 3$?
3. Để chia một đoạn thẳng theo tỉ số $4 : 3$, bạn đánh dấu bao nhiêu bước bằng nhau, và vẽ đường song song qua bước thứ mấy?
4. Bước nào của chứng minh @thm:smr-intercept-converse dùng @lem:smr-one-point?
:::
