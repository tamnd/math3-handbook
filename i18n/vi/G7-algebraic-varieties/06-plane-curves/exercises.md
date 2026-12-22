---
title: "Bài tập"
source: content/G7-algebraic-varieties/06-plane-curves/exercises.md
source_hash: "ac5123f5"
translator: agent
reviewed_by: ""
---


Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:pcrv-folium {level=1}
Tìm bội và các tiếp tuyến của $x^3 + y^3 = 3xy$ tại gốc tọa độ. Đường cong này là gì trong đặc số $3$?
:::

::: exercise exr:pcrv-singular-points {level=1}
Tìm mọi điểm kỳ dị của đường cong xạ ảnh cho bởi $y^2 = x^2(x - 1)$, trong mọi đặc số. Có bao nhiêu tiếp tuyến tại mỗi điểm đó?
:::

::: exercise exr:pcrv-quartics {level=1}
Tìm số chiều của không gian xạ ảnh của mọi đường bậc bốn. Hệ tuyến tính các đường bậc bốn chứa một đường thẳng $L$ cho trước làm một thành phần có số chiều bao nhiêu?
:::

::: exercise exr:pcrv-infinity {level=1}
Tìm các điểm ở vô cực của $y^2 = x^5$, cùng với bội và các tiếp tuyến của chúng.
:::

::: exercise exr:pcrv-one-tangent {level=2}
Cho $\operatorname{char} k \ne 2$, và cho $p$ là một điểm kép của $F$ chỉ có một tiếp tuyến $L$.

1. Chứng tỏ rằng $p$ là một điểm lùi khi và chỉ khi $F|_L \ne 0$ có một không điểm cấp đúng $3$ tại $p$.
2. Tìm một đường bậc bốn bất khả quy có một điểm kép chỉ có một tiếp tuyến và không phải là một điểm lùi.
:::

::: exercise exr:pcrv-product {level=2}
1. Cho $F$ và $G$ là các dạng khác không. Chứng minh rằng $m_p(FG) = m_p(F) + m_p(G)$, và tìm các tiếp tuyến của $FG$ tại $p$.
2. Chứng minh rằng mọi đường cong trơn đều bất khả quy.
:::

::: exercise exr:pcrv-invariant {level=2}
Chứng minh phần thứ ba của @prop:pcrv-invariant.
:::

::: exercise exr:pcrv-hyperflex {level=2}
Cho $\operatorname{char} k = 0$ và cho $F$ là đường cong của $y = x^4$. Tìm mọi điểm uốn. So sánh cấp của $h_F$ và cấp của tiếp tuyến tại gốc tọa độ.
:::

::: exercise exr:pcrv-node-parameter {level=2}
Cho $\operatorname{char} k \ne 2$. Dùng các đường thẳng đi qua điểm nút của $y^2z = x^3 + x^2z$ để tìm một cấu xạ toàn ánh từ $\mathbb{P}^1$ đến đường cong này. Những điểm nào được đạt đến nhiều hơn một lần? Đường cong có bao nhiêu điểm $[a : b : c]$ với $a, b, c \in \mathbb{F}_q$, nếu $q$ lẻ?
:::

::: exercise exr:pcrv-parabola {level=3}
Cho $\operatorname{char} k \ne 2$.

1. Tìm kiểu của gốc tọa độ trên $(y - x^2)^2 = x^5$ và trên $(y - x^2)^2 = x^6$.
2. Tìm một đường bậc bốn có một điểm kiểu $A_6$.
:::

::: exercise exr:pcrv-several {level=3}
Cho $p_1, \dots, p_r$ là các điểm khác nhau và $m_1, \dots, m_r \ge 1$. Chứng minh rằng đối chiều trong @prop:pcrv-conditions bằng $\sum_i \frac{1}{2}m_i(m_i + 1)$ nếu $d \ge m_1 + \cdots + m_r - 1$. Chứng tỏ bằng một ví dụ rằng nói chung không thể làm cho chặn này của $d$ nhỏ hơn.
:::

::: exercise exr:pcrv-hesse {level=3}
Cho $\operatorname{char} k \ne 3$. Chứng tỏ rằng $x^3 + y^3 + z^3 + 3\lambda xyz$ trơn khi và chỉ khi $\lambda^3 \ne -1$. Các đường cong kỳ dị của chùm sinh bởi $x^3 + y^3 + z^3$ và $xyz$ là những đường nào?
:::

