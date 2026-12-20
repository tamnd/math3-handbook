---
title: Các tích hoạt động giống phép nhân
source: content/F6-category-theory/10-monoidal-closed/01-mcc-opening.md
source_hash: "5c65d234"
translator: agent
reviewed_by: ""
---

Mục này thu thập các tích của các vật có tính kết hợp và có đơn vị sai khác đẳng cấu tự nhiên, bắt đầu từ tích tensor của các không gian vectơ.

## Tích tensor của các không gian vectơ

Cho $K$ là một trường. A2 dựng tích tensor $V \otimes W$ của hai không gian vectơ trên $K$, và chứng minh trong @thm:tp-isomorphisms rằng có duy nhất các đẳng cấu tuyến tính
$$ \alpha \colon (U \otimes V) \otimes W \to U \otimes (V \otimes W) , \qquad \lambda \colon K \otimes V \to V , \qquad \sigma \colon V \otimes W \to W \otimes V $$
với $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$, $\lambda(c \otimes v) = c v$ và $\sigma(v \otimes w) = w \otimes v$. A2 nói rằng mỗi đẳng cấu này là một đẳng cấu tự nhiên. Tích tensor là một hàm tử $\otimes \colon \mathsf{Vect}_K \times \mathsf{Vect}_K \to \mathsf{Vect}_K$, gửi một cặp ánh xạ tuyến tính $f \colon V \to V'$ và $g \colon W \to W'$ tới ánh xạ $f \otimes g$ với $(f \otimes g)(v \otimes w) = f(v) \otimes g(w)$ (@prop:tp-map-product). Vậy $(U \otimes V) \otimes W$ và $U \otimes (V \otimes W)$ là hai hàm tử $\mathsf{Vect}_K^3 \to \mathsf{Vect}_K$, và $\alpha$ là một họ các ánh xạ giữa chúng, một ánh xạ cho mỗi bộ ba không gian.

Họ $\alpha$ là một phép biến đổi tự nhiên (@def:fnt-natural). Với các ánh xạ tuyến tính $f \colon U \to U'$, $g \colon V \to V'$ và $h \colon W \to W'$, hình vuông
$$ \alpha_{U', V', W'} \circ ((f \otimes g) \otimes h) = (f \otimes (g \otimes h)) \circ \alpha_{U, V, W} $$
giao hoán, vì cả hai vế gửi $(u \otimes v) \otimes w$ tới $f(u) \otimes (g(v) \otimes h(w))$, và các vectơ này sinh ra $(U \otimes V) \otimes W$. Mỗi $\alpha_{U, V, W}$ là một đẳng cấu, nên $\alpha$ là một [[natural-isomorphism|đẳng cấu tự nhiên]] (@def:fnt-natural-iso). Cùng phép tính đó trên $c \otimes v$ và $v \otimes w$ chỉ ra rằng $\lambda$ và $\sigma$ là tự nhiên.

Trong tọa độ, với các cơ sở xếp theo thứ tự của tích Kronecker (@def:tp-kronecker), ma trận của $\alpha_{U, V, W}$ là một ma trận đơn vị (@sec:mcc-monoidal). Phép đổi chỗ $\sigma$ có một ma trận hoán vị, và ma trận này không phải là ma trận đơn vị khi cả hai không gian có số chiều ít nhất $2$.

## Ba tích nữa

Cùng một khuôn mẫu xuất hiện trong các phạm trù khác.

1. *Tập hợp.* Trong $\mathsf{Set}$, ánh xạ $((a, b), c) \mapsto (a, (b, c))$ là một song ánh $(A \times B) \times C \to A \times (B \times C)$. Với một tập một điểm $1 = \{\ast\}$, ánh xạ $(\ast, a) \mapsto a$ là một song ánh $1 \times A \to A$. Các song ánh này là tự nhiên, theo phép tính ở trên với các phần tử thay cho các tensor thuần. Cũng các ánh xạ đó là các phép đồng phôi trong $\mathsf{Top}$, với các tôpô tích.
2. *Tổng trực tiếp.* Trong $\mathsf{Vect}_K$, tổng trực tiếp $V \oplus W$ cũng có tính kết hợp sai khác đẳng cấu tự nhiên $((u, v), w) \mapsto (u, (v, w))$, và không gian không là một đơn vị. Nó là tích của $\mathsf{Vect}_K$ (@ex:lim-products), còn tích tensor thì không, vì $\dim (V \otimes W) = \dim V \cdot \dim W$.
3. *Tự hàm tử.* Cho $\mathcal{C}$ là một phạm trù. Các hàm tử $\mathcal{C} \to \mathcal{C}$ lập thành phạm trù hàm tử $[\mathcal{C}, \mathcal{C}]$ (@def:fnt-functor-category). Phép hợp thành là một tích trên các vật của nó, với hàm tử đồng nhất $1_{\mathcal{C}}$ là đơn vị. Ở đây $(H \circ G) \circ F = H \circ (G \circ F)$ và $1_{\mathcal{C}} \circ F = F$ đúng dưới dạng đẳng thức, và không cần đẳng cấu nào. Phép hợp thành cũng tác động lên các cấu xạ của $[\mathcal{C}, \mathcal{C}]$, bằng phép hợp thành ngang của @def:fnt-horizontal.

Khác với ba trường hợp kia, các tự hàm tử nói chung không có đẳng cấu tự nhiên $G \circ F \cong F \circ G$. Với các hàm tử $F(X) = X \times X$ và $G(X) = X + X$ trên $\mathsf{Set}$, một tập hai điểm cho $|G(F(X))| = 8$ và $|F(G(X))| = 16$. Vậy một phạm trù monoidal không đòi hỏi một phép đổi chỗ, và @sec:mcc-braided thêm nó vào như một cấu trúc bổ sung.

## Vì sao là đẳng cấu mà không phải đẳng thức

Trong $\mathsf{Set}$, ta có thể đồng nhất $(A \times B) \times C$ với $A \times (B \times C)$, như nhiều tài liệu vẫn làm. Nhưng hai tập này khác nhau, và một phép tính đồng nhất chúng dùng song ánh $\alpha$ ở mỗi bước. Một phạm trù monoidal ghi lại $\alpha$ như một dữ liệu, đòi hỏi nó là tự nhiên, và đòi hỏi hai cách đặt lại dấu ngoặc cho bốn nhân tử phải trùng nhau. Định lý nhất quán của @sec:mcc-coherence khi đó biện minh cho phép đồng nhất.

::: check chk:mcc-opening
1. Chỉ ra rằng $\lambda \colon K \otimes V \to V$ là tự nhiên theo $V$.
2. Viết ma trận của phép đổi chỗ $\sigma \colon K^2 \otimes K^2 \to K^2 \otimes K^2$ trong cơ sở $e_1 \otimes e_1, e_1 \otimes e_2, e_2 \otimes e_1, e_2 \otimes e_2$.
3. Tìm hai hàm tử $F, G \colon \mathsf{Set} \to \mathsf{Set}$, khác với các hàm tử ở trên, với $G \circ F \not\cong F \circ G$.
:::
