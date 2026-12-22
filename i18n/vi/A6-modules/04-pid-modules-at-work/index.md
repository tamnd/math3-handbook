---
title: Định lý cấu trúc trong ứng dụng
source: content/A6-modules/04-pid-modules-at-work/index.md
source_hash: "2dd5da2e"
translator: agent
reviewed_by: ""
---

A4 đã chứng minh rằng mọi môđun hữu hạn sinh trên một miền iđêan chính là tổng trực tiếp của các môđun cyclic, và dạng chuẩn Smith tìm ra các hạng tử đó. Chương này dùng định lý ấy. Chương làm việc bằng tay trên các ma trận nguyên và ma trận đa thức, trên các nhóm abel cho bởi các quan hệ, và trên các nhóm con của $\mathbb{Z}^n$ và các hệ phương trình nguyên. Chương cũng làm việc trên nhóm tới hạn của một đồ thị, trên dạng hữu tỉ và dạng Jordan, và trên các hệ thức truy hồi tuyến tính. Mục cuối chỉ ra chỗ định lý dừng lại. @fig:pidm-opening cho thấy phép tính đầu tiên: sáu phép biến đổi sơ cấp đưa $\operatorname{diag}(2, 4, 6)$ về dạng chuẩn Smith của nó.

::: figure fig:pidm-opening {fig=a6-pidm-opening width=0.95}
Sáu phép biến đổi đưa $\operatorname{diag}(2, 4, 6)$ về dạng chuẩn Smith $\operatorname{diag}(2, 2, 12)$ của nó. Mỗi mũi tên được ghi phép biến đổi của nó: một phép biến đổi trên hàng là phép nhân bên trái, một phép biến đổi trên cột là phép nhân bên phải. Ước chung lớn nhất của các định thức con cỡ $2 \times 2$ là $4$ cả trước và sau, và định thức chỉ thay đổi về dấu.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- đưa một ma trận nguyên hoặc một ma trận đa thức về dạng chuẩn Smith bằng tay, ghi lại $P$ và $Q$, và kiểm tra kết quả bằng các định thức con;
- tìm nhóm abel cho bởi các phần tử sinh và quan hệ, và đếm các nhóm abel có cấp cho trước cùng số phần tử mỗi cấp của chúng;
- tính dạng chuẩn Hermite của một ma trận nguyên, xác định xem hai ma trận có sinh ra cùng một nhóm con của $\mathbb{Z}^n$ hay không, và tìm mọi nghiệm nguyên của $Ax = b$;
- tính nhóm tới hạn của một đồ thị, chơi bắn chip, và kiểm tra xem một cấu hình có hồi quy hay không;
- đọc ra dạng hữu tỉ và dạng Jordan của một ma trận từ dạng chuẩn Smith của $xI - A$, và xác định xem hai ma trận có đồng dạng hay không;
- giải các hệ thức truy hồi tuyến tính và các phương trình vi phân tuyến tính có nghiệm bội;
- đưa ra các môđun không phải là tổng trực tiếp của các môđun cyclic.

## Kiến thức cần có

Từ A4, Chương 9, bạn cần [[smith-normal-form|dạng chuẩn Smith]] (@thm:snf-smith, @alg:snf-smith), cách kiểm tra nó bằng các định thức con (@prop:snf-minors), định lý cấu trúc (@thm:snf-structure) và các nhóm con của $\mathbb{Z}^2$ (@prop:snf-sublattice-count). Từ A4, Chương 10, bạn cần [[module-of-operator|môđun của một toán tử]], [[invariant-factors|các nhân tử bất biến]] và dạng hữu tỉ và dạng Jordan (@thm:canf-rational, @thm:canf-jordan, @thm:canf-similarity). Từ A3, Chương 8, bạn cần các nhóm abel hữu hạn sinh và chỉ số của một nhóm con như một định thức (@prop:fab-index-det). Từ A1, bạn cần [[graph-laplacian|ma trận Laplace của một đồ thị]] (@def:graph-laplacian), các hệ thức truy hồi tuyến tính (@prop:eig-recurrence) và [[matrix-exponential|hàm mũ ma trận]] (@thm:linear-ode), và từ A2, bạn cần phân tích nguyên sơ (@thm:minp-primary-decomposition) và các hàm của một khối Jordan (@prop:jor-power). Từ Chương 3, bạn cần các môđun xạ ảnh và iđêan $(2, 1 + \sqrt{-5})$ (@thm:proj-ideal-not-free).