::: exercise exr:pcrv-hermitian {level=3}
Cho $\operatorname{char} k = p > 0$ và $F = x^{p + 1} + y^{p + 1} + z^{p + 1}$. Chứng tỏ rằng $F$ trơn và $h_F = 0$. Sau đó chứng tỏ rằng với $p \ge 3$ mọi điểm của $F$ là một điểm uốn.
:::

::: exercise exr:pcrv-fourfold {level=3}
Với $\lambda \in k \setminus \{0, 1\}$ đặt $f_\lambda = xy(x - y)(x - \lambda y)$. Chứng minh rằng với $\lambda$ cho trước có nhiều nhất $24$ giá trị $\mu$ sao cho các gốc tọa độ trên $f_\lambda$ và $f_\mu$ tương đương hình thức. Vậy có vô hạn kiểu điểm bội bốn thường. Vì sao lập luận này không dùng được cho các điểm bội ba?
:::

::: exercise exr:pcrv-bitangents {level=4 source=plucker1839}
Một *tiếp tuyến kép* của một đường bậc bốn trơn $F$ là một đường thẳng $L$ sao cho $F|_L$ là bình phương của một dạng bậc hai. Vậy $L$ tiếp xúc tại hai điểm, hoặc nó có cấp tiếp xúc $4$ tại một điểm. Trong đặc số $0$ mọi đường bậc bốn trơn có đúng $28$ tiếp tuyến kép. Chứng minh điều này cho $x^4 + y^4 + z^4$ nếu $\operatorname{char} k \ne 2, 3$. Có bao nhiêu đường trong số đó chỉ có một tiếp điểm?
:::

::: exercise exr:pcrv-harnack {level=4 source=harnack1876}
Cho $F$ là một dạng bậc $d \ge 3$ với các hệ số thực xác định một đường cong trơn trên $\mathbb{C}$. Chứng minh rằng tập các điểm thực của nó trong $\mathbb{P}^2(\mathbb{R})$ có nhiều nhất $\frac{1}{2}(d - 1)(d - 2) + 1$ thành phần liên thông.

Bạn có thể dùng hai sự kiện từ tôpô. Mỗi thành phần là ảnh của một đường tròn qua một ánh xạ liên tục đơn ánh. Hai đường cong đóng trong $\mathbb{P}^2(\mathbb{R})$ luôn gặp nhau nếu không đường nào nâng được thành một đường cong đóng trên mặt cầu $S^2$. *Gợi ý:* trước hết chứng minh $\sum_p \operatorname{ord}_p(G) \le de$ cho một dạng $G$ bậc $e$ mà $F$ không chia hết. Sau đó chọn $G$ bậc $d - 2$ đi qua nhiều điểm thực.
:::

::: exercise exr:pcrv-compute {level=2 compute=true}
Lấy mọi đa thức monic $f$ bậc $6$ trên $\mathbb{F}_7$. Với mỗi $n$ đếm các cặp gồm một $f$ như vậy và một điểm kép kiểu $A_n$ trên $y^2 = f(x)$ có tọa độ trong $\mathbb{F}_7$. Dùng @alg:pcrv-double-type. Sau đó tìm một công thức cho các số này và chứng minh nó.
:::

::: exercise exr:pcrv-lean {level=2 lean=true}
Chứng minh trong Lean rằng $y^2 - x^3$ bất khả quy trên mọi trường. Ở đây nó là một đa thức theo $y$ với các hệ số trong $k[x]$.

```lean
import Mathlib.Algebra.Polynomial.SpecificDegree

open Polynomial

example {k : Type*} [Field k] :
    Irreducible (X ^ 2 - C (X ^ 3) : k[X][X]) := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao các số hạng thấp nhất của một phương trình cho các tiếp tuyến tại gốc tọa độ, và vì sao không cần giới hạn nào.
- Thảo luận với nhóm của bạn: những đặc điểm nào của một hình thực là đáng tin, và những đặc điểm nào cần đến các điểm phức?
- Dạy lại ý chính bằng lời của bạn: bổ sung thành bình phương với các chuỗi lũy thừa xếp mọi điểm kép vào một danh sách như thế nào?
- Dự án: vẽ các đường cong thực $y^2 = x^3 + ax + b$ cho nhiều cặp $(a, b)$, đánh dấu đường cong $4a^3 + 27b^2 = 0$ trong mặt phẳng $(a, b)$, và mô tả hình dạng thay đổi thế nào khi bạn đi qua đường cong đó. Bản thân đường cong này có loại điểm kỳ dị nào?
