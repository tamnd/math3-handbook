---
title: "Bổ đề tỉ số"
source: content/G24-olympiad-geometry/07-lengths-sines/01-lgt-ratio.md
source_hash: "11515667"
translator: agent
reviewed_by: ""
---

Đường cevian $AD$ chia cạnh $BC$ theo một tỉ số, và nó chia góc tại $A$ thành hai góc. Trong bài toán mở đầu, ta biết các góc và muốn tìm một tỉ số. Bổ đề của mục này nối hai điều đó với nhau, cho mọi điểm $D$ của đường thẳng $BC$.

## Bổ đề

::: lemma lem:lgt-ratio (Bổ đề tỉ số) {lean="none: G24 không viết Lean; chứng minh so sánh hai diện tích"}
Cho tam giác $ABC$, và cho $D$ là một điểm của đường thẳng $BC$ với $D \ne B$ và $D \ne C$. Khi đó
$$ \frac{\lvert BD \rvert}{\lvert DC \rvert} = \frac{\lvert AB \rvert \sin \angle BAD}{\lvert AC \rvert \sin \angle DAC} . $$ {#eq:lgt-ratio}
Điểm $D$ nằm giữa $B$ và $C$ khi và chỉ khi $\angle BAD + \angle DAC = \angle BAC$.
:::

@fig:lgt-ratio cho thấy hai vị trí của $D$.

::: figure fig:lgt-ratio {fig=g24-lgt-ratio width=0.9}
Bổ đề tỉ số. (a) Điểm $D$ nằm bên trong cạnh $BC$, và hai góc tại $A$ có tổng bằng $\angle BAC$. (b) Điểm $D$ nằm trên phần kéo dài của $BC$ về phía $C$, và $\angle BAD = \angle BAC + \angle CAD$. Trong cả hai trường hợp, hai tam giác $ABD$ và $ADC$ có cùng chiều cao $h$ kẻ từ $A$.
:::

::: proof
Hai tam giác $ABD$ và $ADC$ có đáy $BD$ và $DC$ nằm trên đường thẳng $BC$. Chúng có cùng chiều cao $h$, là khoảng cách từ $A$ đến đường thẳng này. Theo @thm:ara-triangle, diện tích của chúng lần lượt là $\tfrac12 h \lvert BD \rvert$ và $\tfrac12 h \lvert DC \rvert$. Theo @prop:law-area, hai diện tích này cũng lần lượt bằng $\tfrac12 \lvert AB \rvert \lvert AD \rvert \sin \angle BAD$ và $\tfrac12 \lvert AD \rvert \lvert AC \rvert \sin \angle DAC$. Chia hai diện tích đầu cho nhau, chia hai diện tích sau cho nhau, rồi rút gọn $\tfrac12 h$ và $\tfrac12 \lvert AD \rvert$.

Nếu $D$ nằm giữa $B$ và $C$ thì tia $AD$ nằm bên trong góc $BAC$, và hai góc có tổng bằng $\angle BAC$. Nếu $D$ nằm trên phần kéo dài về phía $C$ thì tia $AC$ nằm bên trong góc $BAD$, nên $\angle BAD = \angle BAC + \angle CAD > \angle BAC$. Nếu $D$ nằm trên phần kéo dài về phía $B$ thì theo cùng cách đó, $\angle DAC > \angle BAC$.
:::

Cả hai vế của @eq:lgt-ratio đều dương, nên đẳng thức này không cho biết $D$ nằm về phía nào của $B$ hay $C$. Câu cuối của bổ đề cho biết điều đó. Dùng độ dài đại số của Chương 3, ta thấy tỉ số $\overline{BD}/\overline{DC}$ bằng vế phải của @eq:lgt-ratio khi $\angle BAD + \angle DAC = \angle BAC$, và bằng số đối của vế phải trong trường hợp còn lại (@prop:rax-signed-ratio). Ta loại trừ các đỉnh: với $D = C$, vế trái không có nghĩa.

## Đường phân giác và đường trung tuyến

Với đường phân giác, $\angle BAD = \angle DAC$, và bổ đề cho $\lvert BD \rvert / \lvert DC \rvert = \lvert AB \rvert / \lvert AC \rvert$, chính là định lý đường phân giác của S16 (@thm:smr-angle-bisector). Với đường trung tuyến, hai độ dài bằng nhau, và bổ đề cho biết các góc.

::: example ex:lgt-median-angles (Đường trung tuyến chia góc)
Gọi $M$ là trung điểm của $BC$. Chứng minh rằng $\sin \angle BAM / \sin \angle MAC = \lvert AC \rvert / \lvert AB \rvert$.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:lgt-ratio (a), hãy đặt $D = M$. Khi đó vế trái của @eq:lgt-ratio bằng $1$.

::: proof
Theo @lem:lgt-ratio với $D = M$, ta có $1 = \lvert AB \rvert \sin \angle BAM / (\lvert AC \rvert \sin \angle MAC)$. Từ đẳng thức này, ta tính được thương của hai sin.
:::

::: check chk:lgt-ratio
1. Cho tam giác $ABC$ có $\lvert AB \rvert = 6$, $\lvert AC \rvert = 4$, và cho điểm $D$ của cạnh $BC$ với $\angle BAD = 30^\circ$ và $\angle DAC = 90^\circ$. Tìm $\lvert BD \rvert / \lvert DC \rvert$.
2. Cho $\lvert AB \rvert > \lvert AC \rvert$. Đường phân giác ngoài tại $A$ cắt đường thẳng $BC$ tại một điểm $E$ nằm trên phần kéo dài về phía $C$. Dùng bổ đề để tìm $\lvert BE \rvert / \lvert EC \rvert$.
3. Vì sao bổ đề loại trừ trường hợp $D = B$?
:::
