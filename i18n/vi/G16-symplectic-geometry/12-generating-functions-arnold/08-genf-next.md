---
title: "Những gì tiếp theo"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/08-genf-next.md
source_hash: "c20429ad"
translator: agent
reviewed_by: ""
---

Trên các đa tạp khác không có các tọa độ toàn cục $x$ và $y$. Thay vào đó, Floer dùng tác dụng trên không gian mọi vòng co rút được trong $M$. Lý thuyết này là chủ đề của cuốn G36 về lý thuyết Floer.

## Điều gì thay đổi

Mỗi bước của chứng minh của ta có một bước tương ứng trong lý thuyết Floer.

| Trên xuyến | Trên một đa tạp đóng $M$ |
| --- | --- |
| không gian $X_N$ các đường gãy | không gian các vòng co rút được trong $M$, có vô hạn chiều |
| tác dụng rời rạc $\mathcal{A}$ | tác dụng, tức là số đối của tổng của tích phân của $\omega$ trên một đĩa nhận vòng này làm biên và tích phân của $H_t$ |
| chỉ số $n(N - 1) + q$ | một hiệu của các chỉ số, vì cả hai phần của dạng toàn phương đều có vô hạn chiều |
| một đường của dòng gradient | một ánh xạ từ một hình trụ tới $M$, là nghiệm của một phương trình giống phương trình của các đường cong chỉnh hình trong Chương 9 |
| đối đồng điều của $(X^b, X^a)$ | một đồng điều dựng từ các quỹ đạo đóng và các hình trụ giữa chúng |

Gradient của tác dụng không có dòng trên các vòng, nhưng từng đường riêng lẻ của nó có nghĩa như các hình trụ. Tính compact là điểm khó. Các mặt cầu có thể tách ra khỏi một dãy các hình trụ, như trong Chương 9. Các định lý ban đầu loại trừ chúng bằng một giả thiết về $\pi_2$ hoặc kiểm soát chúng.

::: theorem thm:genf-floer (Floer) {lean="none: Mathlib has no symplectic manifolds"}
1. Cho $L$ là một đa tạp con Lagrange đóng của một đa tạp symplectic đóng $P$ với $\pi_2(P, L) = 0$. Nếu $\varphi \in \operatorname{Ham}(P)$ và $\varphi(L)$ hoành với $L$, thì chúng có ít nhất $\sum_i \dim H^i(L; \mathbb{F}_2)$ điểm chung.
2. Cho $(M, \omega)$ là một đa tạp symplectic đóng mà lớp $[\omega]$ của nó là một bội thực dương của lớp Chern thứ nhất của $TM$. Nếu mọi điểm bất động co rút được của $\varphi \in \operatorname{Ham}(M)$ đều không suy biến, thì có ít nhất $\sum_i \dim H^i(M; \mathbb{F}_2)$ điểm như vậy.
:::

Ta phát biểu định lý này mà không chứng minh. Phần 1 nằm trong [@floer1988] và phần 2 nằm trong [@floer1989].

## Hai giả thuyết vào cuối năm 2026

Tính đến tháng 12 năm 2026, tình trạng của hai câu hỏi trong cuốn sách này như sau.

| Câu hỏi | Đã được chứng minh | Được tuyên bố trong các bản thảo, chưa được bình duyệt |
| --- | --- | --- |
| Giả thuyết của Arnold | (b) trên $\mathbb{Q}$ (@thm:genf-arnold-betti); (A) trong một số trường hợp, trong đó có $\pi_2(M) = 0$ | một cận mạnh hơn, công bố năm 2022, thấy được phần xoắn [@baixu2022]; các phản ví dụ cho (A), (B) và (a), được liệt kê trong @sec:genf-arnold |
| Giả thuyết về các đa tạp con Lagrange ở gần (@sec:lagr-exact) | một số trường hợp, trong đó có $T^*S^2$ và $T^*T^2$ | một phản ví dụ trong $T^*(S^9 \times S^{N - 1})$ với một $N$ chẵn lớn nào đó [@openai2026ca]; một chứng minh cho chai Klein [@gaowuyuan2026] |

::: check chk:genf-next
1. Hàng nào của bảng thứ nhất thay thế các đường gãy? Vì sao ở đó không cần số $N$?
2. Chứng tỏ rằng phần 2 của @thm:genf-floer không áp dụng cho $T^{2n}$.
3. Áp dụng phần 1 cho đường chéo của $T^{2n} \times T^{2n}$ với dạng $\omega \oplus (-\omega)$ và ánh xạ $\mathrm{id} \times \varphi$. Định lý nào của chương này suy ra từ đó?
:::
