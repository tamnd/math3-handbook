---
title: "Điều kiện xích đếm được"
source: content/F10-topos-theory/09-cohen-topos/05-cotp-cardinals.md
source_hash: "0db62886"
translator: agent
reviewed_by: ""
---

Theo @thm:cotp-generic, topos Cohen của $B$ chứa một họ các tập con đôi một khác nhau của $\hat{\mathbb{N}}$ với tập chỉ số $\hat{B}$. Để $\mathsf{ICH}$ không đúng, topos cũng phải thấy rằng họ này là lớn. Một ánh xạ mới có thể làm cho họ trở nên nhỏ: một ánh xạ từ $\hat{\mathbb{N}}$ lên họ đó là đủ. Trong mục này ta chỉ ra rằng một điều kiện chỉ có thể cưỡng bức ít giá trị như vậy. Lý do là một phép đếm các điều kiện đôi một không tương thích.

## Các phản xích là đếm được

Một *phản xích* các điều kiện là một tập các điều kiện đôi một không tương thích. Chẳng hạn, bốn điều kiện có miền xác định $\{(b, 0), (b, 1)\}$ tạo thành một phản xích. Theo phần 2 của @prop:cotp-truth, các điều kiện nằm dưới một phản xích hoạt động độc lập với nhau: một mệnh đề có thể đúng dưới một phần tử của phản xích và không đúng dưới một phần tử khác.

::: lemma lem:cotp-ccc (Các phản xích là đếm được) {lean="none: chương này không có liên kết với Lean"}
Trong tập sắp thứ tự bộ phận Cohen của một tập $B$:

1. Một phản xích hữu hạn mà mỗi phần tử của nó có đúng $n$ vị trí thì có nhiều nhất $2^n$ phần tử.
2. Mỗi phản xích là đếm được.
:::

::: proof
*1.* Gọi $A$ là một phản xích như vậy. Gọi $E$ là hợp của các miền xác định của các phần tử của nó, và đặt $m = \lvert E \rvert$. Khi đó $E$ hữu hạn, vì $A$ hữu hạn và mỗi miền xác định là hữu hạn. Có $2^m$ hàm $t \colon E \to 2$, và mỗi hàm như vậy là một điều kiện. Một phần tử $p$ của $A$ cố định các giá trị của $t$ trên $n$ vị trí của $E$ và để tự do $m - n$ vị trí. Vậy có đúng $2^{m - n}$ hàm trong số các hàm này mở rộng $p$. Không hàm $t$ nào mở rộng hai phần tử của $A$, vì khi đó $t$ sẽ là một mở rộng chung. Vậy
$$ \lvert A \rvert \cdot 2^{m - n} \le 2^m , \qquad \lvert A \rvert \le 2^n . $$

*2.* Gọi $A$ là một phản xích, và với mỗi $n$ gọi $A_n$ là tập các phần tử của $A$ có đúng $n$ vị trí. Mỗi tập con hữu hạn của $A_n$ là một phản xích thuộc loại ở phần 1, nên nó có nhiều nhất $2^n$ phần tử. Vậy $A_n$ hữu hạn. Khi đó $A = \bigcup_{n \in \mathbb{N}} A_n$ là một hợp đếm được các tập hữu hạn, và nó đếm được theo @thm:crd-union-bound.
:::

Một tập sắp thứ tự bộ phận trong đó mỗi phản xích là đếm được thì thỏa mãn *điều kiện xích đếm được*. Tên gọi này đã cũ: điều kiện nói về các phản xích, không phải về các xích. Chứng minh trong các sách lý thuyết tập hợp thường dùng bổ đề hệ $\Delta$, bổ đề này cũng bao gồm các hàm bộ phận hữu hạn với một số đếm được các giá trị. Với các hàm bộ phận hữu hạn có giá trị trong $2$, phép đếm ở trên là đủ. Gói `examples/F10/conditions` tính hai vế của phép đếm.

