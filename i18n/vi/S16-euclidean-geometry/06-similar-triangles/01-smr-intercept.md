---
title: "Định lý Thales"
source: content/S16-euclidean-geometry/06-similar-triangles/01-smr-intercept.md
source_hash: "71a5a802"
translator: agent
reviewed_by: ""
---

Vẽ một tam giác $ABC$ và một đường thẳng song song với $BC$, cắt cạnh $AB$ tại $D$ và cạnh $AC$ tại $E$ (@fig:smr-intercept (a)). Đo bốn đoạn thẳng. Bạn sẽ thấy $AD : DB$ và $AE : EC$ bằng nhau, sai khác chỉ do sai số của thước. Mục này chứng minh điều đó.

::: figure fig:smr-intercept {fig=s16-smr-intercept width=0.79}
(a) Đường thẳng $DE$ song song với $BC$. (b) Hai tam giác $BDE$ và $CDE$ có chung đáy $DE$, và $B$, $C$ nằm trên một đường thẳng song song với đáy đó, nên chúng có cùng diện tích.
:::

## Chứng minh đầu tiên cho các phân số

Giả sử $AD : DB = 2 : 3$. Chia $AB$ thành 5 phần bằng nhau, sao cho $D$ là điểm cuối của phần thứ hai, và qua mỗi điểm chia, vẽ đường thẳng song song với $BC$. Theo định lý về các đoạn chắn bằng nhau (@thm:pgm-equal-intercepts), các đường song song này cũng chia $AC$ thành 5 phần bằng nhau. Đường song song đi qua $D$ chính là đường thẳng $DE$, vì qua $D$ chỉ có một đường thẳng song song với $BC$ (@def:pll-axiom-parallel). Vậy $E$ là điểm cuối của phần thứ hai trên $AC$, và $AE : EC = 2 : 3$.

Lập luận này vẫn đúng khi $AD : DB = m : n$ với các số tự nhiên $m$ và $n$ bất kỳ: chia $AB$ thành $m + n$ phần bằng nhau. Nhưng tỉ số $AD : DB$ không nhất thiết là một phân số. Nếu $AD$ là đường chéo của một hình vuông và $DB$ là cạnh của nó thì $AD : DB = \sqrt{2} : 1$, mà $\sqrt{2}$ không phải là một phân số. Khi đó không có đoạn nào nằm vừa một số tự nhiên lần trong cả $AD$ lẫn $DB$, và lập luận không có gì để chia. Ta cần một chứng minh đúng với mọi tỉ số. Euclid đã tìm ra một chứng minh như vậy bằng diện tích.

## Diện tích tam giác

Ta viết $\operatorname{area}(ABC)$ cho diện tích của tam giác $ABC$. Từ S7, Chương 7, ta dùng hai sự kiện về diện tích. Diện tích tam giác bằng một nửa tích của đáy và chiều cao, và diện tích của một hình được cắt thành hai mảnh bằng tổng diện tích của hai mảnh. Chương 10 lấy sự kiện thứ hai làm một tiên đề diện tích và chứng minh sự kiện thứ nhất từ các tiên đề. Chứng minh đó không dùng chương này, nên ở đây ta có thể dùng công thức mà không bị lập luận vòng quanh.

Hệ quả thứ nhất so sánh hai tam giác có cùng chiều cao.

::: lemma lem:smr-same-height (Các tam giác có cùng chiều cao)
Nếu hai tam giác $PQR$ và $PQ'R'$ có các đáy $QR$ và $Q'R'$ nằm trên cùng một đường thẳng $\ell$, và $P$ không nằm trên $\ell$, thì
$$ \frac{\operatorname{area}(PQR)}{\operatorname{area}(PQ'R')} = \frac{QR}{Q'R'} . $$
:::

::: proof
Gọi $h$ là khoảng cách từ $P$ đến $\ell$. Đó là chiều cao của cả hai tam giác, nên $\operatorname{area}(PQR) = \tfrac{1}{2} \cdot QR \cdot h$ và $\operatorname{area}(PQ'R') = \tfrac{1}{2} \cdot Q'R' \cdot h$. Chia đẳng thức thứ nhất cho đẳng thức thứ hai, thừa số $\tfrac{1}{2} h$ được giản ước.
:::

