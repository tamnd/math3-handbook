---
title: "Tóm tắt"
source: content/A15-finite-group-theory/01-permutation-groups/summary.md
source_hash: "bcb779a0"
translator: agent
reviewed_by: ""
---

- Một tác động bắc cầu là tác động lên các lớp kề của nhóm con ổn định của một điểm. Các hoán vị giao hoán với một nhóm bắc cầu $G$ tạo thành một nhóm nửa chính quy đẳng cấu với $N_G(G_x)/G_x$ (@prop:prim-cosets, @thm:prim-centralizer).
- Các khối chứa điểm $x$ tương ứng với các nhóm con nằm giữa $G_x$ và $G$. Vậy một nhóm là nguyên thủy khi và chỉ khi các nhóm con ổn định của các điểm là tối đại (@thm:prim-blocks, @cor:prim-maximal).
- Các quỹ đạo của một nhóm con chuẩn tắc là các khối. Trong một nhóm nguyên thủy, mọi nhóm con chuẩn tắc khác 1 đều bắc cầu (@thm:prim-normal-transitive).
- Việc gộp các lớp tìm được khối nhỏ nhất chứa hai điểm cho trước, với nhiều nhất $n - 1$ lần gộp (@alg:prim-minimal-block).
- Một nhóm bắc cầu là nguyên thủy khi và chỉ khi mọi đồ thị quỹ đạo ngoài đường chéo đều liên thông (@thm:prim-higman).
- Một nhóm con chuẩn tắc tối tiểu là một tích các nhóm đơn đẳng cấu với nhau. Một nhóm nguyên thủy có một nhóm con như thế, hoặc có hai nhóm con như thế, và khi đó chúng chính quy, không abel, và mỗi nhóm là tâm hóa tử của nhóm kia (@thm:prim-minimal-normal, @thm:prim-two-minimal).
- Một nhóm nguyên thủy có một nhóm con chuẩn tắc tối tiểu abel $V$ là $V \rtimes G_0$ với $G_0$ bất khả quy trên $V$. Vậy một nhóm nguyên thủy giải được có bậc là lũy thừa của một số nguyên tố (@thm:prim-affine, @cor:prim-solvable).
- Nhóm $\mathrm{PGL}_2(q)$ là 3-bắc cầu chính xác trên $q + 1$ điểm (@prop:prim-pgl2). Một nhóm 4-bắc cầu có bậc lớn hơn 4 không có nhóm con chuẩn tắc chính quy (@thm:prim-regular-normal).
- Một nhóm nguyên thủy bậc $n$ chứa $A_n$ nếu nó chứa một 3-chu trình, hoặc một chu trình có độ dài nguyên tố $p \le n - 3$ (@thm:prim-jordan-three, @thm:prim-jordan-prime).
- Một ít phần tử ngẫu nhiên đủ để chứng minh rằng một nhóm chứa $A_n$, vì ở đó các chu trình nguyên tố dài xuất hiện thường xuyên (@alg:prim-giant, @prop:prim-giant).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Sym}(X)$ | nhóm gồm mọi hoán vị của $X$ | @sec:prim-opening |
| $G_{(Y)}$ | các phần tử của $G$ giữ cố định mỗi điểm của $Y$ | @sec:prim-opening |
| $G_{\{Y\}}$ | các phần tử của $G$ biến tập $Y$ thành chính nó | @sec:prim-opening |
| $\lambda_a$, $\rho_b$ | các phép tịnh tiến trái và phải của một nhóm | @sec:prim-actions |
| $\operatorname{Hol}(G)$ | nhóm toàn hình của $G$ | @sec:prim-actions |
| $\Delta$ | một quỹ đạo cặp, tức là một quỹ đạo của $G$ trên các cặp điểm có thứ tự | @sec:prim-orbitals |
| $\operatorname{Soc}(G)$ | đế của $G$ | @sec:prim-minimal-normal |
| $\mathrm{AGL}(V)$ | nhóm các ánh xạ affine của không gian vectơ $V$ | @sec:prim-minimal-normal |
| $\mathrm{PGL}_2(q)$ | nhóm các ánh xạ phân tuyến tính trên trường có $q$ phần tử | @sec:prim-multiple |
| $\beta(n)$ | tỉ lệ các phần tử có một chu trình nguyên tố dài trong phép kiểm tra | @sec:prim-computing |