```go file=examples/F10/conditions/antichain.go region=counting
// Count returns, for the conditions cs, the number m of places in the
// union E of their domains and the sum over cs of the number of functions
// from E to {0, 1} that extend each condition. A condition with k places
// has 2^(m-k) such extensions. If cs is an antichain, no function extends
// two of them, so the sum is at most 2^m.
func Count(cs []Cond) (m int, sum uint64) {
    var E uint64
    for _, p := range cs {
        E |= p.Dom
    }
    m = bits.OnesCount64(E)
    for _, p := range cs {
        sum += 1 << (m - p.Len())
    }
    return m, sum
}
```

::: example ex:cotp-eight (Tám điều kiện và không có điều kiện thứ chín)
Đặt tên ba vị trí là $0, 1, 2$, và lấy tám điều kiện có miền xác định $\{0, 1, 2\}$, mỗi điều kiện ứng với một hàm từ $\{0, 1, 2\}$ vào $2$. Chúng tạo thành một phản xích với $n = 3$, và phần 1 của @lem:cotp-ccc không cho phép thêm phần tử nào có ba vị trí. Thực ra không điều kiện nào, với bất kỳ kích thước nào, có thể gia nhập phản xích đó. Hạn chế của một điều kiện $q$ về $\{0, 1, 2\}$ mở rộng được thành một trong tám hàm, và $q$ tương thích với phần tử đó. Ví dụ trong gói in ra `antichain: true 8` và `places and extensions: 3 8`, tức là phép đếm $8 \cdot 2^0 = 2^3$. Một phép tìm kiếm trên mọi điều kiện có ba vị trí trong số sáu vị trí không tìm thấy phản xích nào có nhiều hơn $8$ phần tử. Với bốn vị trí trong số năm vị trí, nó tìm thấy $16$, lại là $2^n$.
:::

@fig:cotp-counting cho thấy cùng phép đếm với $n = 2$. Cận $2^n$ không phụ thuộc vào số các vị trí. Vậy các điều kiện có $n$ vị trí không bao giờ tạo thành một phản xích vô hạn, kể cả khi có vô hạn vị trí.

::: figure fig:cotp-counting {fig=f10-cotp-counting width=0.8}
Bốn điều kiện, mỗi điều kiện có hai vị trí: $p_1 = \{0 \mapsto 1, 1 \mapsto 1\}$, $p_2 = \{0 \mapsto 1, 1 \mapsto 0\}$, $p_3 = \{0 \mapsto 0, 2 \mapsto 1\}$ và $p_4 = \{0 \mapsto 0, 2 \mapsto 0\}$. Hợp của các miền xác định là $E = \{0, 1, 2\}$. Tám hàm từ $E$ vào $\{0, 1\}$ là các cột gồm ba ô, chia thành bốn cặp. Mỗi cặp mở rộng một điều kiện, các ô của điều kiện đó được vẽ đầy đủ, và ô tự do có màu xám. Vậy $4 \cdot 2 = 2^3$, và cận $2^2 = 4$ đạt được.
:::

## Một điều kiện cưỡng bức ít giá trị

Định lý tiếp theo là cách chương này dùng điều kiện xích đếm được. Nó chặn số các giá trị mà một ánh xạ bộ phận từ $\hat{S}$ có thể nhận trong số các phần tử mà topos giữ khác nhau. Một phần tử toàn cục của một bó $Y$ trên tập sắp thứ tự bộ phận Cohen là một phần tử của $Y(\varnothing)$, vì $\varnothing$ là phần tử lớn nhất.

