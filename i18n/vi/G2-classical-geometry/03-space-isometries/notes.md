---
title: Ghi chú
source: content/G2-classical-geometry/03-space-isometries/notes.md
source_hash: "03b8baa3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm khối đều có từ trước Euclid. Trong *Timaeus*, Plato gán chúng cho bốn nguyên tố và cho vũ trụ, nên chúng mang tên ông. Quyển XIII của bộ *Cơ sở* dựng năm khối trong một mặt cầu và chứng minh rằng không có khối nào khác, bằng lập luận về góc của @sec:isp-platonic [@heath1908]. Năm 1776, Leonhard Euler chứng minh rằng mỗi chuyển động của một mặt cầu quanh tâm của nó là một phép quay quanh một đường kính [@euler1776]. Năm 1840, Olinde Rodrigues tìm ra công thức cho một phép quay từ trục và góc của nó, cùng quy tắc hợp thành của hai phép quay [@rodrigues1840]. Năm 1830, Michel Chasles đã chứng tỏ rằng mỗi chuyển động của một vật rắn là một phép xoắn vít [@chasles1830].

Ludwig Schläfli đưa ra các ký hiệu của ông vào khoảng năm 1852, trong một nghiên cứu về các hình đều trong mọi số chiều, được xuất bản năm 1901 sau khi ông mất [@schlafli1901]. Felix Klein liệt kê các nhóm hữu hạn các phép quay trong các bài giảng về khối hai mươi mặt đều năm 1884 [@klein1884]. Ông dùng nhóm hai mươi mặt $A_5$ để nghiên cứu phương trình tổng quát bậc năm. Phương trình cực của @prop:isp-pole-counting là chứng minh hiện đại thông dụng cho danh sách của ông.

## Đi tiếp từ đây

Chương 4 thay các nhóm hữu hạn bằng các nhóm rời rạc của mặt phẳng có các phép tịnh tiến theo hai hướng, tức các nhóm hình nền. Giới hạn tinh thể học của chương đó chỉ cho phép các phép quay cấp $1$, $2$, $3$, $4$ và $6$, và trong không gian điều này cũng đúng cho $32$ lớp tinh thể. Chương 7 nghiên cứu mặt cầu, nơi các phần tử của $O(3)$ là các phép đẳng cự và công thức Euler được chứng minh. Định lý bốn phép phản xạ là trường hợp không gian của định lý rằng mỗi phép đẳng cự của không gian $n$ chiều là một tích của nhiều nhất $n + 1$ phép phản xạ. Trong một giáo trình về nhóm Lie, $SO(3)$ là ví dụ đầu tiên, và phủ kép của nó là nhóm các quaternion đơn vị.

## Sách khác

[@coxeter1973] là cuốn sách kinh điển về các đa diện đều và nhóm của chúng, với các ký hiệu Schläfli trong mọi số chiều. [@armstrong1988] trình bày các nhóm quay của các khối và các nhóm con hữu hạn của $SO(3)$, như trong @sec:isp-finite-subgroups. [@weyl1952] đặt các nhóm hữu hạn các phép quay vào nghệ thuật, tự nhiên và tinh thể. Trong Mathlib [@mathlib2026], các nhóm trực giao là `Matrix.orthogonalGroup` và `Matrix.specialOrthogonalGroup`, một phép đẳng cự tuyến tính của một không gian Euclid là `LinearIsometryEquiv`, và các nhóm thay phiên là `alternatingGroup`. Tích có hướng là `crossProduct`.
