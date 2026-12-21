---
title: "Biểu diễn thực và biểu diễn quaternion, và chỉ số Frobenius-Schur"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/index.md
source_hash: "4bfb9c5d"
translator: agent
reviewed_by: ""
---

Chương 4 đã thấy $D_4$ và $Q_8$ có cùng bảng đặc trưng (@prop:ctab-d4-q8). Trong cả hai nhóm, đặc trưng $\psi$ bậc $2$ là $2, -2, 0, 0, 0$. Với $D_4$, các phép đối xứng của một hình vuông cho $\psi$ bằng các ma trận thực. Với $Q_8$, không cơ sở nào làm được điều đó. Vậy bảng không cho biết biểu diễn nào là thực, nhưng việc đếm các bình phương thì cho biết: sáu phần tử của $D_4$ có bình phương $1$, còn $Q_8$ chỉ có hai.

::: figure fig:fsi-opening {fig=a8-fsi-opening width=0.95}
Trái: $D_4$ tác động trên một hình vuông bằng các ma trận thực. Phải: tám phần tử $\pm 1, \pm i, \pm j, \pm k$ của $Q_8$. Cả hai có đặc trưng $\psi = (2, -2, 0, 0, 0)$. Các phần tử có bình phương $1$ được đánh dấu: sáu trong $D_4$, hai trong $Q_8$.
:::

Chương này chia các biểu diễn bất khả quy trên $\mathbb{C}$ thành ba kiểu: thực, phức và quaternion. Một dạng song tuyến tính bất biến phân biệt chúng: dạng đó đối xứng, không tồn tại, hoặc thay phiên. Chỉ số Frobenius-Schur $\nu(\chi) = \frac{1}{|G|}\sum_g \chi(g^2)$ bằng $1$, $0$ hoặc $-1$, và nó tính ra kiểu từ bảng và ánh xạ bình phương. Cũng các số này đếm các căn bậc hai trong $G$ và cho các nhân tử của $\mathbb{R}[G]$.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm kiểu của một biểu diễn bất khả quy, bằng các dạng bất biến hoặc bằng chỉ số;
- đếm các căn bậc hai của mỗi phần tử của một nhóm, và các hoán vị có bình phương $1$;
- đếm các lớp thực và các đặc trưng nhận giá trị thực của một nhóm;
- viết $\mathbb{R}[G]$ thành tích các vành ma trận trên $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{H}$, và tính một chỉ số Schur trong các trường hợp nhỏ.

## Kiến thức cần có

Bạn cần đối ngẫu (@def:rgal-dual), tích trong bất biến (@thm:msk-invariant-inner-product), đặc trưng của các phép dựng và của hai bình phương (@prop:chor-constructions, @prop:chor-sym-alt) và các lũy đẳng trung tâm (@thm:chor-central-idempotents). Từ A2, bạn cần các dạng song tuyến tính (@def:form-bilinear) và sự tách $V \otimes V$ (@prop:wedge-tensor-square). @sec:fsi-real-algebra dùng A6: @thm:artw-artin-wedderburn, @thm:csa-frobenius và @thm:csa-skolem-noether. @sec:fsi-square-roots cũng dùng @sec:symr-lattice.