::: theorem thm:cotp-no-epi (Một điều kiện cưỡng bức ít giá trị) {lean="none: chương này không có liên kết với Lean"}
Trong topos Cohen của một tập $B$, cho $S$ là một tập, $Y$ là một bó và $(y_t)_{t \in T}$ là một họ các phần tử toàn cục của $Y$. Giả sử rằng với mọi $t \neq t'$, không điều kiện nào cưỡng bức $y_t = y_{t'}$. Cho $r$ là một điều kiện, và cho $\psi(x, y)$ là một công thức với $x \colon \hat{S}$ và $y \colon Y$, có thể chứa các phần tử của các bó tại giai đoạn $r$. Giả sử rằng
$$ r \Vdash \forall x \colon \hat{S} \; \forall y, y' \colon Y \; \bigl( \psi(x, y) \wedge \psi(x, y') \Rightarrow y = y' \bigr) . $$
Khi đó tập $T_r$ các $t \in T$ mà $r \Vdash \exists x \colon \hat{S} \; \psi(x, y_t)$ có nhiều nhất $\lvert S \rvert \cdot \aleph_0$ phần tử.
:::

::: proof
Lấy $t \in T_r$. Theo phần 3 của @cor:cotp-constants, có một $q \le r$ cưỡng bức $\psi(\hat{s}, y_t)$ với một $s \in S$ nào đó. Dùng tiên đề chọn, với mỗi $t \in T_r$ ta lấy một điều kiện $q_t$ và một phần tử $s_t$ như vậy. Với $s \in S$, gọi $T_s$ là tập các $t \in T_r$ mà $s_t = s$. Khi đó $T_r = \bigcup_{s \in S} T_s$.

Cố định $s \in S$, và lấy $t \neq t'$ trong $T_s$. Ta khẳng định rằng $q_t$ và $q_{t'}$ không tương thích. Giả sử $u$ là một mở rộng chung. Theo phần 1 của @prop:cotp-truth, $u$ cưỡng bức $\psi(\hat{s}, y_t)$ và $\psi(\hat{s}, y_{t'})$. Theo phần 4 của @prop:cotp-truth áp dụng cho giả thiết tại $u \le r$, điều kiện $u$ cưỡng bức $y_t = y_{t'}$. Điều này trái với giả thiết về họ.

Vậy $t \mapsto q_t$ là đơn ánh trên $T_s$, vì một điều kiện tương thích với chính nó. Ảnh của nó là một phản xích, và phản xích này đếm được theo @lem:cotp-ccc. Vậy mỗi $T_s$ là đếm được, và $\lvert T_r \rvert \le \lvert S \rvert \cdot \aleph_0$ theo @thm:crd-union-bound.
:::

Với một tập vô hạn $S$, cận này là $\lvert S \rvert$ theo @thm:crd-hessenberg. Hai họ thỏa mãn giả thiết về $(y_t)$, và Mục 9.6 dùng cả hai.

1. Các phần tử $j(\hat{A})$ của $P\hat{\mathbb{N}}$ với $A \subseteq \mathbb{N}$, theo phần 5 và phần 6 của @cor:cotp-constants. Ở đây $\lvert T \rvert = 2^{\aleph_0}$.
2. Các tập generic $g(\hat{b})$ với $b \in B$, theo phần 2 của @thm:cotp-generic và phần 5 của @cor:cotp-constants. Ở đây $\lvert T \rvert = \lvert B \rvert$.

Vậy không điều kiện nào cưỡng bức rằng một ánh xạ bộ phận từ $\hat{\mathbb{N}}$ đạt tới mọi $j(\hat{A})$. Nhìn từ bên ngoài, một ánh xạ bộ phận từ $\mathbb{N}$ chỉ đạt tới một số đếm được các tập. Định lý nói rằng topos không thể làm tốt hơn, mặc dù nó có các ánh xạ mới. Trong lý thuyết tập hợp, cùng sự kiện đó nói rằng phép forcing với một tập sắp thứ tự bộ phận thỏa mãn điều kiện xích đếm được thì bảo toàn các bản số.

::: check chk:cotp-cardinals
Khi nào hai điều kiện, mỗi điều kiện có một vị trí, là không tương thích? Tìm phản xích lớn nhất gồm các điều kiện có một vị trí, và so sánh nó với phần 1 của @lem:cotp-ccc.
:::
