---
title: Định lý nhúng Whitney
source: content/G4-manifolds/04-partitions-whitney/05-pou-whitney.md
source_hash: "15cdab96"
translator: agent
reviewed_by: ""
---

Chương 1 đã định nghĩa đa tạp qua các bản đồ của nó, không cần một không gian bao quanh, và đã hỏi liệu rốt cuộc mọi đa tạp có phải là một tập con của một $\mathbb{R}^N$ nào đó hay không. G1 đã trả lời câu hỏi này cho đa tạp tôpô và ánh xạ liên tục (@thm:ury-manifold-embedding). Mục này cho câu trả lời trơn đối với đa tạp compact, kèm theo một cận cho $N$: mọi đa tạp compact $n$ chiều đều vi phôi với một đa tạp con của $\mathbb{R}^{2n+1}$.

## Phép nhúng vào một không gian Euclid nào đó

Nhắc lại từ Chương 3 rằng một phép nhúng trơn là một phép dìm đơn ánh và là một đồng phôi lên ảnh của nó (@def:sie-smooth-embedding), và ảnh của nó là một đa tạp con nhúng.

::: proposition prop:pou-compact-embedding (Đa tạp compact nhúng được)
Cho $M$ là một đa tạp trơn compact $n$ chiều. Khi đó có một phép nhúng trơn $F \colon M \to \mathbb{R}^N$ với một $N$ nào đó.
:::

