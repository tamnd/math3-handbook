---
title: "Đường cong có mũi nhọn"
source: content/N15-several-complex-variables/08-analytic-sets/01-aset-opening.md
source_hash: "aa5d561f"
translator: agent
reviewed_by: ""
---

Cho $A \subseteq \mathbb{C}^2$ là tập $w^2 = z^3$. Ta biết mọi điểm của tập này. Ánh xạ

$$ F : \mathbb{C} \to A , \qquad F(t) = (t^2, t^3) $$ {#eq:aset-cusp}

là toàn ánh: với $(z, w) \in A$ và $z \ne 0$, đặt $t = w/z$. Khi đó $t^2 = w^2/z^2 = z$ và $t^3 = t \cdot t^2 = w$. Điểm duy nhất có $z = 0$ là $F(0)$. Công thức $t = w/z$ cũng cho thấy $F$ là đơn ánh.

Ánh xạ ngược liên tục. Với $z \ne 0$, ánh xạ ngược là $w/z$, và ở gần $0$ ta có $|t| = |z|^{1/2}$. Vậy với tư cách một không gian tôpô, $A$ là mặt phẳng.

Ánh xạ ngược có chỉnh hình không? Nếu có, thì phải tồn tại một hàm chỉnh hình $g$ ở gần $0 \in \mathbb{C}^2$ với $g(t^2, t^3) = t$ khi $t$ nhỏ. Ta viết $g = \sum g_{ij}z^iw^j$. Khi đó

$$ g(t^2, t^3) = g_{00} + g_{10}t^2 + g_{01}t^3 + g_{20}t^4 + g_{11}t^5 + \cdots . $$ {#eq:aset-cusp-pullback}

Ở đây không có số hạng chứa $t$. Vậy không tồn tại hàm $g$ như thế. Ánh xạ $F$ là một song ánh chỉnh hình, ánh xạ ngược của nó liên tục, nhưng ánh xạ ngược này không phải là hạn chế của một hàm chỉnh hình.

Cùng phép tính đó cho thấy $A$ có một mũi nhọn tại $0$. Giả sử ở gần $0$, $A$ là một đa tạp con phức có số chiều 1 (@def:hsev-submanifold). Theo @prop:hsev-equations, có một hàm chỉnh hình $g$ ở gần $0$ với $g = 0$ trên $A$ và $g'(0) \ne 0$. Nhưng khi đó chuỗi @eq:aset-cusp-pullback bằng $0$. Các hệ số của $t^2$ và $t^3$ trong chuỗi là $g_{10}$ và $g_{01}$, nên cả hai đều bằng $0$, và $g'(0) = 0$. Ta gặp mâu thuẫn. Tại mỗi điểm khác, $A$ là ảnh của $F$ ở gần một điểm có $F'(t) \ne 0$, và tại đó $A$ là một đa tạp con.

Từ ví dụ này có ba câu hỏi.

1. *Điều này có thể xảy ra với một ánh xạ giữa hai tập mở có cùng số chiều không?* Đạo hàm $F'(0)$ bằng $0$, và $F$ là đơn ánh. Trong trường hợp một biến, đạo hàm của một hàm đơn ánh không có không điểm (@prop:argp-univalent-derivative). Trong @sec:aset-hypersurface, ta chứng minh điều này cho các ánh xạ từ một tập mở của $\mathbb{C}^n$ vào $\mathbb{C}^n$.
2. *Ở gần một điểm xấu, một tập không điểm tổng quát trông như thế nào?* Ánh xạ $F$ là một mô tả tốt của $A$. Đối với các không điểm của những hàm ba biến hoặc nhiều hơn, nói chung không có ánh xạ như vậy. Trong @sec:aset-parametrization, ta mô tả một tập không điểm theo cách khác: trên một tập mở của một $\mathbb{C}^d$ nào đó, tập này có hữu hạn tờ.
3. *Ta cần bao nhiêu phương trình?* Một phương trình cho một đường cong trong $\mathbb{C}^2$, và hai phương trình thường cho một đường cong trong $\mathbb{C}^3$. Ảnh của $t \mapsto (t^3, t^4, t^5)$ là một đường cong trong $\mathbb{C}^3$. Ta sẽ thấy rằng không có hai hàm nào sinh ra iđêan gồm mọi hàm bằng $0$ trên đường cong này.

Có một lưu ý về các hình vẽ. Ta chỉ vẽ được các điểm thực của một tập không điểm. @fig:aset-three cho thấy tập $x^2 = y^2z$ ở bên phải. Với $z < 0$, hình vẽ chỉ có một đường thẳng. Tập phức có hai tờ ở đó, $x = iy\sqrt{\lvert z \rvert}$ và $x = -iy\sqrt{\lvert z \rvert}$, và hai tờ này gặp nhau trên đường thẳng ấy.

::: check chk:aset-opening
1. Những lũy thừa $t^m$ nào có dạng $g(t^2, t^3)$ với một hàm $g$ chỉnh hình ở gần $0$? Đưa ra một hàm $g$ cho $t^7$.
2. Có hay không một hàm $g$ chỉnh hình ở gần $0 \in \mathbb{C}^2$ với $g(t^2, t^3) = \sin t - t$?
:::
