---
title: Tổng các góc của một tam giác
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/04-pll-angle-sum.md
source_hash: "4ba27a4e"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể chứng minh định lý của phần mở đầu. Chứng minh này là chứng minh của S12, Chương 2, nhưng giờ mỗi bước có một lý do từ các tiên đề, và ta có thể thấy Tiên đề 6 xuất hiện ở đâu.

::: theorem thm:pll-angle-sum (Tổng các góc của một tam giác)
Ba góc của một tam giác có tổng bằng $180^\circ$.
:::

@fig:pll-angle-sum cho thấy ý tưởng: một đường thẳng song song với một cạnh, đi qua đỉnh đối diện.

::: figure fig:pll-angle-sum {fig=s16-pll-angle-sum width=0.57}
Đường thẳng $DE$ đi qua $C$ song song với $AB$. Các góc so le trong tại $C$ lặp lại các góc $\alpha$ và $\beta$ của tam giác, và cùng với $\gamma$ chúng lấp đầy góc bẹt tại $C$.
:::

::: proof
Cho $ABC$ là một tam giác có các góc $\alpha$, $\beta$ và $\gamma$ tại $A$, $B$ và $C$. Cho $DE$ là đường thẳng đi qua $C$ song song với $AB$, với $D$ nằm khác phía với $B$ đối với đường thẳng $AC$, và $E$ nằm khác phía với $A$ đối với đường thẳng $BC$ (@fig:pll-angle-sum).

| Khẳng định | Lý do |
| --- | --- |
| 1. Có một đường thẳng $DE$ đi qua $C$ song song với $AB$ | @cor:pll-parallel-exists |
| 2. $\angle DCA = \alpha$ | hai góc so le trong của cát tuyến $AC$ với hai đường thẳng song song $DE$ và $AB$, @thm:pll-parallel-alternate |
| 3. $\angle ECB = \beta$ | hai góc so le trong của cát tuyến $BC$, @thm:pll-parallel-alternate |
| 4. $\angle DCA + \angle ACB + \angle BCE = 180^\circ$ | $D$, $C$, $E$ nằm trên một đường thẳng; phép cộng góc và hai góc kề bù, @def:prf-axiom-protractor |
| 5. $\alpha + \gamma + \beta = 180^\circ$ | 2, 3 và 4 |

Bước 4 dùng sự kiện rằng $A$ và $B$ nằm cùng phía đối với đường thẳng $DE$, vì đoạn thẳng $AB$ không cắt đường thẳng song song $DE$. Vậy các tia $CA$ và $CB$ chia góc bẹt $DCE$ thành ba phần.
:::

Tiên đề 6 chỉ xuất hiện ở bước 2 và bước 3, qua @thm:pll-parallel-alternate. Bước 1 không cần tiên đề mới: đường thẳng song song đã tồn tại theo @cor:pll-parallel-exists.

Hệ quả đầu tiên là khẳng định của S12 về góc ngoài. Hãy so sánh nó với bất đẳng thức của @thm:pll-exterior-inequality: bây giờ ta biết chính xác số đo.

::: corollary cor:pll-exterior-angle (Định lý góc ngoài)
Một góc ngoài của tam giác bằng tổng hai góc trong không kề với nó.
:::

::: proof
Cho $\angle ACD$ là góc ngoài tại $C$ của tam giác $ABC$. Theo @eq:pll-linear-pair, $\angle ACD = 180^\circ - \angle ACB$. Theo @thm:pll-angle-sum, $180^\circ - \angle ACB = \angle A + \angle B$.
:::

@fig:pll-exterior-angle cho thấy một chứng minh thứ hai, không dùng tổng các góc. Đường thẳng $CE$ song song với $BA$ chia góc ngoài thành một bản sao của $\alpha$ (hai góc so le trong) và một bản sao của $\beta$ (hai góc đồng vị).

::: figure fig:pll-exterior-angle {fig=s16-pll-exterior-angle width=0.57}
Đường thẳng $CE$ song song với $BA$. Nó chia góc ngoài $\angle ACD$ thành $\angle ACE = \alpha$, một góc so le trong, và $\angle ECD = \beta$, một góc đồng vị.
:::

Tổng các góc cho ta một danh sách sự kiện mà ta dùng trong mọi chương sau.

::: corollary cor:pll-angle-facts (Các sự kiện suy ra từ tổng các góc)
(a) Hai góc nhọn của một tam giác vuông có tổng bằng $90^\circ$.

(b) Mỗi góc của một tam giác đều bằng $60^\circ$.

(c) Nếu hai góc của một tam giác bằng hai góc của một tam giác khác thì các góc thứ ba cũng bằng nhau.

