---
title: "Ghi chú"
source: content/G11-characteristic-classes/01-classifying-spaces/notes.md
source_hash: "364adf4e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1956, Milnor dựng một phân thớ phổ dụng cho mỗi nhóm tôpô, trong một bài báo gồm hai phần [@milnor1956a; @milnor1956b], và @prop:clsp-milnor phát biểu kết quả của ông.

## Đi tiếp từ đây

Chương 2 dựng các lớp Stiefel-Whitney và tính đối đồng điều của $\operatorname{Gr}_k(\mathbb{R}^\infty)$ với hệ số trong $\mathbb{Z}/2$. Ở đó, các ô Schubert của @thm:clsp-schubert và phép đếm của @cor:clsp-cell-count cho cỡ của mỗi nhóm, và @prop:clsp-classes-yoneda biến mỗi lớp của đa tạp Grassmann thành một lớp đặc trưng. Chương 5 làm điều tương tự cho các phân thớ phức và $\operatorname{Gr}_k(\mathbb{C}^\infty)$. Chương 8 dùng các không gian Thom của các phân thớ $\gamma_k$. Chương 9 dựng lý thuyết K từ các tập $\operatorname{Vect}_k(X)$. Trên một phức CW có số chiều nhỏ, @prop:clsp-stable-range so sánh các phân thớ cùng một hạng với các lớp ổn định. Tính tuần hoàn Bott trong Chương 10 dùng phép dán như trong @thm:clsp-clutching.

G10 sẽ xét các nhóm đồng luân và các thớ hóa một cách tổng quát, cùng với các không gian phân loại của các nhóm rời rạc.

Mathlib [@mathlib2026] có các phân thớ và các phân thớ vectơ với các tầm thường hóa địa phương, trong `FiberBundle`, `VectorBundle` và `Bundle.Trivialization`, và có phân thớ kéo lùi `Bundle.Pullback`. Mathlib có `HomotopyGroup`, và có các phức CW dưới dạng `Topology.CWComplex`. `Module.Grassmannian` của Mathlib là một tập các môđun con không có tôpô, nên nó không có phân thớ tự nhiên và không có định lý phân loại. Lời giải của @exr:clsp-lean chứng minh trường hợp đơn giản nhất của một phân thớ kéo lùi.

## Sách khác

Hatcher [@hatcher2017, Mục 1.2] chứng minh định lý phân loại bằng các phân thớ kéo lùi và các hàm dán, và ông cho các ô của các đa tạp Grassmann. Phụ lục của cuốn sách đó chứng minh rằng các phức CW là paracompact. Cuốn sách của ông về tôpô đại số [@hatcher2002, Mục 4.2] xét các phân thớ, dãy khớp của các nhóm đồng luân và các không gian khung.
