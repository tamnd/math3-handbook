---
title: "Lược đồ trong Lean, và con đường tiếp theo"
source: content/G13-schemes/12-functor-of-points/09-fop-next.md
source_hash: "973531b5"
translator: agent
reviewed_by: ""
---

## Trong Mathlib

Thư viện Mathlib [@mathlib2026] định nghĩa một lược đồ là một không gian vành địa phương mà một cách địa phương là phổ của một vành, như trong Chương 3. Hàm tử $h_X$ là `CategoryTheory.yoneda.obj X`. *Tôpô Zariski* trên phạm trù các lược đồ là một danh sách các họ được tính là phủ, `AlgebraicGeometry.Scheme.zariskiTopology`. Một instance có tên `subcanonical_zariskiTopology` là @prop:fop-sheaf, và @thm:fop-representable là `AlgebraicGeometry.Scheme.LocalRepresentability.isRepresentable`. Một lược đồ nhóm là một đối tượng nhóm `CategoryTheory.GrpObj` trong phạm trù các $S$-lược đồ. Với các lược đồ afin, đây là một đại số Hopf. Hàm tử Grassmann cũng đã có ở đó với tên `Module.Grassmannian.functor`, với các thương thay cho các không gian con. Trong tệp này, định lý nói rằng có một lược đồ biểu diễn nó vẫn nằm trong danh sách những việc chưa làm xong.

Các nhà toán học cũng đã hình thức hóa những đối tượng mới hơn nhiều. Năm 2020, Buzzard, Commelin và Massot định nghĩa các không gian perfectoid trong Lean [@buzzardcommelinmassot2020]. Tháng 12 năm 2020, Scholze đề nghị một chứng minh hình thức cho một định lý về các không gian vectơ lỏng [@scholze2022]. Một nhóm quanh Commelin hoàn thành nó năm 2022 [@leanliquid2022]. Dự án *Liquid Tensor Experiment* này cần các tập cô đặc, và nay chúng có trong Mathlib với tên `Condensed`.

## Bốn con đường

Từ đây bạn có thể đi đâu? Trong @fig:fop-map bạn thấy bốn tập sách.

::: figure fig:fop-map {fig=g13-fop-map width=0.95}
Bốn con đường đi từ tập này. Mỗi ô cho biết con đường bắt đầu từ phần nào của G13.
:::

*Đối đồng điều của lược đồ (G14).* Với một lược đồ con đóng $Z \subseteq X$, không phải mọi lát cắt của $\mathcal{O}_Z(n)$ đều là thu hẹp của một lát cắt trên $X$. Các nhóm đối đồng điều đo phần còn thiếu. Nhờ chúng, các định lý mà tập này chỉ phát biểu sẽ có chứng minh, chẳng hạn tính không đổi của đa thức Hilbert.

*Đối đồng điều étale (G19).* Điều kiện bó của @def:fop-sheaf dùng các phủ gồm các tập con mở. Ta có thể lấy các ánh xạ étale làm phủ, hoặc các ánh xạ phẳng trung thành và tựa compact. Hàm tử của một lược đồ vẫn là một bó đối với chúng, và bước chính là phép hạ xuống của Chương 11. Tôpô mịn hơn này cho các nhóm đối đồng điều giúp đếm các điểm trên các trường hữu hạn.

*Stack và moduli (G23).* Các đường cong giống $g$ không có không gian moduli mịn. Một stack gửi $T$ đến một phạm trù các họ chứ không chỉ đến một tập hợp.

*Toán học cô đặc (X6).* Ở đây các đối tượng thử không phải là các vành. Chúng là các tập profinite, tức là các giới hạn của các tập hữu hạn, chẳng hạn các số nguyên $p$-adic. Một *tập cô đặc* là một hàm tử trên chúng và là một bó đối với các phủ gồm hữu hạn ánh xạ mà gộp lại là toàn ánh. Vậy một không gian tôpô $X$ trở thành hàm tử $T \mapsto \{\text{các ánh xạ liên tục } T \to X\}$. Bạn đã gặp tất cả các ý tưởng ở đây: các đối tượng thử, các phủ, các bó và bổ đề Yoneda.

::: check chk:fop-next
1. Khẳng định nào của chương này nói rằng tôpô Zariski là “subcanonical”, tức là mỗi hàm tử $h_X$ là một bó?
2. Trong Mathlib, một điểm của lược đồ Grassmann là một thương. Thương nào của $A^n$ ứng với một hạng tử trực tiếp $W$ có hạng $r$, và hạng của thương đó là bao nhiêu?
3. Cho $T$ là một tập profinite có vô hạn điểm. Vì sao một ánh xạ $T \to \mathbb{R}$ cho nhiều thông tin hơn một họ số thực?
:::
