---
title: "Các giới hạn của định lý"
source: content/G9-differential-topology/09-h-cobordism-theorem/08-hcob-limits.md
source_hash: "90f8b41e"
translator: agent
reviewed_by: ""
---

Kết quả @thm:hcob-h-cobordism có hai giả thiết mạnh: các nhóm cơ bản tầm thường, và số chiều ít nhất là $6$. Khi không có chúng thì còn lại điều gì? Mục này thuật lại những gì đã biết. Các định lý lớn trong mục này có các chứng minh dài mà ta không trình bày, và ta nêu tên các nguồn.

## Hai đa tạp h-cobordant với nhau nhưng khác nhau

Các [[lens-space|không gian thấu kính]] $L(7, 1)$ và $L(7, 2)$ đều có nhóm cơ bản $\mathbb{Z}/7$ (@prop:covr-lens). Chúng tương đương đồng luân với nhau, vì $2 \equiv 3^2 \bmod 7$, và chúng không đồng phôi với nhau [@milnor1966].

::: theorem thm:hcob-milnor-lens (Milnor) {lean="none: Mathlib không có không gian thấu kính và không có quan hệ cobordism"}
Các 7-đa tạp đóng $L(7, 1) \times S^4$ và $L(7, 2) \times S^4$ h-cobordant với nhau, và chúng không vi phôi với nhau.
:::

