---
title: Sự bằng nhau
source: content/G2-classical-geometry/01-hilbert-axioms/04-hax-congruence.md
source_hash: "1305f6a3"
translator: agent
reviewed_by: ""
---

Nhóm tiên đề thứ ba có thêm hai quan hệ không định nghĩa: sự bằng nhau của các đoạn thẳng và sự bằng nhau của các góc. Cả hai đều được viết là $\cong$. Ta viết $AB \cong CD$ cho các đoạn thẳng và $\angle ABC \cong \angle DEF$ cho các góc.

::: definition def:hax-congruence (Các tiên đề về sự bằng nhau)
Các tiên đề về sự bằng nhau là sáu phát biểu sau.

- C1: với mỗi đoạn thẳng $AB$ và mỗi tia $r$ có gốc $C$, có đúng một điểm $D \ne C$ trên $r$ với $AB \cong CD$.
- C2: sự bằng nhau của các đoạn thẳng là một quan hệ tương đương.
- C3: nếu $B$ nằm giữa $A$ và $C$, $E$ nằm giữa $D$ và $F$, $AB \cong DE$ và $BC \cong EF$, thì $AC \cong DF$.
- C4: cho $\angle BAC$ là một góc, $r$ là một tia có gốc $D$, và $H$ là một phía của đường thẳng chứa $r$. Khi đó có đúng một tia $s$ có gốc $D$ nằm ở phía $H$ sao cho góc tạo bởi $r$ và $s$ bằng $\angle BAC$.
- C5: sự bằng nhau của các góc là một quan hệ tương đương.
- C6 ([c.g.c]{.idx}): nếu $AB \cong DE$, $AC \cong DF$ và $\angle BAC \cong \angle EDF$, thì cũng có $BC \cong EF$, $\angle ABC \cong \angle DEF$ và $\angle ACB \cong \angle DFE$.
:::

::: lean def:hax-congruence
:::

C1 và C4 nói rằng ta có thể đặt một đoạn thẳng lên một tia và đặt một góc tại một tia, và kết quả là duy nhất. C3 cộng các đoạn thẳng. Hai tam giác $ABC$ và $DEF$ bằng nhau, $ABC \cong DEF$, khi ba cặp cạnh và ba cặp góc của chúng bằng nhau theo thứ tự này. Vậy C6 nói rằng hai cạnh và góc xen giữa chúng xác định một tam giác sai khác sự bằng nhau, như trong @fig:hax-sas.

::: figure fig:hax-sas {fig=g2-hax-sas width=1}
Tiên đề c.g.c. Các ký hiệu cho thấy $AB \cong DE$, $AC \cong DF$ và $\angle BAC \cong \angle EDF$. Khi đó tiên đề cho $BC \cong EF$ và sự bằng nhau của hai cặp góc còn lại.
:::

Euclid chứng minh c.g.c bằng cách dời một tam giác lên tam giác kia. Hilbert lấy nó làm một tiên đề, và @sec:hax-cartesian cho thấy điều này là cần thiết: các tiên đề khác đúng trong một mặt phẳng mà c.g.c không đúng.

::: definition def:hax-hilbert-plane (Mặt phẳng Hilbert)
Một **mặt phẳng Hilbert** là một hình học liên thuộc với một quan hệ nằm giữa và hai quan hệ bằng nhau thỏa mãn các tiên đề I1 đến I3, B1 đến B4 và C1 đến C6.
:::

::: lean def:hax-hilbert-plane
:::

Trong một mặt phẳng Hilbert, nhiều sự kiện của hình học phổ thông cần một chứng minh, và một số chứng minh này dài. Ta dùng các sự kiện sau và dẫn đến [@hartshorne2000, Chapter 2] cho các chứng minh của chúng. Các góc có thể được cộng và so sánh, gần giống như các đoạn thẳng. Góc $\angle \alpha$ nhỏ hơn $\angle BAC$ khi $\angle \alpha \cong \angle BAD$ với một điểm $D$ nằm trong miền trong của $\angle BAC$. Với hai góc, có đúng một góc nhỏ hơn hoặc chúng bằng nhau. Hai góc tạo thành một đường thẳng, như $\angle ABD$ và $\angle DBC$ với $B$ nằm giữa $A$ và $C$, là hai góc bù nhau; các góc bù của các góc bằng nhau thì bằng nhau, và các góc đối đỉnh thì bằng nhau. Một góc vuông là một góc bằng góc bù của nó. Mỗi đoạn thẳng có một trung điểm, và từ mỗi điểm có một đường thẳng vuông góc với một đường thẳng cho trước [@hartshorne2000, Section 10].

