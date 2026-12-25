---
title: Môđun của một toán tử
source: content/A2-advanced-linear-algebra/07-rational-form/01-rcf-module.md
source_hash: "9cb8f4e4"
translator: agent
reviewed_by: ""
---

Cho $T$ là một toán tử trên một không gian vectơ $V$ có số chiều hữu hạn $n$ trên một trường $F$. Với một đa thức $p$ trong $F[x]$ và một vectơ $v$, vectơ $p(T)v$ được xác định, và Chương 5 đã chỉ ra rằng $p \mapsto p(T)$ giữ nguyên tổng và tích (@prop:minp-evaluation). Vậy các đa thức tác động lên $V$, giống như các vô hướng.

::: definition def:rcf-module-of-operator (Môđun của một toán tử)
**Môđun của toán tử** $T$ là không gian $V$ cùng với phép nhân một vectơ với một đa thức
$$ p \cdot v = p(T) v \qquad (p \in F[x], \; v \in V). $$
Ta viết nó là $V_T$. Với một ma trận $A$ cỡ $n \times n$, ta viết $V_A$ cho môđun của $A$ trên $F^n$.
:::

::: lean def:rcf-module-of-operator
:::

Các quy tắc của không gian vectơ đúng với phép nhân này, với các đa thức ở chỗ của các vô hướng:
$$ p \cdot (u + v) = p \cdot u + p \cdot v, \quad (p + q) \cdot v = p \cdot v + q \cdot v, \quad (pq) \cdot v = p \cdot (q \cdot v), \quad 1 \cdot v = v. $$
Quy tắc thứ ba là $(pq)(T) = p(T) q(T)$. Một tập hợp có một phép cộng và một phép nhân với các phần tử của một vành, thỏa các quy tắc này, là một [môđun]{.idx} trên vành đó. A6 nghiên cứu môđun nói chung. Ở đây ta chỉ cần môđun $V_T$, và ta dùng từ này như tên gọi cho cấu trúc này. Một đa thức hằng $c$ tác động như vô hướng $c$, và $x$ tác động như $T$. Vậy $V_T$ chứa không gian vectơ $V$ và toán tử $T$ trong cùng một đối tượng.

Có một khác biệt lớn so với không gian vectơ. Trong một không gian vectơ, $c \cdot v = 0$ với $c \neq 0$ buộc $v = 0$. Trong $V_T$, đa thức $m_T$ khác $0$, và $m_T \cdot v = 0$ với mọi $v$.

::: example ex:rcf-module-diagonal (Môđun của một ma trận chéo)
Cho $A = \operatorname{diag}(2, 3)$ trên $\mathbb{Q}^2$. Khi đó $p \cdot (a, b) = (p(2) a, p(3) b)$. Đa thức $x - 2$ triệt tiêu trục thứ nhất, và $x - 3$ triệt tiêu trục thứ hai. Tích của chúng $(x - 2)(x - 3) = m_A$ triệt tiêu $\mathbb{Q}^2$. Vectơ $v = (1, 1)$ chỉ bị triệt tiêu bởi các bội của $m_A$, và $p \cdot v = (p(2), p(3))$ chạy khắp $\mathbb{Q}^2$ khi $p$ chạy khắp $\mathbb{Q}[x]$.
:::

## Từ điển

Mỗi khái niệm cho một toán tử có một tên trong ngôn ngữ môđun. Một [môđun con]{.idx} của $V_T$ là một không gian con $W$ sao cho $p \cdot w$ nằm trong $W$ với mọi $p$ và mọi $w$ trong $W$. Một [ánh xạ môđun]{.idx} $S: V_T \to V'_{T'}$ là một ánh xạ tuyến tính với $S(p \cdot v) = p \cdot S(v)$. Một đẳng cấu môđun là một ánh xạ môđun vừa đơn ánh vừa toàn ánh.

::: proposition prop:rcf-dictionary (Từ điển)
Cho $T$ tác động trên $V$ và $T'$ tác động trên $V'$, cả hai trên $F$.

