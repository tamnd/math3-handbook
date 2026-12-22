---
title: "Dán đồng điều"
source: content/G5-algebraic-topology/07-exact-sequences-excision/01-exc-examples.md
source_hash: "a5feef47"
translator: agent
reviewed_by: ""
---

Chương 6 đã tính đồng điều của một vài không gian từ các đơn hình của chúng. Với các không gian lớn hơn, cách này dài, và với các không gian không cho sẵn đơn hình thì không làm được. Mục này cho thấy một không gian dựng từ các mảnh đơn giản nên nhận đồng điều của nó từ các mảnh như thế nào, và nhắc lại phần đại số cần cho việc đó.

## Mặt cầu từ hai chỏm

Phủ mặt cầu $S^2$ bằng các tập mở $U = \{ z > -\frac{1}{2} \}$ và $V = \{ z < \frac{1}{2} \}$ (@fig:exc-opening). Mỗi tập là một đĩa mở, nên nó co rút được và có đồng điều rút gọn tầm thường (@cor:shom-contractible). Phần giao $U \cap V$ là một dải mở quanh xích đạo. Nó co rút biến dạng lên xích đạo, nên $H_1(U \cap V) \cong \mathbb{Z}$ theo @thm:shom-homotopy-invariance và @thm:shom-hurewicz.

Cho $z$ là một chu trình kỳ dị $2$ chiều của $S^2$, và giả sử mỗi đơn hình của nó nằm trong $U$ hoặc trong $V$. Khi đó $z = u + v$, trong đó $u$ là một xích trong $U$ và $v$ là một xích trong $V$. Từ $\partial z = 0$ ta được $\partial u = -\partial v$. Xích này nằm trong $U$ và trong $V$, nên nó là một chu trình $1$ chiều của dải. Ngược lại, một chu trình $1$ chiều $c$ của dải là biên trong $U$ và trong $V$, vì các tập này có $H_1 = 0$. Nếu $c = \partial u = \partial v$ thì $u - v$ là một chu trình $2$ chiều của $S^2$. Hai bước này là nghịch đảo của nhau sai khác các biên, nên ta kỳ vọng
$$ H_2(S^2) \cong H_1(U \cap V) \cong \mathbb{Z} . $$ {#eq:exc-sphere-guess}

Còn hai lỗ hổng. Một chu trình $2$ chiều không nhất thiết được tạo từ các đơn hình nhỏ, và Mục 7.3 lấp lỗ hổng này bằng cách cắt các đơn hình thành các mảnh nhỏ. Cụm từ “nghịch đảo sai khác các biên” cần một đại số của các dãy khớp, và Mục 7.2 dựng nó. Sau đó Mục 7.4 chứng minh @eq:exc-sphere-guess và cùng kết quả đó cho mọi mặt cầu.

## Dãy khớp của các nhóm abel

Một dãy các đồng cấu nhóm abel
$$ \cdots \to A_{n+1} \xrightarrow{f_{n+1}} A_n \xrightarrow{f_n} A_{n-1} \to \cdots $$
là *khớp* tại $A_n$ nếu $\operatorname{im} f_{n+1} = \ker f_n$. Dãy là khớp nếu nó khớp tại mỗi nhóm có một ánh xạ đi vào và một ánh xạ đi ra. Đây là định nghĩa của A2 cho các ánh xạ tuyến tính (@def:quo-exact-sequence), và cùng lời lẽ đó áp dụng cho các nhóm. Dãy khớp chứa nhiều thông tin dưới một dạng ngắn gọn:

1. $0 \to A \xrightarrow{f} B$ là khớp khi và chỉ khi $f$ là đơn ánh.
2. $A \xrightarrow{g} B \to 0$ là khớp khi và chỉ khi $g$ là toàn ánh.
3. $0 \to A \xrightarrow{f} B \to 0$ là khớp khi và chỉ khi $f$ là một đẳng cấu.
4. Một [[short-exact-sequence|dãy khớp ngắn]] $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ nói rằng $f$ là đơn ánh, $g$ là toàn ánh và $\operatorname{im} f = \ker g$. Vậy $C \cong B / f(A)$, theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism).

Trong một dãy khớp dài, một nhóm nằm giữa hai nhóm không là nhóm không, và một ánh xạ nằm giữa hai nhóm không là một đẳng cấu. Nếu $W \to X \xrightarrow{f} Y \to Z$ là khớp với $W = Z = 0$, thì $f$ là đơn ánh theo ý 1 và là toàn ánh theo ý 2. Hầu hết các phép tính trong chương này dùng quy tắc này.

Một dãy khớp ngắn các nhóm abel không nhất thiết chẻ ra, khác với các dãy không gian vectơ trong A2 (@pit:quo-groups-do-not-split). Dãy
$$ 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0 $$ {#eq:exc-times-two}
là khớp, nhưng $\mathbb{Z}$ không phải là $\mathbb{Z} \oplus \mathbb{Z}/2$, vì $\mathbb{Z}$ không có phần tử cấp $2$. Các nhóm abel là các $\mathbb{Z}$-môđun, và bổ đề chẻ ra của A4 (@thm:modh-split) cho phép kiểm tra. Dãy $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ là một [[split-exact-sequence|dãy khớp chẻ ra]] nếu $g$ có một nghịch đảo phải $g'$, và khi đó $B \cong A \oplus C$. Nếu $C$ là nhóm abel tự do thì một $g'$ như vậy tồn tại. Với mỗi phần tử của một cơ sở của $C$, hãy chọn một nghịch ảnh qua $g$, rồi mở rộng tuyến tính.

Vậy một dãy khớp ngắn kết thúc ở một nhóm abel tự do thì chẻ ra. Chẳng hạn, một dãy khớp $0 \to \mathbb{Z} \to B \to \mathbb{Z} \to 0$ buộc $B \cong \mathbb{Z}^2$.

::: check chk:exc-examples
1. Cho $0 \to \mathbb{Z} \xrightarrow{f} \mathbb{Z} \to B \to 0$ là khớp, với $f(1) = m \ge 1$. $B$ là gì?
2. Cho $0 \to A \to \mathbb{Z}^3 \to \mathbb{Z} \to 0$ là khớp. Hãy chứng minh rằng $A$ là nhóm tự do hạng $2$.
3. Trong lập luận cho @eq:exc-sphere-guess, vì sao $\partial u$ là một chu trình?
:::