## Các trường hợp bằng nhau

::: theorem thm:hax-isosceles (Tam giác cân)
Trong một tam giác $ABC$ với $AB \cong AC$, các góc tại $B$ và $C$ bằng nhau.
:::

::: proof
Áp dụng c.g.c cho tam giác $ABC$ và cùng tam giác đó đọc thành $ACB$. Ta có $AB \cong AC$, $AC \cong AB$, và $\angle BAC$ là cùng một góc với $\angle CAB$. Vậy c.g.c cho $\angle ABC \cong \angle ACB$.
:::

::: lean thm:hax-isosceles
:::

Chứng minh của Euclid cho định lý này, Mệnh đề I.5, cần thêm các đường phụ và nhiều tam giác hơn. Chứng minh ở trên so sánh tam giác với chính nó.

::: theorem thm:hax-asa (g.c.g) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu $\angle BAC \cong \angle EDF$, $AB \cong DE$ và $\angle ABC \cong \angle DEF$, thì các tam giác $ABC$ và $DEF$ bằng nhau.
:::

::: proof
Theo C1, có một điểm $F'$ trên tia từ $D$ qua $F$ với $DF' \cong AC$. Các tam giác $ABC$ và $DEF'$ thỏa mãn c.g.c, vì $\angle EDF'$ chính là góc $\angle EDF$. Vậy $\angle DEF' \cong \angle ABC \cong \angle DEF$. Các điểm $F$ và $F'$ ở cùng phía đối với đường thẳng $DE$, vì chúng nằm trên một tia từ $D$. Theo tính duy nhất trong C4, các tia từ $E$ qua $F$ và qua $F'$ trùng nhau. Vậy $F'$ nằm trên đường thẳng $EF$ và trên đường thẳng $DF$. Các đường thẳng này chỉ gặp nhau tại $F$, nên $F' = F$, và $DF \cong AC$. Bây giờ c.g.c cho phần còn lại.
:::

::: theorem thm:hax-sss (c.c.c) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu $AB \cong DE$, $BC \cong EF$ và $CA \cong FD$, thì các tam giác $ABC$ và $DEF$ bằng nhau.
:::

::: proof
Ở phía của đường thẳng $AB$ không chứa $C$, C4 và C1 cho một điểm $G$ với $\angle BAG \cong \angle EDF$ và $AG \cong DF$. Theo c.g.c, $ABG \cong DEF$, nên $BG \cong EF \cong BC$ và $AG \cong DF \cong AC$. Đoạn thẳng $CG$ gặp đường thẳng $AB$ tại một điểm $H$. Ta xét trường hợp $H$ nằm giữa $A$ và $B$; các trường hợp khác cần cùng các bước với một hiệu của các góc thay cho một tổng [@hartshorne2000, Section 10].

Các tam giác $ACG$ và $BCG$ là tam giác cân, nên @thm:hax-isosceles cho $\angle ACG \cong \angle AGC$ và $\angle BCG \cong \angle BGC$. Điểm $H$ nằm trong miền trong của $\angle ACB$ và của $\angle AGB$, nên các góc này là tổng của các cặp góc bằng nhau, và $\angle ACB \cong \angle AGB$. Theo c.g.c cho các tam giác $ACB$ và $AGB$, ta được $\angle CAB \cong \angle GAB \cong \angle EDF$. Bây giờ c.g.c cho $ABC$ và $DEF$ kết thúc chứng minh.
:::

## Định lý góc ngoài

