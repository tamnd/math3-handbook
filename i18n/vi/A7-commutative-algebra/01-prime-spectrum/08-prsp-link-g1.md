---
title: "Liên kết: không gian tôpô"
source: content/A7-commutative-algebra/01-prime-spectrum/08-prsp-link-g1.md
source_hash: "b38af075"
translator: agent
reviewed_by: ""
---

Các Mục 1.3 đến 1.6 đã định nghĩa tại chỗ vài từ ngữ về tôpô. Bạn đọc đã biết G1 có thể đặt các phổ vào giữa các không gian của cuốn sách đó. Ngoài tính chất $T_0$, các phổ khác hẳn các không gian mêtric của giải tích ở hầu hết các tính chất tách. Các chương sau không phụ thuộc vào mục này.

## Phổ giữa các không gian tôpô {#sec:prsp-link-g1-spaces link=G1}

G1 định nghĩa một [[topological-space|không gian tôpô]] qua các tập mở của nó (@def:tsp-topology), và các tập đóng là phần bù của chúng (@def:tsp-closed). Ba quy tắc của ta cho các tập đóng chính là các tiên đề ấy sau khi lấy phần bù, và bao đóng của ta là bao đóng của @def:tsp-closure. Các tập $D(f)$ tạo thành một [[topology-basis|cơ sở]] theo nghĩa của @def:tsp-basis, theo @eq:prsp-basic-meet. Một đồng cấu vành cho một [[top-continuous-map|ánh xạ liên tục]] giữa các phổ theo @prop:prsp-functorial.

G1 gọi một không gian là [[top-compact-space|compact]] khi mọi phủ mở đều có một phủ con hữu hạn, không kèm tiên đề tách nào (@def:tcpt-compact). Theo nghĩa này, @prop:prsp-quasi-compact nói rằng $\operatorname{Spec} A$ là compact. Các sách đại số thường nói tựa compact, vì Bourbaki dành từ compact cho các không gian Hausdorff.

Các tiên đề tách cho thấy một phổ cách xa một không gian mêtric đến đâu.

- $\operatorname{Spec} A$ là một [[t0-space|không gian $T_0$]] (@def:sax-t0). Nếu $\mathfrak{p} \ne \mathfrak{q}$, một trong hai không nằm trong iđêan kia, chẳng hạn $\mathfrak{p} \not\subseteq \mathfrak{q}$. Khi đó $\mathfrak{q} \notin V(\mathfrak{p})$, nên tập mở $\operatorname{Spec} A \setminus V(\mathfrak{p})$ chứa $\mathfrak{q}$ và không chứa $\mathfrak{p}$.
- $\operatorname{Spec} A$ là một [[t1-space|không gian $T_1$]] (@def:sax-t1) đúng khi mọi điểm đều đóng, tức là khi mọi iđêan nguyên tố đều tối đại, hay tương đương $\dim A \le 0$. Vậy $\operatorname{Spec}\mathbb{Z}$ không là $T_1$.
- $\operatorname{Spec} A$ là một [[hausdorff-space|không gian Hausdorff]] (@def:tcpt-hausdorff) đúng khi mọi iđêan nguyên tố đều tối đại [@atiyahmacdonald1969, Chapter 3, Exercise 11]. Trong một không gian Hausdorff, mọi tập con bất khả quy chỉ gồm một điểm, vì hai điểm của nó sẽ có các lân cận mở rời nhau. Vậy $\operatorname{Spec}\mathbb{Z}$, vốn bất khả quy và vô hạn, rất xa với Hausdorff.

Theo @prop:tcon-clopen, $X$ là một [[top-connected-space|không gian liên thông]] (@def:tcon-connected) đúng khi $\emptyset$ và $X$ là các tập duy nhất của nó vừa mở vừa đóng. Đây là điều kiện của @prop:prsp-idempotents. Một không gian bất khả quy thì liên thông, vì một cách tách thành hai tập đóng khác rỗng rời nhau là một hợp của hai tập đóng khác $X$. Chiều ngược lại sai: hai trục tọa độ tạo thành một không gian liên thông nhưng không bất khả quy.

G1 không có từ cho không gian bất khả quy, vì một không gian Hausdorff bất khả quy chỉ là một điểm. Trên một tập vô hạn, [[cofinite-topology|tôpô đối hữu hạn]] là bất khả quy, và nó là tôpô của các điểm đóng của $\operatorname{Spec}\mathbb{C}[x]$. Phổ của $\mathbb{Z}_{(p)}$ trong @exr:prsp-localization-image là [[sierpinski-space|không gian Sierpiński]].

Những không gian nào là phổ? Một phổ là tựa compact và $T_0$. Các tập mở tựa compact của nó tạo thành một cơ sở và đóng với các giao hữu hạn, và mọi tập đóng bất khả quy đều có một điểm tổng quát. Hochster gọi một không gian có các tính chất này là một không gian phổ. Năm 1969 ông chứng minh rằng các tính chất này là đủ [@hochster1969]: một không gian tôpô đồng phôi với $\operatorname{Spec} A$ với một vành $A$ nào đó đúng khi nó là một không gian phổ. Ta phát biểu điều này mà không chứng minh. @exr:prsp-hochster yêu cầu chiều dễ. Vậy mọi không gian $T_0$ hữu hạn, vốn là không gian phổ, đều là một phổ.