Nguồn là [@milnor1961b]. Vậy một h-cobordism $W$ có số chiều $8$ giữa chúng không phải là hình trụ. Định lý của ta nói gì về nó? Phủ phổ dụng $\widetilde{W}$ là compact, vì nhóm có $7$ phần tử. Phủ này có số chiều $8$. Phép bao hàm $V \to W$ là một tương đương đồng luân, nên phần của $\widetilde{W}$ nằm trên $V$ là phủ phổ dụng $S^3 \times S^4$ của $V$. Điều tương tự đúng với $V'$. Do đó $\widetilde{W}$ là một h-cobordism với các nhóm cơ bản tầm thường, và theo @thm:hcob-h-cobordism,
$$ \widetilde{W} \cong S^3 \times S^4 \times [0, 1] . $$ {#eq:hcob-cover-cylinder}
Vậy $W$ là thương của một hình trụ theo bảy phép đối xứng. Nhưng không có vi phôi nào như trong @eq:hcob-cover-cylinder biến các phép đối xứng này thành các ánh xạ giữ nguyên độ cao $t \in [0, 1]$. Nếu có thì $W$ sẽ là một hình trụ.

## Vật cản

*Có thể để phần này cho lần đọc thứ hai.* Điều gì không còn đúng trong chứng minh khi $\pi = \pi_1(W)$ không tầm thường? Cho $W$ là một h-cobordism từ $V$ đến $V'$, và nâng mọi quai lên phủ phổ dụng $\widetilde{W}$. Trên mỗi quai có các ảnh của một bản nâng dưới tác động của các phần tử $g \in \pi$. Vậy phức xích quai của $\widetilde{W}$ gồm các môđun tự do trên *vành nhóm*
$$ \mathbb{Z}[\pi] = \Bigl\{ \sum_g a_g g \ :\ a_g \in \mathbb{Z}, \text{ hầu hết bằng } 0 \Bigr\} , $$ {#eq:hcob-group-ring}
với một phần tử cơ sở cho mỗi quai của $W$. Các ma trận của phức này có các phần tử trong $\mathbb{Z}[\pi]$, và hệ số của $g$ đếm các điểm mà tại đó mặt cầu dán gặp bản nâng của mặt cầu đai có nhãn $g$.

Các lập luận của @sec:hcob-whitney dùng được cho từng nhãn. Nếu hai điểm có dấu ngược nhau và có *cùng một* $g$ thì vòng đi qua hai điểm đó là tầm thường trong $W$, nên có một đĩa Whitney. Một quai có thể trượt qua ảnh của một quai khác dưới tác động của $g$. Vậy ta có thể cộng $\pm g$ lần một cột vào một cột khác. Ta còn được tự do chọn bản nâng: cách chọn này nhân một cột hoặc một hàng với $\pm g$. Cuối cùng còn lại hai chỉ số, và ma trận $D$ giữa chúng khả nghịch trên $\mathbb{Z}[\pi]$. Các phép biến đổi của ta có đưa nó về ma trận đơn vị không?

Trên $\mathbb{Z}$, câu trả lời là có (@lem:hcob-elementary). Trên $\mathbb{Z}[\pi]$, câu trả lời có thể là không. Vật cản là một phần tử của một nhóm. Hãy lấy mọi ma trận khả nghịch trên $\mathbb{Z}[\pi]$ với mọi cỡ, trong đó $A$ được coi là giống với $\begin{pmatrix} A & 0 \\ 0 & 1 \end{pmatrix}$. Đây là điều mà một cặp quai chuẩn làm với một ma trận. *Nhóm Whitehead* $\operatorname{Wh}(\pi)$ là thương của nhóm này theo nhóm con được sinh bởi các ma trận sơ cấp và các ma trận $1 \times 1$ có dạng $(\pm g)$. Nhóm này giao hoán [@milnor1966]. *Độ xoắn* $\tau(W, V) \in \operatorname{Wh}(\pi)$ của một h-cobordism mà các quai chỉ có hai chỉ số kề nhau là lớp của $D$ hoặc của nghịch đảo của nó, tùy theo tính chẵn lẻ của chỉ số.

::: theorem thm:hcob-s-cobordism (Định lý s-cobordism của Barden, Mazur và Stallings) {lean="none: Mathlib không có nhóm Whitehead và không có phân tích quai"}
Cho $V$ là một đa tạp đóng liên thông có số chiều ít nhất là $5$ với nhóm cơ bản $\pi$.

1. Cho $W$ là một h-cobordism từ $V$ đến $V'$. Có một vi phôi $W \to V \times [0, 1]$ biến mỗi $x \in V$ thành $(x, 0)$ khi và chỉ khi $\tau(W, V) = 0$.
2. Mỗi phần tử của $\operatorname{Wh}(\pi)$ là độ xoắn của một h-cobordism từ $V$.
:::

Về chứng minh, xem [@kervaire1965; @milnor1966]. Với $\pi = 1$, phần 1 là định lý của ta, vì $\operatorname{Wh}(1) = 0$ theo @lem:hcob-elementary. Bây giờ ta xét một nhóm khác $0$.

::: example ex:hcob-unit (Một phần tử khả nghịch không phải là cộng hoặc trừ một phần tử của nhóm)
Cho $\pi = \mathbb{Z}/5$ với phần tử sinh $t$. Trong $\mathbb{Z}[\pi]$, ta có $t^3 = t^{-2}$ và
$$ (t + t^{-1} - 1)(t^2 + t^{-2} - 1) = t^3 + t^{-1} + t + t^{-3} - t - t^{-1} - t^2 - t^{-2} + 1 = 1 . $$ {#eq:hcob-unit}
Vậy $u = (t + t^{-1} - 1)$ là một ma trận $1 \times 1$ khả nghịch. Lớp của nó trong $\operatorname{Wh}(\mathbb{Z}/5)$ khác $0$. Để thấy điều đó, hãy thay $t$ bằng $\zeta = e^{2\pi i/5}$ trong mọi phần tử của một ma trận và lấy giá trị tuyệt đối của định thức. Cách làm này cho một đồng cấu từ các ma trận khả nghịch đến các số thực dương. Các ma trận sơ cấp đi đến $1$, và các ma trận $(\pm t^k)$ cũng vậy. Nhưng $u$ đi đến $|2\cos 72^\circ - 1| \approx 0.382$. Theo phần 2 của @thm:hcob-s-cobordism, có một h-cobordism có số chiều $6$ với độ xoắn này trên mỗi 5-đa tạp đóng liên thông có nhóm $\mathbb{Z}/5$. Nó không phải là hình trụ.
:::

## Các số chiều nhỏ

Bây giờ giả sử mọi nhóm đều tầm thường. Với số chiều $n$ nào của $W$ thì mỗi h-cobordism đơn liên có hai đầu đơn liên là một hình trụ?

| $n = \dim W$ | Có vi phôi với một hình trụ không? | Lý do |
| --- | --- | --- |
| $1$ | có | $W$ là một đoạn |
| $2$ | không có $W$ nào như thế | mỗi 1-đa tạp đóng khác rỗng có một đường tròn |
| $3$ | có | $V \cong S^2$, và giả thuyết Poincaré trong số chiều $3$ [@perelman2002] |
| $4$ | còn mở | $V \cong S^3$, và chưa có chứng minh nào đã qua bình duyệt cho biết mỗi mặt cầu đồng luân có số chiều $4$ có vi phôi với $S^4$ hay không (xem phần ghi chú) |
| $5$ | không | một cặp 4-đa tạp [@donaldson1987] |
| $\geq 6$ | có | @thm:hcob-h-cobordism |

Với $n = 3$, hãy dán một quả cầu vào mỗi đầu của $W$. Kết quả là một 3-đa tạp đóng đơn liên, nên nó là $S^3$. Theo định lý đĩa (@thm:tubn-disc), phần bù của hai đĩa rời nhau trong $S^3$ luôn là cùng một đa tạp sai khác một vi phôi, và $W$ là một hình trụ.

Số chiều $5$ là số chiều đáng ngạc nhiên nhất. Các mức nằm giữa các quai có số chiều $4$. Một đĩa Whitney là một ánh xạ từ một đĩa có số chiều $2$ vào một đa tạp có số chiều $4$. Ở vị trí tổng quát, nó vẫn có các điểm kép cô lập, và @lem:hcob-disc-exists không còn đúng. Có thể bỏ các điểm này đi bằng một cách khác không?

::: theorem thm:hcob-freedman-donaldson (Freedman, Donaldson) {lean="none: Mathlib không có quan hệ cobordism"}
1. Cho $W$ là một h-cobordism đơn liên có số chiều $5$ với hai đầu đơn liên. Khi đó $W$ đồng phôi với $V \times [0, 1]$.
2. Có các 4-đa tạp trơn đóng đơn liên $V$ và $V'$ h-cobordant với nhau và không vi phôi với nhau.
:::

Phần 1 nằm trong [@freedman1982]. Freedman đặt một đĩa mới tại mỗi điểm kép, rồi đặt các đĩa tại các điểm kép của các đĩa mới, và cứ thế không bao giờ dừng. Giới hạn là một đĩa về mặt tôpô, nhưng nó không trơn. Phần 2 nằm trong [@donaldson1987]. Donaldson dùng một phương trình vi phân trên một 4-đa tạp, và các nghiệm của phương trình này nhìn thấy cấu trúc trơn. Gộp lại, hai phần nói rằng $V$ và $V'$ đồng phôi với nhau và không vi phôi với nhau. Vậy trong số chiều $4$, các đa tạp trơn và các đa tạp tôpô khác xa nhau, ngay cả khi các nhóm tầm thường.

::: pitfall pit:hcob-five (Số chiều của cái gì?)
Số $6$ trong định lý là số chiều của cobordism. Các đa tạp $V$ và $V'$ có số chiều ít nhất là $5$. Một câu như “định lý sai trong số chiều $4$” nói về $V$, và có cùng nghĩa với “định lý sai khi $\dim W = 5$”.
:::

::: check chk:hcob-limits
1. Cho $V$ đóng và liên thông với $\dim V \geq 5$, và giả sử $\pi_1(V)$ là một nhóm có $\operatorname{Wh}(\pi_1(V)) = 0$. Bạn biết gì về các h-cobordism từ $V$?
2. Tại sao $\operatorname{Wh}(1) = 0$?
3. Giả sử mỗi mặt cầu đồng luân có số chiều $4$ vi phôi với $S^4$. Hãy chứng tỏ rằng khi đó câu trả lời ở hàng $n = 4$ là “có”.
:::
