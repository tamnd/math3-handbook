---
title: "Tóm tắt"
source: content/F10-topos-theory/03-sheaves-sites/summary.md
source_hash: "a0e045c0"
translator: agent
reviewed_by: ""
---

- Một tiền bó có thể không là bó theo hai cách: một họ tương thích không có phần tử dán, hoặc có hai phần tử dán.
- Phép dựng cộng $P^+$ lấy các họ tương thích trên các sàng phủ, sai khác sự trùng nhau trên một sàng phủ nhỏ hơn (@def:shfs-plus). Vì là một đối giới hạn lọc, nó cần một site nhỏ. Nó là tách, và nó là một bó nếu $P$ là tách (@thm:shfs-plus).
- Bó liên kết $\mathbf{a} P = P^{++}$ là liên hợp trái của phép bao hàm các bó, và $\mathbf{a}$ bảo toàn các giới hạn hữu hạn (@thm:shfs-sheafification). Nó biến thành đẳng cấu đúng các ánh xạ vừa là đơn ánh địa phương vừa là toàn ánh địa phương (@prop:shfs-local-iso).
- Các giới hạn và các vật lũy thừa của các bó là các giới hạn và các vật lũy thừa của các tiền bó. Một đối giới hạn của các bó là $\mathbf{a}$ của đối giới hạn của các tiền bó (@prop:shfs-limits-colimits, @prop:shfs-exponential).
- Một ánh xạ bó là đơn cấu khi và chỉ khi nó là đơn ánh tại mỗi giai đoạn, và là toàn cấu khi và chỉ khi nó là toàn ánh địa phương (@thm:shfs-epi). Một ánh xạ vừa là đơn cấu vừa là toàn cấu thì là một đẳng cấu (@cor:shfs-balanced). Trên đường tròn, ánh xạ mũ của các hàm liên tục là toàn cấu, nhưng không là toàn ánh trên cả đường tròn.
- Các sàng đóng tạo thành một bó $\Omega_J$, và bó này phân loại các bó con (@thm:shfs-classifier). Các bó con là các tiền bó con đóng (@lem:shfs-closed-sub).
- Các bó con của một bó tạo thành một đại số Heyting. Các phép giao và các phép kéo theo là của các tiền bó con, còn các phép hợp và các ảnh là các bao đóng (@prop:shfs-subsheaves, @prop:shfs-quantifiers).
- Nếu một phạm trù con đầy $\mathcal{D}$ phủ mỗi vật của một site, thì phép hạn chế lên $\mathcal{D}$ là một tương đương giữa các phạm trù bó (@thm:shfs-comparison). Một topos Grothendieck là một phạm trù tương đương với $\mathsf{Sh}(\mathcal{C}, J)$ với một site nhỏ nào đó (@def:shfs-grothendieck-topos).
- Các $G$-tập liên tục của một nhóm tôpô là các bó đối với tôpô nguyên tử trên site nhỏ $\mathcal{O}_G$ các quỹ đạo (@thm:shfs-continuous-g-sets).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Match}(S, P)$ | tập các họ tương thích của một tiền bó $P$ trên một sàng $S$ | @sec:shfs-plus |
| $P^{+}$ | phép dựng cộng của một tiền bó $P$ | @sec:shfs-plus |
| $\mathbf{a}$ | hàm tử bó liên kết | @sec:shfs-sheafification |
| $\overline{S}$ | bao đóng của một sàng $S$, hoặc của một tiền bó con, đối với một tôpô Grothendieck | @sec:shfs-classifier |
| $\Omega_J$ | bó các sàng đóng đối với một tôpô $J$ | @sec:shfs-classifier |
| $\exists_\varphi$ | ảnh của các bó con theo một ánh xạ bó $\varphi$ | @sec:shfs-subsheaves |
| $\forall_\varphi$ | ảnh phổ dụng của các bó con theo một ánh xạ bó $\varphi$ | @sec:shfs-subsheaves |
| $J_{\mathcal{D}}$ | tôpô cảm sinh trên một phạm trù con đầy trù mật $\mathcal{D}$ của một site | @sec:shfs-comparison |
| $\mathsf{B} G$ | phạm trù các $G$-tập liên tục của một nhóm tôpô $G$ | @sec:shfs-continuous-actions |
| $\mathcal{O}_G$ | site các quỹ đạo $G/U$ của một nhóm tôpô $G$, với $U$ là một nhóm con mở | @sec:shfs-continuous-actions |
