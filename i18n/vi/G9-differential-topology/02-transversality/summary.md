---
title: "Tóm tắt"
source: content/G9-differential-topology/02-transversality/summary.md
source_hash: "c177f592"
translator: agent
reviewed_by: ""
---

- Nếu $f$ và $\partial f$ hoành với $Z$ thì $f^{-1}(Z)$ là một đa tạp con có biên, có cùng đối chiều với $Z$, và biên của nó nằm trong $\partial X$. Hầu hết mọi thành viên của một họ hoành đều hoành (@thm:trnv-preimage-boundary, @thm:trnv-parametric).
- Một đa tạp con của $\mathbb{R}^K$ có một lân cận với một phép co rút trơn. Vậy các ánh xạ liên tục đồng luân với các ánh xạ trơn ở gần chúng, tương đối với một tập đóng mà ở đó chúng đã trơn (@lem:trnv-retraction, @thm:trnv-whitney-approximation, @cor:trnv-smooth-homotopy).
- Mỗi ánh xạ trơn đồng luân với một ánh xạ hoành ở gần nó. Đồng luân có thể là hằng ở gần một tập đóng mà ở đó ánh xạ đã tốt sẵn (@thm:trnv-homotopy, @thm:trnv-extension).
- Cho một đa tạp con là tập con đóng. Nếu đối chiều của nó ít nhất là 2, nó không làm mất tính liên thông của một đa tạp liên thông, và nếu đối chiều ít nhất là 3, nó không làm thay đổi nhóm cơ bản (@prop:trnv-complement).
- Khi đích có số chiều ít nhất là 5, một ánh xạ của một mặt compact có thể được biến thành một phép nhúng, với ánh xạ ở gần biên được giữ cố định (@prop:trnv-discs).
- Trên một đa tạp compact, các phép dìm, các phép ngập, các phép nhúng, các vi phôi và các ánh xạ hoành với một $Z$ đóng tạo thành các tập mở trong tôpô $C^1$ (@thm:trnv-stability). Nếu đối chiều của $Z$ là $\dim M$ thì số điểm trong nghịch ảnh của $Z$ giữ nguyên dọc theo một đồng luân gồm các ánh xạ hoành (@cor:trnv-constant-count).
- Một thay đổi nhỏ làm cho $r$-jet của một ánh xạ trở thành hoành với đếm được đa tạp con của $J^r(M, N)$ (@thm:trnv-jet).
- Tập các ma trận có hạng $i$ có đối chiều $(m - i)(n - i)$. Vậy nói chung các ánh xạ với $n \geq 2m$ là phép dìm, các hàm chỉ có các điểm tới hạn với ma trận Hesse khả nghịch, và các ánh xạ giữa các mặt có nếp gấp và điểm lùi (@prop:trnv-rank, @cor:trnv-generic, @def:trnv-fold-cusp).
- Số học khoảng chứng nhận số giao điểm của hai đường cong, và của mọi cặp ở gần chúng (@alg:trnv-crossings, @alg:trnv-certificate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f \pitchfork Z$ | ánh xạ $f$ hoành với đa tạp con $Z$ | @sec:trnv-opening |
| $\partial f$ | hạn chế của $f$ trên biên của miền xác định | @sec:trnv-opening |
| $\nu_Z$ | phân thớ pháp của $Z$ trong một đa tạp | @sec:trnv-approximation |
| $D_c\nu_Z$ | các vectơ pháp tuyến có độ dài nhỏ hơn $c$ | @sec:trnv-approximation |
| $d_r(f, g)$ | khoảng cách của hai ánh xạ cùng các đạo hàm của chúng đến cấp $r$ | @sec:trnv-stability |
| $J^r(M, N)$ | đa tạp các $r$-jet của các ánh xạ từ $M$ vào $N$ | @sec:trnv-jets |
| $j^r f$ | $r$-jet của $f$, một ánh xạ từ $M$ vào đa tạp các jet | @sec:trnv-jets |
| $L_i(M, N)$ | các 1-jet có hạng $i$ | @sec:trnv-generic |
| $S(f)$ | đường cong gồm các điểm có hạng $1$ của một ánh xạ giữa các mặt | @sec:trnv-generic |
