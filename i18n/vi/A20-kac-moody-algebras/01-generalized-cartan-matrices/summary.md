---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/summary.md
source_hash: "3f64a1d9"
translator: agent
reviewed_by: ""
---

- Một ma trận Cartan suy rộng có số $2$ trên đường chéo, các số nguyên không dương ngoài đường chéo, và $a_{ij} = 0$ khi và chỉ khi $a_{ji} = 0$ (@def:gcmx-generalized-cartan). Chúng ta dùng $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$, nên $A = C^T$ với ma trận $C$ của A9, và sơ đồ có các mũi tên của A9 (@def:gcmx-diagram).
- $A$ đối xứng hóa được khi $A = DB$ với $D$ chéo dương và $B$ đối xứng. Điều này đúng khi và chỉ khi các tích dọc theo mỗi chu trình bằng nhau theo hai chiều (@prop:gcmx-cycles).
- Một ma trận không phân tích được có kiểu hữu hạn, kiểu afin hoặc kiểu bất định khi nghiệm Perron của $2I - A$ nhỏ hơn, bằng hoặc lớn hơn $2$. Ma trận chuyển vị $A^T$ có cùng kiểu (@thm:gcmx-trichotomy). Một vectơ dương thường đủ để quyết định kiểu (@cor:gcmx-vector-test).
- Các ma trận kiểu hữu hạn và kiểu afin đối xứng hóa được, và kiểu được đọc ra từ dấu của $B$: xác định dương, nửa xác định dương và suy biến, hoặc không thuộc hai trường hợp ấy (@thm:gcmx-form). Các phần thực sự của một ma trận afin có kiểu hữu hạn (@prop:gcmx-affine-submatrix).
- Kiểu hữu hạn cho danh sách của A9. Kiểu afin cho bảy họ vô hạn và bảy sơ đồ đơn lẻ, một số không xoắn và một số xoắn (@thm:gcmx-classification).
- Các nhãn sinh ra hạt nhân của $A$, các đối nhãn sinh ra hạt nhân của $A^T$, và các tổng của chúng là $h$ và $h^\vee$. Các sơ đồ không xoắn đến từ nghiệm cao nhất, với các nhãn $1, \theta_1, \dots, \theta_\ell$ (@prop:gcmx-highest-root).
- Một ma trận hyperbolic là một ma trận bất định mà mọi phần thực sự của nó là hữu hạn hoặc afin. $E_{10}$ là một ma trận như thế, với $\det E_{10} = -1$ (@prop:gcmx-e10), và không sơ đồ hyperbolic nào có nhiều hơn $10$ đỉnh (@exr:gcmx-rank-bound).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A = (a_{ij})$ | một ma trận Cartan suy rộng, với $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$ | @sec:gcmx-matrices |
| $N = 2I - A$ | ma trận không âm có nghiệm Perron quyết định kiểu | @sec:gcmx-matrices |
| $D$, $B$ | thừa số chéo và thừa số đối xứng của một phép đối xứng hóa $A = DB$ | @sec:gcmx-symmetrizable |
| $\delta$ | vectơ dương trong hạt nhân của một ma trận afin | @sec:gcmx-trichotomy |
| $X_\ell^{(k)}$ | một sơ đồ afin với các đỉnh $0, \dots, \ell$ | @sec:gcmx-classification |
| $T_{p,q,r}$ | cây có ba nhánh gồm $p$, $q$, $r$ đỉnh, mỗi nhánh tính cả đỉnh trung tâm | @sec:gcmx-classification |
| $a_i$, $a_i^\vee$ | các nhãn và các đối nhãn của một ma trận afin | @sec:gcmx-marks |
| $h$, $h^\vee$ | số Coxeter và số Coxeter đối ngẫu | @sec:gcmx-marks |
| $E_n$ | cây gồm đường đi $1, 3, 4, \dots, n$ và đỉnh $2$ được nối với $4$ | @sec:gcmx-hyperbolic |
