---
title: "Trạng thái và phép đo"
source: content/D14-computational-complexity/08-quantum/02-bqpc-qubits.md
source_hash: "012f61cc"
translator: agent
reviewed_by: ""
---

Một máy có $m$ bit ở tại một trong $2^m$ vị trí. Một máy lượng tử có một biên độ cho mỗi vị trí đó.

## Trạng thái

::: definition def:bqpc-state (Qubit và trạng thái) {lean="none: các trạng thái là các vectơ đơn vị trong một không gian thực có cơ sở là các từ; Mathlib chưa có trạng thái lượng tử"}
Cho $m \geq 0$. Một *trạng thái của $m$ qubit* là một vectơ
$$ \lvert \psi \rangle = \sum_{x \in \{0, 1\}^m} a_x \lvert x \rangle , \qquad a_x \in \mathbb{R} , \qquad \sum_x a_x^2 = 1 . $$ {#eq:bqpc-state}
Ở đây $2^m$ vectơ $\lvert x \rangle$ là cơ sở chuẩn của không gian $\mathbb{R}^{2^m}$, với một vectơ cơ sở cho mỗi từ $x$. Số $a_x$ là *biên độ* của $x$. Chữ cái thứ $j$ của các từ thuộc về *qubit* thứ $j$.
:::

Vậy một [[quantum-state|**trạng thái lượng tử**]] là một vectơ có độ dài $1$, và một [[qubit|**qubit**]] là một trong $m$ vị trí của các từ. Ký hiệu $\lvert \cdot \rangle$ đánh dấu một vectơ và không có nghĩa nào khác. Trong chương này $\langle x, y \rangle$ vẫn là mã của một cặp từ. Ta viết tích vô hướng của hai trạng thái bằng một dấu chấm: $\lvert \psi \rangle \cdot \lvert \varphi \rangle = \sum_x a_x b_x$.

Một trạng thái của một qubit là $\cos \alpha \, \lvert 0 \rangle + \sin \alpha \, \lvert 1 \rangle$ với một góc $\alpha$ nào đó. Vậy các trạng thái này tạo thành một đường tròn. Vật lý dùng các biên độ phức. Ở cuối chương ta thấy rằng các số thực là đủ.

## Phép đo

*Đo* tất cả các qubit của $\lvert \psi \rangle$ cho kết quả $x$ với xác suất $a_x^2$. Theo @eq:bqpc-state các số này có tổng bằng $1$. Ta thường chỉ nhìn vào một số qubit.

::: definition def:bqpc-measurement (Phép đo một số qubit) {lean="none: Mathlib chưa có phép đo lượng tử"}
Cho $\lvert \psi \rangle$ là một trạng thái của $m$ qubit với các biên độ $a_{uv}$, trong đó $u$ gồm $k$ chữ cái đầu và $v$ gồm các chữ cái còn lại. Một [[quantum-measurement|**phép đo lượng tử**]], hay *phép đo*, $k$ qubit đầu cho kết quả $u \in \{0, 1\}^k$ với xác suất
$$ p(u) = \sum_v a_{uv}^2 . $$
Sau kết quả $u$, trạng thái là $\frac{1}{\sqrt{p(u)}} \sum_v a_{uv} \lvert uv \rangle$. Một kết quả với $p(u) = 0$ không xảy ra, và không có trạng thái nào sau nó. Định nghĩa này cũng áp dụng cho mọi cách chọn $k$ qubit khác.
:::

@fig:bqpc-measure cho thấy quy tắc này với hai qubit. Phép đo chọn một phần của vectơ và kéo dãn phần đó tới độ dài $1$. Nếu ta đo một số qubit trước rồi đo các qubit còn lại, thì mỗi từ $x$ có xác suất $a_x^2$, như khi ta đo tất cả cùng lúc. Thật vậy, $p(u) \cdot a_{uv}^2 / p(u) = a_{uv}^2$ nếu $p(u) > 0$. Nếu $p(u) = 0$, thì mọi $a_{uv}$ đều bằng $0$.

::: figure fig:bqpc-measure {fig=d14-bqpc-measure width=1}
Phép đo qubit thứ nhất của $\frac{1}{\sqrt{10}} (2 \lvert 00 \rangle + \lvert 01 \rangle - \lvert 10 \rangle + 2 \lvert 11 \rangle)$. Các cột là các biên độ. Kết quả chọn ra hai cột, và cả hai được chia cho $\sqrt{p}$.
:::

Các trạng thái $\lvert \psi \rangle$ và $- \lvert \psi \rangle$ có cùng các xác suất với mọi phép đo. Một ánh xạ tuyến tính giữ nguyên dấu chung, nên không bước nào về sau cho thấy sự khác biệt. Dấu của một biên độ riêng lẻ thì khác: ta đã thấy tác dụng của nó trong @ex:bqpc-two-steps.

## Tích và trạng thái vướng víu

Cho $\lvert \psi \rangle$ là một trạng thái của $k$ qubit với các biên độ $a_u$, và $\lvert \varphi \rangle$ là một trạng thái của $l$ qubit khác với các biên độ $b_v$. Nếu hai nhóm không liên quan gì đến nhau, thì cùng nhau chúng ở trong *trạng thái tích*
$$ \lvert \psi \rangle \lvert \varphi \rangle = \sum_{u, v} a_u b_v \lvert uv \rangle . $$ {#eq:bqpc-product}
Độ dài của nó là $1$, vì $\sum_{u,v} a_u^2 b_v^2 = 1$. Với các từ, ta được $\lvert u \rangle \lvert v \rangle = \lvert uv \rangle$. Các kết quả $u$ và $v$ của hai nhóm là độc lập, với các xác suất $a_u^2 b_v^2$. Các tích vô hướng nhân với nhau:
$$ \lvert \psi \rangle \lvert \varphi \rangle \cdot \lvert \psi' \rangle \lvert \varphi' \rangle = \bigl( \lvert \psi \rangle \cdot \lvert \psi' \rangle \bigr) \bigl( \lvert \varphi \rangle \cdot \lvert \varphi' \rangle \bigr) . $$ {#eq:bqpc-product-dot}

Một trạng thái của hai nhóm qubit mà không phải là tích của một trạng thái của nhóm thứ nhất và một trạng thái của nhóm thứ hai là một [[entangled-state|**trạng thái vướng víu**]].

::: example ex:bqpc-entangled (Một trạng thái không phải là tích)
Cho $\lvert \beta \rangle = \frac{1}{\sqrt2} (\lvert 00 \rangle + \lvert 11 \rangle)$. Giả sử nó là một tích với các biên độ $a_0, a_1$ và $b_0, b_1$. Từ $01$ có biên độ $a_0 b_1 = 0$, nên $a_0 = 0$ hoặc $b_1 = 0$. Nhưng khi đó $a_0 b_0 = 0$ hoặc $a_1 b_1 = 0$, trong khi cả hai tích này phải bằng $\frac{1}{\sqrt2}$. Vậy $\lvert \beta \rangle$ là vướng víu.

Một phép đo qubit thứ nhất cho $0$ hoặc $1$ với xác suất $\frac12$. Sau kết quả $0$ trạng thái là $\lvert 00 \rangle$, và sau kết quả $1$ trạng thái là $\lvert 11 \rangle$. Một phép đo qubit thứ hai sau đó luôn cho cùng một bit như phép đo thứ nhất.
:::

## Không có bản sao

Một chương trình sao chép được một biến. Ta tìm một ánh xạ tuyến tính cố định sao chép các trạng thái. Các cổng của mục sau là các ánh xạ tuyến tính giữ nguyên độ dài của mỗi vectơ, và đó là các ánh xạ có ma trận trực giao. Vậy một tích các cổng cũng thuộc loại này. Ánh xạ có thể dùng thêm các qubit khác, bắt đầu ở một trạng thái cố định và có thể kết thúc ở bất kỳ trạng thái nào.

::: proposition prop:bqpc-no-cloning (Không sao chép) {lean="none: Mathlib chưa có trạng thái lượng tử; @exr:bqpc-lean phát biểu một trường hợp cho các ma trận"}
Cho $m \geq 1$ và $r \geq 0$. Cho $U$ là một ánh xạ tuyến tính có ma trận trực giao trên không gian của $2m + r$ qubit, và cho $\lvert e \rangle$ là một trạng thái của $m + r$ qubit. Cho $\lvert \psi \rangle$ và $\lvert \varphi \rangle$ là hai trạng thái của $m$ qubit với
$$ U \, \lvert \psi \rangle \lvert e \rangle = \lvert \psi \rangle \lvert \psi \rangle \lvert g \rangle , \qquad U \, \lvert \varphi \rangle \lvert e \rangle = \lvert \varphi \rangle \lvert \varphi \rangle \lvert h \rangle $$ {#eq:bqpc-clone}
với các trạng thái $\lvert g \rangle$ và $\lvert h \rangle$ nào đó của $r$ qubit. Khi đó $\lvert \psi \rangle = \pm \lvert \varphi \rangle$, hoặc hai trạng thái trực giao với nhau.
:::

Đây là [[no-cloning-theorem|**định lý không sao chép**]] của W. K. Wootters và W. H. Zurek [@wootterszurek1982].

::: proof
Đặt $s = \lvert \psi \rangle \cdot \lvert \varphi \rangle$ và $t = \lvert g \rangle \cdot \lvert h \rangle$. Một ma trận trực giao giữ nguyên các tích vô hướng. Vậy ta lấy tích vô hướng của hai đẳng thức và dùng @eq:bqpc-product-dot ở cả hai vế. Các vế trái cho $s \cdot \lvert e \rangle \cdot \lvert e \rangle = s$, và các vế phải cho $s^2 t$. Nếu $s \neq 0$, thì $s t = 1$. Theo bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz) $|s| \leq 1$ và $|t| \leq 1$, nên $|s| = 1$. Với hai vectơ có độ dài $1$, điều này có nghĩa là $\lvert \psi \rangle = \pm \lvert \varphi \rangle$: với $s = \pm 1$ ta có $\bigl| \lvert \psi \rangle - s \lvert \varphi \rangle \bigr|^2 = 1 - 2 s^2 + s^2 = 0$.
:::

Vậy không có ánh xạ nào như vậy sao chép được cả $\lvert 0 \rangle$ lẫn $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)$. Các trạng thái cơ sở thì sao chép được. Ánh xạ $\lvert a \rangle \lvert b \rangle \mapsto \lvert a \rangle \lvert a \oplus b \rangle$, trong đó $\oplus$ là phép cộng môđun $2$, sao chép $a \in \{0, 1\}$ nếu $b = 0$. Ánh xạ này tuyến tính, nên nó đưa $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle) \lvert 0 \rangle$ tới trạng thái vướng víu $\lvert \beta \rangle$ chứ không tới hai bản sao.

::: check chk:bqpc-qubits
1. Đo qubit thứ hai trong trạng thái của @fig:bqpc-measure. Các xác suất là bao nhiêu, và trạng thái sau kết quả $1$ là gì?
2. Trạng thái $\frac{1}{\sqrt2} (\lvert 00 \rangle - \lvert 01 \rangle)$ có vướng víu không?
3. Trong @eq:bqpc-clone cho $\lvert \psi \rangle$ và $\lvert \varphi \rangle$ là hai trạng thái cơ sở khác nhau. Chứng minh cho biết gì về $t$?
:::
