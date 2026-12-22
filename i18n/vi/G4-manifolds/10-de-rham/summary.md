---
title: Tóm tắt
source: content/G4-manifolds/10-de-rham/summary.md
source_hash: "be32906f"
translator: agent
reviewed_by: ""
---

- Nhóm de Rham $H^k(M)$ là không gian các $k$-dạng đóng modulo các dạng khớp (@def:drc-de-rham-group). $H^0(M)$ là không gian các hàm hằng địa phương (@prop:drc-h0), và $H^1(S^1) \cong \mathbb{R}$ qua $\int_{S^1}$ (@prop:drc-circle). Một ánh xạ trơn cho một ánh xạ tuyến tính $F^*$ theo chiều ngược lại (@def:drc-induced-map).
- Toán tử đồng luân $K$ cho mỗi $\omega$ trên $M \times \mathbb{R}$ hệ thức $d K\omega + K d\omega = i_1^*\omega - i_0^*\omega$ (@lem:drc-homotopy-formula). Vậy các ánh xạ đồng luân cảm sinh cùng một ánh xạ trên đối đồng điều (@thm:drc-homotopy-invariance), và một tập mở hình sao có các nhóm của một điểm (@thm:drc-poincare-lemma).
- Một phủ mở $M = U \cup V$ cho dãy khớp dài Mayer-Vietoris (@thm:drc-mayer-vietoris), với đồng cấu nối của @eq:drc-connecting.
- $H^k(S^n)$ là $\mathbb{R}$ với $k = 0, n$ và là $0$ trong các trường hợp khác (@thm:drc-spheres). Mặt xuyến có các số Betti $1, 2, 1$, với $H^1(T^2)$ cho bởi các chu kỳ (@prop:drc-torus). Các số Betti xác định đặc trưng Euler (@def:drc-betti-number).
- $\mathbb{R}P^n$ có các lớp bất biến của $S^n$: các nhóm của một điểm khi $n$ chẵn, và thêm một $\mathbb{R}$ ở bậc $n$ khi $n$ lẻ (@prop:drc-projective). Trên một đa tạp compact liên thông, $H^n(M) \cong \mathbb{R}$ qua tích phân nếu $M$ đã định hướng, và $H^n(M) = 0$ nếu nó không định hướng được (@thm:drc-top-cohomology).
- Bậc của một ánh xạ giữa các đa tạp compact liên thông đã định hướng cùng số chiều là một số nguyên, số đếm có dấu các nghịch ảnh của một giá trị chính quy (@def:drc-degree, @prop:drc-degree-count). Ánh xạ xuyên tâm đối của $S^n$ có bậc $(-1)^{n+1}$ (@prop:drc-antipodal), nên các mặt cầu chẵn chiều không có trường vectơ không triệt tiêu ở đâu (@prop:drc-hairy-ball). Mỗi đa thức phức có bậc dương đều có một nghiệm (@prop:drc-fundamental-algebra).
- Định lý de Rham: tích phân trên các xích là một đẳng cấu từ $H^k(M)$ lên đối ngẫu của đồng điều kỳ dị thực (@thm:drc-de-rham). Trên một đa tạp compact đã định hướng, đối ngẫu Poincaré cho $b_k = b_{n-k}$ (@prop:drc-poincare-duality).
- Đặc trưng Euler theo de Rham bằng số đếm $V - E + F$ của G3 (@prop:drc-euler). Theo tính đơn ánh trong phần 1 của @thm:drc-top-cohomology, mà ta đã phát biểu không chứng minh, dạng độ cong $K \, dA$ có lớp bằng $2\pi\chi$ lần phần tử sinh. Ánh xạ Gauss của một mặt có bậc $\frac{1}{2}\chi$ (@eq:drc-gauss-map-degree).
- Trên máy tính, các số Betti thu được từ hạng của các ma trận biên của một phép tam giác phân (@alg:drc-betti), và bậc thu được từ phương pháp Newton và dấu của các định thức Jacobi (@alg:drc-degree).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H^k(M)$ | nhóm đối đồng điều de Rham thứ $k$ của một đa tạp $M$ | @sec:drc-definition |
| $[\omega]$ | lớp đối đồng điều của một dạng đóng $\omega$ | @sec:drc-definition |
| $F^*$ | ánh xạ cảm sinh trên đối đồng điều bởi một ánh xạ trơn $F$ | @sec:drc-definition |
| $\delta$ | đồng cấu nối của dãy Mayer-Vietoris | @sec:drc-mayer-vietoris |
| $b_k(M)$ | số Betti thứ $k$, $\dim H^k(M)$ | @sec:drc-spheres-tori |
| $\chi(M)$ | đặc trưng Euler $\sum_k (-1)^k b_k(M)$ | @sec:drc-spheres-tori |
| $\deg(F)$ | bậc của một ánh xạ trơn giữa các đa tạp compact đã định hướng | @sec:drc-degree |
