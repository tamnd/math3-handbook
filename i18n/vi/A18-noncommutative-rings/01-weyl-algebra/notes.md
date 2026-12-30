---
title: "Ghi chú"
source: content/A18-noncommutative-rings/01-weyl-algebra/notes.md
source_hash: "5e5d340f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Heisenberg, Born và Jordan gặp hệ thức $pq - qp = \frac{h}{2\pi i}$ trong cơ học lượng tử năm 1925, và Weyl nghiên cứu các cặp toán tử có hệ thức này trong các bức thư năm 1925 và trong một bài báo năm 1927 [@scholz2006, section "Weyl at the backstage"]. D. E. Littlewood nghiên cứu đại số với các phần tử sinh $p, q$ và $[p, q] = 1$ vào năm 1933, trong một bài báo về phân loại các đại số [@littlewood1933]. Định lý XIV của ông là một quy tắc cho tích của hai đơn thức $p^i q^j$, cùng loại với @exr:weya-dpow-xpow, theo lời J. Dixmier [@dixmier1968, 2.1]. Dixmier đặt tên cố định vào năm 1968. Ông gọi $A_n(k)$ là đại số Weyl chỉ số $n$, theo một gợi ý của I. E. Segal, và ông liệt kê cơ sở, tính đơn, tâm $k$, tính Noether và các phần tử khả nghịch như những sự kiện gần như hiển nhiên [@dixmier1968, Introduction]. Mối quan tâm của ông đến từ lý thuyết Lie: các thương nguyên thủy của đại số bao phổ dụng của một đại số Lie lũy linh trên $\mathbb{C}$ là các đại số Weyl. Cùng bài báo đó nghiên cứu sâu $A_1$, tìm các tự đẳng cấu của nó (@prop:weya-automorphisms), và hỏi trong Bài toán 11.1 có phải mọi tự đồng cấu của $A_1$ đều là tự đẳng cấu hay không.

O.-H. Keller nêu câu hỏi Jacobi vào năm 1939 [@keller1939], như [@gao2026, Section 1] ghi lại. J. T. Stafford chứng minh @thm:weya-stafford vào năm 1978 [@stafford1978]. Y. Tsuchimoto vào năm 2005 [@tsuchimoto2005, Corollary 7.3], và A. Belov-Kanel và M. Kontsevich vào năm 2007 [@belovkanelkontsevich2007], đã chứng minh rằng giả thuyết Jacobi trong chiều $2n$ kéo theo giả thuyết Dixmier cho $A_n$. Ánh xạ của @prop:weya-alpoege-map được L. Alpöge thông báo vào tháng 7 năm 2026 [@gao2026, Section 1]. A. F. Ramos, D. B. Hulak và R. de Queiroz đã kiểm tra nó bằng Isabelle [@ramoshulakdequeiroz2026]. Việc kiểm tra trong cuốn sách này, bằng tay và bằng `examples/A18/weyl`, là của chúng tôi.

## Đi tiếp từ đây

Chương 2 chỉ ra rằng $A_n(k)$ có một vành chia các thương, nhờ điều kiện Ore. Chương 3 và Chương 4 chứng minh định lý Goldie, định lý này thay thế bức tranh Wedderburn của @rem:weya-not-wedderburn cho các vành Noether. Chương 10 đo sự tăng trưởng của một đại số: lọc Bernstein, với $\dim B_m = \binom{m + 2n}{2n}$, cho $A_n(k)$ chiều $2n$. Chương 11 chứng minh bất đẳng thức Bernstein cho môđun trên $A_n(k)$ và nghiên cứu các môđun holonom (holonomic module). Các vành $D(S)$ của @sec:weya-operators cho các vành tọa độ của các đường cong và các đa tạp là điểm khởi đầu của lý thuyết $\mathcal{D}$-môđun.

## Sách khác

[@coutinho1995] là một giáo trình nhập môn về đại số Weyl. Các Chương 1 đến 4, 7 và 8 của sách đó bao quát nội dung của chương này, với Chương 4 về giả thuyết Jacobi, và các Chương 9 đến 11 dẫn đến môđun holonom và đa tạp đặc trưng. [@mcconnellrobson2001] là tài liệu tham khảo chuẩn cho các vành Noether không giao hoán, và do đó cho các chương sau của tập sách này. [@dixmier1968] viết bằng tiếng Pháp và được truy cập mở trên Numdam. Mathlib không có đại số Weyl. Nó có đạo hàm `Polynomial.derivative`, các đạo hàm `Derivation`, và các đạo hàm Hasse `Polynomial.hasseDeriv` của @exr:weya-hasse, cùng với `Polynomial.factorial_smul_hasseDeriv` cho đồng nhất thức $c!\, \partial^{(c)} = \theta(\partial^c)$ [@mathlib2026].
