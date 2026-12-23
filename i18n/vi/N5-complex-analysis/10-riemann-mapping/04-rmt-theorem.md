---
title: Định lý ánh xạ Riemann
source: content/N5-complex-analysis/10-riemann-mapping/04-rmt-theorem.md
source_hash: "35b00841"
translator: agent
reviewed_by: ""
---

Riemann phát biểu định lý trong luận án năm 1851 của ông và chứng minh nó bằng một lập luận mà về sau người ta phát hiện có một lỗ hổng. Mục này phát biểu định lý, chứng minh phần duy nhất và rút ra các hệ quả. Chứng minh sự tồn tại chiếm mục tiếp theo.

## Phát biểu

::: theorem thm:rmt-riemann-mapping (Định lý ánh xạ Riemann) {lean="none: rests on prop:rmt-extremal and prop:rmt-onto"}
Cho $U \ne \mathbb{C}$ là một miền đơn liên và cho $a \in U$. Khi đó có duy nhất một ánh xạ bảo giác $f$ từ $U$ lên $\mathbb{D}$ với $f(a) = 0$ và $f'(a) > 0$.
:::

Ta gọi @thm:rmt-riemann-mapping là **định lý ánh xạ Riemann**, và gọi $f$ là *ánh xạ Riemann* của $U$ với điểm gốc $a$. Các điều kiện $f(a) = 0$ và $f'(a) > 0$ chuẩn hóa ánh xạ. Không có chúng thì có nhiều ánh xạ hơn: nếu $f$ là một ánh xạ như vậy thì $T \circ f$ cũng vậy với mỗi tự đẳng cấu $T$ của đĩa. Số $f'(a)$ đo xem $U$ lớn đến mức nào khi nhìn từ $a$. Nghịch đảo $1/f'(a)$ của nó là *bán kính bảo giác* của $U$ tại $a$: với đĩa $D(a, R)$ ánh xạ là $(z - a)/R$, và bán kính bảo giác là $R$.

Giả thiết $U \ne \mathbb{C}$ là cần thiết. Một ánh xạ bảo giác $f \colon \mathbb{C} \to \mathbb{D}$ sẽ là một hàm nguyên bị chặn, nên là hằng theo định lý Liouville (@thm:cif-liouville), và một hằng số không phải là đơn ánh.

## Tính duy nhất

::: theorem thm:rmt-uniqueness (Tính duy nhất của ánh xạ chuẩn hóa)
Cho $f_1$ và $f_2$ là các ánh xạ bảo giác từ một miền $U$ lên $\mathbb{D}$ với $f_1(a) = f_2(a) = 0$ và $f_1'(a) > 0$, $f_2'(a) > 0$. Khi đó $f_1 = f_2$.
:::

::: proof
Ánh xạ $T = f_2 \circ f_1^{-1}$ là một ánh xạ bảo giác từ $\mathbb{D}$ lên $\mathbb{D}$ với $T(0) = 0$. Theo @thm:conf-disc-automorphisms nó là một phép quay, $T(w) = e^{i\theta} w$. Theo quy tắc dây chuyền và @prop:conf-inverse,
$$ e^{i\theta} = T'(0) = \frac{f_2'(a)}{f_1'(a)} > 0 , $$
nên $e^{i\theta} = 1$ và $f_2 = T \circ f_1 = f_1$.
:::

::: lean thm:rmt-uniqueness
:::

## Các hệ quả

Định lý phân loại các miền đơn liên. Tương đương bảo giác là một quan hệ tương đương (@def:conf-equivalent, @prop:conf-inverse), và định lý xếp mọi miền đơn liên khác $\mathbb{C}$ vào lớp của $\mathbb{D}$.

::: corollary cor:rmt-two-classes (Hai lớp) {lean="none: rests on thm:rmt-riemann-mapping"}
Hai miền đơn liên bất kỳ khác $\mathbb{C}$ đều tương đương bảo giác. Sai khác một tương đương bảo giác, có đúng hai miền đơn liên, $\mathbb{C}$ và $\mathbb{D}$.
:::

::: proof
Nếu $U$ và $V$ đơn liên và khác $\mathbb{C}$, cho $f$ và $g$ là các ánh xạ bảo giác từ chúng lên $\mathbb{D}$. Khi đó $g^{-1} \circ f$ là một ánh xạ bảo giác từ $U$ lên $V$. Miền $\mathbb{C}$ không tương đương với $\mathbb{D}$ theo định lý Liouville, như ở trên.
:::

Tôpô không nhìn thấy sự khác biệt giữa hai lớp: ánh xạ $z \mapsto \frac{z}{1 + |z|}$ là một phép đồng phôi từ $\mathbb{C}$ lên $\mathbb{D}$. Sự khác biệt mang tính giải tích. Các tự đẳng cấu của một miền đơn liên $U \ne \mathbb{C}$ là các ánh xạ $f^{-1} \circ T \circ f$ với $T$ là một tự đẳng cấu của đĩa, nên chúng tạo thành một nhóm có cùng dạng với mọi miền như vậy (@exr:rmt-automorphisms).

Với nhiều miền, ánh xạ có thể được viết ra tường minh. Chương 9 có biến đổi Cayley cho nửa mặt phẳng trên, hàm mũ cho các dải và các lũy thừa cho các hình quạt. Chúng kết hợp với các ánh xạ $\varphi_a(z) = \frac{z - a}{1 - \bar a z}$ (@prop:conf-phi) để cho các ánh xạ chuẩn hóa.

::: example ex:rmt-slit-disc (Đĩa có vết cắt)
Cho $U = \mathbb{D} \setminus (-1, 0]$, như trong @fig:rmt-opening. Căn bậc hai chính ánh xạ $U$ lên nửa đĩa phải, và $u = i \sqrt z$ biến nó thành nửa đĩa trên $\{ |u| < 1 , \ \operatorname{Im} u > 0 \}$. Ánh xạ Möbius $u \mapsto \frac{1 + u}{1 - u}$ đưa đoạn $(-1, 1)$ thành nửa trục dương và nửa đường tròn trên thành nửa trục ảo dương, nên nó ánh xạ nửa đĩa trên lên góc phần tư thứ nhất. Phép bình phương ánh xạ góc phần tư lên nửa mặt phẳng trên $\mathbb{H}$, và biến đổi Cayley ánh xạ $\mathbb{H}$ lên $\mathbb{D}$. Hợp thành
$$ g(z) = \frac{v - i}{v + i} , \qquad v = \Big( \frac{1 + i\sqrt z}{1 - i\sqrt z} \Big)^2 , $$ {#eq:rmt-slit-disc}
là một ánh xạ bảo giác từ $U$ lên $\mathbb{D}$. Để chuẩn hóa tại $a = 1/2$, đặt $f = e^{i\theta} \varphi_{g(a)} \circ g$, với $\theta$ được chọn để $f'(a) > 0$.
:::

Định lý bao quát cả những miền mà ta không biết công thức nào, chẳng hạn phần trong của một đa giác có nhiều cạnh hoặc của một đường cong có các góc nhọn tại một tập điểm trù mật. Với những miền đó ánh xạ phải được tính, và @sec:rmt-computing chỉ ra một cách.

::: check chk:rmt-theorem
Tìm ánh xạ Riemann của nửa mặt phẳng trên $\mathbb{H}$ với điểm gốc $i$, và bán kính bảo giác của nó tại $i$.
:::
