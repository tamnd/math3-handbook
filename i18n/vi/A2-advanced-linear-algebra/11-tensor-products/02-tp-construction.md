---
title: Tích tensor
source: content/A2-advanced-linear-algebra/11-tensor-products/02-tp-construction.md
source_hash: "2375812c"
translator: agent
reviewed_by: ""
---

Tích ngoài của mục trước giải bài toán cho $F^m$ và $F^n$, nhưng nó dùng tọa độ. Bây giờ ta phát biểu tính chất mà ta muốn, không dùng cơ sở, rồi xây dựng một không gian có tính chất đó.

::: definition def:tp-tensor-product (Tích tensor)
Cho $V$ và $W$ là các không gian vectơ trên $F$. Một **tích tensor** của $V$ và $W$ là một không gian vectơ $V \otimes W$ cùng với một ánh xạ song tuyến tính $V \times W \to V \otimes W$, viết là $(v, w) \mapsto v \otimes w$, có tính chất sau. Với mọi không gian vectơ $U$ và mọi ánh xạ song tuyến tính $\beta : V \times W \to U$ có đúng một ánh xạ tuyến tính $\tilde\beta : V \otimes W \to U$ với
$$ \tilde\beta(v \otimes w) = \beta(v, w) \quad \text{với mọi } v \in V, \ w \in W. $$ {#eq:tp-universal}
Các phần tử của $V \otimes W$ được gọi là các tensor.
:::

::: lean def:tp-tensor-product
:::

Đây là một tính chất phổ dụng, như với không gian thương ở Chương 2: không gian được mô tả qua các ánh xạ đi ra từ nó. Ánh xạ song tuyến tính $\otimes$ là ánh xạ song tuyến tính tổng quát nhất trên $V \times W$, theo nghĩa mọi ánh xạ song tuyến tính khác đều phân tích qua nó.

::: theorem thm:tp-universal (Tích tensor tồn tại và duy nhất)
Cho $V$ và $W$ là các không gian vectơ trên $F$.

1. Tồn tại một tích tensor của $V$ và $W$.
2. Nếu $(T, \otimes)$ và $(T', \otimes')$ là hai tích tensor của $V$ và $W$, thì có đúng một ánh xạ tuyến tính $\varphi : T \to T'$ với $\varphi(v \otimes w) = v \otimes' w$ với mọi $v$ và $w$, và $\varphi$ là một đẳng cấu.
:::

::: proof
*Tính duy nhất.* Tính chất phổ dụng của $T$, áp dụng cho ánh xạ song tuyến tính $\otimes'$, cho một ánh xạ tuyến tính $\varphi : T \to T'$ với $\varphi(v \otimes w) = v \otimes' w$, và tính chất của $T'$ cho một ánh xạ tuyến tính $\psi$ theo chiều ngược lại. Hợp $\psi \circ \varphi$ và ánh xạ đồng nhất của $T$ đều gửi $v \otimes w$ tới $v \otimes w$, nên theo tính duy nhất trong tính chất phổ dụng của $T$ chúng bằng nhau. @exr:tp-unique yêu cầu bạn hoàn tất lập luận này.

*Sự tồn tại.* Gọi $E$ là không gian vectơ có một vectơ cơ sở $\delta_{(v, w)}$ cho mỗi cặp $(v, w) \in V \times W$. Các phần tử của nó là các tổng hữu hạn $\sum_k c_k \delta_{(v_k, w_k)}$, và hai tổng như vậy chỉ bằng nhau khi chúng có cùng hệ số tại mỗi cặp. Gọi $R$ là không gian con của $E$ sinh bởi mọi vectơ có một trong bốn dạng
$$ \delta_{(v + v', w)} - \delta_{(v, w)} - \delta_{(v', w)}, \quad \delta_{(cv, w)} - c\,\delta_{(v, w)}, \quad \delta_{(v, w + w')} - \delta_{(v, w)} - \delta_{(v, w')}, \quad \delta_{(v, cw)} - c\,\delta_{(v, w)}. $$
Đặt $T = E / R$ (@def:quo-quotient-space) và gọi $v \otimes w$ là lớp của $\delta_{(v, w)}$. Ánh xạ $\otimes$ song tuyến tính vì $R$ chứa bốn hiệu trên: chẳng hạn $(v + v') \otimes w - v \otimes w - v' \otimes w$ là lớp của một phần tử của $R$, nên bằng không.

Cho $\beta : V \times W \to U$ là song tuyến tính. Theo @thm:fld-free-on-basis có đúng một ánh xạ tuyến tính $L : E \to U$ với $L(\delta_{(v, w)}) = \beta(v, w)$. Vì $\beta$ song tuyến tính, $L$ gửi mỗi loại trong bốn loại phần tử sinh của $R$ về không, nên $L$ triệt tiêu trên $R$. Theo tính chất phổ dụng của thương (@thm:quo-universal) có một ánh xạ tuyến tính $\tilde\beta : T \to U$ với $\tilde\beta(v \otimes w) = L(\delta_{(v, w)}) = \beta(v, w)$. Nó là ánh xạ duy nhất như vậy: các vectơ $\delta_{(v, w)}$ sinh ra $E$, nên các lớp $v \otimes w$ của chúng sinh ra $T$, và một ánh xạ tuyến tính được xác định bởi các giá trị của nó trên một tập sinh.
:::

::: lean thm:tp-universal
:::

Nhờ phần duy nhất, ta có thể nói về *tích tensor*, và ta viết $V \otimes W$ cho bất kỳ không gian nào có tính chất đó. Không gian $E$ trong chứng minh là cực kỳ lớn: với $V = W = \mathbb{R}^2$ nó có một vectơ cơ sở cho mỗi cặp điểm của mặt phẳng. Cách xây dựng này chỉ được dùng một lần, để biết rằng không gian đó tồn tại. Từ đó trở đi ta chỉ dùng tính chất phổ dụng và cơ sở của @thm:tp-basis.

Khi trường có vai trò, ta viết $V \otimes_F W$. Điều này xảy ra ở @sec:tp-extension, nơi $\mathbb{C}$ là một không gian vectơ trên $\mathbb{R}$ và trên $\mathbb{C}$, và hai tích tensor khác nhau.

## Tensor thuần

::: definition def:tp-pure-tensor (Tensor thuần)
Một tensor có dạng $v \otimes w$ với $v \in V$ và $w \in W$ là một **tensor thuần**. Các sách khác gọi là tensor đơn hoặc tensor khả phân.
:::

::: lean def:tp-pure-tensor
:::

Vì $\otimes$ song tuyến tính, các tensor thuần tuân theo các quy tắc
$$ (v + v') \otimes w = v \otimes w + v' \otimes w, \qquad v \otimes (w + w') = v \otimes w + v \otimes w', \qquad (cv) \otimes w = c\,(v \otimes w) = v \otimes (cw), $$
và đặc biệt $0 \otimes w = v \otimes 0 = 0$. Phần cuối của chứng minh trên cho thấy các tensor thuần sinh ra $V \otimes W$. Vì một bội của một tensor thuần cũng là tensor thuần, điều này có nghĩa là:

::: proposition prop:tp-sum-of-pure (Mọi tensor là một tổng các tensor thuần)
Mọi phần tử của $V \otimes W$ là một tổng hữu hạn $v_1 \otimes w_1 + \dots + v_r \otimes w_r$ các tensor thuần.
:::

::: proof
Các tensor thuần sinh ra $V \otimes W$, nên mọi tensor là một tổ hợp $\sum_k c_k (v_k \otimes w_k)$, và $c_k(v_k \otimes w_k) = (c_k v_k) \otimes w_k$ là tensor thuần.
:::

::: lean prop:tp-sum-of-pure
:::

::: pitfall pit:tp-not-pure (Không phải tensor nào cũng thuần)
Nói chung một tổng các tensor thuần không phải là tensor thuần. Trong $F^2 \otimes F^2$, tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ không có dạng $v \otimes w$; @sec:tp-bases chứng minh điều này bằng hạng của một ma trận. Một số tổng lại gộp được: $e_1 \otimes e_1 + e_1 \otimes e_2 = e_1 \otimes (e_1 + e_2)$. Một tensor cũng có nhiều cách viết thành tổng các tensor thuần, và không cách nào được ưu tiên hơn.
:::

::: pitfall pit:tp-well-defined (Định nghĩa ánh xạ qua ánh xạ song tuyến tính)
“Ánh xạ tuyến tính với $v \otimes w \mapsto v$” không tồn tại cho $V \otimes W \to V$ khi $W \ne 0$: lấy $w \ne 0$, khi đó $(2v) \otimes w = v \otimes (2w)$, nhưng công thức cho $2v$ ở vế trái và $v$ ở vế phải. Cách an toàn luôn là một. Hãy viết ra một ánh xạ $\beta$ trên các cặp $(v, w)$, kiểm tra rằng $\beta$ song tuyến tính, rồi để tính chất phổ dụng cho ánh xạ tuyến tính $\tilde\beta$ với $\tilde\beta(v \otimes w) = \beta(v, w)$.
:::

Sau đây là cách an toàn đó áp dụng vào ví dụ đơn giản nhất.

::: example ex:tp-f-tensor-v (Tích tensor với trường)
Không gian $F \otimes V$ đẳng cấu với $V$, qua $c \otimes v \mapsto cv$. Ánh xạ $(c, v) \mapsto cv$ từ $F \times V$ vào $V$ là song tuyến tính, nên có một ánh xạ tuyến tính $\mu : F \otimes V \to V$ với $\mu(c \otimes v) = cv$. Theo chiều ngược lại, $\nu(v) = 1 \otimes v$ là tuyến tính, vì $\otimes$ tuyến tính ở vị trí thứ hai. Khi đó $\mu(\nu(v)) = \mu(1 \otimes v) = v$, và $\nu(\mu(c \otimes v)) = 1 \otimes cv = c \otimes v$. Vì các tensor thuần sinh ra $F \otimes V$, $\nu \circ \mu$ là ánh xạ đồng nhất, và $\mu$ là một đẳng cấu với nghịch đảo $\nu$.
:::

::: check chk:tp-construction
1. Hãy viết $(2e_1 + e_2) \otimes (e_1 - e_2)$ thành một tổ hợp của bốn tensor $e_i \otimes e_j$ trong $F^2 \otimes F^2$.
2. $3e_1 \otimes e_2 + 6 e_2 \otimes e_2$ có phải là một tensor thuần không? Nếu có, hãy viết nó dưới dạng $v \otimes w$.
3. Quy tắc nào sau đây định nghĩa một ánh xạ tuyến tính trên $V \otimes V$: “$v \otimes w \mapsto v + w$”, “$v \otimes w \mapsto w \otimes v$”?
:::
