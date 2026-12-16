---
title: "Các đường thẳng đi qua một điểm"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/01-ctr-concurrent.md
source_hash: "83cebf6f"
translator: agent
reviewed_by: ""
---

Hai đường thẳng phân biệt cắt nhau tại nhiều nhất một điểm (@thm:prf-lines-meet-once). Nếu chúng không song song thì chúng cắt nhau tại đúng một điểm. Với ba đường thẳng thì có nhiều trường hợp hơn. Chúng có thể là ba đường song song, hoặc hai đường song song và một đường cắt cả hai. Nếu không có hai đường nào song song thì mỗi cặp cắt nhau, và ba giao điểm có thể là ba điểm khác nhau hoặc là một điểm.

::: definition def:ctr-concurrent (Các đường thẳng đồng quy)
Ba hay nhiều đường thẳng là **đồng quy** nếu có một điểm nằm trên tất cả các đường thẳng đó.
:::

Ba đường thẳng vẽ ngẫu nhiên hầu như không bao giờ đồng quy. Ba giao điểm tạo thành một tam giác nhỏ. Vì vậy, khẳng định rằng ba đường thẳng của một tam giác đồng quy là một khẳng định mạnh, và nó cần được chứng minh.

::: pitfall pit:ctr-drawing (Một hình vẽ có vẻ cho thấy một điểm chung)
Một nét bút chì rộng khoảng 0.3 mm. Ba đường thẳng có thể lệch khỏi một điểm 0.1 mm, và trên giấy chúng vẫn có vẻ đi qua một điểm. Hãy vẽ một tam giác với $AB = 7$ cm, $BC = 8$ cm và $CA = 9$ cm. Đánh dấu trung điểm $D$ của $BC$, trung điểm $E$ của $CA$, và điểm $F$ trên $AB$ với $AF = 3.6$ cm. Các đoạn thẳng $AD$, $BE$ và $CF$ có vẻ đi qua một điểm. Thực ra không phải vậy: chúng tạo thành một tam giác nhỏ với các cạnh ngắn hơn 1 mm. Với $AF = 3.5$ cm thì chúng đi qua một điểm, theo @thm:ctr-centroid. Một hình vẽ gợi ý một định lý. Chỉ có chứng minh mới quyết định được.
:::

## Phương pháp

Mỗi chứng minh trong chương này có cùng một dạng.

::: remark rem:ctr-method (Cách chứng minh ba đường thẳng đồng quy)
Gọi $\ell$, $m$ và $n$ là ba đường thẳng. Trước hết, chỉ ra rằng $\ell$ và $m$ cắt nhau, tại một điểm $P$. Sau đó, chỉ ra rằng $P$ nằm trên $n$. Ở bước thứ hai, hãy dùng một tính chất mô tả các điểm của $n$. Nếu $n$ là một đường trung trực, hãy chỉ ra rằng $P$ cách đều hai đầu mút của đoạn thẳng. Nếu $n$ là một đường phân giác, hãy chỉ ra rằng $P$ cách đều hai cạnh của góc. Khi đó các định lý của Chương 4 cho thấy $P$ nằm trên $n$.
:::

Bước đầu tiên dễ bị quên. Hai đường thẳng trong một hình vẽ có vẻ cắt nhau, nhưng chúng chỉ cắt nhau nếu không song song, và trong một chứng minh điều này cần có lý do. Với các đường thẳng đi qua các đỉnh của một tam giác, ta còn muốn biết rằng chúng cắt nhau bên trong tam giác. Hai bổ đề tiếp theo cho ta điều này. Chúng chỉ dùng các tiên đề của Chương 1, thông qua định lý Pasch (@exr:prf-pasch). Khi đọc lần đầu, bạn có thể chấp nhận chúng và quay lại chứng minh sau.

## Hai bổ đề về các đường thẳng bên trong một tam giác

Bổ đề thứ nhất nói rằng một tia nằm trong một góc cắt mọi đoạn thẳng nối hai cạnh của góc.

::: lemma lem:ctr-crossbar (Một tia nằm trong một góc)
Cho tam giác $ABC$, và $D$ là một điểm nằm trong góc $\angle BAC$. Khi đó tia $AD$ cắt đoạn thẳng $BC$ tại một điểm nằm giữa $B$ và $C$.
:::

::: proof
Theo tiên đề thước thẳng, có một điểm $E$ trên đường thẳng $AC$ sao cho $A$ nằm giữa $C$ và $E$. Đường thẳng $AD$ cắt cạnh $CE$ của tam giác $BCE$ tại $A$. Nó không đi qua $B$, $C$ hay $E$: điểm $D$ không nằm trên các đường thẳng $AB$ và $AC$, nên đường thẳng $AD$ khác cả hai đường thẳng đó. Theo định lý Pasch, đường thẳng $AD$ cắt cạnh $BC$ hoặc cạnh $BE$ tại một điểm $X$.

