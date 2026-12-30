---
title: "Tóm tắt"
source: content/G27-dimension-and-continua/01-peano-curves/summary.md
source_hash: "b3c8f549"
translator: agent
reviewed_by: ""
---

- Một đường cong lấp đầy ánh xạ $I$ lên một tập có điểm trong. Đường cong Hilbert là điểm bất động của một ánh xạ co trên các đường đi. Nó ánh xạ $I$ lên $I^2$, thỏa $\lvert H(s) - H(t) \rvert \le 2\sqrt{5} \lvert s - t \rvert^{1/2}$, và không có ánh xạ liên tục nào từ $I$ lên $I^2$ là song ánh (@def:pean-hilbert-curve, @prop:pean-hilbert-onto, @prop:pean-no-bijection).
- Ánh xạ nhị phân gửi $C$ lên $I$, mọi tập con đóng của $C$ là một co rút của $C$, và do đó $C$ ánh xạ lên mọi compactum khác rỗng (@def:pean-binary-map, @lem:pean-cantor-retract, @thm:pean-alexandroff-hausdorff).
- Một ảnh Hausdorff của một compactum thì mêtric hóa được, và tính liên thông địa phương truyền sang ảnh đó. Một continuum Peano liên thông đường địa phương và liên thông cung, và các tập con mở liên thông của nó cũng vậy. Hai điểm gần nhau là các điểm đầu mút của một cung nhỏ (@prop:pean-hausdorff-image, @lem:pean-small-paths, @thm:pean-arcwise, @lem:pean-small-arcs).
- Một không gian Hausdorff là một ảnh liên tục của $I$ khi và chỉ khi nó là một continuum Peano. Vậy $I^n$ và $Q$ là các ảnh của $I$, còn đường cong sin của nhà tôpô thì không (@thm:pean-hahn-mazurkiewicz, @cor:pean-images-of-interval).
- Một cách gán nhãn Sperner của một đơn hình đã được tam giác phân có một số lẻ đơn hình đủ nhãn. Điều này cho bổ đề KKM và định lý điểm bất động Brouwer (@thm:pean-sperner, @lem:pean-kkm, @cor:pean-brouwer).
- Định lý Brouwer và một bổ đề đếm cho các ánh xạ Lipschitz chứng minh định lý bất biến miền, và do đó các tập mở của $\mathbb{R}^m$ và của $\mathbb{R}^n$ với $m \ne n$ không đồng phôi (@lem:pean-thin-image, @thm:pean-domain, @cor:pean-invariance-dimension).
- Một đường cong phẳng có số mũ Hölder lớn hơn $\tfrac12$ không lấp đầy tập mở nào (@prop:pean-holder-limit).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $w_i$ | bốn phép đồng dạng $w_0, \dots, w_3$ của đường cong Hilbert | @sec:pean-hilbert |
| $H$ | đường cong Hilbert | @sec:pean-hilbert |
| $S_w$ | hợp thành $w_{i_1} \circ \dots \circ w_{i_n}$ ứng với một từ $w$ | @sec:pean-hilbert |
| $Q_w$ | ô của một từ $w$ | @sec:pean-hilbert |
| $J_w$ | khoảng thời gian của một từ $w$ | @sec:pean-hilbert |
| $c$ | ánh xạ nhị phân từ $C$ lên $I$ | @sec:pean-alexandroff-hausdorff |
| $\lambda$ | ánh xạ Lebesgue từ $C$ lên $I^2$ | @sec:pean-alexandroff-hausdorff |
| $L$ | đường cong Lebesgue, tức $\lambda$ mở rộng tuyến tính trên các khe hở của $C$ | @sec:pean-hahn-mazurkiewicz |
| $\Delta^n$ | đơn hình chuẩn $n$ chiều trong $\mathbb{R}^{n+1}$ | @sec:pean-sperner |
| $\chi(x)$ | giá $\{ i : x_i > 0 \}$ của một điểm của $\Delta^n$ | @sec:pean-sperner |
| $\lvert y \rvert_\infty$ | chuẩn sup trên $\mathbb{R}^n$ | @sec:pean-domain |