Hệ quả thứ hai là điều mà S7 đã minh họa bằng ba tam giác nghiêng: các tam giác có chung một đáy và có đỉnh nằm trên một đường thẳng song song với đáy thì có cùng diện tích. Chiều cao của chúng bằng nhau vì hai đường vuông góc kẻ từ các đỉnh đến đường thẳng chứa đáy và hai đường song song tạo thành một hình chữ nhật, và các cạnh đối của hình chữ nhật thì bằng nhau (@thm:pgm-properties).

## Định lý

::: theorem thm:smr-intercept (Định lý Thales)
Cho tam giác $ABC$, cho $D$ là một điểm của cạnh $AB$ và $E$ là một điểm của cạnh $AC$, khác các đỉnh. Nếu $DE$ song song với $BC$ thì
$$ \frac{AD}{AB} = \frac{AE}{AC} \quad \text{và} \quad \frac{AD}{DB} = \frac{AE}{EC} . $$
:::

::: proof
Xét hai tam giác $ADE$ và $ABE$. Các đáy $AD$ và $AB$ của chúng nằm trên đường thẳng $AB$, và chúng có chung đỉnh $E$, nên @lem:smr-same-height cho
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ABE)} = \frac{AD}{AB} . $$
Tương tự, hai tam giác $ADE$ và $ACD$ có các đáy $AE$ và $AC$ nằm trên đường thẳng $AC$ và có chung đỉnh $D$, nên
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ACD)} = \frac{AE}{AC} . $$
Bây giờ ta chứng minh hai mẫu số bằng nhau. Đoạn thẳng $DE$ cắt tam giác $ABE$ thành hai tam giác $ADE$ và $BDE$, và cắt tam giác $ACD$ thành hai tam giác $ADE$ và $CDE$. Hai tam giác $BDE$ và $CDE$ ở @fig:smr-intercept (b) có chung đáy $DE$, và các đỉnh $B$ và $C$ của chúng nằm trên đường thẳng $BC$, song song với $DE$. Vậy chúng có cùng chiều cao và cùng diện tích. Khi đó
$$ \operatorname{area}(ABE) = \operatorname{area}(ADE) + \operatorname{area}(BDE) = \operatorname{area}(ADE) + \operatorname{area}(CDE) = \operatorname{area}(ACD) . $$
Hai phân số có cùng tử số và cùng mẫu số, nên $AD / AB = AE / AC$.

Với đẳng thức thứ hai, viết $AB = AD + DB$ và $AC = AE + EC$; ở đây ta dùng việc $D$ nằm giữa $A$ và $B$, và $E$ nằm giữa $A$ và $C$. Lấy nghịch đảo hai vế của đẳng thức thứ nhất: $(AD + DB)/AD = (AE + EC)/AE$, tức là $1 + DB/AD = 1 + EC/AE$. Trừ đi 1 rồi lại lấy nghịch đảo.
:::

Không có chỗ nào trong chứng minh này hỏi tỉ số có phải là phân số hay không. Diện tích là các số, và ta chỉ chia một số cho một số khác.

::: remark rem:smr-not-fractions (Các tỉ số không phải là phân số)
Vì sao ta quan tâm đến các tỉ số như $\sqrt{2}$, khi không cây thước nào phân biệt được $\sqrt{2}$ với $1.4142$? Vì định lý là một khẳng định về mọi tam giác, và một chứng minh phải bao quát tất cả chúng. Chứng minh đầu tiên bao quát các tỉ số là phân số. Ta có thể hoàn tất nó bằng một phép kẹp. Nếu $AD : DB$ nằm giữa hai phân số thì $AE : EC$ cũng nằm giữa đúng hai phân số đó. Với các phân số ngày càng gần nhau, hai tỉ số phải bằng nhau. Nhà toán học Hy Lạp Eudoxus đã làm cho ý tưởng này trở nên chặt chẽ, và đó là lý thuyết của Quyển V trong bộ sách của Euclid (@joyce1996v). Chứng minh bằng diện tích giấu phép kẹp bên trong công thức diện tích. Với một tam giác có các cạnh không phải là phân số của một đơn vị, chính công thức $\tfrac{1}{2} \cdot \text{đáy} \cdot \text{chiều cao}$ cũng cần đến số thực, và Chương 10 chứng minh nó từ các tiên đề diện tích.
:::

