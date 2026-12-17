---
title: Hình học như một nhóm
source: content/G2-classical-geometry/12-erlangen/01-erl-program.md
source_hash: "d312b352"
translator: agent
reviewed_by: ""
---

Mỗi chương của tập này cố định một tập điểm và một nhóm các ánh xạ của nó. Khi đó các định lý chỉ nói về những tính chất mà các ánh xạ giữ: độ dài trong Chương 2, tỉ số trên một đường thẳng trong Chương 5, tỉ số kép trong Chương 9. Klein biến thói quen này thành một định nghĩa.

::: definition def:erl-klein-geometry (Hình học Klein)
Một **hình học Klein** là một cặp $(X, G)$ gồm một tập $X$ và một nhóm $G$ tác động (@def:act-action) bắc cầu (@def:act-fixed-points) lên $X$. Các phần tử của $X$ là các điểm của nó, và một hình là một tập con của $X$. Hai hình $F$ và $F'$ bằng nhau khi $F' = g \cdot F$ với một $g$ nào đó thuộc $G$.
:::

Vì $G$ là một nhóm, quan hệ bằng nhau là một quan hệ tương đương: phần tử đơn vị cho $F = 1 \cdot F$, phần tử nghịch đảo đảo chiều $F' = g \cdot F$, và tích nối hai quan hệ bằng nhau. Các lớp là các quỹ đạo của $G$ trên tập các hình. Ta đòi hỏi $G$ đưa mỗi điểm tới mỗi điểm, để không điểm nào đặc biệt. Một hình học có một điểm đặc biệt, như mặt phẳng với các phép quay quanh $0$, là một hình học nhỏ hơn nằm trong một hình học thuần nhất.

