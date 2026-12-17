---
title: Hai trường hợp c.g.c và g.c.g
source: content/S12-geometry-and-transformations/05-congruent-shapes/02-cng-sas-asa.md
source_hash: "d9064006"
translator: agent
reviewed_by: ""
---

Trong Chương 3, hai cạnh và góc xen giữa cho một tam giác. Một cạnh và hai góc ở hai đầu của nó cũng vậy. Bây giờ ta chứng minh rằng những yếu tố này xác định một tam giác, sai khác một phép biến đổi.

## Hai cạnh và góc xen giữa

::: theorem thm:cng-sas (Trường hợp c.g.c)
Cho $ABC$ và $DEF$ là các tam giác với
$$
AB = DE, \qquad AC = DF, \qquad \angle A = \angle D.
$$
Khi đó $ABC \cong DEF$.
:::

Tên c.g.c nghĩa là “cạnh, góc, cạnh”: góc nằm xen giữa hai cạnh. Khẳng định của @thm:cng-sas là **trường hợp bằng nhau cạnh góc cạnh**. @fig:cng-sas-proof cho thấy các phép biến đổi của chứng minh.

::: figure fig:cng-sas-proof {fig=s12-cng-sas-proof width=0.85}
Các dấu chỉ các yếu tố đã cho trên $DEF$. (a) Một phép trượt và một phép quay đặt $A$ lên $D$ và $B$ lên $E$, và $C$ đi tới $C'$. (b) Nếu $C'$ ở phía bên kia của $DE$, phép lật qua đường thẳng $DE$ đưa nó tới $F$.
:::

::: proof
Ta dời tam giác $ABC$ theo ba bước.

Bước 1. Có một phép trượt biến $A$ thành $D$: trượt theo hiệu các tọa độ của chúng.

Bước 2. Quay quanh $D$ cho đến khi ảnh của tia $AB$ nằm dọc theo tia $DE$. Ảnh của $B$ nằm trên tia này, và khoảng cách từ nó đến $D$ là $AB$, vì các phép biến đổi giữ nguyên độ dài. Vì $AB = DE$, ảnh của $B$ là $E$.

Bước 3. Gọi $C'$ là ảnh của $C$ lúc này. Nó không nằm trên đường thẳng $DE$, vì $ABC$ là một tam giác. Nếu $C'$ nằm ở phía bên kia của đường thẳng $DE$ so với $F$, hãy lật qua đường thẳng $DE$. Phép lật này để $D$ và $E$ ở nguyên chỗ, và nó đưa $C'$ sang phía của $F$.

Bây giờ $C'$ và $F$ nằm cùng phía đối với đường thẳng $DE$. Góc $EDC'$ bằng góc $A$, vì các phép biến đổi giữ nguyên góc, và $\angle A = \angle D$. Theo sự kiện về thước đo góc của @sec:apl-crossing, chỉ có một tia xuất phát từ $D$ ở phía này của đường thẳng $DE$ tạo với nó góc này. Vậy $C'$ nằm trên tia $DF$. Ngoài ra $DC' = AC = DF$. Vậy $C' = F$.

Các phép biến đổi biến $A$, $B$, $C$ thành $D$, $E$, $F$. Theo @thm:mov-line, chúng biến mỗi cạnh thành cạnh tương ứng. Vậy $ABC \cong DEF$.
:::

Bước 3 là lý do mà trong cuốn sách này, phép lật được tính là một phép biến đổi. Nếu không có phép lật, một tam giác và ảnh đối xứng của nó sẽ có cùng các cạnh và cùng các góc, nhưng chúng sẽ không được coi là bằng nhau. Với phép lật, chứng minh đúng cho cả hai trường hợp. Bản can của một tam giác có thể được lật lại trước khi bạn đặt nó lên tam giác kia.

Chứng minh cũng cho thấy góc xen giữa hai cạnh được dùng ở đâu. Góc xác định tia $DF$, và cạnh thứ hai xác định điểm $F$ trên tia đó. Nếu góc bằng nhau nằm ở một đỉnh khác, nó sẽ không xác định tia $DF$, và chứng minh sẽ không đúng. @sec:cng-sss cho thấy c.c.g thực sự không phải là một trường hợp bằng nhau.

Một tam giác vuông có một góc vuông xen giữa hai cạnh ngắn hơn, hai cạnh góc vuông của nó. Vì vậy trường hợp c.g.c cho một quy tắc ngắn gọn.

::: proposition prop:cng-legs (Hai tam giác vuông có cùng các cạnh góc vuông)
Nếu hai cạnh góc vuông của tam giác vuông này bằng hai cạnh góc vuông của tam giác vuông kia, thì hai tam giác đó bằng nhau.
:::