Cho $ABC$ là một tam giác và cho $D$ là một điểm với $C$ nằm giữa $B$ và $D$. Góc $\angle ACD$ là một góc ngoài của tam giác, và các góc tại $A$ và $B$ là các góc trong không kề với nó.

::: theorem thm:hax-exterior-angle (Định lý góc ngoài) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Một góc ngoài của một tam giác lớn hơn mỗi góc trong không kề với nó.
:::

::: proof
Cho $E$ là trung điểm của $AC$. Theo B2 và C1, có một điểm $F$ với $E$ nằm giữa $B$ và $F$ và $EF \cong BE$. Các góc $\angle AEB$ và $\angle CEF$ là hai góc đối đỉnh, nên c.g.c cho $AEB \cong CEF$, và $\angle BAC \cong \angle ECF$.

Điểm $F$ nằm trong miền trong của $\angle ACD$. Nó ở phía của đường thẳng $AC$ chứa $D$, vì $B$ ở phía kia so với cả hai điểm. Thật vậy, đoạn thẳng $BF$ gặp đường thẳng $AC$ tại $E$, và đoạn thẳng $BD$ gặp nó tại $C$. Nó ở phía của đường thẳng $CD$ chứa $A$, vì các đoạn thẳng $FE$ và $EA$ không gặp đường thẳng đó. Vậy $\angle ACF$, vốn bằng $\angle BAC$, nhỏ hơn $\angle ACD$. Với góc tại $B$, lấy trung điểm của $BC$ và góc đối đỉnh của $\angle ACD$; các bước tương tự được áp dụng.
:::

[Định lý góc ngoài]{.idx} là Mệnh đề I.16 của Euclid, và chứng minh của ông là chứng minh ở trên. Nó không dùng định đề thứ năm. Nó có hai hệ quả mà ta thường dùng.

::: proposition prop:hax-alternate-angles (Các góc so le trong) {lean="none: chứng minh cần định lý góc ngoài, mà thư viện này chưa phát biểu"}
Cho một đường thẳng $t$ gặp các đường thẳng $\ell$ và $m$ tại các điểm phân biệt $P$ và $Q$. Nếu các góc so le trong mà $t$ tạo với $\ell$ và $m$ bằng nhau, thì $\ell \parallel m$. Vậy qua mỗi điểm không nằm trên một đường thẳng, có một đường thẳng song song với nó.
:::

::: proof
Nếu $\ell$ và $m$ gặp nhau tại một điểm $R$, thì $PQR$ là một tam giác trong đó một trong hai góc so le trong là một góc ngoài và góc kia là một góc trong không kề với nó. Chúng bằng nhau, và điều này mâu thuẫn với @thm:hax-exterior-angle. Với khẳng định thứ hai, cho $P$ nằm ngoài $\ell$ và $Q$ là một điểm của $\ell$. Theo C4, ta có thể chép tại $P$, ở phía kia của đường thẳng $PQ$, góc mà $\ell$ tạo với $PQ$, và đường thẳng mới song song với $\ell$.
:::

::: proposition prop:hax-two-angles (Hai góc của một tam giác) {lean="none: chứng minh cần định lý góc ngoài, mà thư viện này chưa phát biểu"}
Mỗi góc của một tam giác nhỏ hơn góc bù của mỗi góc khác. Nói riêng, một tam giác có nhiều nhất một góc vuông.
:::

::: proof
Góc bù của góc tại $C$ là góc ngoài tại $C$. Áp dụng @thm:hax-exterior-angle. Một góc vuông là góc bù của chính nó, nên một góc vuông thứ hai sẽ nhỏ hơn một góc vuông.
:::

::: check chk:hax-congruence
1. Tiên đề nào cho điểm $D$ trên một tia với $CD \cong AB$? Nó nói gì về số các điểm như vậy?
2. Trong một tam giác $ABC$ với $AB \cong AC$, cho $M$ là trung điểm của $BC$. Chứng minh rằng $ABM \cong ACM$.
3. Dùng @thm:hax-exterior-angle để chứng tỏ rằng trong một tam giác $ABC$ có góc vuông tại $C$, góc tại $A$ nhỏ hơn một góc vuông.
:::
