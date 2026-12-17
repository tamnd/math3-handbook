---
title: Ghi chú
source: content/G4-manifolds/01-smooth-manifolds/notes.md
source_hash: "2dfa6fb7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài giảng năm 1854 của Riemann, công bố năm 1868, đã cho từ đa tạp ý nghĩa của nó trong hình học [@riemann1868]. Ông dựng một đa tạp mở rộng $n$ lần từng bước từ các đa tạp có ít chiều hơn, và ông quy một vị trí về $n$ số. Ông không có tôpô và không có điều kiện nào trên các phép đổi tọa độ (@exr:smf-riemann). Công trình Analysis situs năm 1895 của Poincaré mô tả các đa tạp trong một không gian Euclid theo hai cách: bằng các phương trình và bất phương trình, và bằng các mảnh cho bởi tham số khớp với nhau nơi chúng chồng lên nhau [@poincare1895]. Cách thứ hai gần với một tập bản đồ, nhưng các mảnh nằm trong một không gian bao quanh.

Hai câu hỏi phải được giải quyết trước khi các bản đồ có thể mang theo số chiều. Năm 1911, Brouwer chứng minh rằng một tập mở của $\mathbb{R}^n$ và một tập mở của $\mathbb{R}^m$ không đồng phôi khi $m \ne n$ [@brouwer1911b], nên số chiều của một đa tạp được xác định tốt. Cuốn sách năm 1913 của Weyl về mặt Riemann đưa ra định nghĩa đầu tiên của đa tạp bằng các lân cận được ánh xạ một đối một lên các đĩa, không cần không gian bao quanh [@weyl1913]. Bài báo năm 1936 của Whitney đưa ra định nghĩa của chương này cho mỗi lớp $C^r$ và mỗi số chiều, với điều kiện tách $(\gamma)$, và chứng minh rằng mỗi đa tạp như vậy là một đa tạp con của một không gian Euclid [@whitney1936] (@exr:smf-whitney). Đa tạp Grassmann xuất hiện trong các chú thích của ông như một ví dụ.

## Đi tiếp từ đây

Chương 2 định nghĩa ánh xạ trơn giữa các đa tạp và không gian tiếp xúc tại một điểm. Nó chứng minh rằng đường thẳng với bản đồ $t \mapsto t^3$ vi phôi với $\mathbb{R}$, và nó chứng minh tính bất biến của biên bằng định lý hàm ngược. Chương 3 tìm các đa tạp dưới dạng tập mức của các ánh xạ trơn, và thu được $S^n$ và nhóm trực giao $O(n)$ theo cách này. Chương 4 chứng minh định lý nhúng Whitney cho các đa tạp compact, và định lý Sard. Chương 9 xác định đa tạp nào trong chương này định hướng được, từ dấu của các định thức Jacobi của các ánh xạ chuyển, và chứng minh định lý Stokes trên đa tạp có biên. Chương 12 biến $SO(3)$ thành một nhóm Lie. G5 chứng minh tính bất biến của số chiều và của biên cho các đa tạp tôpô.

## Sách khác

[@lee2013, Chapter 1] là nguồn gần nhất với chương này. Sách có bổ đề bản đồ cho đa tạp trơn, các đa tạp Grassmann và đa tạp có biên. [@tu2011, Chapter 2] đi chậm hơn, với nhiều phép tính trong bản đồ và với không gian xạ ảnh thực như một thương.

Mathlib xây dựng đa tạp theo hai tầng [@mathlib2026]. Một `ChartedSpace H M` là một không gian $M$ với một tập bản đồ `atlas H M` gồm các bản đồ vào một không gian mô hình $H$, và `chartAt H p` là một bản đồ được chọn tại $p$, với `mem_chart_source` và `chart_mem_atlas`. Một `ModelWithCorners` nhúng $H$ vào một không gian vectơ, và `IsManifold I n M` nói rằng các ánh xạ chuyển thuộc lớp $C^n$, thông qua phỏng nhóm `contDiffGroupoid`. Tập bản đồ cực đại là `StructureGroupoid.maximalAtlas`, và `ChartedSpaceCore.toChartedSpace` đóng vai trò của bổ đề bản đồ. Mặt cầu có thể hiện `EuclideanSpace.instIsManifoldSphere`, với các bản đồ chiếu nổi `stereographic'`. Tích có `prodChartedSpace` và `IsManifold.prod`. Biên dùng `EuclideanHalfSpace`, `modelWithCornersEuclideanHalfSpace`, `ModelWithCorners.boundary` và `ModelWithCorners.IsInteriorPoint`. Mathlib cho phép có góc ngay từ đầu, nên hình vuông trong phần lỗi hay gặp của @sec:smf-boundary là một đa tạp có góc ở đó. Không gian xạ ảnh là `Projectivization` và đa tạp Grassmann là `Module.Grassmannian`, dưới dạng các kiểu gồm các không gian con.