Giả sử $X$ nằm trên cạnh $BE$. Khi đó $X \ne E$, vì đường thẳng $AD$ chỉ cắt đường thẳng $AC$ tại $A$. Theo @lem:prf-ray-one-side, áp dụng tại $E$ trên đường thẳng $AC$, điểm $X$ nằm cùng phía với $B$ đối với $AC$. Điểm $D$ cũng nằm ở phía đó, nên $X$ nằm trên tia $AD$. Điểm $E$ nằm trên tia đối của tia $AC$, nên theo cùng bổ đề đó tại $A$, nó nằm khác phía với $C$ đối với $AB$. Theo bổ đề tại $B$, điểm $X$ của đoạn thẳng $BE$ cũng nằm ở phía đó. Nhưng tia $AD$ nằm cùng phía với $C$ đối với $AB$. Đây là một mâu thuẫn.

Vậy $X$ nằm trên cạnh $BC$, và $X \ne B, C$. Theo @lem:prf-ray-one-side tại $B$, điểm $X$ nằm cùng phía với $C$ đối với $AB$, và các điểm của tia $AD$ cũng vậy. Các điểm của tia đối nằm ở phía kia. Vậy $X$ nằm trên tia $AD$.
:::

Tia phân giác của góc $B$ của tam giác $ABC$ là một tia nằm trong góc $\angle ABC$. Theo bổ đề, nó cắt cạnh đối diện $AC$ tại một điểm nằm giữa $A$ và $C$. Định lý đường phân giác ở Chương 6 (@thm:smr-angle-bisector) đã dùng sự kiện này mà không chứng minh.

Bổ đề thứ hai nói rằng hai đoạn thẳng nối hai đỉnh với các cạnh đối diện thì cắt nhau (@fig:ctr-cevians).

::: lemma lem:ctr-cevians-cross (Hai đoạn thẳng xuất phát từ hai đỉnh cắt nhau)
Cho tam giác $ABC$, $D$ là một điểm nằm giữa $A$ và $C$, và $E$ là một điểm nằm giữa $A$ và $B$. Khi đó hai đoạn thẳng $BD$ và $CE$ cắt nhau tại một điểm $I$ nằm giữa $B$ và $D$ và nằm giữa $C$ và $E$. Điểm $I$ nằm trong góc $\angle BAC$.
:::

::: figure fig:ctr-cevians {fig=s16-ctr-cevians width=0.49}
$D$ nằm trên cạnh $AC$ và $E$ nằm trên cạnh $AB$. Hai đoạn thẳng $BD$ và $CE$ cắt nhau tại điểm $I$ bên trong tam giác.
:::

::: proof
Đường thẳng $CE$ cắt cạnh $AB$ của tam giác $ABD$ tại $E$. Nó không đi qua $A$ hay $B$, vì nó chỉ cắt đường thẳng $AB$ tại $E$, và không đi qua $D$, vì nó chỉ cắt đường thẳng $AC$ tại $C$. Theo định lý Pasch, nó cắt cạnh $AD$ hoặc cạnh $BD$. Cạnh $AD$ nằm trên đường thẳng $AC$, mà đường thẳng này chỉ cắt đường thẳng $CE$ tại $C$, và $C$ không nằm giữa $A$ và $D$. Vậy đường thẳng $CE$ cắt đoạn thẳng $BD$ tại một điểm $I$ nằm giữa $B$ và $D$.

Lập luận tương tự với tam giác $ACE$ và đường thẳng $BD$ cho một điểm $I'$ nằm giữa $C$ và $E$ trên đường thẳng $BD$. Cả $I$ và $I'$ đều nằm trên hai đường thẳng $BD$ và $CE$, là hai đường thẳng phân biệt. Theo @thm:prf-lines-meet-once, $I = I'$.

Với khẳng định cuối, $D$ nằm cùng phía với $C$ đối với $AB$ (@lem:prf-ray-one-side), và đoạn thẳng $DI$ không cắt đường thẳng $AB$. Vậy $I$ nằm cùng phía với $C$ đối với $AB$. Tương tự, $I$ nằm giữa $C$ và $E$, nên nó nằm cùng phía với $B$ đối với $AC$. Theo @def:prf-angle, $I$ nằm trong góc $\angle BAC$.
:::

::: check chk:ctr-concurrent
1. Cho ba đường thẳng, không có hai đường nào song song. Có thể có bao nhiêu điểm nằm trên hai trong ba đường thẳng đó?
2. Trong @rem:ctr-method, vì sao chỉ cho thấy trên hình vẽ rằng giao điểm $P$ của $\ell$ và $m$ nằm trên $n$ là chưa đủ?
3. Trong tam giác $ABC$, $E$ là trung điểm của $AB$ và $D$ là trung điểm của $AC$. Vì sao hai đoạn thẳng $BD$ và $CE$ cắt nhau?
4. Trong hệ tiên đề của Hilbert, mệnh đề Pasch là một tiên đề. Chương 1 đã chứng minh nó từ tiên đề nào của cuốn sách này?
:::
