---
title: Tóm tắt
source: content/G4-manifolds/03-submersions-immersions/summary.md
source_hash: "92b6efe6"
translator: agent
reviewed_by: ""
---

- Hạng của một ánh xạ trơn $F$ tại $p$ là hạng của $dF_p$ (@def:sie-rank). Một phép dìm có vi phân đơn ánh tại mỗi điểm, và một phép ngập có vi phân toàn ánh (@def:sie-immersion, @def:sie-submersion). Gần một điểm, hạng chỉ có thể tăng (@prop:sie-rank-semicontinuous). Hàm độ cao trên mặt xuyến dựng đứng giảm hạng tại bốn điểm, và hình số tám $(\sin 2t, \sin t)$ là một phép dìm đơn ánh.
- Định lý hạng: trong các bản đồ thích hợp, một ánh xạ có hạng không đổi $r$ có dạng $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^r, 0, \dots, 0)$ (@thm:sie-rank-theorem). Chứng minh dùng định lý hàm ngược hai lần. Về mặt địa phương, phép dìm là phép bao hàm và phép ngập là phép chiếu (@cor:sie-local-forms).
- Một phép nhúng trơn là một phép dìm đồng thời là đồng phôi lên ảnh của nó (@def:sie-smooth-embedding). Hình số tám trên một khoảng mở và đường thẳng trù mật có hệ số góc vô tỉ trên mặt xuyến là những phép dìm đơn ánh nhưng không phải phép nhúng (@prop:sie-figure-eight, @prop:sie-dense-line). Một phép dìm đơn ánh riêng, chẳng hạn một phép dìm đơn ánh từ một đa tạp compact, là một phép nhúng (@thm:sie-proper-embedding).
- Một đa tạp con nhúng là một tập con với tôpô không gian con và một cấu trúc trơn làm cho phép bao hàm là một phép nhúng (@def:sie-embedded-submanifold). Một tập con là đa tạp con nhúng khi và chỉ khi nó có các bản đồ lát cắt, và khi đó cấu trúc của nó là duy nhất (@thm:sie-slice-chart). Đồ thị của các ánh xạ trơn và ảnh của các phép nhúng là những ví dụ (@prop:sie-graph). Không gian tiếp xúc $T_pS$ là một không gian con của $T_pM$, gồm vận tốc của các đường cong trong $S$ (@prop:sie-tangent-subspace).
- Một điểm tới hạn của $F$ là một điểm mà tại đó $dF_p$ không toàn ánh, và một giá trị chính quy là một giá trị mà tập mức của nó không chứa điểm tới hạn nào (@def:sie-critical-point, @def:sie-regular-value). Một tập mức chính quy $F^{-1}(c)$ là một đa tạp con nhúng đóng có số chiều $m - n$, với $T_pS = \ker dF_p$ (@thm:sie-regular-level-set). Mặt nón $x^2 + y^2 = z^2$ tại giá trị tới hạn $0$ không phải là một đa tạp con.
- Các mặt cầu, $O(n)$ có số chiều $n(n-1)/2$ với $T_I O(n)$ là các ma trận phản xứng, $SO(n)$, $SL(n, \mathbb{R})$ có số chiều $n^2 - 1$ và $O(2, 1)$ có số chiều $3$ là các tập mức chính quy (@prop:sie-orthogonal-group, @prop:sie-lorentz). Các bản đồ Cayley của $SO(3)$ cho cùng một cấu trúc (@prop:sie-so3).
- Một ánh xạ trơn là phép ngập khi và chỉ khi nó có lát cắt địa phương đi qua mỗi điểm (@thm:sie-submersion-sections). Phép ngập là ánh xạ mở (@prop:sie-open-map), và một ánh xạ đi ra từ đích của một phép ngập toàn ánh là trơn khi hợp của nó với phép ngập là trơn (@cor:sie-characteristic).
- Ánh xạ Hopf $H(z_1, z_2) = (2 z_1 \bar{z}_2, |z_1|^2 - |z_2|^2)$ là một phép ngập từ $S^3$ lên $S^2$ có các thớ là các đường tròn $\lambda z$ (@prop:sie-hopf-map). Trong hình chiếu nổi, hai thớ bất kỳ là hai đường tròn móc vào nhau.
- Một đa tạp con dìm có một tôpô và một cấu trúc trơn làm cho phép bao hàm là một phép dìm (@def:sie-immersed-submanifold). Hình số tám có hai cấu trúc như vậy. Một ánh xạ trơn vào $M$ lấy giá trị trong $S$ là trơn vào $S$ khi nó liên tục vào $S$, và luôn như vậy khi $S$ là đa tạp con nhúng (@thm:sie-immersed-smooth).
- Các mặt chính quy của G3 là các đa tạp con nhúng có số chiều $2$ của $\mathbb{R}^3$, và các định lý về đồ thị và tập mức của G3 là các trường hợp riêng của chương này (@sec:sie-link-g3).
- Trên máy tính, hạng của một ma trận Jacobi là số giá trị kỳ dị của nó lớn hơn một ngưỡng sai số (@alg:sie-rank). Vi phân của ánh xạ Hopf có các giá trị kỳ dị $2$, $2$ và $0$ tại mỗi điểm (@alg:sie-hopf).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{rank}_{p} F$ | hạng của một ánh xạ trơn $F$ tại một điểm $p$, tức là hạng của vi phân $dF_p$ của nó | @sec:sie-rank |
