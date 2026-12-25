---
title: "Tóm tắt"
source: content/G9-differential-topology/07-handle-decompositions/summary.md
source_hash: "05dc45c1"
translator: agent
reviewed_by: ""
---

- Một quai chỉ số $\lambda$ là một viên gạch $D^\lambda \times D^{n-\lambda}$ được dán dọc theo $S^{\lambda-1} \times D^{n-\lambda}$ (@def:hndl-handle). Cấu trúc trơn của kết quả là duy nhất sai khác một vi phôi, và vi phôi này là ánh xạ đồng nhất trên viên gạch và ở ngoài một lân cận của phần được dán (@lem:hndl-side). Sai khác một đồng luân, quai là một ô có số chiều $\lambda$ (@lem:hndl-core).
- Một phép đẳng luân của ánh xạ dán không làm thay đổi đa tạp. Dữ liệu của phép gắn là một mặt cầu nhúng và một khung pháp của phân thớ pháp của mặt cầu đó (@prop:hndl-isotopy). Các khung pháp của một nút trong $S^3$ là các số nguyên (@ex:hndl-unknot-framings).
- Đi qua một điểm tới hạn có chỉ số $\lambda$ là gắn một quai chỉ số $\lambda$ (@thm:hndl-morse). Vậy mỗi đa tạp compact với $\partial W = V \sqcup V'$ có một phân tích quai tương đối với $V$ (@cor:hndl-existence), và mỗi phân tích sinh ra từ một hàm Morse (@prop:hndl-function).
- Ta gắn được các quai theo thứ tự của các chỉ số, và gắn được mọi quai có cùng chỉ số cùng một lúc (@thm:hndl-rearrangement). Khi đọc từ trên xuống, một quai chỉ số $\lambda$ là một quai chỉ số $n - \lambda$ (@prop:hndl-dual). Trong một đa tạp liên thông, chỉ cần một 0-quai hoặc không cần 0-quai nào (@prop:hndl-one-zero-handle).
- Phức xích của một phân tích đã xếp thứ tự có một phần tử sinh cho mỗi quai, và các phần tử của các ma trận của nó là các số giao $S_\beta \cdot B_\alpha$ của các mặt cầu dán và các mặt cầu đai. Đồng điều của phức này là $H_*(W, V; \mathbb{Z})$ (@thm:hndl-boundary-operator).
- Phân tích đối ngẫu có các ma trận chuyển vị, sai khác các dấu. Khi $W$ có định hướng, điều này chứng minh $H_k(W, V) \cong H^{n-k}(W, V')$ (@thm:hndl-duality).
- Một $4k$-đa tạp compact có định hướng và có biên có một dạng giao và một ký số (@def:hndl-form-boundary). Dạng này là unimodular nếu mỗi thành phần của biên có đồng điều của một mặt cầu (@prop:hndl-radical).
- Một phép trượt của một quai qua một quai khác cộng một cột của một ma trận vào một cột khác, và thực hiện bước ngược lại trên các hàng của ma trận tiếp theo (@prop:hndl-slide). Ta có thể thêm vào hoặc bỏ đi một cặp quai chuẩn (@prop:hndl-standard-pair).
- Các phép trượt phân loại các mặt đóng. Một dải xoắn biến hai dải không xoắn xen kẽ nhau thành hai dải xoắn (@lem:hndl-three-bands, @thm:hndl-surfaces).
- Mỗi 3-đa tạp đóng liên thông có định hướng có một phép tách Heegaard (@prop:hndl-heegaard). Phẫu thuật trên một mặt cầu là việc mà một quai làm với biên, và vết của phẫu thuật là cobordism với một quai này (@def:hndl-surgery, @prop:hndl-trace).
- Một vòng móc có khung pháp $L$ trong $S^3$ cho một 4-đa tạp $W_L$. Dạng giao của đa tạp này là ma trận móc nối, và $H_1(\partial W_L)$ là đối hạt nhân của ma trận này (@prop:hndl-linking-matrix). Mỗi 3-đa tạp đóng liên thông có định hướng là một biên như thế (@thm:hndl-lickorish-wallace, không chứng minh).
- Một chương trình tính các nhóm đồng điều và các chu trình từ các ma trận bằng các số nguyên chính xác, và rút gọn một ma trận bằng một danh sách các phép trượt (@alg:hndl-homology, @alg:hndl-slides).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D^\lambda \times D^{n-\lambda}$ | một quai chỉ số $\lambda$ trong số chiều $n$ | @sec:hndl-handles |
| $W \cup_\varphi h$ | đa tạp $W$ với một quai $h$ được gắn bằng ánh xạ dán $\varphi$ | @sec:hndl-handles |
| $W_{(\lambda)}$ | vành cổ với mọi quai có chỉ số không vượt quá $\lambda$ | @sec:hndl-order |
| $N_\lambda$ | biên trên sau khi gắn các quai này | @sec:hndl-order |
| $S_\beta$, $B_\alpha$ | một mặt cầu dán và một mặt cầu đai | @sec:hndl-complex |
| $D_\lambda$ | ma trận của ánh xạ biên trên các quai chỉ số $\lambda$ | @sec:hndl-complex |
| $Q_W$ | dạng giao của một đa tạp $W$ có biên | @sec:hndl-complex |
| $\sigma(W)$ | ký số của $W$ | @sec:hndl-complex |
| $V_g$ | khối quai có giống $g$ | @sec:hndl-order |
| $M_\varphi$ | kết quả của một phẫu thuật trên $M$ | @sec:hndl-low |
| $W_L$ | 4-đa tạp của một vòng móc có khung pháp $L$ | @sec:hndl-low |
| $Q_L$ | ma trận móc nối của một vòng móc có khung pháp $L$ | @sec:hndl-low |
