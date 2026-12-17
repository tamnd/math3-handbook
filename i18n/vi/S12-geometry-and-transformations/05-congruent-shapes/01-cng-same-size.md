---
title: Cùng hình dạng, cùng kích thước
source: content/S12-geometry-and-transformations/05-congruent-shapes/01-cng-same-size.md
source_hash: "535ec78e"
translator: agent
reviewed_by: ""
---

Hai con tem từ cùng một tờ, hai viên gạch từ cùng một hộp, hai chiếc chìa khóa cắt từ cùng một mẫu: mỗi cặp có cùng hình dạng và cùng kích thước. Một bản can của cái này khớp lên cái kia. Trong mục này, ta làm cho ý tưởng này chính xác bằng các phép biến đổi của Chương 4.

## Hai hình bằng nhau

Hãy đặt một bản can của một tam giác $ABC$ lên trang giấy, và dời nó. Bạn có thể trượt nó, xoay nó, hoặc lật nó lại. Trong @fig:cng-onto, một phép quay nửa vòng rồi một phép lật đưa tam giác $ABC$ chồng khít lên tam giác $DEF$.

::: figure fig:cng-onto {fig=s12-cng-onto width=0.85}
Một phép quay nửa vòng tâm $O$ biến tam giác $ABC$ thành tam giác nét đứt. Sau đó một phép lật qua đường thẳng $m$ đặt tam giác nét đứt lên tam giác $DEF$.
:::

::: definition def:cng-congruent (Hai hình bằng nhau)
**Hai hình bằng nhau** là hai hình mà một phép trượt, một phép lật, một phép quay, hoặc nhiều phép như vậy thực hiện nối tiếp nhau, đưa hình thứ nhất chồng khít lên hình thứ hai. Ta viết $F \cong G$ và nói “$F$ bằng $G$”.
:::

Mỗi phép biến đổi giữ nguyên độ dài và góc, theo @prop:mov-basic. Một chuỗi các phép biến đổi cũng vậy: mỗi bước giữ nguyên chúng, nên cả chuỗi cũng giữ nguyên chúng. Một phép biến đổi hoàn tác một chuỗi các phép biến đổi lại là một chuỗi các phép biến đổi, như phần cuối của @sec:mov-what-stays cho thấy. Vì vậy nếu $F \cong G$, thì cũng có $G \cong F$. Và nếu $F \cong G$ và $G \cong H$, thì $F \cong H$: thực hiện chuỗi thứ nhất, rồi chuỗi thứ hai.

Hai hình bằng nhau không phải là cùng một hình. Chúng là hai tập điểm khác nhau ở hai chỗ khác nhau. Vì vậy ta không viết $F = G$. Với các số, chẳng hạn độ dài và số đo góc, ta viết $=$, như trong $AB = DE$. Với các hình, ta viết $\cong$, như trong $F \cong G$. Một đoạn thẳng bằng một đoạn thẳng khác khi và chỉ khi hai đoạn có cùng độ dài, nên với các đoạn thẳng, ta viết các độ dài bằng nhau.

## Các yếu tố tương ứng

Khi các phép biến đổi biến $A$ thành $D$, $B$ thành $E$ và $C$ thành $F$, ta viết
$$
ABC \cong DEF.
$$
Thứ tự của các chữ cái cho biết đỉnh nào đi tới đỉnh nào: chữ thứ nhất tới chữ thứ nhất, chữ thứ hai tới chữ thứ hai, và chữ thứ ba tới chữ thứ ba. Các đỉnh $A$ và $D$ là **các yếu tố tương ứng**. Các cạnh $AB$ và $DE$ cũng vậy, và các góc tại $B$ và tại $E$ cũng vậy.

::: proposition prop:cng-parts (Hai tam giác bằng nhau có các yếu tố tương ứng bằng nhau)
Nếu $ABC \cong DEF$, thì các cạnh tương ứng bằng nhau và các góc tương ứng bằng nhau:
$$
AB = DE, \quad BC = EF, \quad CA = FD, \quad \angle A = \angle D, \quad \angle B = \angle E, \quad \angle C = \angle F.
$$
:::

::: proof
Chuỗi các phép biến đổi biến $A$ thành $D$ và $B$ thành $E$, và nó giữ nguyên độ dài, nên $DE = AB$. Các cạnh khác cũng vậy. Nó cũng giữ nguyên góc, và nó biến góc $BAC$ thành góc $EDF$, nên $\angle A = \angle D$. Các góc khác cũng vậy.
:::

Trong một hình vẽ, ta đánh dấu các cạnh bằng nhau bằng cùng một số gạch, và các góc bằng nhau bằng cùng một số cung. @fig:cng-letters cho thấy hai tam giác bằng nhau với các dấu này.

::: figure fig:cng-letters {fig=s12-cng-letters width=0.75}
Các tam giác $ABC$ và $PQR$ bằng nhau. Một, hai và ba gạch chỉ các cặp cạnh bằng nhau. Một, hai và ba cung chỉ các cặp góc bằng nhau.
:::

::: example ex:cng-letters (Đọc các chữ cái)
Trong @fig:cng-letters, hãy viết hệ thức bằng nhau và các yếu tố bằng nhau.

Bước 1. Góc có một cung ở tại $A$ và tại $P$. Hai cung ở tại $B$ và $Q$, và ba cung ở tại $C$ và $R$.

Bước 2. Vậy hệ thức bằng nhau là $ABC \cong PQR$.

Bước 3. Các cạnh bằng nhau là $AB = PQ$ (một gạch), $BC = QR$ (hai gạch) và $CA = RP$ (ba gạch).
:::

Cùng một hệ thức bằng nhau có thể có những tên khác. $BCA \cong QRP$ nói cùng một điều, vì $B$ vẫn đi tới $Q$, $C$ tới $R$ và $A$ tới $P$. Nhưng $ABC \cong QPR$ là một khẳng định khác, và ở đây nó sai.

::: pitfall pit:cng-order (Các chữ cái sai thứ tự)
Một bạn học sinh thấy hai tam giác bằng nhau $ABC$ và $PQR$ và viết $ABC \cong PQR$ vì các chữ cái theo thứ tự bảng chữ cái. Các chữ cái phải đi theo các phép biến đổi. Hãy tìm các cặp góc bằng nhau trước, hoặc các cặp cạnh bằng nhau, rồi viết các chữ cái theo thứ tự tương ứng.
:::

## Hai hình bằng nhau là một chứng minh cho các yếu tố bằng nhau

Hai hình bằng nhau là một công cụ để chứng minh. Để chứng minh hai đoạn thẳng hoặc hai góc bằng nhau, hãy tìm hai tam giác bằng nhau chứa chúng như các yếu tố tương ứng. Nhưng làm sao ta biết hai tam giác bằng nhau, nếu ta không thể dời chúng? Ta cần những trường hợp chỉ dùng một vài yếu tố của mỗi tam giác. Các mục tiếp theo đưa ra ba trường hợp như vậy.

::: check chk:cng-same-size
1. $KLM \cong XYZ$. Cạnh nào bằng $LM$? Góc nào bằng góc tại $X$?
2. Một phép trượt đưa hình vuông $F$ chồng khít lên hình vuông $G$, và một phép quay đưa $G$ chồng khít lên hình vuông $H$. Có $F \cong H$ không? Vì sao?
3. Hai tam giác có cùng diện tích. Chúng có nhất thiết bằng nhau không?
:::
