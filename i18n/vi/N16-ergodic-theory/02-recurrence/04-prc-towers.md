---
title: "Các tháp"
source: content/N16-ergodic-theory/02-recurrence/04-prc-towers.md
source_hash: "32963cbb"
translator: agent
reviewed_by: ""
---

Nếu các cột trong @fig:prc-kac có cùng chiều cao $n$, không gian sẽ là một chồng gồm $n$ tầng bằng nhau, và $T$ sẽ đi lên mỗi lần một tầng. Bổ đề Rokhlin cho điều này, sai khác một tập nhỏ.

Một nguyên tử của $\mu$ là một tập $E$ với $\mu(E) > 0$ mà mọi tập con đều có độ đo $0$ hoặc $\mu(E)$. Nếu $\mu$ không có nguyên tử thì có các tập có độ đo dương nhỏ: một tập $E$ với $\mu(E) > 0$ có một tập con $E'$ với $0 < \mu(E') < \mu(E)$. Một trong hai tập $E'$ và $E \setminus E'$ có độ đo không quá một nửa độ đo của $E$, và ta làm tiếp với tập đó.

::: theorem thm:prc-rokhlin (Bổ đề Rokhlin)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ ergodic không có nguyên tử. Cho $n \ge 1$ và $\varepsilon > 0$. Khi đó có một tập $B$ sao cho $B, T^{-1}B, \dots, T^{-(n-1)}B$ đôi một rời nhau và hợp của chúng có độ đo lớn hơn $1 - \varepsilon$. Nếu $T$ khả nghịch thì $B' = T^{-(n-1)}B$ có các ảnh đôi một rời nhau $B', TB', \dots, T^{n-1}B'$ với cùng hợp đó.
:::

Các tập này là các tầng của một **tháp Rokhlin** có chiều cao $n$. Với $T$ khả nghịch, đáy của nó là $B'$. Phần còn lại của không gian là tập sai số.

*Ý tưởng.* Lấy một tập nhỏ $A$. Hầu mọi điểm đi vào $A$ tại một thời điểm nào đó. Ta đưa vào $B$ các điểm mà thời gian còn phải đi là một bội dương của $n$.

::: proof
Vì $\mu$ không có nguyên tử, có một tập $A$ với $0 < \mu(A) < \frac{\varepsilon}{n}$. Cho $E_j$ là tập các điểm đi vào $A$ lần đầu tại thời điểm $j \ge 0$, như trong @eq:prc-entry-sets. Đặt
$$ B = \bigcup_{k \ge 1} E_{kn} . $$

*Các tập rời nhau.* Giả sử $x \in T^{-i}B \cap T^{-i'}B$ với $0 \le i < i' < n$. Khi đó $y = T^i x$ thuộc một $E_{kn}$ nào đó với $k \ge 1$. Cho $s = i' - i$, nên $0 < s < n \le kn$. Khi đó quỹ đạo của $T^s y$ đi vào $A$ lần đầu tại thời điểm $kn - s$. Đây không phải là một bội của $n$, nên $T^s y = T^{i'} x$ không thuộc $B$.

*Chúng phủ gần hết không gian.* Hệ là ergodic và $\mu(A) > 0$, nên hầu mọi $x$ thuộc một $E_j$ nào đó (@thm:mps-ergodic-forms). Nếu $j \ge n$, hãy viết $j = kn + i$ với $k \ge 1$ và $0 \le i < n$. Khi đó $T^i x \in E_{kn} \subseteq B$, nên $x \in T^{-i}B$. Các điểm còn lại có $j < n$. Vì $E_j \subseteq T^{-j}A$, độ đo của chúng không quá $n \mu(A) < \varepsilon$.

Nếu $T$ khả nghịch thì $T^i B' = T^{-(n - 1 - i)}B$, nên các ảnh của $B'$ là chính các tập ấy theo thứ tự ngược lại.
:::

Tính ergodic cho sự đi vào $A$, dù $A$ nhỏ đến đâu. Ánh xạ đồng nhất không có tháp nào có chiều cao $2$. Với hoán vị vòng quanh của ba điểm, một hệ có nguyên tử, một tháp có chiều cao $2$ chỉ phủ được hai điểm. Khi không có ánh xạ ngược, $T^j B'$ chỉ là một tập con của tầng $T^{-(n-1-j)}B$, và có thể không đo được.

Với $T$ khả nghịch, ta cũng có thể cắt các cột của @fig:prc-kac từ dưới lên thành các khối gồm $n$ tầng. Trong mỗi cột có không quá $n - 1$ tầng bị thừa ra. @fig:prc-rokhlin cho thấy điều này với phép quay vàng, $A = [0, 0.1)$ và $n = 6$. Tập sai số lớn, vì $A$ không nhỏ.

::: figure fig:prc-rokhlin {fig=n16-prc-rokhlin width=0.95}
Một tháp có chiều cao $6$ cho phép quay vàng. (a) Các cột trên $A = [0, 0.1)$, cắt thành các khối gồm sáu tầng. Các tầng màu xám bị thừa ra. (b) Các khối đặt cạnh nhau: sáu tầng có độ đo $0.1361$, và tập sai số $E$ có độ đo $0.1836$.
:::

Chương 8 dùng các tháp cho entropy, và Chương 9 dùng chúng để làm cho hai hệ đẳng cấu. @exr:prc-aperiodic chứng minh bổ đề Rokhlin cho mỗi hệ chuẩn mà hầu như không có điểm nào tuần hoàn, dù ergodic hay không.

::: check chk:prc-towers
1. Hãy cho một tháp Rokhlin có chiều cao $2$ cho phép quay theo $\frac14$ trên đường tròn, với tập sai số rỗng. Vì sao định lý không áp dụng được?
2. Vì sao $k = 0$ bị bỏ ra trong định nghĩa của $B$?
:::
