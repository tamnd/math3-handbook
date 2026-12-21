---
title: "Ghi chú"
source: content/G5-algebraic-topology/09-cohomology/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1935 và 1936, Alexander và Kolmogorov tìm ra, một cách độc lập, các nhóm hàm trên các đơn hình với một đối biên làm tăng bậc [@alexander1936]. Alexander định nghĩa chúng cho mọi không gian bằng các hàm trên các bộ điểm (@exr:coh-alexander), và cả hai đều thấy rằng các nhóm mới mang một phép nhân. Whitney định nghĩa tích tensor của các nhóm abel năm 1938 [@whitney1938].

Eilenberg và Mac Lane nghiên cứu các mở rộng của các nhóm abel năm 1942, và họ tìm thấy nhóm $\operatorname{Ext}(A, G)$ trong đối đồng điều của một không gian với hệ số trong $G$ [@eilenbergmaclane1942]. Cartan và Eilenberg xây dựng đại số đồng điều năm 1956, với Ext và Tor là các hàm tử dẫn xuất trên một vành bất kỳ [@cartaneilenberg1956].

## Đi tiếp từ đây

Chương 10 định nghĩa tích cup, thứ phân biệt $\mathbb{C}P^2$ với $S^2 \vee S^4$ (@exr:coh-sphere-wedge). Chương 11 chứng minh đối ngẫu Poincaré cho các đa tạp đóng, và dùng @thm:coh-uct để so sánh phần xoắn ở các bậc bù nhau.

Trong Mathlib [@mathlib2026], tích tensor là `TensorProduct`, Ext là `CategoryTheory.Abelian.Ext`, Tor là `CategoryTheory.Tor`, và đồng điều kỳ dị là `AlgebraicTopology.singularHomologyFunctor`. Đối đồng điều kỳ dị, định lý hệ số phổ dụng và phép phân loại các ánh xạ vào đường tròn chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Sections 3.1 and 3.A] chứng minh cả hai định lý hệ số phổ dụng bằng cùng một dãy chẻ ra. Massey [@massey1991] tính nhiều ví dụ bằng các đối xích tế bào trước lý thuyết kỳ dị.
