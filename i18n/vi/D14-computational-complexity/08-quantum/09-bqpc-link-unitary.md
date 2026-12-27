---
title: "Liên kết: toán tử unita và tích tensor"
source: content/D14-computational-complexity/08-quantum/09-bqpc-link-unitary.md
source_hash: "248dde9b"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của A2 Đại số tuyến tính nâng cao. Các chương sau không phụ thuộc vào mục này.

## Tích tensor và biên độ phức {#sec:bqpc-link-tensor link=A2}

Trong A2, không gian của $m$ qubit là tích tensor $V \otimes \dots \otimes V$ của $m$ bản sao của không gian $V$ của một qubit (@def:tp-tensor-product), và $\lvert x \rangle$ là tensor $\lvert x_1 \rangle \otimes \dots \otimes \lvert x_m \rangle$. Một trạng thái tích là một tensor thuần $\lvert \psi \rangle \otimes \lvert \varphi \rangle$. Một trạng thái vướng víu là một trạng thái không thuần, như trong @pit:tp-not-pure. Một cổng $U$ trên $k$ qubit đầu là ánh xạ $U \otimes I$, có ma trận là một tích Kronecker (@sec:tp-kronecker). Trong A2, ký hiệu $\langle u, v \rangle$ là một tích trong, còn ở đây nó là mã của một cặp.

Một phép sao chép sẽ gửi $\lvert \psi \rangle$ tới $\lvert \psi \rangle \otimes \lvert \psi \rangle$. Ánh xạ này không tuyến tính: với $2 \lvert \psi \rangle$ nó cho một thừa số $4$.

Các sách về tính toán lượng tử lấy các trạng thái có biên độ phức $a_x$ và $\sum_x |a_x|^2 = 1$. Các cổng là các ma trận unita (@def:cip-unitary), và một từ $x$ có xác suất $|a_x|^2$. Thêm một qubit là thay được các số phức.

::: proposition prop:bqpc-real (Biên độ thực là đủ) {lean="none: một phép tính với các khối; Mathlib chưa có trạng thái lượng tử"}
Với một ma trận vuông $U = A + \mathrm{i} B$ với các ma trận thực $A$ và $B$, đặt
$$ \widetilde U = \begin{pmatrix} A & -B \\ B & A \end{pmatrix} . $$
Với một vectơ $\lvert \psi \rangle = \lvert a \rangle + \mathrm{i} \lvert b \rangle$ với các vectơ thực $\lvert a \rangle$ và $\lvert b \rangle$, đặt $\lvert \widetilde \psi \rangle = \lvert 0 \rangle \lvert a \rangle + \lvert 1 \rangle \lvert b \rangle$, với thêm một qubit ở phía trước.

1. Nếu $U$ là unita, thì $\widetilde U$ là trực giao, và $\widetilde U \lvert \widetilde \psi \rangle = \lvert \widetilde \varphi \rangle$ với $\lvert \varphi \rangle = U \lvert \psi \rangle$.
2. Một phép đo các qubit cũ của $\lvert \widetilde \psi \rangle$ có cùng các xác suất như phép đo $\lvert \psi \rangle$.
:::

::: proof
Ta có $U \lvert \psi \rangle = (A \lvert a \rangle - B \lvert b \rangle) + \mathrm{i} (B \lvert a \rangle + A \lvert b \rangle)$. Hai vectơ thực này là hai nửa của $\widetilde U \lvert \widetilde \psi \rangle$. Vectơ $\lvert \widetilde \psi \rangle$ có cùng độ dài với $\lvert \psi \rangle$, vì $\sum_x (a_x^2 + b_x^2) = \sum_x |a_x + \mathrm{i} b_x|^2$. Một ma trận unita $U$ giữ nguyên độ dài (@thm:cip-unitary-equivalent), nên ma trận thực $\widetilde U$ giữ nguyên độ dài của mỗi vectơ thực và là trực giao. Trong phép đo của Phần 2, từ $x$ có xác suất $a_x^2 + b_x^2 = |a_x + \mathrm{i} b_x|^2$. Điều tương tự đúng với các tổng theo các từ, nên cũng đúng nếu ta chỉ đo một số qubit cũ.
:::

Một mạch có các cổng phức trên $k$ qubit trở thành một mạch có các cổng thực trên $k + 1$ qubit. Mọi cổng dùng chung một qubit mới đó. Theo @thm:bqpc-shi, là định lý chỉ được phát biểu, các cổng Hadamard và các cổng Toffoli xấp xỉ được các cổng thực này.

::: check chk:bqpc-link-unitary
1. Cổng Pauli thứ ba là $Y = \begin{pmatrix} 0 & -\mathrm{i} \\ \mathrm{i} & 0 \end{pmatrix}$. Hãy viết ra $\widetilde Y$.
2. Vectơ $\lvert \widetilde \varphi \rangle$ nào ứng với $\lvert \varphi \rangle = \mathrm{i} \lvert \psi \rangle$? Một phép đo các qubit cũ có cho thấy thừa số $\mathrm{i}$ không?
:::
