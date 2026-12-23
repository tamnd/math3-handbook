---
title: "Tóm tắt"
source: content/G13-schemes/05-properties-of-morphisms/summary.md
source_hash: "fd1b76e9"
translator: agent
reviewed_by: ""
---

- Các tính chất của chương này mang tính địa phương trên đích, nên một phủ afin là đủ để kiểm tra chúng (@lem:mph-communication, @thm:mph-affine-local). Chúng được bảo toàn khi lấy hợp thành, và ở đây ta chứng tỏ rằng tất cả trừ tính tựa hữu hạn được bảo toàn khi đổi cơ sở.
- Có kiểu hữu hạn nghĩa là có hữu hạn phần tử sinh trên các mảnh afin, và tựa compact (@def:mph-finite-type). Trên một lược đồ Noether, điều này cũng là có trình bày hữu hạn.
- Ảnh của một tập xây dựng được qua một cấu xạ kiểu hữu hạn đến một lược đồ Noether là xây dựng được (@thm:mph-chevalley). Nếu thớ tổng quát không rỗng thì ảnh chứa một tập mở khác rỗng (@cor:mph-generic-image).
- Hữu hạn nghĩa là hữu hạn sinh như một môđun. Một cấu xạ hữu hạn là đóng, và các thớ của nó là hữu hạn (@prop:mph-finite-closed). Tính hữu hạn là tính nguyên cùng với kiểu hữu hạn.
- Xét một lược đồ kiểu hữu hạn trên một trường hoặc trên $\mathbb{Z}$. Một điểm là đóng khi và chỉ khi trường thặng dư của nó hữu hạn trên trường ấy, hoặc là một trường hữu hạn. Các điểm đóng trù mật trong mỗi tập đóng (@prop:mph-closed-points).
- Trên một trường, $\dim X$ là bậc siêu việt của trường hàm, và $\dim Z + \operatorname{codim}(Z, X) = \dim X$ với $X$ bất khả quy (@prop:mph-dimension).
- Số chiều của thớ đi qua $x$ chỉ có thể nhảy lên trên các tập đóng của nguồn (@thm:mph-fibre-dimension).
- Các tính chất toàn ánh, hữu hạn và đẳng cấu trải rộng từ thớ tổng quát đến một tập mở của cơ sở (@prop:mph-spreading).
- Mỗi lược đồ nguyên có một phép chuẩn hóa. Nó là hữu hạn với các lược đồ kiểu hữu hạn trên một trường và với các thứ tự trong các trường số (@thm:mph-normalization).
- Một cấu xạ tựa hữu hạn tách đến một lược đồ Noether là một phép nhúng mở, tiếp theo là một cấu xạ hữu hạn (@thm:mph-zariski, không chứng minh ở đây).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f^{-1}(V) \to V$ | thu hẹp của $f$ trên một tập mở $V$ của đích | @sec:mph-permanence |
| $N_d$ | số các điểm đóng bậc $d$ trên một trường hữu hạn | @sec:mph-closed-points |
| $\dim X$ | số chiều của một lược đồ | @sec:mph-dimension |
| $\operatorname{codim}(Z, X)$ | đối chiều của một tập con đóng bất khả quy | @sec:mph-dimension |
| $\dim_x X$ | số chiều lớn nhất của một thành phần chứa $x$ | @sec:mph-dimension |
| $X_\eta$ | thớ tổng quát của một lược đồ $X$ trên một lược đồ nguyên với điểm tổng quát $\eta$ | @sec:mph-spreading |
| $f_\eta$ | cấu xạ mà $f$ cảm sinh trên các thớ tổng quát | @sec:mph-spreading |
| $X_V$ | nghịch ảnh trong $X$ của một tập mở $V$ của cơ sở | @sec:mph-spreading |
| $f_V$ | thu hẹp của $f$ trên các nghịch ảnh của một tập mở $V$ của cơ sở | @sec:mph-spreading |