::: proof
Mỗi điểm $p$ có một bản đồ $(U, \varphi)$ và một lân cận mở $V$ với $\bar{V} \subseteq U$, chẳng hạn nghịch ảnh của một quả cầu nhỏ. Do tính compact, có hữu hạn cặp như vậy $(U_i, \varphi_i)$, $V_i$, $i = 1, \dots, k$, sao cho các $V_i$ phủ $M$. Theo @prop:pou-cutoff, có các hàm bướu $\rho_i$ cho $\bar{V}_i$ có giá nằm trong $U_i$. Đặt
$$ F = \big( \rho_1 \varphi_1, \ \dots, \ \rho_k \varphi_k, \ \rho_1, \ \dots, \ \rho_k \big) \colon M \to \mathbb{R}^{kn + k} , $$ {#eq:pou-compact-embedding}
trong đó $\rho_i \varphi_i$ được đặt bằng $0$ bên ngoài $U_i$. Mỗi thành phần đều trơn, theo quy tắc dán theo giá.

$F$ là đơn ánh. Cho $F(p) = F(q)$, và lấy $i$ với $p \in V_i$. Khi đó $\rho_i(q) = \rho_i(p) = 1$, nên $q \in U_i$, và $\varphi_i(q) = \rho_i \varphi_i(q) = \rho_i \varphi_i(p) = \varphi_i(p)$. Vì $\varphi_i$ là đơn ánh nên $q = p$.

$F$ là một phép dìm. Cho $p \in V_i$. Gần $p$ hàm $\rho_i$ bằng $1$, nên các thành phần $\rho_i \varphi_i$ của $F$ trùng với $\varphi_i$ gần $p$. Vi phân $d(\varphi_i)_p$ là một đẳng cấu, nên $dF_p$ là đơn ánh.

Cuối cùng, $M$ compact và $\mathbb{R}^N$ Hausdorff, nên theo @thm:tcpt-homeomorphism đơn ánh liên tục $F$ là một đồng phôi lên ảnh của nó. Vậy $F$ là một phép nhúng trơn.
:::

::: lean prop:pou-compact-embedding
:::

Đây là chứng minh của @thm:ury-manifold-embedding trong G1, với các hàm bướu trơn. Cận $N = k(n + 1)$ phụ thuộc vào số bản đồ. Với $S^2$ và hai bản đồ chiếu nổi của nó, cận này cho $N = 6$, trong khi $S^2$ nằm trong $\mathbb{R}^3$.

## Các phép chiếu giữ được phép nhúng

Cho $M \subseteq \mathbb{R}^N$ là một đa tạp compact $n$ chiều được nhúng. Với một vectơ đơn vị $\mathbf{a} \in S^{N-1}$, cho $\pi_{\mathbf{a}}(\mathbf{x}) = \mathbf{x} - (\mathbf{x} \cdot \mathbf{a}) \mathbf{a}$ là phép chiếu trực giao lên siêu phẳng $\mathbf{a}^\perp \cong \mathbb{R}^{N-1}$. Khi nào thu hẹp của $\pi_{\mathbf{a}}$ lên $M$ vẫn là một phép nhúng?

1. Nó là đơn ánh khi $\pi_{\mathbf{a}}(\mathbf{x}) \ne \pi_{\mathbf{a}}(\mathbf{y})$ với $\mathbf{x} \ne \mathbf{y}$ trong $M$, tức là khi $\mathbf{a}$ không song song với cát tuyến $\mathbf{x} - \mathbf{y}$ nào.
2. Nó là một phép dìm khi vi phân của nó tại mỗi $\mathbf{x}$, tức là phép chiếu $\pi_{\mathbf{a}}$ trên không gian tiếp xúc $T_{\mathbf{x}}M \subseteq \mathbb{R}^N$, là đơn ánh. Hạt nhân của $\pi_{\mathbf{a}}$ là đường thẳng chứa $\mathbf{a}$, nên điều này đúng khi $\mathbf{a} \notin T_{\mathbf{x}}M$ với mọi $\mathbf{x}$.

Mỗi điều kiện loại đi một tập các hướng, và một phép đếm số chiều cho thấy các tập bị loại là nhỏ khi $N$ lớn. Các hướng cát tuyến là các giá trị của ánh xạ
$$ \sigma \colon (M \times M \setminus \Delta) \times \mathbb{R} \to \mathbb{R}^N , \qquad \sigma(\mathbf{x}, \mathbf{y}, t) = t (\mathbf{x} - \mathbf{y}) , $$
trong đó $\Delta$ là đường chéo. Miền xác định của nó là một đa tạp có số chiều $2n + 1$, một tập con mở của tích (@prop:smf-product, @prop:smf-open-subset). Các hướng tiếp xúc là các giá trị của ánh xạ
$$ \tau \colon TM \to \mathbb{R}^N , \qquad \tau(\mathbf{x}, v) = d\iota_{\mathbf{x}}(v) , $$
trong đó $\iota$ là phép bao hàm. Miền xác định của nó là phân thớ tiếp xúc, có số chiều $2n$ (@thm:tgt-tangent-bundle), và nó trơn trong các bản đồ tự nhiên. Một vectơ $\mathbf{a}$ song song với một cát tuyến khi và chỉ khi $\mathbf{a}$ là một giá trị của $\sigma$, và $\mathbf{a}$ nằm trong một không gian tiếp xúc khi và chỉ khi $\mathbf{a}$ là một giá trị của $\tau$.

::: theorem thm:pou-whitney (Định lý nhúng Whitney, dạng compact) {lean="none: Mathlib có một phép nhúng của mỗi đa tạp compact vào một không gian Euclid nào đó, nhưng không có phép nhúng vào không gian có số chiều 2n cộng 1"}
Cho $M$ là một đa tạp trơn compact $n$ chiều. Khi đó có một phép nhúng trơn của $M$ vào $\mathbb{R}^{2n+1}$ và một phép dìm của $M$ vào $\mathbb{R}^{2n}$.
:::

::: proof
Theo @prop:pou-compact-embedding, ta có thể giả sử $M \subseteq \mathbb{R}^N$ được nhúng. Giả sử $N > 2n + 1$. Khi đó $2n + 1 < N$, nên ảnh của $\sigma$ và của $\tau$ có độ đo không trong $\mathbb{R}^N$, theo @prop:pou-mini-sard. Hợp của chúng cũng có độ đo không, nên nó không phải là toàn bộ $\mathbb{R}^N \setminus \{ \mathbf{0} \}$. Chọn một vectơ nằm ngoài cả hai ảnh và khác $\mathbf{0}$, và gọi $\mathbf{a}$ là bội của nó có độ dài $1$. Vì cả hai ảnh đều đóng đối với phép nhân vô hướng, $\mathbf{a}$ không là giá trị của $\sigma$ hay của $\tau$. Vậy thu hẹp của $\pi_{\mathbf{a}}$ lên $M$ là một phép dìm đơn ánh vào $\mathbf{a}^\perp \cong \mathbb{R}^{N-1}$. Theo @thm:tcpt-homeomorphism, nó là một đồng phôi lên ảnh của nó, vì $M$ compact. Vậy nó là một phép nhúng của $M$ vào $\mathbb{R}^{N-1}$. Lặp lại cho đến khi $N = 2n + 1$.

Với phép dìm, ta bắt đầu từ $M \subseteq \mathbb{R}^{2n+1}$. Ánh xạ $\tau$ có miền xác định số chiều $2n < 2n + 1$, nên ảnh của nó có độ đo không. Một vectơ đơn vị $\mathbf{a}$ nằm ngoài ảnh đó cho một phép dìm $\pi_{\mathbf{a}}$ của $M$ vào $\mathbb{R}^{2n}$.
:::

Đây là **định lý nhúng Whitney** cho đa tạp compact. Câu trả lời cho câu hỏi của Chương 1 là có: một đa tạp compact định nghĩa bằng các bản đồ thì vi phôi với một đa tạp con của $\mathbb{R}^{2n+1}$, và định nghĩa trừu tượng không cho thêm đa tạp compact mới nào. Dù vậy định nghĩa đó vẫn quan trọng. $\mathbb{R}P^2$ và $SO(3)$ không có chỗ tự nhiên nào trong một không gian Euclid, và định nghĩa trừu tượng cho phép ta làm việc trên chúng mà không cần chọn một chỗ như vậy.

Với một đường cong, $n = 1$, định lý cho một phép nhúng vào $\mathbb{R}^3$ và một phép dìm vào $\mathbb{R}^2$. Các hướng cát tuyến của một đường cong trong $\mathbb{R}^3$ có thể lấp đầy một tập mở của mặt cầu các hướng, vì $\sigma$ có miền xác định số chiều $3$. Vậy một phép chiếu xuống mặt phẳng thường có các điểm bắt chéo. Các hướng tiếp xúc tạo thành đường cong $\pm \gamma'(t)/\lVert \gamma'(t) \rVert$ trên $S^2$, một tập có độ đo không, và phép chiếu theo bất kỳ hướng nào khác đều là một phép dìm. @fig:pou-whitney-projection minh họa điều này cho một nút ba lá.

::: figure fig:pou-whitney-projection {fig=g4-pou-whitney-projection width=1.0}
(a) Một nút ba lá $\gamma$ trong $\mathbb{R}^3$. (b) Mặt cầu các hướng với hai đường cong $\pm \gamma'/\lVert \gamma' \rVert$ gồm các hướng tiếp xúc, một tập có độ đo không. Phép chiếu theo một hướng nằm ngoài các đường cong này là một phép dìm. (c) Phép chiếu của nút xuống một mặt phẳng theo một hướng nằm ngoài các đường cong: một đường cong đóng dìm có ba điểm bắt chéo. Không có phép chiếu nào của nút ba lá xuống một mặt phẳng là đơn ánh.
:::

Chứng minh cho nhiều hơn một hướng: hầu hết mọi hướng đều dùng được. Vậy một thay đổi nhỏ của một phép chiếu vẫn giữ nó là một phép nhúng. @exr:pou-compute ước lượng độ đo của tập các hướng xấu của nút ba lá trên một lưới của $S^2$.

## Định lý trong trường hợp tổng quát

Có hai cải tiến của @thm:pou-whitney là đúng, và ta phát biểu chúng mà không chứng minh.

Cải tiến thứ nhất bỏ giả thiết compact. Cho $M$ là một đa tạp trơn $n$ chiều không compact. Một lập luận cùng loại, với các hàm bướu trên đếm được các mảnh compact của $M$, cho một phép dìm đơn ánh vào $\mathbb{R}^{2n+1}$. Phép dìm này có thể không là đồng phôi lên ảnh của nó. Để sửa điều này, ta thêm một hàm vét cạn trơn $f$ (@prop:pou-exhaustion) làm một tọa độ nữa: ánh xạ $(F, f)$ là ánh xạ riêng, và một phép dìm đơn ánh riêng là một phép nhúng có ảnh đóng. Nếu chọn các phép chiếu cẩn thận hơn, mọi đa tạp trơn $n$ chiều đều có một phép nhúng trơn vào $\mathbb{R}^{2n+1}$ dưới dạng một tập con đóng [@whitney1936], [@lee2013, Theorem 6.15].

Cải tiến thứ hai hạ số chiều. Năm 1944, Whitney chứng minh rằng mọi đa tạp trơn $n$ chiều đều nhúng được vào $\mathbb{R}^{2n}$ [@whitney1944]. Trong một bài báo thứ hai cùng năm, ông chỉ ra rằng nó dìm được vào $\mathbb{R}^{2n-1}$ khi $n > 1$. Đây là định lý nhúng Whitney dạng mạnh. Chứng minh của nó loại bỏ lần lượt từng điểm kép của một phép dìm vào $\mathbb{R}^{2n}$, bằng một kỹ thuật ngày nay gọi là thủ thuật Whitney. Với $n = 2$ và $\mathbb{R}P^2$, cận $2n = 4$ là tốt nhất, như ta thấy ngay sau đây.

## Mặt phẳng xạ ảnh trong bốn chiều

::: proposition prop:pou-rp2-r4 (Một phép nhúng của mặt phẳng xạ ảnh) {lean="none: phát biểu dùng cấu trúc trơn của mặt phẳng xạ ảnh, mà thư viện này chưa định nghĩa"}
Ánh xạ $G \colon S^2 \to \mathbb{R}^4$, $G(x, y, z) = (x^2 - y^2, \ xy, \ xz, \ yz)$, thỏa $G(-\mathbf{p}) = G(\mathbf{p})$. Ánh xạ $F \colon \mathbb{R}P^2 \to \mathbb{R}^4$ với $F([\mathbf{p}]) = G(\mathbf{p})$ là một phép nhúng trơn.
:::

::: proof
Mỗi thành phần của $G$ là một dạng toàn phương, nên $G(-\mathbf{p}) = G(\mathbf{p})$ và $F$ xác định tốt. Vì ánh xạ thương $\pi \colon S^2 \to \mathbb{R}P^2$ là một vi phôi địa phương (@prop:tgt-double-cover) và $F \circ \pi = G$, ánh xạ $F$ trơn, và nó là một phép dìm khi $G$ là một phép dìm.

$F$ là đơn ánh. Cho $G(\mathbf{p}) = G(\mathbf{q})$, với $\mathbf{p} = (x, y, z)$. Trong ký hiệu phức, $(x + iy)^2 = (x^2 - y^2) + 2ixy$, nên $G(\mathbf{p})$ xác định $(x + iy)^2$. Từ đó ta biết $x + iy$ sai khác một dấu, biết $x^2 + y^2$, và do đó biết $z^2 = 1 - x^2 - y^2$. Nếu $z = 0$ thì $\mathbf{p} = (x, y, 0)$ được xác định sai khác một dấu. Nếu $z \ne 0$, chọn dấu của $z$; khi đó $x = xz/z$ và $y = yz/z$ được xác định từ hai thành phần cuối. Trong cả hai trường hợp $\mathbf{q} = \pm \mathbf{p}$, nên $[\mathbf{q}] = [\mathbf{p}]$.

$G$ là một phép dìm. Cho $\mathbf{v} = (v^1, v^2, v^3)$ tiếp xúc với $S^2$ tại $\mathbf{p}$, nên $\mathbf{p} \cdot \mathbf{v} = 0$, và giả sử $dG_{\mathbf{p}}(\mathbf{v}) = 0$:
$$ 2(x v^1 - y v^2) = 0 , \quad y v^1 + x v^2 = 0 , \quad z v^1 + x v^3 = 0 , \quad z v^2 + y v^3 = 0 . $$
Hai phương trình đầu nói rằng $(x + iy)(v^1 + iv^2) = 0$. Nếu $x + iy \ne 0$ thì $v^1 = v^2 = 0$, và hai phương trình cuối cho $x v^3 = y v^3 = 0$, nên $v^3 = 0$. Nếu $x = y = 0$ thì $z = \pm 1$, hai phương trình cuối cho $v^1 = v^2 = 0$, và $\mathbf{p} \cdot \mathbf{v} = z v^3 = 0$ cho $v^3 = 0$. Vậy $dG_{\mathbf{p}}$ là đơn ánh trên $T_{\mathbf{p}}S^2$.

$\mathbb{R}P^2$ compact, vì nó là ảnh của $S^2$. Vậy theo @thm:tcpt-homeomorphism, phép dìm đơn ánh $F$ là một phép nhúng.
:::

$\mathbb{R}P^2$ không nhúng được vào $\mathbb{R}^3$. Chương 9 chứng minh rằng mọi siêu mặt compact của $\mathbb{R}^{n+1}$ đều định hướng được, còn $\mathbb{R}P^2$ thì không định hướng được. Tuy vậy nó dìm được vào $\mathbb{R}^3$. @thm:pou-whitney chỉ cho một phép dìm vào $\mathbb{R}^{2n} = \mathbb{R}^4$, nhưng định lý dạng mạnh cho một phép dìm vào $\mathbb{R}^{2n-1} = \mathbb{R}^3$. Boy đã tìm ra một phép dìm như vậy năm 1901, khi còn là học trò của Hilbert [@boy1903]. @fig:pou-boy vẽ phép dìm này. Mặt này tự cắt dọc theo một đường cong đóng có ba vòng, cả ba vòng cùng đi qua một điểm bội ba.

::: figure fig:pou-boy {fig=g4-pou-boy width=1.0}
Mặt Boy, một phép dìm của $\mathbb{R}P^2$ vào $\mathbb{R}^3$, vẽ theo tham số hóa của Bryant và Kusner, nhìn từ hai hướng. (a) Nhìn dọc theo trục đối xứng bậc ba của nó. (b) Nhìn từ bên cạnh. Mặt này không có biên và không có điểm kỳ dị, nhưng tự cắt dọc theo các đường cong.
:::

::: check chk:pou-whitney
1. Với $S^1$ và hai bản đồ chiếu nổi, hãy viết ra ánh xạ @eq:pou-compact-embedding. Nó nhận giá trị trong $\mathbb{R}^N$ nào?
2. Những phép chiếu nào của đường tròn $x^2 + y^2 = 1$, $z = 0$ trong $\mathbb{R}^3$ xuống một mặt phẳng là đơn ánh? Những phép chiếu nào là phép dìm?
3. Tính $G(\mathbf{p})$ trong @prop:pou-rp2-r4 với $\mathbf{p} = (1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$.
:::
