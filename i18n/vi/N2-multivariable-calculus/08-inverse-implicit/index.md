---
title: Định lý hàm ngược và định lý hàm ẩn
source: content/N2-multivariable-calculus/08-inverse-implicit/index.md
source_hash: "2289d38a"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính từ $\mathbb{R}^n$ vào chính nó có ánh xạ ngược khi và chỉ khi định thức của nó khác không. Một ánh xạ khả vi trông giống một ánh xạ tuyến tính ở thang nhỏ: gần một điểm $\mathbf{a}$, ánh xạ $\mathbf{f}$ gần với ánh xạ affine $\mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})(\mathbf{x} - \mathbf{a})$. Vậy ta chờ đợi rằng $\mathbf{f}$ có ánh xạ ngược gần $\mathbf{a}$ khi ma trận $D\mathbf{f}(\mathbf{a})$ khả nghịch. @fig:inv-ift-grid cho thấy điều này với ánh xạ bình phương một số phức: một lưới nhỏ gần $\mathbf{a}$ biến thành một lưới cong. Lưới cong này gần với ảnh của cùng lưới đó qua xấp xỉ tuyến tính.

::: figure fig:inv-ift-grid {fig=n2-ift-grid width=0.95}
Ánh xạ $\mathbf{f}(x, y) = (x^2 - y^2, 2xy)$ gần $\mathbf{a} = (1, 0.5)$. (a) Một lưới vuông quanh $\mathbf{a}$. (b) Ảnh của nó qua $\mathbf{f}$, một lưới cong quanh $\mathbf{f}(\mathbf{a}) = (0.75, 1)$, vẽ chồng lên ảnh của cùng lưới đó qua xấp xỉ affine $\mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})(\mathbf{x} - \mathbf{a})$ (nét đứt). Gần $\mathbf{f}(\mathbf{a})$, hai lưới gần như trùng nhau.
:::

Định lý hàm ngược làm cho sự chờ đợi này trở nên chính xác. Chứng minh của nó cần một công cụ để giải phương trình, và ta lấy nguyên lý ánh xạ co của N1 rồi chuyển nó sang $\mathbb{R}^n$. Chứng minh cũng cho một phương pháp: nó tìm nghiệm của $\mathbf{f}(\mathbf{x}) = \mathbf{y}$ như giới hạn của một dãy.

Định lý hàm ẩn trả lời một câu hỏi liên quan. Khi nào một phương trình $F(x, y) = 0$ xác định $y$ như một hàm của $x$? Đường tròn $x^2 + y^2 = 1$ là đồ thị của $\sqrt{1 - x^2}$ gần $(0.6, 0.8)$, nhưng gần $(1, 0)$ nó không là đồ thị của hàm nào của $x$. Định lý nói rằng đạo hàm riêng $F_y$ quyết định: ở chỗ nó khác không, phương trình xác định $y$ như một hàm khả vi của $x$. Với nhiều biến, $m$ phương trình với $n$ ẩn xác định $m$ ẩn như những hàm của các ẩn còn lại, khi khối $m \times m$ thích hợp của ma trận Jacobi khả nghịch. Khi đó một tập mức, gần mỗi điểm của nó, là đồ thị của một hàm, và không gian tiếp xúc của nó là hạt nhân của một ma trận.

Mục cuối biến ý tưởng tuyến tính địa phương thành một thuật toán. Phương pháp Newton giải một hệ $n$ phương trình với $n$ ẩn bằng một dãy các hệ tuyến tính, và gần một nghiệm, số chữ số đúng tăng gấp đôi sau mỗi bước.

## Mục tiêu

Sau chương này bạn có thể:

- dùng định thức Jacobi để quyết định một ánh xạ có khả nghịch gần một điểm hay không, và tính đạo hàm của ánh xạ ngược địa phương;
- giải thích vì sao một ánh xạ có thể khả nghịch gần mỗi điểm của miền xác định mà không là đơn ánh;
- dùng nguyên lý ánh xạ co trong $\mathbb{R}^n$ để giải phương trình và để chặn sai số của một phép xấp xỉ;
- chứng minh định lý hàm ngược bằng ánh xạ co, và suy ra định lý hàm ẩn từ nó;
- quyết định một phương trình hay một hệ xác định những biến nào như hàm của các biến còn lại, và tính đạo hàm của các hàm ẩn đó;
- nhận ra các giá trị chính quy, và mô tả không gian tiếp xúc của một tập mức như hạt nhân của một ma trận Jacobi;
- giải hệ phương trình phi tuyến bằng phương pháp Newton, và giải thích sự hội tụ bậc hai của nó.

## Kiến thức cần có

Từ Chương 1 bạn cần chuẩn toán tử (@def:operator-norm, @prop:rn-operator-norm-rules). Từ Chương 2 bạn cần tập mở và tập đóng, và tính đầy đủ của $\mathbb{R}^n$ (@def:open-set, @def:closed-set, @prop:top-cauchy-complete, @prop:top-closed-sequences). Từ Chương 4 và Chương 5 bạn cần đạo hàm toàn phần, ma trận Jacobi, lớp $C^1$, quy tắc dây chuyền và bất đẳng thức giá trị trung bình (@def:total-derivative, @def:jacobian-matrix, @def:class-c1-rn, @thm:chain-rule-rn, @thm:mean-value-inequality). Từ N1 bạn cần định lý ánh xạ co và phương pháp Newton cho một biến (@thm:contraction-fixed-point, @alg:newton). Từ A1 bạn cần ma trận khả nghịch, hạt nhân và phân tích LU (@thm:invertible-matrix, @def:kernel, @alg:lu).
