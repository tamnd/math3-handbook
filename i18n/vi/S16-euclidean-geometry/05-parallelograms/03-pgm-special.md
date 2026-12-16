---
title: Hình chữ nhật, hình thoi và hình vuông
source: content/S16-euclidean-geometry/05-parallelograms/03-pgm-special.md
source_hash: "8ae5f468"
translator: agent
reviewed_by: ""
---

Ta dùng các tên gọi của S7, Chương 3. Một hình chữ nhật là một tứ giác có bốn góc vuông. Một hình thoi là một tứ giác có bốn cạnh bằng nhau. Một hình vuông là một tứ giác có bốn góc vuông và bốn cạnh bằng nhau, nên nó vừa là hình chữ nhật vừa là hình thoi. Trước hết ta kiểm tra rằng các hình này là hình bình hành, để có thể áp dụng @thm:pgm-properties cho chúng.

::: proposition prop:pgm-special-parallelogram (Hình chữ nhật và hình thoi là hình bình hành)
Mọi hình chữ nhật và mọi hình thoi đều là hình bình hành.
:::

::: proof
Cho $ABCD$ là một hình chữ nhật. Hai đường thẳng $AB$ và $DC$ cùng vuông góc với đường thẳng $AD$, nên chúng song song theo @cor:pll-corresponding-parallel. Tương tự, hai đường thẳng $AD$ và $BC$ cùng vuông góc với $AB$, nên chúng song song.

Cho $ABCD$ là một hình thoi, với cả bốn cạnh bằng $s$. Trước hết ta chứng minh rằng $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Giả sử chúng nằm cùng phía. Hai tam giác $ABC$ và $ADC$ có $AB = AD$, $BC = DC$ và cạnh chung $AC$, nên chúng bằng nhau theo trường hợp c.c.c, và $\angle CAB = \angle CAD$. Hai tia $AB$ và $AD$ nằm cùng phía đối với đường thẳng $AC$ và tạo với tia $AC$ cùng một góc. Theo @def:prf-axiom-protractor (b), chúng là cùng một tia. Trên tia này có một điểm cách $A$ một khoảng $s$, theo @def:prf-axiom-ruler, nên $B = D$. Điều này sai, nên $B$ và $D$ nằm ở hai phía khác nhau. Bây giờ chứng minh của @thm:pgm-tests (a) đúng từng chữ: trường hợp c.c.c cho $\triangle ABC \cong \triangle CDA$, và các góc so le trong bằng nhau cho $AB \parallel DC$ và $BC \parallel AD$.
:::

Vậy hình chữ nhật và hình thoi có mọi tính chất của hình bình hành. Mỗi hình còn có một tính chất về hai đường chéo mà một hình bình hành bất kỳ không có, và tính chất đó là một dấu hiệu nhận biết.

::: theorem thm:pgm-rectangle-rhombus (Hai đường chéo của hình chữ nhật, hình thoi và hình vuông)
Cho $ABCD$ là một hình bình hành.

(a) $ABCD$ là hình chữ nhật khi và chỉ khi hai đường chéo của nó bằng nhau: $AC = BD$.

(b) $ABCD$ là hình thoi khi và chỉ khi hai đường chéo của nó vuông góc: $AC \perp BD$.

(c) $ABCD$ là hình thoi khi và chỉ khi đường chéo $AC$ là đường phân giác của góc $\angle A$.

(d) $ABCD$ là hình vuông khi và chỉ khi hai đường chéo của nó bằng nhau và vuông góc.
:::

@fig:pgm-family cho thấy ba trường hợp.

::: figure fig:pgm-family {fig=s16-pgm-family width=0.87}
Hai đường chéo của (a) một hình chữ nhật, bằng nhau; (b) một hình thoi, vuông góc, và mỗi đường là đường phân giác của hai góc; (c) một hình vuông, bằng nhau và vuông góc.
:::

::: proof
Trong mỗi phần, nửa đầu chứng minh tính chất và nửa sau chứng minh dấu hiệu nhận biết.

(a) Cho $ABCD$ là một hình chữ nhật. Hai tam giác $DAB$ và $CBA$ có $DA = CB$ theo @thm:pgm-properties, các góc vuông $\angle DAB = \angle CBA$, và cạnh chung $AB$. Theo trường hợp c.g.c, chúng bằng nhau, nên $DB = CA$. Bây giờ cho $ABCD$ là một hình bình hành với $AC = BD$. Hai tam giác $DAB$ và $CBA$ có $DA = CB$, $AB = BA$ và $DB = CA$, nên theo trường hợp c.c.c chúng bằng nhau, và $\angle DAB = \angle CBA$. Đây là hai góc trong cùng phía tạo bởi hai đường thẳng song song $AD$ và $BC$, nên chúng có tổng bằng $180^\circ$ theo @thm:pll-parallel-alternate. Vậy mỗi góc bằng $90^\circ$. Các góc đối bằng nhau, nên $\angle C = \angle A = 90^\circ$ và $\angle D = \angle B = 90^\circ$, và $ABCD$ là một hình chữ nhật.

(b) Cho hai đường chéo cắt nhau tại $O$, là trung điểm của mỗi đường, theo @thm:pgm-properties. Cho $ABCD$ là một hình thoi. Khi đó $BA = BC$, và $O$ là trung điểm của $AC$. Theo @cor:cgr-isosceles-half, đoạn thẳng $BO$ vuông góc với $AC$. Vậy $BD \perp AC$. Bây giờ cho $ABCD$ là một hình bình hành với $AC \perp BD$. Hai tam giác $AOB$ và $COB$ có $AO = CO$, các góc vuông tại $O$, và cạnh chung $OB$. Theo trường hợp c.g.c, $AB = CB$. Các cạnh đối cũng bằng nhau, nên cả bốn cạnh bằng nhau.

