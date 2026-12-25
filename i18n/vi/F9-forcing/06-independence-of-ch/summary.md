---
title: "Tóm tắt"
source: content/F9-forcing/06-independence-of-ch/summary.md
source_hash: "f1d5e512"
translator: agent
reviewed_by: ""
---

- Poset $\operatorname{Fn}(\kappa \times \omega, 2)$ thêm $\kappa$ số thực mới khác nhau (@lem:cnch-rows). Để bác bỏ CH, ta còn phải biết rằng $\omega_2^M$ vẫn là bản số không đếm được thứ hai.
- Mỗi họ không đếm được các tập hữu hạn có một họ con không đếm được với một lõi chung và các phần còn lại rời nhau (@lem:cnch-delta-system).
- Vậy $\operatorname{Fn}(I, J)$ có điều kiện xích đếm được nếu $J$ đếm được, với mỗi tập $I$ (@prop:cnch-ccc).
- Nếu $\mathbb{P}$ có ccc trong $M$, thì mỗi hàm thuộc $M[G]$ giữa các tập cũ chỉ có đếm được giá trị có thể có tại mỗi điểm (@lem:cnch-approximation). Vậy $M[G]$ có cùng các bản số và các độ đồng cuối như $M$ (@thm:cnch-ccc-cardinals).
- Trong mở rộng bởi $\omega_2^M$ hàng, CH sai (@thm:cnch-not-ch). Nếu ZF phi mâu thuẫn, thì ZFC không chứng minh được CH và cũng không chứng minh được $\neg$CH (@thm:cnch-independence).
- Nếu $\kappa^{\aleph_0} = \kappa$ trong $M$, thì $\kappa$ hàng cho đúng $2^{\aleph_0} = \kappa$, bằng cách đếm các tên đẹp (@thm:cnch-continuum). Giá trị $\aleph_\omega$ là không thể có.
- Các điều kiện đếm được không thêm số thực nào, và chúng cho một danh sách có độ dài $\omega_1$ gồm mọi số thực. Vậy có thể cưỡng bức CH trên mỗi $M$ (@thm:cnch-force-ch).
- Một số thực là một số thực Cohen trên $M$ khi và chỉ khi nó tránh mỗi tập đóng không đâu trù mật có mã trong $M$ (@thm:cnch-cohen-real). Một số thực Cohen làm cho các số thực cũ trở thành một tập có độ đo không (@prop:cnch-ground-null), và nó không cho hàm nào trội hơn mọi hàm cũ (@prop:cnch-no-dominating).
- Các tự đẳng cấu của poset tác động lên các tên (@lem:cnch-symmetry). Các tên đối xứng di truyền cho một mô hình $N$ của ZF (@thm:cnch-symmetric-zf). Trong $N$, tập các số thực mới là vô hạn và không có danh sách nào, nên tiên đề chọn sai (@thm:cnch-no-choice).
- Một chương trình tìm các hệ Δ trong các họ hữu hạn (@alg:cnch-delta).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $g_\alpha$ | hàng $\alpha$ của bảng generic, là một số thực mới | @sec:cnch-opening |
| $\omega_\alpha^M$ | số thứ tự mà $M$ gọi là $\omega_\alpha$ | @sec:cnch-opening |
| $G_x$ | bộ lọc gồm các phần hữu hạn của $x \in 2^\omega$ | @sec:cnch-cohen-reals |
| $M[x]$ | mở rộng $M[G_x]$ với một số thực Cohen $x$ trên $M$ | @sec:cnch-cohen-reals |
| $[T]$ | tập đóng gồm các nhánh của cây $T$ | @sec:cnch-cohen-reals |
| $N_s$ | tập các $x \in 2^\omega$ bắt đầu bằng $s$ | @sec:cnch-cohen-reals |
| $\pi \tau$ | tên $\tau$ sau khi được tự đẳng cấu $\pi$ di chuyển | @sec:cnch-symmetric |
| $a_n$, $A$ | hàng $n$ xem như một tập các số, và tập mọi hàng | @sec:cnch-symmetric |
| $\operatorname{fix}(E)$ | các hoán vị giữ nguyên mỗi phần tử của $E$ | @sec:cnch-symmetric |
| $\mathrm{HS}$ | lớp các tên đối xứng di truyền trong $M$ | @sec:cnch-symmetric |
| $N$ | mô hình con đối xứng $\{\tau_G : \tau \in \mathrm{HS}\}$ | @sec:cnch-symmetric |
| $p \Vdash_N \varphi$ | điều kiện $p$ cưỡng bức rằng $\varphi$ đúng trong $N$ | @sec:cnch-symmetric |