## Cạnh thứ ba

Định lý nói về hai cạnh mà đường song song cắt. Chính đoạn song song $DE$ cũng có cùng tỉ số đó với cạnh thứ ba.

::: corollary cor:smr-intercept-third (Cạnh thứ ba)
Trong @thm:smr-intercept, ta còn có
$$ \frac{DE}{BC} = \frac{AD}{AB} . $$
:::

::: proof
Qua $E$ vẽ đường thẳng song song với $AB$, cắt $BC$ tại $F$ (@fig:smr-third-ratio). Tứ giác $BDEF$ có hai cặp cạnh đối song song, nên nó là một hình bình hành, và $BF = DE$ theo @thm:pgm-properties. Trong tam giác $CAB$, đường thẳng $EF$ song song với cạnh $AB$, nên @thm:smr-intercept, với $C$ là đỉnh chung, cho $CE / CA = CF / CB$. Lấy 1 trừ đi hai vế: $(CA - CE)/CA = (CB - CF)/CB$, tức là $AE / AC = BF / BC$. Mà $AE / AC = AD / AB$ theo @thm:smr-intercept, và $BF = DE$, nên $DE / BC = AD / AB$.
:::

::: figure fig:smr-third-ratio {fig=s16-smr-third-ratio width=0.49}
Đường thẳng $EF$ song song với $AB$. Khi đó $BDEF$ là một hình bình hành, và $BF = DE$.
:::

::: example ex:smr-intercept-lengths
Ở @fig:smr-intercept (a), cho $AD = 4$ cm, $DB = 6$ cm, $AE = 5$ cm và $BC = 15$ cm. Theo @thm:smr-intercept, $AE / EC = AD / DB = 4/6$, nên $EC = 5 \cdot 6 / 4 = 7.5$ cm. Theo @cor:smr-intercept-third, $DE / 15 = AD / AB = 4 / 10$, nên $DE = 6$ cm.
:::

::: example ex:smr-intercept-equation
Trong tam giác $ABC$ có $DE$ song song với $BC$, các đoạn thẳng là $AD = x$, $DB = 3$, $AE = x + 2$ và $EC = 5$, tính bằng xentimét. Khi đó $x / 3 = (x + 2)/5$, nên $5x = 3x + 6$ và $x = 3$. Kiểm tra: $AD : DB = 3 : 3$ và $AE : EC = 5 : 5$, cả hai đều bằng $1 : 1$. Thật ra $D$ và $E$ là các trung điểm, và $DE$ là đường trung bình ở Chương 5.
:::

::: pitfall pit:smr-wrong-ratio (Tỉ số sai cho cạnh thứ ba)
Với $AD = 4$, $DB = 6$ và $BC = 15$, một lỗi hay gặp là viết $DE / BC = AD / DB$, và được $DE = 10$. Cạnh thứ ba đi với cả cạnh: $DE / BC = AD / AB = 4 / 10$, nên $DE = 6$. Các đoạn $AD$ và $DB$ chỉ lập tỉ số với các đoạn $AE$ và $EC$. Một cách kiểm tra nhanh: $DE$ phải ngắn hơn $BC$, vì tam giác nhỏ nằm bên trong tam giác lớn.
:::

Định lý vẫn đúng khi đường song song cắt các đường thẳng $AB$ và $AC$ ở phía ngoài $B$ và $C$. Khi đó $BC$ là đường song song với cạnh $DE$ của tam giác $ADE$, và ta áp dụng định lý cho tam giác đó. @exr:smr-x-shape xét trường hợp đường song song nằm ở phía bên kia của $A$.

::: check chk:smr-intercept
1. Trong tam giác $ABC$, $DE$ song song với $BC$, với $D$ trên $AB$ và $E$ trên $AC$. Nếu $AD = 2$, $AB = 8$ và $AC = 12$, hãy tìm $AE$ và $EC$.
2. Cũng trong tam giác đó, nếu $BC = 10$, hãy tìm $DE$.
3. Bước nào của chứng minh @thm:smr-intercept dùng việc $DE$ song song với $BC$?
4. Vì sao việc chia $AB$ thành các phần bằng nhau không chứng minh được định lý khi $AD : DB = \sqrt{2} : 1$?
:::
