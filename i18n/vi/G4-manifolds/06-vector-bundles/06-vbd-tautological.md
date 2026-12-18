---
title: Phân thớ chính tắc
source: content/G4-manifolds/06-vector-bundles/06-vbd-tautological.md
source_hash: "81684d27"
translator: agent
reviewed_by: ""
---

Một điểm của $\mathbb{R}P^n$ là một đường thẳng qua gốc tọa độ của $\mathbb{R}^{n+1}$. Vậy mỗi điểm của $\mathbb{R}P^n$ mang theo một đường thẳng, đó là chính điểm ấy khi được xem như một không gian con. Các đường thẳng này tạo thành một phân thớ đường thẳng trên $\mathbb{R}P^n$, và dải Möbius là trường hợp đầu tiên của nó.

::: definition def:vbd-tautological (Phân thớ chính tắc)
**Phân thớ chính tắc** trên $\mathbb{R}P^n$ là
$$ \gamma^1_n = \{ ([\mathbf{x}], \mathbf{v}) \in \mathbb{R}P^n \times \mathbb{R}^{n+1} : \mathbf{v} \in \mathbb{R}\mathbf{x} \} , \qquad ([\mathbf{x}], \mathbf{v}) \mapsto [\mathbf{x}] . $$ {#eq:vbd-tautological}
Thớ phía trên $[\mathbf{x}]$ chính là đường thẳng $\mathbb{R}\mathbf{x}$. Tổng quát hơn, phân thớ chính tắc $\gamma^k(\mathbb{R}^n)$ trên đa tạp Grassmann $\mathrm{Gr}(k, \mathbb{R}^n)$ của @def:smf-grassmannian có thớ $S$ phía trên điểm $S$.
:::

Phân thớ $\gamma^1_n$ là một phân thớ đường thẳng con của tích $\mathbb{R}P^n \times \mathbb{R}^{n+1}$. Trên bản đồ afin $U_i = \{ x^i \ne 0 \}$ của @eq:smf-affine-chart, lát cắt
$$ s_i[\mathbf{x}] = \Big( [\mathbf{x}], \ \frac{\mathbf{x}}{x^i} \Big) $$
không phụ thuộc vào cách chọn $\mathbf{x}$ trên đường thẳng, và nó sinh ra thớ. Trong bản đồ, $\mathbf{x}/x^i$ là vectơ $\mathbf{v}$ của @thm:smf-projective, có phần tử $1$ tại vị trí $i$ và các tọa độ bản đồ ở các vị trí còn lại, nên $s_i$ trơn. Theo @thm:vbd-frame-trivial, lát cắt này cho tầm thường hóa địa phương $\Phi_i([\mathbf{x}], \mathbf{v}) = ([\mathbf{x}], v^i)$ trên $U_i$, vì $\mathbf{v} = v^i \, \mathbf{x}/x^i$. Từ đó suy ra các hàm chuyển: nếu $\mathbf{v} = c\,\mathbf{x}/x^j$ thì $v^i = c\,x^i/x^j$. Vậy
$$ g_{ij}[\mathbf{x}] = \frac{x^i}{x^j} , \qquad [\mathbf{x}] \in U_i \cap U_j . $$ {#eq:vbd-tautological-transition}
Thương này không phụ thuộc vào cách chọn $\mathbf{x}$, và nó không bao giờ bằng $0$ trên $U_i \cap U_j$. Điều kiện đối chu trình là $(x^i/x^j)(x^j/x^l) = x^i/x^l$.

## Trường hợp n = 1

Không gian $\mathbb{R}P^1$ là một đường tròn. Ánh xạ $h(\cos t, \sin t) = [\cos\tfrac{t}{2} : \sin\tfrac{t}{2}]$ là một vi phôi $S^1 \to \mathbb{R}P^1$: khi $t$ thay đổi một lượng $2\pi$, vectơ $(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})$ đổi thành vectơ đối của nó, và vectơ đối này cho cùng một đường thẳng. Khi điểm đi một vòng quanh $S^1$, đường thẳng quay được nửa vòng. Thớ của $\gamma^1_1$ quay theo, nên nó trở về trong trạng thái bị lật ngược, như trong dải Möbius.

::: proposition prop:vbd-tautological-mobius (Phân thớ chính tắc trên đường thẳng xạ ảnh)
Ánh xạ
$$ [t, v] \mapsto \Big( \big[ \cos\tfrac{t}{2} : \sin\tfrac{t}{2} \big], \ v \big( \cos\tfrac{t}{2}, \sin\tfrac{t}{2} \big) \Big) $$ {#eq:vbd-tautological-mobius}
là một đẳng cấu phân thớ từ dải Möbius $E_1$ lên $\gamma^1_1$ trên vi phôi $h$. Vậy $\gamma^1_1$ là một dải Möbius.
:::

::: proof
Ánh xạ này xác định tốt: tên gọi khác $[t + 2\pi, -v]$ của điểm đó đi tới đường thẳng của $-(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})$, là cùng một đường thẳng, và tới vectơ $-v \cdot (-(\cos\tfrac{t}{2}, \sin\tfrac{t}{2}))$, là cùng một vectơ. Ký hiệu ánh xạ đó là $F$. Nó tuyến tính trên mỗi thớ, và trên thớ phía trên $(\cos t, \sin t)$ nó là $v \mapsto v\,\mathbf{x}$ với $\mathbf{x} = (\cos\tfrac{t}{2}, \sin\tfrac{t}{2}) \ne \mathbf{0}$, một đẳng cấu tuyến tính từ $\mathbb{R}$ lên đường thẳng $\mathbb{R}\mathbf{x}$. Vì $h$ là song ánh nên $F$ là song ánh. Gần một điểm có $\cos\tfrac{t}{2} \ne 0$, ta dùng tầm thường hóa @eq:vbd-mobius-chart của $E_1$ và tầm thường hóa $\Phi_1$ của $\gamma^1_1$. Trong các tầm thường hóa này, $F$ có dạng $(t, v) \mapsto (h(t), \, v\cos\tfrac{t}{2})$, với $h$ được đọc trong một bản đồ. Ánh xạ này trơn, và ma trận Jacobi của nó là ma trận tam giác với các phần tử đường chéo $h'(t) \ne 0$ và $\cos\tfrac{t}{2} \ne 0$. Gần một điểm có $\sin\tfrac{t}{2} \ne 0$, ta dùng $\Phi_2$ theo cùng cách. Vậy $F$ là một vi phôi địa phương song ánh theo @thm:tgt-inverse-function, và ánh xạ ngược của nó trơn.
:::

@exr:vbd-tautological-rp1 kiểm tra cùng sự kiện đó bằng hàm chuyển @eq:vbd-tautological-transition. @fig:vbd-tautological vẽ các đường thẳng của $\gamma^1_1$ và dải mà chúng tạo thành.

::: figure fig:vbd-tautological {fig=g4-vbd-tautological width=1.0}
(a) Các đường thẳng qua gốc tọa độ của $\mathbb{R}^2$ tại các góc $\tfrac{t}{2}$ với $t = 0, \tfrac{\pi}{6}, \dots, \tfrac{11\pi}{6}$, tức là các thớ của $\gamma^1_1$. (b) Cũng các đường thẳng đó, lấy với độ dài $2$, đặt tại các điểm $(2\cos t, 2\sin t)$ của một đường tròn, với đường thẳng ở góc $\tfrac{t}{2}$ trong mặt phẳng chứa bán kính và phương thẳng đứng. Cùng nhau chúng tạo thành một dải Möbius.
:::

## Lát cắt nào cũng có không điểm

::: proposition prop:vbd-tautological-nontrivial (Phân thớ chính tắc không tầm thường)
Với $n \ge 1$, mỗi lát cắt liên tục của $\gamma^1_n$ đều có một không điểm. Vậy $\gamma^1_n$ không tầm thường.
:::

::: proof
Cho $s$ là một lát cắt liên tục, và viết $s[\mathbf{x}] = ([\mathbf{x}], \lambda(\mathbf{x})\,\mathbf{x})$ với $\mathbf{x} \in S^n$. Khi đó $\lambda(\mathbf{x}) = \langle s[\mathbf{x}], \mathbf{x} \rangle$, với thành phần thứ hai của $s$, nên $\lambda$ là một hàm liên tục trên $S^n$. Hai điểm $\mathbf{x}$ và $-\mathbf{x}$ cho cùng một đường thẳng, nên $\lambda(-\mathbf{x})(-\mathbf{x}) = \lambda(\mathbf{x})\,\mathbf{x}$, và $\lambda(-\mathbf{x}) = -\lambda(\mathbf{x})$. Nối $\mathbf{x}$ với $-\mathbf{x}$ bằng một đường đi trong $S^n$, tập này liên thông khi $n \ge 1$. Dọc theo đường đi, $\lambda$ đi từ $\lambda(\mathbf{x})$ đến $-\lambda(\mathbf{x})$, nên nó bằng $0$ tại một điểm nào đó, theo định lý giá trị trung gian. Tại điểm đó $s$ bằng không. Theo @thm:vbd-frame-trivial, một phân thớ đường thẳng tầm thường có một lát cắt không có không điểm.
:::

Theo nghĩa này, các lát cắt của $\gamma^1_n$ là các hàm lẻ trên $S^n$. Cùng lập luận đó với $n = 1$ chính là lập luận của @ex:vbd-mobius-section.

## Đa tạp Grassmann

Phân thớ $\gamma^k(\mathbb{R}^n)$ trên $\mathrm{Gr}(k, \mathbb{R}^n)$ là một phân thớ con của $\mathrm{Gr}(k, \mathbb{R}^n) \times \mathbb{R}^n$ có hạng $k$. Trên bản đồ $U_Q$ của một phân tách $\mathbb{R}^n = P \oplus Q$, một không gian con $S$ là đồ thị của một ánh xạ tuyến tính $A \colon P \to Q$, theo @eq:smf-grassmann-graph. Với một cơ sở $\mathbf{e}_1, \dots, \mathbf{e}_k$ của $P$, các vectơ $s_i(S) = \mathbf{e}_i + A\mathbf{e}_i$ là một cơ sở của $S$, và chúng trơn theo $S$, vì các phần tử của $A$ là các tọa độ bản đồ. Vậy $s_1, \dots, s_k$ là một khung địa phương của $\gamma^k(\mathbb{R}^n)$ trên $U_Q$. Các phần bù trực giao $S^\perp$ tạo thành một phân thớ con thứ hai, có hạng $n - k$, và $\gamma^k(\mathbb{R}^n) \oplus (\gamma^k(\mathbb{R}^n))^\perp$ là phân thớ tầm thường $\mathrm{Gr}(k, \mathbb{R}^n) \times \mathbb{R}^n$, như với $TM$ và $NM$ trong @prop:vbd-normal-subbundle.

Các phân thớ chính tắc là phổ dụng theo nghĩa sau. Cho $M \subseteq \mathbb{R}^n$ là một đa tạp con nhúng có số chiều $k$. Ánh xạ Gauss $G \colon M \to \mathrm{Gr}(k, \mathbb{R}^n)$, $G(p) = T_pM$, là trơn, và $G^*\gamma^k(\mathbb{R}^n) \cong TM$, vì cả hai đều có thớ $T_pM$ tại $p$. Tương tự, $G^*(\gamma^k(\mathbb{R}^n))^\perp \cong NM$. Với một mặt trong $\mathbb{R}^3$, mặt phẳng $T_pM$ được xác định bởi pháp tuyến đơn vị của nó sai khác dấu, và $G$ là ánh xạ Gauss của G3, đọc trong $\mathbb{R}P^2 = \mathrm{Gr}(1, \mathbb{R}^3)$ thông qua đường thẳng pháp. Mỗi phân thớ vectơ trên một đa tạp compact là kéo lùi của một $\gamma^k(\mathbb{R}^n)$ nào đó, với $n$ lớn, bởi một ánh xạ duy nhất sai khác đồng luân khi $n$ đủ lớn. Đây là khởi đầu của lý thuyết các lớp đặc trưng, trong [@milnorstasheff1974].

::: check chk:vbd-tautological
1. Cho biết hàm chuyển $g_{12}$ của $\gamma^1_2$, như trong @eq:vbd-tautological-transition, tại điểm $[1 : -2 : 3]$.
2. Lát cắt $[\mathbf{x}] \mapsto ([\mathbf{x}], \, x^1 \mathbf{x} / \lvert \mathbf{x} \rvert^2)$ của $\gamma^1_n$ có xác định tốt không? Nó bằng không ở đâu?
3. Hạng của $\gamma^2(\mathbb{R}^4)$ là bao nhiêu, và số chiều của không gian đáy của nó là bao nhiêu?
:::
