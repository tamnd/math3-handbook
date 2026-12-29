---
title: "Cách biến đổi góc"
source: content/G24-olympiad-geometry/02-angle-chasing/05-cyq-method.md
source_hash: "3f728a2a"
translator: agent
reviewed_by: ""
---

Ta tập hợp những thói quen trong các lời giải đã gặp và dùng chúng cho một bài toán nữa.

## Ba thói quen

*Từ điều đã cho đến điều cần tìm và ngược lại.* Hãy viết mỗi giả thiết thành một đẳng thức giữa các góc định hướng. Một góc vuông cho $90^\circ$, một đường tròn cho hai góc bằng nhau, và một đường phân giác cho một phép đối xứng. Hãy viết điều phải chứng minh ở cùng dạng đó: một đường tròn cần hai góc bằng nhau, còn ba điểm thẳng hàng cần một góc $\equiv 0$. Rồi làm từ cả hai đầu cho đến khi hai chuỗi biến đổi gặp nhau.

*Tìm điểm thứ tư.* Một đường tròn đi qua ba điểm của hình chỉ trở thành công cụ khi có điểm thứ tư nằm trên nó. Điểm thứ tư thường gặp là chân của một đường cao, điểm chính giữa của một cung, một ảnh đối xứng của trực tâm, hoặc giao điểm thứ hai của một đường thẳng với một đường tròn.

*Đặt tên cho một điểm giả định.* Giả sử ta phải chứng minh rằng một điểm có hai tính chất. Hãy đặt tên cho điểm có tính chất dễ thấy hơn, rồi chứng minh tính chất kia cho nó. Cuối cùng, hãy kiểm tra những điểm nào có thể trùng nhau, vì chuỗi góc cần các điểm khác nhau.

## Bài 1 năm 2004

::: example ex:cyq-imo2004 (IMO 2004, Bài 1)
Cho $ABC$ là một tam giác nhọn với $\lvert AB \rvert \ne \lvert AC \rvert$. Đường tròn đường kính $BC$ cắt lại các cạnh $AB$ và $AC$ tại $F$ và $E$. Gọi $M$ là trung điểm của $BC$, và cho các tia phân giác của hai góc $\angle BAC$ và $\angle FME$ cắt nhau tại $R$. Chứng minh rằng hai đường tròn $BFR$ và $CER$ có một điểm chung nằm trên cạnh $BC$.
:::

Đây là bài đầu tiên của kỳ thi Olympic tổ chức tại Athens [@djukic2006; @imo2004]. Theo @cor:cir-semicircle, $F$ và $E$ là chân các đường cao kẻ từ $C$ và $B$. Trên hình vẽ, điểm $R$ có vẻ nằm trên đường tròn $AEF$, và hai đường tròn có vẻ cùng đi qua điểm $K$, nơi tia phân giác tại $A$ cắt $BC$. Vì vậy ta đặt tên cho $K$ trước, như một điểm giả định, rồi chứng minh rằng nó nằm trên cả hai đường tròn.

::: proof
*Điểm $R$.* Tam giác nhọn, nên $F$ nằm giữa $A$ và $B$, còn $E$ nằm giữa $A$ và $C$ (@lem:dan-foot). Vậy tia phân giác của $\angle FAE$ là tia phân giác của $\angle BAC$. Các điểm $E$ và $F$ nằm trên đường tròn tâm $M$, nên $\lvert ME \rvert = \lvert MF \rvert$, và đường phân giác của $\angle FME$ là đường trung trực của $EF$ (@prop:iso-apex-line). Các tam giác vuông $ABE$ và $ACF$ cho $\lvert AE \rvert = \lvert AB \rvert \cos A$ và $\lvert AF \rvert = \lvert AC \rvert \cos A$, nên $\lvert AE \rvert \ne \lvert AF \rvert$. Do đó $A$ không nằm trên đường trung trực của $EF$ (@thm:iso-perp-bisector), hai đường phân giác là hai đường thẳng khác nhau, và $R$ là điểm chung duy nhất của chúng. Gọi $L$ là điểm của đường tròn $AEF$ nằm trên đường trung trực của $EF$ và khác phía với $A$ đối với $EF$. Theo @thm:cyq-arc-midpoint cho tam giác $AEF$, $L$ nằm trên tia phân giác tại $A$. Vậy $R = L$, và $R$ là một điểm của đường tròn $AEF$ khác $A$, $E$, $F$.

*Điểm giả định.* Theo @lem:ctr-crossbar, tia phân giác tại $A$ cắt $BC$ tại một điểm $K$ nằm giữa $B$ và $C$. Nếu $R = K$ thì $K$ nằm trên cả hai đường tròn. Nếu không, đường thẳng $RK$ là đường phân giác $AR$. Theo @thm:dan-concyclic trong đường tròn $AEFR$, và theo (1) của @sec:cyq-altitudes,
$$ \begin{aligned} \measuredangle FRK = \measuredangle FRA \equiv \measuredangle FEA = \measuredangle(EF, CA) &\equiv \measuredangle(EF, AB) + \measuredangle(AB, CA) \\ &\equiv \measuredangle(CA, BC) + \measuredangle(AB, CA) \\ &\equiv \measuredangle(AB, BC) = \measuredangle FBK . \end{aligned} $$
Điểm $B$ không nằm trên đường thẳng $FK$, vì nếu không thì đường thẳng này là $AB$ và $K = B$. Điểm $R$ cũng không nằm trên nó, vì nếu không thì $F$ nằm trên đường thẳng $AK$ và $F = A$. Theo @thm:dan-concyclic, $K$ nằm trên đường tròn $BFR$. Theo cùng cách đó, $\measuredangle ERK \equiv \measuredangle(AC, BC) = \measuredangle ECK$, và $K$ nằm trên đường tròn $CER$.
:::

::: check chk:cyq-method
1. Trong lời giải trên, hãy tìm hai chỗ mà chuỗi góc cần các điểm khác nhau.
2. Bạn phải chứng minh rằng một điểm $P$ nằm trên một đường tròn $\omega$. Hãy mô tả một cách bắt đầu với điểm thứ tư và một cách bắt đầu với một điểm giả định.
:::
