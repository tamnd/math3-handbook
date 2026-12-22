---
title: "Ghi chú"
source: content/G8-riemannian-geometry/01-riemannian-metrics/notes.md
source_hash: "2cdab43e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Riemann đọc bài giảng của ông về các cơ sở của hình học năm 1854, và bài giảng được in năm 1868 [@riemann1868]. Ông mô tả một không gian $n$ chiều bằng $n$ số và một phần tử độ dài, là căn bậc hai của một dạng toàn phương theo các vi phân. Ông cũng viết ra mêtric có độ cong hằng $\alpha$ dưới dạng một bội của mêtric phẳng. Mô hình quả cầu là trường hợp $\alpha = -1$ của nó, sai khác một thừa số $2$ trong các tọa độ. Trước đó, Gauss đã nghiên cứu các ánh xạ bảo toàn hình dạng của các hình nhỏ [@gauss1825].

Năm 1868, Beltrami chứng minh rằng hình học Lobachevsky đúng trên một mặt có độ cong hằng âm [@beltrami1868]. Trong những năm 1870, Clifford tìm ra rằng mặt cầu $S^3$ chứa một xuyến phẳng, một bản sao thu phóng của mặt xuyến trong @sec:rmet-opening. Fubini năm 1904 và Study năm 1905 tìm ra mêtric trên $\mathbb{C}P^n$ mang tên hai ông [@study1905]. Ánh xạ của Hopf từ $S^3$ đến $S^2$ có từ năm 1931 [@hopf1931]. Năm 1966, O'Neill tính độ cong ở hai phía của một phép ngập Riemann [@oneill1966], và Mục 4.8 chứng minh công thức của ông.

Whitney chứng minh năm 1936 rằng mỗi đa tạp trơn nhúng được vào một $\mathbb{R}^N$ nào đó [@whitney1936]. Nash chứng minh rằng mỗi mêtric Riemann được cảm sinh bởi một phép nhúng như vậy [@nash1956].

## Đi tiếp từ đây

Chương 2 dựng liên thông Levi-Civita của mỗi mêtric trong chương này, và giải thích góc quay trong @ex:rmet-hopf-lift. Chương 4 tính độ cong của các tích cong, của các phép ngập Riemann và của $\mathbb{C}P^n$. Chương 10 phân loại các đa tạp đầy đủ có độ cong hằng thành các thương của $\mathbb{R}^n$, $S^n$ và $\mathbb{H}^n$. Chương 11 áp dụng @thm:rmet-quotient-metric cho các không gian đối xứng.

## Sách khác

Lee trình bày các không gian mô hình, các phép ngập và các mêtric bất biến trong [@lee2018, Chapters 2 and 3]. Petersen bắt đầu từ nhiều ví dụ, với các tích cong và các phép ngập, trong [@petersen2016, Chapter 1]. Do Carmo có một phần trình bày ngắn, với mêtric song bất biến trên một nhóm compact [@docarmo1992, Chapter 1]. Gallot, Hulin và Lafontaine có nhiều ví dụ cùng các bài tập có lời giải [@gallot2004, Chapter 2].

Mathlib có các mêtric trơn trên phân thớ vectơ dưới tên `Bundle.ContMDiffRiemannianMetric`, và khoảng cách dưới tên `Manifold.riemannianEDist`, với lớp `IsRiemannianManifold` [@mathlib2026]. Với nửa mặt phẳng, `UpperHalfPlane.dist_eq` cho khoảng cách $2\operatorname{arsinh} \frac{|z - w|}{2\sqrt{\operatorname{Im} z \, \operatorname{Im} w}}$, khớp với @eq:rmet-half-space-distance. Ta không tìm thấy phép ngập Riemann trong Mathlib.
