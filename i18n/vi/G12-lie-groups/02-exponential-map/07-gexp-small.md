---
title: "Không có nhóm con nhỏ"
source: content/G12-lie-groups/02-exponential-map/07-gexp-small.md
source_hash: "2e143cc5"
translator: agent
reviewed_by: ""
---

Đường tròn có nhiều nhóm con hữu hạn, nhưng chỉ $\{1\}$ ở lại gần $1$. Nếu $z = e^{i\theta}$ với $0 < |\theta| < 120^\circ$ thì ta nhân đôi góc cho đến khi nó ít nhất là $120^\circ$. Lúc đó nó nhỏ hơn $240^\circ$, nên lũy thừa của $z$ nằm ngoài cung $|\theta| < 120^\circ$. Lập luận này dùng được trong mỗi nhóm Lie. Một nhóm tôpô là một **nhóm không có nhóm con nhỏ** nếu một lân cận nào đó của $e$ không chứa nhóm con nào ngoài $\{e\}$.

::: proposition prop:gexp-no-small-subgroups (Các nhóm Lie không có nhóm con nhỏ) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Mỗi nhóm Lie là một nhóm không có nhóm con nhỏ.
:::

::: proof
Cho $\exp$ là đơn ánh trên quả cầu mở $B_{2\rho}$ của $\mathfrak{g}$, và là một phép đồng phôi từ nó lên một tập mở. Cho $U = \exp B_\rho$, và cho $g = \exp X \in U$ với $X \ne 0$. Lấy số nguyên lớn nhất $m \ge 0$ với $2^m |X| < \rho$. Khi đó $\rho \le 2^{m + 1} |X| < 2\rho$. Vậy $g^{2^{m + 1}} = \exp(2^{m + 1} X)$ là ảnh của một điểm của $B_{2\rho}$ nằm ngoài $B_\rho$ (@fig:gexp-small), và nó không nằm trong $U$. Vậy không nhóm con nào bên trong $U$ chứa $g$.
:::

::: figure fig:gexp-small {fig=g12-gexp-small width=0.75}
Một lân cận $U = \exp B_\rho$ trong tọa độ loại một. Phép nhân đôi đưa mỗi phần tử khác $e$ ra khỏi $U$, và nó rơi vào vành giữa $B_\rho$ và $B_{2\rho}$, nơi $\exp$ vẫn là đơn ánh.
:::

::: example ex:gexp-small-subgroups (Hai nhóm compact có các nhóm con nhỏ)
1. Cho $G = \prod_{k \ge 1} S^1$ với [[product-topology|tôpô tích]], một nhóm compact. Một lân cận của $e$ chỉ đặt điều kiện lên hữu hạn thừa số. Vậy nó chứa nhóm con gồm mọi $(z_k)$ có $z_1 = \dots = z_N = 1$ với một $N$ nào đó.
2. Cho $G = \mathbb{Z}_p$ là nhóm cộng của các [[p-adic-number|số nguyên p-adic]] (@def:cmpl-p-adic-numbers). Các quả cầu $p^m \mathbb{Z}_p$ là các nhóm con, và chúng tạo thành một cơ sở lân cận của $0$.

Vậy không nhóm nào trong hai nhóm là một nhóm Lie. Các thương theo các nhóm con nhỏ này là các nhóm Lie: $T^N$ và nhóm hữu hạn $\mathbb{Z}_p/p^m\mathbb{Z}_p$.
:::

## Bài toán thứ năm của Hilbert

Năm 1900, Hilbert hỏi rằng lý thuyết của Lie về các nhóm phép biến đổi có thể được dựng đến đâu mà không cần giả thiết các hàm khả vi [@hilbert1902b]. Với một nhóm tác động lên chính nó, câu hỏi là: những nhóm tôpô nào là nhóm Lie?

::: theorem thm:gexp-gleason-yamabe (Gleason và Yamabe) {lean="none: chứng minh cần lý thuyết cấu trúc của các nhóm compact địa phương, mà Mathlib không có"}
Cho $G$ là một nhóm tôpô Hausdorff compact địa phương.

1. Với mỗi lân cận $U$ của $e$ có một nhóm con mở $G'$ của $G$ và một nhóm con chuẩn tắc compact $K \subseteq U$ của $G'$ sao cho $G'/K$ là một nhóm Lie.
2. Nếu tôpô của $G$ có một cơ sở đếm được và $G$ không có nhóm con nhỏ thì $G$ là một nhóm Lie.
3. Nếu $G$ là một đa tạp tôpô thì $G$ là một nhóm Lie.
:::

Ta phát biểu định lý này mà không chứng minh. Chứng minh nằm trong [@tao2014, Chapter 5], và không chứng minh nào về sau của cuốn sách này dùng định lý. Phần 2 suy ra từ phần 1 và @thm:gexp-continuous-smooth. Chọn $U$ không có nhóm con nào ngoài $\{e\}$. Khi đó $K = \{e\}$, và nhóm con mở $G'$ là một nhóm Lie. Với $g \in G$, phép liên hợp bởi $g$ là một đồng cấu liên tục từ nhóm con mở $G' \cap g^{-1} G' g$ đến $G'$, nên nó trơn. Vậy các bản đồ của $G'$, đưa sang các lớp kề $gG'$, làm cho $G$ thành một nhóm Lie.

Hai kết quả về sau dùng các ý tưởng như vậy, và ta mô tả chúng bằng lời. Một tập hữu hạn $A$ trong một nhóm, với $e \in A$ và $A = A^{-1}$, là một nhóm xấp xỉ nếu các tích $ab$ với $a, b \in A$ được phủ bởi một số bị chặn các tịnh tiến của $A$. Breuillard, Green và Tao chứng minh rằng các tập như vậy, sai khác một thừa số bị chặn, được dựng từ các nhóm hữu hạn và các nhóm lũy linh [@breuillardgreentao2012]. Chứng minh của họ chuyển qua một giới hạn là một nhóm compact địa phương, và ở đó nó dùng định lý Gleason và Yamabe. Thứ hai, cho một nhóm compact địa phương tác động trung thành lên một đa tạp liên thông có số chiều $3$. Pardon chứng minh rằng nhóm đó là một nhóm Lie [@pardon2013]. Với số chiều bất kỳ, đây là giả thuyết của Hilbert và Smith. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố một chứng minh [@openai2026ab]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

::: check chk:gexp-small
1. Cung đóng $|\theta| \le 120^\circ$ của $S^1$ có chứa một nhóm con nào khác $\{1\}$ không?
2. $\mathbb{Q}$ với tôpô của $\mathbb{R}$ có phải là một nhóm không có nhóm con nhỏ không? Nó có compact địa phương không?
3. Với $G = \mathbb{Z}_p$ và lân cận $U = p^m \mathbb{Z}_p$, tìm các nhóm $G'$ và $K$ của phần 1 của @thm:gexp-gleason-yamabe.
:::
