---
title: "Một đồ thị nhìn từ xa"
source: content/D7-extremal-combinatorics/04-regularity-lemma/01-szrl-opening.md
source_hash: "1cfc0191"
translator: agent
reviewed_by: ""
---

Ta hãy mô tả đồ thị của @fig:szrl-opening bằng các con số. Gọi $V_1, V_2, V_3$ là ba nhóm, mỗi nhóm 20 đỉnh. Trong khối có các hàng của $V_i$ và các cột của $V_j$, ta đếm các ô đen rồi chia cho số tất cả các ô, là $20 \cdot 20 = 400$.

| | $V_1$ | $V_2$ | $V_3$ |
| --- | --- | --- | --- |
| $V_1$ | 344 trên 400, 0.860 | 207 trên 400, 0.518 | 43 trên 400, 0.108 |
| $V_2$ | 207 trên 400, 0.518 | 50 trên 400, 0.125 | 326 trên 400, 0.815 |
| $V_3$ | 43 trên 400, 0.108 | 326 trên 400, 0.815 | 154 trên 400, 0.385 |

Số ô đen của cả ma trận là $344 + 50 + 154 + 2(207 + 43 + 326) = 1700 = 2 \cdot 850$, vì mỗi cạnh cho hai ô. Bảng này có sáu số khác nhau, thay cho $\binom{60}{2} = 1770$ câu trả lời “có” hoặc “không” mà ta cần để xác định đồ thị.

Lấy 10 đỉnh đầu tiên của $V_2$ và 10 đỉnh đầu tiên của $V_3$. Nếu khối của $V_2$ và $V_3$ là một màu xám đều thì khoảng 81 hoặc 82 trong số 100 ô giữa hai tập này là ô đen. Ta chưa hề nhìn vào các ô đó. Bảng còn dự đoán các con số khác. Ba đỉnh ngẫu nhiên, mỗi đỉnh lấy từ một nhóm, tạo thành một tam giác với xác suất khoảng $\frac{207}{400} \cdot \frac{326}{400} \cdot \frac{43}{400} \approx 0.0453$. Vậy có khoảng $0.0453 \cdot 20^3 \approx 363$ tam giác có một đỉnh trong mỗi nhóm.

Những dự đoán này có thể sai. Giả sử trong một khối có mật độ $\frac{1}{2}$, góc phần tư trên bên trái và góc phần tư dưới bên phải toàn màu đen, còn hai góc phần tư kia toàn màu trắng. Con số $\frac{1}{2}$ đúng với cả khối nhưng sai với mỗi góc phần tư. Một khối như vậy không phải là một màu xám đều. Ta có thể sửa điều này bằng cách chia mỗi nhóm trong hai nhóm thành hai nửa. Khi đó cả bốn khối mới đều có mật độ 0 hoặc 1, và mô tả là hoàn hảo.

Vậy có ba câu hỏi.

1. Khi nào một khối là một màu xám đều? Câu trả lời là một định nghĩa với một tham số $\varepsilon$, trong @sec:szrl-regular-pairs.
2. Nếu một mô tả chưa tốt, một mô tả mịn hơn có giúp được không? Việc chia nhỏ có thể tạo ra các khối xấu mới ở những chỗ khác. Ta cần một con số cho thấy sự tiến bộ. Đó là năng lượng, trong @sec:szrl-energy.
3. Ta cần bao nhiêu nhóm? Nếu mỗi đỉnh là một nhóm riêng thì mô tả là hoàn hảo, nhưng nó dài bằng chính đồ thị. Bổ đề của @sec:szrl-regularity nói rằng với mọi đồ thị, chỉ cần một số nhóm không vượt quá một cận chung.

Bổ đề cho phép có một số khối xấu, và chúng chỉ chiếm một phần nhỏ của ma trận. @sec:szrl-bounds chỉ ra rằng ngoại lệ này là cần thiết.

::: check chk:szrl-opening
1. Trong đồ thị của @fig:szrl-opening, nếu cả ba con số giữa các nhóm khác nhau đều là 0.5 thì bạn dự đoán có bao nhiêu tam giác với một đỉnh trong mỗi nhóm?
2. Một đồ thị có 40 đỉnh và gồm hai bản sao rời nhau của $K_{20}$. Bảng nào mô tả nó bằng hai nhóm? Bảng với một nhóm cho biết điều gì?
3. Một mục trên đường chéo của một bảng như vậy có thể bằng 1 không?
:::