1. Một không gian con $W$ của $V$ là một môđun con của $V_T$ khi và chỉ khi nó bất biến dưới $T$.
2. Một ánh xạ tuyến tính $S: V \to V'$ là một ánh xạ môđun $V_T \to V'_{T'}$ khi và chỉ khi $S T = T' S$.
3. $V_T$ và $V'_{T'}$ đẳng cấu khi và chỉ khi có một ánh xạ tuyến tính khả nghịch $S: V \to V'$ với $T' = S T S^{-1}$. Với hai ma trận cỡ $n \times n$, $V_A \cong V_B$ khi và chỉ khi $A$ và $B$ đồng dạng.
4. Các đa thức $p$ với $p \cdot v = 0$ với mọi $v$ trong $V$ là các bội của $m_T$.
5. Môđun con nhỏ nhất chứa $v$ là $\{ p(T)v : p \in F[x] \}$, bao tuyến tính của $v, Tv, T^2 v, \dots$
:::

::: proof
1. Nếu $W$ là một môđun con thì $x \cdot w = Tw$ nằm trong $W$. Nếu $W$ bất biến thì $T^k w$ nằm trong $W$ với mọi $k$, và mọi tổ hợp $p(T)w$ cũng vậy.
2. Nếu $S$ là một ánh xạ môđun, lấy $p = x$: $S(Tv) = T'S(v)$. Nếu $ST = T'S$ thì $S T^k = T'^k S$ theo quy nạp, nên $S p(T) = p(T') S$ với mọi $p$.
3. Đây là phần 2 với một $S$ khả nghịch. Với ma trận, một $S: F^n \to F^n$ khả nghịch là một ma trận khả nghịch, và $B = SAS^{-1}$ là định nghĩa của sự đồng dạng.
4. Đây là định nghĩa của $m_T$ (@thm:minp-minimal-polynomial).
5. Mọi môđun con chứa $v$ đều chứa mọi $p(T)v$. Tập các vectơ này là một môđun con, vì $q \cdot p(T)v = (qp)(T)v$.
:::

::: lean prop:rcf-dictionary
:::

@fig:rcf-dictionary đặt hai ngôn ngữ cạnh nhau. Phần còn lại của chương làm việc trong cả hai. Các phát biểu nói về ma trận và sự đồng dạng. Các chứng minh thường dễ đọc hơn khi nói về môđun.

::: figure fig:rcf-dictionary {fig=a2-rcf-dictionary width=0.85}
Từ điển giữa một toán tử và môđun của nó. Mỗi hàng ghép một khái niệm cho $T$ trên $V$ (bên trái) với khái niệm cho $V_T$ trên $F[x]$ (bên phải).
:::

Môđun của phần 5 là không gian con cyclic của mục sau. Các tổng trực tiếp của Chương 4 cũng chuyển sang được. Nếu $V = W_1 \oplus W_2$ với cả hai $W_i$ bất biến thì $V_T$ là tổng trực tiếp của các môđun con $W_1$ và $W_2$. Trong một cơ sở gồm các cơ sở của $W_1$ và $W_2$, ma trận của $T$ là chéo khối (@thm:inv-block-triangular). Vậy một cách tách $V_T$ thành các môđun con là một cách tách ma trận thành các khối. Mục tiêu của chương là tách $V_T$ thành các mảnh đơn giản nhất có thể.

::: pitfall pit:rcf-not-vector-space (Một môđun trên F[x] không phải là một không gian vectơ trên F[x])
Vành $F[x]$ không phải là một trường: $x$ không có nghịch đảo. Vậy các sự kiện về cơ sở không chuyển sang được. Chẳng hạn, $V_T$ không có cơ sở trên $F[x]$ trừ khi $V = 0$, vì $m_T \cdot v = 0$ với mọi $v$, nên không một vectơ nào độc lập trên $F[x]$. Một $V_T$ hữu hạn chiều có một cơ sở trên $F$, nhưng cấu trúc của nó trên $F[x]$ là một tổng trực tiếp của các mảnh cyclic, như chương này chỉ ra.
:::

::: check chk:rcf-module
Cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ trên $\mathbb{Q}^2$. Tính $(x^2 + 3x + 5) \cdot (a, b)$ trong $V_A$. Những đa thức nào triệt tiêu từng vectơ? Tìm các môđun con của $V_A$.
:::
