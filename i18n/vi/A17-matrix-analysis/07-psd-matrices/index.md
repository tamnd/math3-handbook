---
title: Ma trận nửa xác định dương và thứ tự Loewner
source: content/A17-matrix-analysis/07-psd-matrices/index.md
source_hash: "a01ca20b"
translator: agent
reviewed_by: ""
---

Với các số thực, $0 \le a \le b$ cho $a^2 \le b^2$. Với các ma trận nửa xác định dương, quy tắc này không đúng, mặc dù căn bậc hai vẫn bảo toàn thứ tự. Để nhìn thấy thứ tự, ta vẽ mỗi ma trận nửa xác định dương $M$ cỡ $2 \times 2$ thành ảnh của đĩa đơn vị qua $M^{1/2}$. Khi đó $A \preceq B$ có nghĩa là tập của $A$ nằm bên trong tập của $B$. @fig:psdm-opening cho thấy một cặp $A \preceq B$ mà các bình phương của chúng không theo thứ tự đó.

::: figure fig:psdm-opening {fig=a17-psdm-opening width=0.95}
Mỗi ma trận $M$ được vẽ thành tập $E(M) = \{M^{1/2}u : \lvert u \rvert \le 1\}$, ảnh của đĩa đơn vị qua $M^{1/2}$. Bên trái, $A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ suy biến, nên $E(A)$ là một đoạn thẳng, và đoạn này nằm bên trong hình elip $E(B)$ của $B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Điều này cho thấy $A \preceq B$. Bên phải, đoạn thẳng $E(A^2)$ đi ra ngoài hình elip $E(B^2)$ ở cả hai đầu, nên $A^2 \preceq B^2$ không đúng.
:::

Chương này hỏi những phép toán nào tôn trọng thứ tự, và xây dựng các công cụ cho các câu trả lời. Mục 7.1 đưa ra ví dụ và các sự kiện cơ bản. Mục 7.2 kiểm tra một ma trận khối bằng phần bù Schur của nó, và Mục 7.3 chứng minh rằng phép lấy nghịch đảo đảo ngược thứ tự và $t \mapsto t^r$ bảo toàn thứ tự với $0 \le r \le 1$. Mục 7.4 nhân các ma trận theo từng phần tử, và Mục 7.5 chứng minh các bất đẳng thức cổ điển cho định thức. Mục 7.6 xây dựng các ma trận nửa xác định dương từ các hàm và từ các khoảng cách. Mục 7.7 định nghĩa trung bình nhân và tổng song song của hai ma trận, và Mục 7.8 nghiên cứu các ánh xạ tuyến tính bảo toàn tính dương.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định một ma trận khối có nửa xác định dương hay không bằng phần bù Schur của nó, cả khi các khối góc của nó suy biến;
- chứng minh các quan hệ thứ tự bằng các phép tương đẳng, các nghịch đảo và các lũy thừa $A^r$ với $0 \le r \le 1$, và tìm các phản ví dụ với $r > 1$;
- dùng định lý tích Schur và các bất đẳng thức Fischer, Hadamard, Oppenheim và Minkowski;
- kiểm tra một ma trận khoảng cách của các điểm trong một không gian Euclid bằng các ma trận xác định âm có điều kiện;
- tính trung bình nhân và tổng song song của hai ma trận xác định dương, và so sánh các trung bình điều hòa, nhân và cộng;
- quyết định một ánh xạ tuyến tính giữa các không gian ma trận có dương hoặc dương hoàn toàn hay không bằng ma trận Choi của nó.

## Kiến thức cần có

Từ A1 bạn cần các ma trận [[positive-definite|xác định dương]] và [[positive-semidefinite|nửa xác định dương]] (@def:positive-definite, @def:positive-semidefinite). Bạn cũng cần định lý phổ cho các ma trận đối xứng thực (@thm:spectral-real), các phép kiểm tra tính xác định cho chúng (@thm:positive-definite-tests) và phân tích Cholesky (@thm:cholesky). Từ A2 bạn cần các toán tử dương và các [[operator-square-root|căn bậc hai dương]] của chúng (@def:spec-positive-operator, @thm:spec-square-root), định lý phổ phức (@thm:spec-complex) và các toán tử chuẩn tắc giao hoán (@thm:spec-commuting). Bạn cũng cần [[kronecker-product|tích Kronecker]] và các quy tắc của nó (@def:tp-kronecker, @prop:tp-kronecker-rules), luật quán tính Sylvester (@thm:form-hermitian-inertia) và định thức của một ma trận tam giác khối (@lem:inv-block-det). Các chuẩn cũng đến từ A2: chuẩn toán tử (@def:man-operator-norm, @prop:man-norm-formulas) và cận của bán kính phổ bởi chuẩn (@prop:man-rho-norm). Từ N1 bạn cần định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass) và bất đẳng thức Jensen (@prop:jensen-finite). Một bài tập dùng [[euler-phi|hàm phi Euler]] (@def:euler-phi).

Từ Chương 2 bạn cần thứ tự $A \preceq B$ và tác động của nó lên các trị riêng (@prop:wmin-monotone).

Các Mục 7.1 đến 7.5 là phần cốt lõi, và Chương 8 dựa trên các Mục 7.2, 7.3, 7.4 và 7.7. Mục 7.6 chỉ cần Mục 7.4, và Mục 7.8 chỉ cần Mục 7.2, ngoài Mục 7.1. Ở lần đọc đầu bạn có thể bỏ qua định lý Schoenberg chỉ được phát biểu ở cuối Mục 7.4, vì không chứng minh nào dùng nó.
