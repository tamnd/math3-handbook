---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/summary.md
source_hash: "2d1b87a2"
translator: agent
reviewed_by: ""
---

- Với một vành chia $D$, các không gian con của không gian phải $D^3$ cho một mặt phẳng xạ ảnh $\mathbf{P}^2(D)$. Các hệ số của một đường thẳng đứng ở bên trái. Mặt phẳng đối ngẫu là $\mathbf{P}^2(D^{\mathrm{op}})$, và hình Desargues khép kín (@thm:dsrg-plane, @thm:dsrg-desargues).
- Một mặt phẳng là $(C, l)$-bắc cầu khi và chỉ khi nó là $(C, l)$-Desargues. Vậy nó là mặt phẳng Desargues khi và chỉ khi nó có mọi phép cộng tuyến có tâm có thể có (@def:dsrg-transitive, @thm:dsrg-baer, @cor:dsrg-all).
- Nếu mọi phép elation với trục $l$ đều tồn tại, thì chúng tạo thành một nhóm abel $T$, và với hai điểm bất kỳ $P$ và $P'$ không nằm trên $l$, có đúng một phần tử biến $P$ thành $P'$. Các tự đồng cấu giữ nguyên mỗi tâm tạo thành một vành chia $K$ (@lem:dsrg-translations, @lem:dsrg-kernel).
- Nếu cũng có mọi phép vị tự xạ ảnh với trục $l$ và một tâm $O$, thì mặt phẳng là $\mathbf{P}^2(D)$ với $D = K^{\mathrm{op}}$. Vậy các mặt phẳng Desargues là các mặt phẳng trên các vành chia, và mặt phẳng xác định $D$ (@thm:dsrg-coordinates).
- Trong một mặt phẳng Desargues, tổng và tích của hai điểm của một đường thẳng có thể được vẽ với một điểm phụ. Kết quả không phụ thuộc vào điểm này, và vành là $D$ (@prop:dsrg-drawing).
- Mỗi mặt phẳng Pappus là một mặt phẳng Desargues. Chứng minh dùng ba bảng Pappus, kể cả khi một tam giác nội tiếp trong tam giác kia (@thm:dsrg-hessenberg).
- Các mặt phẳng Pappus là các mặt phẳng trên các trường, và mỗi mặt phẳng Desargues hữu hạn là một trong các mặt phẳng đó (@cor:dsrg-pappian, @cor:dsrg-finite).
- Ba điểm chéo của một tứ đỉnh của $\mathbf{P}^2(D)$ cùng nằm trên một đường thẳng khi và chỉ khi $2 = 0$ trong $D$ (@prop:dsrg-fano).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{P}^2(D)$ | mặt phẳng xạ ảnh trên vành chia $D$ | @sec:dsrg-plane |
| $[v]$ | điểm $\{ v \lambda : \lambda \in D \}$ | @sec:dsrg-plane |
| $X$, $Y$, $Z$ | các điểm chung của các cạnh trong hình Desargues | @sec:dsrg-plane |
| $\Gamma(C, l)$ | các phép cộng tuyến với tâm $C$ và trục $l$, cùng với $1$ | @sec:dsrg-baer |
| $T$, $T_C$ | các phép elation với trục $l$, và các phép elation với tâm $C$, mỗi tập cùng với $0$ | @sec:dsrg-coordinates |
| $K$ | hạt nhân của nhóm phép tịnh tiến $T$ | @sec:dsrg-coordinates |
| $D$ | vành chia $K^{\mathrm{op}}$ | @sec:dsrg-coordinates |
| $m^*$ | các điểm của $m$ không nằm trên $l$ | @sec:dsrg-drawing |
| $A + B$, $A \cdot B$ | tổng và tích của hai điểm bằng hình vẽ | @sec:dsrg-drawing |
| $C_{ij}$ | các điểm giao chéo của một bảng Pappus | @sec:dsrg-pappus |
