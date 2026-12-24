---
title: Mở rộng vô hướng
source: content/A2-advanced-linear-algebra/11-tensor-products/06-tp-extension.md
source_hash: "ad7ae974"
translator: agent
reviewed_by: ""
---

Ma trận thực $A = \begin{bmatrix} 0.8 & -0.6 \\ 0.5 & 0.7 \end{bmatrix}$ có đa thức đặc trưng $t^2 - 1.5t + 0.86$ và không có trị riêng thực. A1 tìm các trị riêng phức $0.75 \pm 0.5454\,i$ của nó bằng cách cho $A$ tác động lên $\mathbb{C}^2$. Với một toán tử $T$ trên một không gian vectơ thực $V$, điều này không có nghĩa, vì $V$ không có vectơ phức. Tích tensor cho một không gian có các vectơ phức, được dựng từ $V$ mà không cần chọn cơ sở.

## Phức hóa

Trường $\mathbb{C}$ là một không gian vectơ thực hai chiều, với cơ sở $1, i$. Vậy với một không gian vectơ thực $V$, tích tensor $\mathbb{C} \otimes_{\mathbb{R}} V$ trên $\mathbb{R}$ được xác định. Nó là một không gian vectơ thực, và ta biến nó thành một không gian phức. Với $z \in \mathbb{C}$, gọi $m_z : \mathbb{C} \to \mathbb{C}$ là ánh xạ tuyến tính thực $w \mapsto zw$, và định nghĩa tích của $z$ với một tensor $t$ bởi
$$ z \cdot t = (m_z \otimes \mathrm{id}_V)(t), \qquad \text{sao cho} \quad z \cdot (w \otimes v) = (zw) \otimes v. $$
Các quy tắc của @prop:tp-map-product cho $z \cdot (z' \cdot t) = (zz') \cdot t$, và $m_{z + z'} = m_z + m_{z'}$ cho luật phân phối. Với $z$ thực, đây là phép nhân cũ với vô hướng thực.

::: definition def:tp-complexification (Phức hóa)
**Phức hóa** của một không gian vectơ thực $V$ là không gian vectơ phức $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$, với phép nhân với vô hướng phức ở trên. Phức hóa của một ánh xạ tuyến tính thực $T : V \to W$ là $T_{\mathbb{C}} = \mathrm{id}_{\mathbb{C}} \otimes T : V_{\mathbb{C}} \to W_{\mathbb{C}}$.
:::

::: lean def:tp-complexification
:::

Ánh xạ $T_{\mathbb{C}}$ là tuyến tính phức: $T_{\mathbb{C}}$ và $m_z \otimes \mathrm{id}$ giao hoán, vì theo @prop:tp-map-product cả hai ánh xạ hợp đều là $m_z \otimes T$.

::: proposition prop:tp-complex-basis (Vectơ và cơ sở của $V_{\mathbb{C}}$) {lean="none: thư viện này có phức hóa, nhưng không có cơ sở của nó từ một cơ sở thực hay ma trận của ánh xạ phức hóa"}
Cho $V$ là một không gian vectơ thực.

1. Mọi phần tử của $V_{\mathbb{C}}$ viết được theo đúng một cách dưới dạng $1 \otimes x + i \otimes y$ với $x, y \in V$. Ta viết nó là $x + iy$.
2. Nếu $e_1, \dots, e_n$ là một cơ sở của $V$ trên $\mathbb{R}$ thì $1 \otimes e_1, \dots, 1 \otimes e_n$ là một cơ sở của $V_{\mathbb{C}}$ trên $\mathbb{C}$. Vậy $\dim_{\mathbb{C}} V_{\mathbb{C}} = \dim_{\mathbb{R}} V$.
3. Với một ánh xạ tuyến tính thực $T$, $T_{\mathbb{C}}(x + iy) = Tx + i\,Ty$, và ma trận của $T_{\mathbb{C}}$ trong các cơ sở của phần 2 là ma trận thực của $T$.
:::

::: proof
Theo @thm:tp-basis, với cơ sở thực $1, i$ của $\mathbb{C}$, $2n$ tensor $1 \otimes e_k$ và $i \otimes e_k$ lập thành một cơ sở thực của $V_{\mathbb{C}}$. Gộp các số hạng lại ta được phần 1. Vì $i \otimes e_k = i \cdot (1 \otimes e_k)$, các $1 \otimes e_k$ sinh ra không gian trên $\mathbb{C}$, và phần 1 cho thấy chúng độc lập, đó là phần 2. Phần 3 suy ra từ $T_{\mathbb{C}}(1 \otimes e_j) = 1 \otimes Te_j$. @exr:tp-complexify-basis yêu cầu các chi tiết.
:::

Vậy $(\mathbb{R}^n)_{\mathbb{C}} = \mathbb{C}^n$, một ma trận thực tác động lên $\mathbb{C}^n$ theo cùng công thức, và các trị riêng phức của một ma trận thực $A$ là các trị riêng của toán tử $T_{\mathbb{C}}$. Giờ đây chúng được định nghĩa cho một toán tử $T$ trên một không gian thực bất kỳ, không cần cơ sở. Xem như một không gian thực, $V_{\mathbb{C}}$ có số chiều $2n$; đây là phép thu hẹp vô hướng của @def:fld-restriction-of-scalars.