::: definition def:erl-invariant (Bất biến)
Cho $(X, G)$ là một hình học Klein, và cho $\mathcal{F}$ là một tập các hình, hoặc các danh sách điểm, sao cho $g \cdot F$ thuộc $\mathcal{F}$ với mỗi $F$ thuộc $\mathcal{F}$ và $g$ thuộc $G$. Một **bất biến** trên $\mathcal{F}$ là một ánh xạ $f$ từ $\mathcal{F}$ tới một tập nào đó với $f(g \cdot F) = f(F)$ với mọi $g$ và $F$. Nó là một **bất biến đầy đủ** khi $f(F) = f(F')$ kéo theo $F$ và $F'$ bằng nhau. Một tính chất của các hình là bất biến khi ánh xạ tới $\{\text{đúng}, \text{sai}\}$ mà nó xác định là một bất biến.
:::

Một bất biến đầy đủ phân loại các hình: nó không đổi trên mỗi quỹ đạo và nhận các giá trị khác nhau trên các quỹ đạo khác nhau. Một định lý của hình học là một mệnh đề về các tính chất bất biến.

::: example ex:erl-triangles (Tam giác trong bốn hình học)
Cho $\mathcal{F}$ là tập các bộ ba $(A, B, C)$ gồm các điểm của mặt phẳng không cùng nằm trên một đường thẳng.

1. Với $\mathrm{E}(2)$, ba độ dài cạnh tạo thành một bất biến đầy đủ, theo @cor:ipl-triangles.
2. Với các phép đồng dạng của @def:ipl-similarity, ba góc tạo thành một bất biến đầy đủ: khi các góc bằng nhau, một phép đồng dạng với tỉ số $|A'B'| / |AB|$ biến $ABC$ thành một tam giác có các cạnh của $A'B'C'$.
3. Với nhóm afin $\mathrm{AGL}_2(\mathbb{R})$, hai tam giác bất kỳ đều bằng nhau, theo @thm:afg-maps-basis. Chỉ các ánh xạ hằng là bất biến trên $\mathcal{F}$.
4. Với $\mathrm{PGL}_3(\mathbb{R})$ tác động lên $\mathbb{RP}^2$, ngay cả hai danh sách bất kỳ gồm bốn điểm, không có ba điểm nào thẳng hàng, cũng bằng nhau, theo @thm:pmap-frame.
:::

Nhóm càng lớn thì càng ít bất biến. Bảng dưới đây tập hợp các hình học của tập này. Mỗi nhóm tác động bắc cầu lên tập của nó: với mặt cầu đây là @thm:sph-isometries, và với $\mathbf{H}^2$ đây là @lem:hyb-transitive.

| Hình học | Điểm $X$ | Nhóm $G$ | Vài bất biến |
| --- | --- | --- | --- |
| Euclid | $\mathbb{R}^2$ | $\mathrm{E}(2)$ | khoảng cách, góc, diện tích |
| đồng dạng | $\mathbb{R}^2$ | $\mathrm{Sim}(2)$ | góc, tỉ số của hai khoảng cách |
| afin | $\mathbb{R}^2$ | $\mathrm{AGL}_2(\mathbb{R})$ | tính song song, tỉ số trên một đường thẳng, tỉ số của hai diện tích |
| xạ ảnh | $\mathbb{RP}^2$ | $\mathrm{PGL}_3(\mathbb{R})$ | liên thuộc, tỉ số kép |
| cầu | $S^2$ | $\mathrm{O}(3)$ | khoảng cách cầu, góc, diện tích |
| eliptic | $\mathbb{RP}^2$ | $\mathrm{O}(3) / \{\pm I\}$ | khoảng cách eliptic, góc |
| hyperbolic | $\mathbf{H}^2$ | $\mathrm{O}^+(2,1)$ | khoảng cách hyperbolic, góc, diện tích |

Ở đây $\mathrm{Sim}(2)$ là nhóm các phép đồng dạng của mặt phẳng. Một bất biến cũng có thể phân biệt các hình học. Trong mỗi mặt phẳng trong ba mặt phẳng metric, tổng các góc của một tam giác là một bất biến, vì các phép đẳng cự giữ góc. Trong $\mathrm{E}^2$ nó bằng $\pi$ với mọi tam giác, trên $S^2$ nó lớn hơn $\pi$ (@thm:sph-girard), và trong $\mathbf{H}^2$ nó nhỏ hơn $\pi$ (@thm:hyb-angle-sum). @fig:erl-three-geometries vẽ ba trường hợp.

::: figure fig:erl-three-geometries {fig=g2-erl-three-geometries width=1.0}
Ba tam giác có độ dài các cạnh $1$, $1$ và $1.2$. Trái: trên mặt cầu đơn vị tổng các góc là $3.70 > \pi$. Giữa: trong mặt phẳng nó là $\pi$. Phải: trong $\mathbf{H}^2$, vẽ trong mô hình Klein của @sec:erl-cayley-klein, nó là $2.72 < \pi$.
:::

Klein phát biểu chương trình này năm 1872, khi ông nhận chức tại khoa ở Erlangen [@klein1872], và nó được gọi là **chương trình Erlangen**. Theo ngôn ngữ của chương này, bài toán của ông là: cho một tập và một nhóm tác động lên nó, hãy nghiên cứu các tính chất của các hình mà nhóm giữ. Ông cũng đề nghị so sánh hai hình học bằng cách so sánh các nhóm của chúng. Hai mục tiếp theo đi theo kế hoạch này: @sec:erl-hierarchy so sánh các nhóm chứa nhau, và @sec:erl-homogeneous dựng lại tập $X$ từ nhóm.

::: check chk:erl-program
1. Độ dài của một đoạn thẳng có phải là một bất biến của hình học đồng dạng không? Trung điểm của một đoạn thẳng có được các ánh xạ afin giữ không?
2. Một đường tròn và một elip có bằng nhau trong hình học afin không? Trong hình học Euclid thì sao?
3. Hãy nêu một bất biến cho thấy không phép đẳng cự nào của $S^2$ biến một tam giác có các góc $\pi/2$, $\pi/2$, $\pi/2$ thành một tam giác có các góc nhỏ hơn.
:::