::: proof
Các góc vuông nằm xen giữa các cạnh góc vuông, và chúng bằng nhau. Vậy hai tam giác có hai cạnh và góc xen giữa bằng nhau, và ta áp dụng được @thm:cng-sas.
:::

@fig:cng-legs cho thấy hai tam giác như vậy trên một lưới. Các cạnh góc vuông của mỗi tam giác là 3 và 2, nên các cạnh dài cũng bằng nhau, dù hai tam giác chỉ theo những hướng khác nhau.

::: figure fig:cng-legs {fig=s12-cng-legs width=0.5}
Hai tam giác vuông có các cạnh góc vuông 3 và 2. Một phép quay một phần tư vòng và một phép trượt đưa tam giác thứ nhất chồng khít lên tam giác thứ hai.
:::

## Một cạnh và hai góc ở hai đầu

::: theorem thm:cng-asa (Trường hợp g.c.g)
Cho $ABC$ và $DEF$ là các tam giác với
$$
AB = DE, \qquad \angle A = \angle D, \qquad \angle B = \angle E.
$$
Khi đó $ABC \cong DEF$.
:::

Tên g.c.g nghĩa là “góc, cạnh, góc”: cạnh nằm xen giữa hai góc. Khẳng định của @thm:cng-asa là **trường hợp bằng nhau góc cạnh góc**.

::: proof
Thực hiện Bước 1 đến Bước 3 của chứng minh @thm:cng-sas. Các bước này chỉ dùng $AB = DE$. Bây giờ $A$ nằm trên $D$, $B$ nằm trên $E$, và $C'$ nằm cùng phía với $F$ đối với đường thẳng $DE$.

Góc $EDC'$ bằng $\angle A$, nên bằng $\angle D$. Theo sự kiện về thước đo góc, $C'$ nằm trên tia $DF$. Tương tự, góc $DEC'$ bằng $\angle B$, nên bằng $\angle E$, và $C'$ nằm trên tia $EF$. Hai tia nằm trên hai đường thẳng khác nhau, và hai đường thẳng khác nhau gặp nhau tại nhiều nhất một điểm. Cả $C'$ và $F$ đều nằm trên cả hai tia, nên $C' = F$, như trong @fig:cng-asa-proof.
:::

::: figure fig:cng-asa-proof {fig=s12-cng-asa-proof width=0.45}
Cạnh xuất phát từ $D$ theo góc của $A$ và cạnh xuất phát từ $E$ theo góc của $B$ chỉ gặp nhau tại $F$. Vậy đỉnh thứ ba của tam giác đã dời phải là $F$.
:::

## Đo đạc bằng hai tam giác bằng nhau

Hai tam giác bằng nhau giúp bạn đo một độ dài mà bạn không thể với tới. Bạn dựng một bản sao bằng nó của một tam giác ở phía bên mình, và bạn đo bản sao đó. @fig:cng-river cho thấy một cách xưa để đo bề rộng của một con sông.

::: figure fig:cng-river {fig=s12-cng-river width=0.5}
Người đo đạc cắm cọc $M$ ở chính giữa $A$ và $C$, và dừng lại tại $D$, nơi $M$ và cái cây $T$ thẳng hàng. Các tam giác $MAT$ và $MCD$ bằng nhau, nên $CD$ là bề rộng của con sông.
:::

::: example ex:cng-river (Bề rộng của một con sông)
Một người đo đạc đứng tại $A$ trên một bờ sông, đối diện với một cái cây $T$ ở bờ bên kia. Người đó đi 40 m dọc theo bờ đến $B$, vuông góc với $AT$, và cắm một cái cọc $M$ ở đó. Sau đó người đó đi tiếp 40 m đến $C$, rẽ một góc vuông ra xa con sông, và đi cho đến khi $M$ và $T$ thẳng hàng. Người đó dừng lại tại $D$ và đo được $CD = 35$ m. Con sông rộng bao nhiêu?

Bước 1. So sánh các tam giác $MAT$ và $MCD$. Các cạnh $MA$ và $MC$ đều bằng 40 m.

Bước 2. Các góc tại $A$ và $C$ là góc vuông. Các góc tại $M$ là hai góc đối đỉnh, nên chúng bằng nhau theo @thm:apl-vertically-opposite.

Bước 3. Theo @thm:cng-asa, $MAT \cong MCD$. Vậy $AT = CD = 35$ m. Con sông rộng 35 m.
:::

::: check chk:cng-sas-asa
1. Trong các tam giác $PQR$ và $XYZ$, $PQ = XY$, $QR = YZ$ và $\angle Q = \angle Y$. Trường hợp nào cho thấy chúng bằng nhau?
2. Hai tam giác vuông có các cạnh góc vuông 5 và 12. Chúng có bằng nhau không? Vì sao?
3. Trong chứng minh của @thm:cng-asa, vì sao hai tia chỉ gặp nhau tại một điểm?
:::
