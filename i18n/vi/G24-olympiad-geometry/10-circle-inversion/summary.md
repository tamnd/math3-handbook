---
title: "Tóm tắt"
source: content/G24-olympiad-geometry/10-circle-inversion/summary.md
source_hash: "3883e4f0"
translator: agent
reviewed_by: ""
---

1. Phép nghịch đảo biến $P \ne O$ thành điểm $P'$ của tia $OP$ với $\lvert OP \rvert \lvert OP' \rvert = k^2$, và khi thực hiện nó hai lần, mọi điểm trở về chỗ cũ.
2. Đường thẳng đi qua $O$ biến thành chính nó. Đường thẳng không đi qua $O$ biến thành đường tròn đi qua $O$, và ngược lại. Đường tròn không đi qua $O$ biến thành ảnh của nó qua phép vị tự có tỉ số $k^2 / \operatorname{pow}(O, \omega)$.
3. Phép nghịch đảo bảo toàn sự tiếp xúc và góc tại các điểm khác $O$. Một đường tròn khác đường tròn nghịch đảo $\Gamma$ là ảnh của chính nó khi và chỉ khi nó trực giao với $\Gamma$. Một phép nghịch đảo có tâm tại một điểm giới hạn biến hai đường tròn thành hai đường tròn đồng tâm.
4. Tại một đỉnh $A$, phép nghịch đảo với $k^2 = bc$, rồi phép đối xứng qua đường phân giác, đổi chỗ $B$ và $C$, và đổi chỗ đường thẳng $BC$ và đường tròn ngoại tiếp.
5. Hãy chọn tâm nghịch đảo tại một điểm mà nhiều đường tròn cùng đi qua.

## Các định lý của chương

| Kết quả | Nội dung | Nhãn |
| --- | --- | --- |
| công thức khoảng cách | $\lvert A'B' \rvert = k^2 \lvert AB \rvert / (\lvert OA \rvert \lvert OB \rvert)$ | @lem:ivc-similar |
| đường thẳng và đường tròn | ảnh của mọi đường thẳng và mọi đường tròn | @thm:ivc-line-circle |
| tiếp xúc | sự tiếp xúc tại $T \ne O$ được bảo toàn | @prop:ivc-tangent |
| góc | góc giữa hai đường cong tại một điểm khác $O$ được bảo toàn | @prop:ivc-angle |
| đường tròn trực giao | với $\omega \ne \Gamma$: $\omega' = \omega$ khi và chỉ khi $\omega$ trực giao với $\Gamma$ | @thm:ivc-orthogonal |
| đường tròn biến thành chính nó | phép nghịch đảo có tâm $P$ và $k^2 = \operatorname{pow}(P, \omega) > 0$ biến $\omega$ thành chính nó | @prop:ivc-power-circle |
| hai đường tròn đồng tâm | sau phép nghịch đảo có tâm tại một điểm giới hạn, hai đường tròn trở thành đồng tâm | @thm:ivc-concentric |
| bất đẳng thức Ptolemy | $\lvert AC \rvert \lvert BD \rvert \le \lvert AB \rvert \lvert CD \rvert + \lvert AD \rvert \lvert BC \rvert$ | @prop:ivc-ptolemy |
| chuỗi Steiner | nếu một chuỗi gồm $n$ đường tròn khép kín thì mọi chuỗi gồm $n$ đường tròn đều khép kín | @thm:ivc-steiner |
| phép biến hình tại một đỉnh | $\Phi$ đổi chỗ $B$ và $C$, và đổi chỗ đường thẳng $BC$ và đường tròn ngoại tiếp | @prop:ivc-root-bc |
| đường tròn tiếp xúc với $AB$, $AC$ và đường tròn ngoại tiếp | $I$ hoặc $I_a$ là trung điểm của đoạn thẳng nối hai tiếp điểm trên $AB$ và $AC$ | @thm:ivc-mixtilinear |

## Các ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P'$ | ảnh của $P$ qua phép nghịch đảo | @sec:ivc-map |
| $\Phi$ | phép nghịch đảo có tâm $A$ và $k^2 = bc$, rồi phép đối xứng qua đường phân giác | @sec:ivc-vertex |
