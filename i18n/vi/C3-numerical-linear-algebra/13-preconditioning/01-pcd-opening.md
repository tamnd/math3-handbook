---
title: Cùng một bài toán, nhanh hơn nhiều lần
source: content/C3-numerical-linear-algebra/13-preconditioning/01-pcd-opening.md
source_hash: "0946137e"
translator: agent
reviewed_by: ""
---

Bài toán mẫu của @sec:cit-opening trên lưới $63 \times 63$ có $n = 3969$ ẩn, và ma trận 5 điểm $A$ của nó có $\kappa = 1659.4$. Theo @cor:cgm-kappa-bound, số bước của CG tăng như $\sqrt{\kappa}$, và @fig:pcd-opening cho thấy cần 118 bước để giảm phần dư đi $10^{8}$ lần.

Một [[preconditioner|bộ tiền điều kiện]] là một ma trận đối xứng xác định dương $M$ có hai tính chất (@def:itm-preconditioner, nhắc lại từ C1). Việc giải $M z = r$ rẻ, và $M^{-1} A$ gần ma trận đơn vị hơn $A$. CG có tiền điều kiện (@prop:itm-pcg, nhắc lại) cần một lần giải với $M$ ở mỗi bước. Tốc độ của nó được quyết định bởi $\kappa(M^{-1} A)$ thay cho $\kappa(A)$. Hình thử năm lựa chọn của $M$.

- $M = I$ là CG thường.
- $M = \operatorname{diag}(A)$ là bộ tiền điều kiện Jacobi. Ở đây đường chéo là $4I$, nên các bước lặp không thay đổi (@pit:itm-jacobi-constant).
- $M = L L^{\mathsf T}$ từ phân tích Cholesky không đầy đủ, IC(0), giữ cấu trúc thưa của $A$ trong nhân tử của nó và bỏ mọi phần tử lấp đầy (@sec:pcd-incomplete). Nó cần 51 bước.
- Dạng cải biên MIC chuyển phần lấp đầy bị bỏ lên đường chéo. Nó cần 36 bước.
- SSOR với giá trị tối ưu của SOR $\omega = 2/(1 + \sin \pi h) = 1.9065$ của @eq:cit-omega-opt dùng các phần tam giác của $A$ (@sec:pcd-splitting). Nó cần 34 bước.

Mỗi lựa chọn trong ba lựa chọn cuối tốn hai lần giải tam giác ở mỗi bước, gần bằng một phép nhân với $A$. Vậy công của một bước tăng nhiều nhất gấp đôi, trong khi số bước giảm đi từ 2.3 đến 3.5 lần.

Vì sao điều này hiệu quả? @fig:pcd-spectra so sánh các trị riêng của $A$ và của $M^{-1} A$ với IC(0) trên lưới $15 \times 15$. 225 trị riêng của $A$ trải từ 0.0769 đến 7.923, nên $\kappa = 103.1$. Các trị riêng của $M^{-1} A$ nằm trong $[0.1202, 1.1976]$, nên $\kappa = 9.96$, và 182 trong số đó lớn hơn 0.9. Theo @prop:cgm-cluster, một cụm cùng vài giá trị ngoại lai chỉ tốn ít bước của CG.

::: figure fig:pcd-spectra {fig=c3-pcd-spectra width=0.85}
Các trị riêng của ma trận 5 điểm $A$ của lưới $15 \times 15$ (trên) và của $M^{-1} A$ với nhân tử IC(0) $M$ (dưới), theo thang lôgarit. Các trị riêng thứ nhất nằm trong $[0.0769, 7.923]$; các trị riêng thứ hai nằm trong $[0.1202, 1.1976]$, và 218 trong số 225 trị riêng nằm trong $(0.5, 1.5)$.
:::

Một bộ tiền điều kiện không nhất thiết phải đối xứng, và phương pháp Krylov không nhất thiết phải là CG. @sec:pcd-forms đặt $M$ ở bên trái, bên phải, hoặc cả hai bên, và cho thấy GMRES cực tiểu hóa gì trong mỗi trường hợp. @sec:pcd-equivalence chặn $\kappa(M^{-1} A)$ qua các dạng toàn phương và xét phép chia tỉ lệ đường chéo. @sec:pcd-incomplete xây dựng các phân tích không đầy đủ, và @sec:pcd-splitting xây dựng các bộ tiền điều kiện từ phép tách, đa thức và bình phương tối thiểu. @sec:pcd-saddle tiền điều kiện các hệ điểm yên ngựa, và @sec:pcd-next điểm qua những gì nằm xa hơn.

::: check chk:pcd-opening
1. Vì sao bộ tiền điều kiện Jacobi không làm thay đổi CG trên bài toán mẫu?
2. Từ $\kappa = 103.1$ và $\kappa = 9.96$, @prop:cgm-steps dự đoán IC(0) giảm số bước đi bao nhiêu lần?
3. Vì sao $M = A$ là một bộ tiền điều kiện vô dụng, dù $M^{-1} A = I$?
:::