(c) Cho $ABCD$ là một hình thoi. Theo trường hợp c.c.c, $\triangle ABC \cong \triangle ADC$, nên $\angle BAC = \angle DAC$, và $AC$ là đường phân giác của $\angle A$. Bây giờ cho $ABCD$ là một hình bình hành với $\angle BAC = \angle DAC$. Các góc so le trong tạo bởi hai đường thẳng song song cho $\angle DAC = \angle BCA$ và $\angle BAC = \angle DCA$. Vậy $\angle BCA = \angle DAC = \angle BAC = \angle DCA$. Trong hai tam giác $ABC$ và $ADC$, ta có $\angle BAC = \angle DAC$, cạnh chung $AC$, và $\angle BCA = \angle DCA$. Theo trường hợp g.c.g, chúng bằng nhau, nên $AB = AD$. Cùng với các cạnh đối bằng nhau, cả bốn cạnh bằng nhau.

(d) Một hình vuông vừa là hình chữ nhật vừa là hình thoi, nên hai đường chéo của nó bằng nhau theo (a) và vuông góc theo (b). Nếu hai đường chéo của một hình bình hành bằng nhau và vuông góc thì nó là hình chữ nhật theo (a) và là hình thoi theo (b), nên nó là hình vuông.
:::

::: example ex:pgm-carpenter
Một người thợ mộc làm khung cửa. Chị cắt hai cạnh dài bằng nhau và hai cạnh ngắn bằng nhau, rồi ghép chúng lại. Khung là tứ giác lồi, nên nó là hình bình hành theo @thm:pgm-tests (a). Sau đó chị đo hai đường chéo bằng thước dây. Nếu chúng bằng nhau thì khung là hình chữ nhật theo @thm:pgm-rectangle-rhombus (a), và các góc của nó là góc vuông. Một lần đo kiểm tra được cả bốn góc. Bước đầu tiên là quan trọng: định lý nói về hình bình hành, và cái bẫy tiếp theo cho thấy một khung có hai đường chéo bằng nhau mà không phải là hình chữ nhật.
:::

## Các mệnh đề đảo sai

Như trong S7, một hình thang là một tứ giác có ít nhất một cặp cạnh song song. Cho $ABCD$ là một hình thang với $AB \parallel DC$. Nó là một **hình thang cân** khi hai góc của nó ở hai đầu cạnh $AB$ bằng nhau: $\angle A = \angle B$. Mọi hình chữ nhật đều là hình thang cân. Trong @exr:pgm-isosceles-trapezoid, bạn chứng minh rằng một hình thang cân có $AD = BC$ và $AC = BD$.

::: pitfall pit:pgm-false-converses (Những dấu hiệu không phải là dấu hiệu)
Mỗi mệnh đề dưới đây nghe giống một dấu hiệu nhận biết, và mỗi mệnh đề đều sai. @fig:pgm-false đưa ra một phản ví dụ cho mỗi mệnh đề.

1. “Một tứ giác có hai đường chéo bằng nhau là hình chữ nhật.” Một hình thang cân không phải là hình chữ nhật có hai đường chéo bằng nhau.
2. “Một tứ giác có một cặp cạnh song song và cặp cạnh kia bằng nhau là hình bình hành.” Cũng hình thang cân đó có $AB \parallel DC$ và $AD = BC$.
3. “Một tứ giác có hai đường chéo vuông góc là hình thoi.” Một hình cánh diều có các cạnh 2, 2, 4 và 4 có hai đường chéo vuông góc.
4. “Một tứ giác có một đường chéo là đường phân giác của hai góc là hình thoi.” Trong cũng hình cánh diều đó, đường chéo đi qua hai đỉnh nằm giữa các cạnh bằng nhau là đường phân giác của các góc ở cả hai đầu.

Các dấu hiệu đúng trong @thm:pgm-rectangle-rhombus bắt đầu từ một hình bình hành. Trước khi dùng một dấu hiệu như vậy, hãy chứng minh rằng tứ giác là hình bình hành.
:::

::: figure fig:pgm-false {fig=s16-pgm-false width=0.75}
Các phản ví dụ. (a) Một hình thang cân: $AB \parallel DC$, $AD = BC$ và $AC = BD$, nhưng nó không phải là hình bình hành và cũng không phải là hình chữ nhật. (b) Một hình cánh diều: hai đường chéo của nó vuông góc và $KM$ là đường phân giác của các góc tại $K$ và $M$, nhưng nó không phải là hình thoi.
:::

Mệnh đề 2 suýt trùng với @thm:pgm-tests (d). Ở đó, hai cạnh bằng nhau chính là hai cạnh song song. Nếu cặp cạnh bằng nhau và cặp cạnh song song là hai cặp khác nhau thì tứ giác có thể là hình bình hành hoặc hình thang cân.

::: check chk:pgm-special
1. Một hình bình hành có hai đường chéo dài 7 và 7. Đó là loại hình bình hành nào?
2. Hai đường chéo của một tứ giác vuông góc và cắt nhau tại trung điểm của mỗi đường. Đó là loại tứ giác nào, và những kết quả nào chứng tỏ điều đó?
3. Một tứ giác có bốn góc vuông và hai cạnh kề nhau bằng nhau. Nó có phải là hình vuông không?
:::
