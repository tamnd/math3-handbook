---
title: Thứ bậc của các hình học phẳng
source: content/G2-classical-geometry/12-erlangen/02-erl-hierarchy.md
source_hash: "a0ddb2f5"
translator: agent
reviewed_by: ""
---

Các nhóm ở bốn hàng đầu của bảng trong @sec:erl-program chứa nhau. Ý tưởng thứ hai của Klein là thứ tự này của các nhóm là một thứ tự của các hình học, trong đó các định lý chỉ đi theo một chiều.

::: theorem thm:erl-hierarchy (Dãy các nhóm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Đồng nhất $\mathbb{R}^2$ với bản đồ afin $z \ne 0$ của $\mathbb{RP}^2$ (@def:rpp-affine-chart), và đồng nhất một ánh xạ afin $x \mapsto Mx + t$ với lớp của ma trận khối có các hàng $(M, t)$ và $(0, 1)$. Khi đó
$$\mathrm{E}(2) \subset \mathrm{Sim}(2) \subset \mathrm{AGL}_2(\mathbb{R}) \subset \mathrm{PGL}_3(\mathbb{R}),$$
mỗi bao hàm là thực sự, và $\mathrm{AGL}_2(\mathbb{R})$ là nhóm con gồm các phép biến đổi xạ ảnh biến đường thẳng $z = 0$ lên chính nó. Mỗi bất biến của một nhóm lớn hơn, trên các hình của bản đồ, là một bất biến của mỗi nhóm nhỏ hơn.
:::

::: proof
Một phép đẳng cự là một phép đồng dạng với tỉ số $1$. Theo @prop:ipl-similarity-form, một phép đồng dạng có dạng $x \mapsto kAx + b$ với $A$ trực giao, nên nó là afin với $M = kA$. Theo @prop:pmap-affine-maps, các ánh xạ afin đúng là các phép biến đổi xạ ảnh biến $z = 0$ lên chính nó, và chúng tác động lên bản đồ theo $x \mapsto Mx + t$. Ánh xạ $x \mapsto 2x$ là một phép đồng dạng và không là một phép đẳng cự. Phép trượt $(x, y) \mapsto (x + y, y)$ là afin, nhưng nó biến hai vectơ đơn vị $(1, 0)$ và $(0, 1)$ thành các vectơ có độ dài $1$ và $\sqrt{2}$, nên nó không là một phép đồng dạng. Ánh xạ xạ ảnh $[x : y : z] \mapsto [z : y : x]$ đưa đường thẳng $z = 0$ tới đường thẳng $x = 0$, nên nó không là afin. Cuối cùng, nếu $f(g \cdot F) = f(F)$ với mọi $g$ của một nhóm, thì điều này đúng với mọi $g$ của mỗi nhóm con.
:::

@fig:erl-hierarchy vẽ dãy này. Một định lý được chứng minh bằng các công cụ của một nhóm lớn hơn cũng là một định lý của mỗi nhóm nhỏ hơn. Một định lý của hình học xạ ảnh, như định lý Pascal, đúng trong mặt phẳng afin và trong mặt phẳng Euclid. Một định lý của hình học Euclid không nhất thiết là một định lý của hình học afin: nó có thể nói về một tính chất, như một góc vuông, mà một ánh xạ afin không giữ.

::: figure fig:erl-hierarchy {fig=g2-erl-hierarchy width=0.9}
Dãy các nhóm phẳng của @thm:erl-hierarchy, từ nhóm nhỏ nhất ở dưới tới nhóm lớn nhất ở trên, cùng với các bất biến mà mỗi nhóm thêm vào so với nhóm phía trên nó. Mỗi mũi tên là một bao hàm của các nhóm.
:::

## Chuyển một chứng minh

Dãy này cũng có ích bên trong một hình học. Để chứng minh một tính chất bất biến, trước hết ta có thể đưa hình tới một vị trí mà ở đó chứng minh ngắn.

::: proposition prop:erl-transfer (Chứng minh trên một hình của mỗi quỹ đạo)
Cho một nhóm $G$ tác động lên một tập $\mathcal{F}$ các hình, và cho $P$ là một tính chất bất biến của các hình này. Nếu $P$ đúng với một hình của mỗi quỹ đạo, thì $P$ đúng với mọi hình của $\mathcal{F}$. Đặc biệt, nếu $G$ tác động bắc cầu lên $\mathcal{F}$, thì chỉ cần chứng minh $P$ cho một hình.
:::

::: proof
Cho $F$ thuộc $\mathcal{F}$. Quỹ đạo của nó chứa một hình $F_0$ mà $P$ đúng với nó, nên $F = g \cdot F_0$ với một $g$ nào đó. Vì $P$ là bất biến, $P(F) = P(g \cdot F_0) = P(F_0)$, và điều này đúng.
:::

::: lean prop:erl-transfer
:::

Nhóm càng lớn thì càng ít quỹ đạo, và càng ít trường hợp riêng phải chứng minh. Vì vậy ta chọn nhóm lớn nhất giữ tính chất đó.

::: example ex:erl-medians (Các đường trung tuyến đồng quy)
Cho $\mathcal{F}$ là tập các tam giác của mặt phẳng, và cho $P$ nói rằng ba đường trung tuyến gặp nhau tại một điểm và điểm này chia mỗi đường trung tuyến theo tỉ số $2 : 1$. Các ánh xạ afin giữ đường thẳng, trung điểm và tỉ số trên một đường thẳng (@prop:afg-ratio-kept), nên $P$ là một tính chất bất biến của hình học afin. Theo @thm:afg-maps-basis, nhóm $\mathrm{AGL}_2(\mathbb{R})$ tác động bắc cầu lên các tam giác. Vậy chỉ cần chứng minh $P$ cho tam giác đều có các đỉnh $A = (1, 0)$, $B = (-\tfrac12, \tfrac{\sqrt 3}{2})$ và $C = (-\tfrac12, -\tfrac{\sqrt 3}{2})$. Trung điểm của $BC$ là $(-\tfrac12, 0)$, nên đường trung tuyến từ $A$ là đoạn của trục $x$ từ $(1, 0)$ tới $(-\tfrac12, 0)$, và nó đi qua $0$ với tỉ số $1 : \tfrac12 = 2 : 1$. Phép quay góc $2\pi/3$ quanh $0$ hoán vị $A$, $B$ và $C$ và biến các đường trung tuyến thành nhau, nên cả ba đều đi qua $0$ với cùng tỉ số. @fig:erl-transfer vẽ phép chuyển này.
:::

::: figure fig:erl-transfer {fig=g2-erl-transfer width=0.9}
Trái: tam giác đều, có các đường trung tuyến gặp nhau tại tâm của nó và là các trục đối xứng của nó. Phải: ảnh của nó qua một ánh xạ afin $f$. Các đường trung tuyến đi tới các đường trung tuyến, vì $f$ giữ trung điểm, nên chúng vẫn gặp nhau, tại $f(0)$, theo tỉ số $2 : 1$.
:::

Chương 5 đã chứng minh cùng kết quả bằng tọa độ trọng tâm (@prop:afg-centroid). Ở đây chứng minh không cần tính toán gì cả, chỉ cần tính đối xứng của một tam giác. Cùng phương pháp này thất bại với các đường cao, dù chúng cũng gặp nhau: một ánh xạ afin không biến đường cao thành đường cao, nên tính chất này không là afin, và ta không thể đưa nó về tam giác đều.

::: example ex:erl-pascal-circle (Định lý Pascal từ một đường tròn)
Định lý Pascal (@thm:pmap-pascal) nói về sáu điểm trên một cônic và về các đường thẳng qua chúng, nên nó là một tính chất bất biến của hình học xạ ảnh. Theo @thm:pmap-conic-normal-form, mỗi cônic là ảnh của mỗi cônic khác qua một phép biến đổi xạ ảnh, và phép này mang sáu điểm trên một cônic tới sáu điểm trên cônic kia. Vậy chỉ cần chứng minh định lý Pascal cho sáu điểm trên một cônic, chẳng hạn đường tròn đơn vị. Trên đường tròn ta có thể dùng các công cụ của hình học Euclid, như góc nội tiếp, dù định lý không hề nói về góc.
:::

::: check chk:erl-hierarchy
1. “Điểm $M$ là trung điểm của $AB$” có phải là một tính chất bất biến của $\mathrm{PGL}_3(\mathbb{R})$ trên các hình của bản đồ không?
2. Nhóm nào của dãy là nhóm lớn nhất giữ tính chất “các đường thẳng $\ell$ và $m$ song song”?
3. Vì sao ta không thể chứng minh rằng các đường phân giác của một tam giác gặp nhau bằng cách đưa tam giác về một tam giác đều?
:::
