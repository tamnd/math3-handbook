---
title: "Ghi chú"
source: content/G26-convex-geometry/03-polytopes/notes.md
source_hash: "d231e543"
translator: agent
reviewed_by: ""
---

## Lịch sử

Barvinok gọi @thm:pltp-main là định lý Weyl-Minkowski, và trong Mục 6 ông gọi bước của @thm:pltp-fourier-motzkin là phép khử Fourier-Motzkin [@barvinok2010]. Henk, Richter-Gebert và Ziegler gọi cùng kết quả đó là Định lý chính của lý thuyết đa diện lồi (Main Theorem of Polytope Theory). Trong số ba loại thuật toán đi từ dạng này sang dạng kia, các tác giả này liệt kê phép khử Fourier-Motzkin [@henkrichtergebertziegler2017, p. 384].

## Đi tiếp từ đây

Chương 4 đếm các mặt của đa diện lồi bằng @thm:pltp-facets và @prop:pltp-polar-faces, và Chương 7 dùng @thm:pltp-common-perturbation.

Trong Mathlib [@mathlib2026], bao lồi là `convexHull`. Phần 1 của @thm:pltp-birkhoff là `doublyStochastic_eq_convexHull_permMatrix`, cùng với `extremePoints_doublyStochastic`. Mathlib không có mặt tối đa, cũng không có quạt pháp tuyến.

## Sách khác

Sách của Ziegler [@ziegler1995] trình bày định lý chính trong Bài giảng 1 và zonotope trong Bài giảng 7, như chương sổ tay của Henk, Richter-Gebert và Ziegler đã nói.
