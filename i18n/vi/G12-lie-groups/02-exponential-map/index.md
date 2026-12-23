---
title: "Ánh xạ mũ"
source: content/G12-lie-groups/02-exponential-map/index.md
source_hash: "95090103"
translator: agent
reviewed_by: ""
---

Cố định ba trục trong một căn phòng. Xoay một cái hộp góc $90^\circ$ quanh trục $y$, rồi góc $90^\circ$ quanh trục $x$. Một phép xoay duy nhất cho cùng kết quả: phép xoay góc $120^\circ$ quanh hướng $(1, 1, 1)$ (@fig:gexp-opening). Trong đại số Lie, tổng của hai vectơ quay có độ dài $127.28^\circ$ và hướng $(1, 1, 0)$. Vậy ánh xạ mũ không biến tổng thành tích. Chương này tìm vectơ của tích. Nó là tổng của một chuỗi, và mỗi số hạng của chuỗi được tạo thành từ các móc.

::: figure fig:gexp-opening {fig=g12-gexp-opening width=1.0}
(a) Các vectơ quay $\mathbf{a}$ và $\mathbf{b}$ của hai phép xoay góc $90^\circ$, tổng của chúng, và vectơ của tích. (b) Tích đưa $\mathbf{e}_1$ đến $\mathbf{e}_2$, $\mathbf{e}_2$ đến $\mathbf{e}_3$ và $\mathbf{e}_3$ đến $\mathbf{e}_1$, nên nó là phép xoay góc $120^\circ$ quanh $(1, 1, 1)$.
:::

Mục 2.1 tính hai phép xoay. Mục 2.2 xét các nhóm abel, ở đó mọi móc đều bằng không. Mục 2.3 tìm đạo hàm của $\exp$ tại mỗi điểm. Mục 2.4 tích phân nó và chứng minh công thức Baker, Campbell và Hausdorff, dưới dạng một tích phân và dưới dạng chuỗi Dynkin.

Mục 2.5 dùng công thức để cho mỗi nhóm Lie các tọa độ giải tích. Mục 2.6 chứng minh rằng một đồng cấu liên tục giữa các nhóm Lie thì trơn. Mục 2.7 chứng minh rằng một nhóm Lie không có nhóm con nhỏ, và phát biểu định lý Gleason và Yamabe về các nhóm compact địa phương. Mục 2.8 tính chuỗi theo bậc và đo sai số của hai phương pháp tách.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các nhóm con rời rạc của $\mathbb{R}^n$ và các nhóm Lie abel liên thông;
- lấy đạo hàm của $\exp X(t)$, và tìm các điểm mà tại đó $\exp$ không phải là một vi phôi địa phương;
- viết các số hạng đầu của $\log(\exp X \exp Y)$, với một điều kiện để hội tụ, và tổng hữu hạn cho một đại số Lie lũy linh;
- dùng tọa độ loại một và loại hai;
- chứng minh rằng một đồng cấu trơn khi nó chỉ liên tục hoặc đo được Borel;
- giải thích bài toán thứ năm của Hilbert hỏi điều gì và câu trả lời nói điều gì;
- tính chuỗi và đạo hàm của $\exp$ bằng một chương trình, với một cận cho sai số.

## Kiến thức cần có

Chương 1: các ánh xạ $\operatorname{Ad}$ và $\operatorname{ad}$ (@def:gliea-adjoint, @thm:gliea-ad), tích nửa trực tiếp (@def:gliea-semidirect) và nhóm Heisenberg (@eq:gliea-heisenberg). G4, Chương 12: các nhóm con một tham số, ánh xạ mũ ở gần $0$, và các nhóm quay. Từ A1, [[matrix-exponential|hàm mũ ma trận]] và các trị riêng. Từ A2, định lý phổ cho các ma trận chuẩn tắc. Từ N1, chuỗi lũy thừa. Bài tập về các đồng cấu đo được Borel dùng [[lebesgue-measure|độ đo Lebesgue]] trên $\mathbb{R}$ của N6.