(d) Trong một tam giác cân có góc $\theta$ xen giữa hai cạnh bằng nhau, mỗi góc ở đáy bằng $90^\circ - \frac{\theta}{2}$.
:::

::: proof
(a) Nếu $\angle C = 90^\circ$ thì $\angle A + \angle B = 180^\circ - 90^\circ = 90^\circ$. (b) Một tam giác đều là tam giác cân với cạnh đáy là cạnh nào cũng được, nên theo @thm:cgr-base-angles cả ba góc bằng nhau. Mỗi góc bằng $180^\circ \div 3 = 60^\circ$. (c) Mỗi góc thứ ba bằng $180^\circ$ trừ tổng hai góc kia, và các tổng này bằng nhau. (d) Hai góc ở đáy bằng nhau theo @thm:cgr-base-angles, nên mỗi góc bằng $\frac{1}{2}(180^\circ - \theta)$.
:::

::: example ex:pll-algebra-angles
Trong một tam giác, các góc là $x + 10^\circ$, $2x$ và $3x - 40^\circ$. Theo @thm:pll-angle-sum, $6x - 30^\circ = 180^\circ$, nên $x = 35^\circ$, và các góc là $45^\circ$, $70^\circ$ và $65^\circ$. Kiểm tra: $45 + 70 + 65 = 180$.
:::

::: example ex:pll-exterior-use
Góc ngoài tại $C$ của tam giác $ABC$ bằng $130^\circ$, và $\angle A = 2\angle B$. Theo @cor:pll-exterior-angle, $\angle A + \angle B = 130^\circ$, nên $3\angle B = 130^\circ$. Khi đó $\angle B = 43\tfrac{1}{3}^\circ$, $\angle A = 86\tfrac{2}{3}^\circ$, và $\angle ACB = 180^\circ - 130^\circ = 50^\circ$.
:::

::: example ex:pll-bisector-angle
Trong tam giác $ABC$, $\angle A = 70^\circ$ và $\angle B = 50^\circ$. Tia phân giác của góc $C$ cắt $AB$ tại $D$. Ta tìm $\angle ADC$. Trước hết $\angle C = 180^\circ - 70^\circ - 50^\circ = 60^\circ$, nên $\angle ACD = 30^\circ$. Trong tam giác $ADC$, $\angle ADC = 180^\circ - 70^\circ - 30^\circ = 80^\circ$. Để kiểm tra, $\angle BDC$ là một góc ngoài của tam giác $ADC$, nên nó bằng $70^\circ + 30^\circ = 100^\circ$, và đúng là $80^\circ + 100^\circ = 180^\circ$.
:::

::: pitfall pit:pll-circular (Một vòng tròn chứng minh)
Đây là một “chứng minh” tổng các góc. “Theo định lý góc ngoài, $\angle ACD = \angle A + \angle B$. Cộng $\angle ACB$ vào hai vế: $180^\circ = \angle A + \angle B + \angle ACB$.” Mỗi bước đều đúng, nhưng định lý góc ngoài đã được chứng minh từ tổng các góc ở @cor:pll-exterior-angle. Vậy chứng minh này dùng chính điều nó phải chứng minh, lỗi của @pit:prf-circular. Nó chỉ là một chứng minh nếu định lý góc ngoài có một chứng minh riêng, như chứng minh trong @fig:pll-exterior-angle. Khi bạn dẫn một định lý, hãy kiểm tra rằng chứng minh của nó không dùng khẳng định mà bạn đang chứng minh.
:::

::: remark rem:pll-sum-and-axiom (Tổng các góc và Tiên đề 6)
Tổng các góc cần Tiên đề 6, và theo một nghĩa nào đó nó chính là Tiên đề 6. Chỉ với Tiên đề 1 đến 5, ta có thể chứng minh rằng tổng các góc của mọi tam giác nhiều nhất là $180^\circ$. Ta cũng có thể chứng minh rằng nếu một tam giác có tổng đúng bằng $180^\circ$ thì mọi tam giác đều vậy, và từ đó suy ra Tiên đề 6. Vì vậy tam giác các đỉnh núi của Gauss ở phần mở đầu là một phép thử công bằng cho tiên đề. @exr:pll-saccheri và @exr:pll-legendre đi những bước đầu tiên của lý thuyết này.
:::

::: check chk:pll-angle-sum
1. Hai góc của một tam giác bằng $38^\circ$ và $57^\circ$. Tìm góc thứ ba và ba góc ngoài.
2. Một tam giác vuông có một góc $24^\circ$. Tìm góc nhọn còn lại.
3. Những bước nào trong chứng minh của @thm:pll-angle-sum dùng Tiên đề 6?
4. Một tam giác cân có thể có góc ở đáy bằng $90^\circ$ không? Hãy nêu hai lý do khác nhau.
:::