Không gian $V_{\mathbb{C}}$ có một phép liên hợp, $\overline{x + iy} = x - iy$. Đó là ánh xạ $\kappa \otimes \mathrm{id}_V$, trong đó $\kappa(z) = \bar z$ là tuyến tính thực trên $\mathbb{C}$, nên nó tuyến tính thực, và nó tuyến tính liên hợp trên $\mathbb{C}$: $\overline{z \cdot t} = \bar z \cdot \bar t$. Nó giao hoán với $T_{\mathbb{C}}$. Vậy nếu $T_{\mathbb{C}} u = \lambda u$ thì $T_{\mathbb{C}} \bar u = \bar\lambda \bar u$: các trị riêng phức của một toán tử thực đi theo từng cặp liên hợp, như A1 đã chỉ ra cho ma trận (@prop:eig-conjugate).

## Các mặt phẳng bất biến thực

Một vectơ riêng phức của $T_{\mathbb{C}}$ cho một mặt phẳng thực mà $T$ ánh xạ vào chính nó.

::: proposition prop:tp-real-plane (Mặt phẳng của một trị riêng phức) {lean="none: chứng minh cần phần thực và phần ảo của một vectơ của phức hóa, mà thư viện này chưa phát biểu"}
Cho $T$ là một toán tử trên một không gian vectơ thực $V$, và cho $\lambda = a + ib$ với $b \ne 0$ là một trị riêng của $T_{\mathbb{C}}$ với vectơ riêng $u = x + iy$. Khi đó $x$ và $y$ độc lập tuyến tính, và
$$ Tx = ax - by, \qquad Ty = bx + ay. $$ {#eq:tp-real-plane}
Vậy mặt phẳng $P$ sinh bởi $x$ và $y$ bất biến dưới $T$, và ma trận của $T$ trên $P$ trong cơ sở $x, y$ là $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$.
:::

::: proof
Theo phần 3 của @prop:tp-complex-basis, $T_{\mathbb{C}} u = Tx + i\,Ty$, và $\lambda u = (ax - by) + i(bx + ay)$. Theo tính duy nhất trong phần 1, các phần thực và các phần ảo bằng nhau, đó là @eq:tp-real-plane. Nếu $x$ và $y$ phụ thuộc thì $u = (s + ir) \cdot (1 \otimes w)$ với một vectơ thực $w \ne 0$, nên $1 \otimes Tw = \lambda \cdot (1 \otimes w)$; phần ảo cho $bw = 0$, điều này sai.
:::

Đây là nguồn gốc của các mặt phẳng bất biến của @prop:inv-real-invariant. Viết $\lambda = r(\cos\theta + i \sin\theta)$ với $r = |\lambda|$. Ma trận $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$ bằng $r$ nhân với ma trận quay góc $-\theta$. Vậy trên mặt phẳng $P$, trong các tọa độ của cơ sở $x, y$, toán tử $T$ quay mỗi vectơ một góc $-\theta$ và nhân độ dài của nó với $r$.

Với ma trận $A$ ở đầu mục, $\lambda = 0.75 + 0.5454\,i$ có $r = \sqrt{0.86} \approx 0.927$, nên mọi quỹ đạo $p, Ap, A^2 p, \dots$ xoắn ốc vào phía 0 và quay một góc $\theta \approx 36^\circ$ ở mỗi bước. @fig:tp-spiral cho thấy một quỹ đạo và hai vectơ $x$ và $y$.

::: figure fig:tp-spiral {fig=a2-tp-spiral width=0.8}
Quỹ đạo của $p = (1.6, 0.4)$ dưới $A = \begin{bmatrix} 0.8 & -0.6 \\ 0.5 & 0.7 \end{bmatrix}$: các chấm là $A^k p$ với $k = 0, \dots, 14$. Các mũi tên đen là phần thực $x$ và phần ảo $y$ của một vectơ riêng của $A$ ứng với $\lambda = 0.75 + 0.5454\,i$. Trong cơ sở $x, y$, ma trận $A$ bằng $0.927$ nhân với một phép quay khoảng $-36^\circ$, nên quỹ đạo quay và co lại theo cùng một hệ số ở mỗi bước.
:::

## Các trường khác

Không có gì trong cách xây dựng là riêng cho $\mathbb{R}$ và $\mathbb{C}$. Với một trường $K$ chứa $F$, chẳng hạn $\mathbb{Q} \subset \mathbb{R}$ hoặc $\mathbb{F}_2 \subset \mathbb{F}_4$, không gian $K \otimes_F V$ là một không gian vectơ trên $K$ với $\dim_K (K \otimes_F V) = \dim_F V$. Chứng minh giống như của @prop:tp-complex-basis, với một cơ sở của $K$ trên $F$. Đây là phép mở rộng vô hướng từ $F$ lên $K$.

::: pitfall pit:tp-base-field (Trường dưới dấu tensor có vai trò)
Không gian $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ không phải là $\mathbb{C}$. Theo @thm:tp-basis nó có cơ sở thực $1 \otimes 1$, $1 \otimes i$, $i \otimes 1$, $i \otimes i$, nên số chiều thực của nó là 4, và như một không gian phức (theo thừa số bên trái) nó có số chiều 2. Trong $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ bạn không thể chuyển $i$ qua dấu tensor: $i \otimes 1 \ne 1 \otimes i$. @exr:tp-c-tensor-c tìm xem $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ là gì.
:::

::: check chk:tp-extension
1. Hãy viết $(2 + i) \cdot \bigl((1 - i) \otimes e_1\bigr)$ dưới dạng $x + iy$ với $x, y \in \mathbb{R}^2$.
2. Ma trận thực $\begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$ có vectơ riêng $u = (i\sqrt2, 1)$ ứng với $\lambda = i\sqrt2$. Hãy tìm $x$ và $y$, và kiểm tra @eq:tp-real-plane.
3. $\dim_{\mathbb{R}} \bigl(\mathbb{C}^2 \otimes_{\mathbb{R}} \mathbb{R}^3\bigr)$ bằng bao nhiêu?
:::
