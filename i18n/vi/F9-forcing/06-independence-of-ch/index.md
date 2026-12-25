---
title: "Cohen: tính độc lập của CH"
source: content/F9-forcing/06-independence-of-ch/index.md
source_hash: "aa913bd8"
translator: agent
reviewed_by: ""
---

Có bao nhiêu số thực? Cantor chứng minh rằng số các số thực lớn hơn $\aleph_0$, và ông tin rằng bản số tiếp theo, $\aleph_1$, là câu trả lời. Đây là giả thuyết continuum, viết tắt là CH. Mô hình $\mathbf{L}$ của Gödel trong Chương 3 cho thấy rằng ZFC không thể bác bỏ giả thuyết này. ZFC có chứng minh được nó không? Năm 1963, Paul Cohen chỉ ra rằng ZFC không chứng minh được CH. Chương này trình bày chứng minh của ông. Kế hoạch là thêm $\aleph_2$ số thực mới vào một mô hình. Vì sao chỉ riêng việc đó thì chưa đủ, và điều gì làm cho kế hoạch thành công?

::: figure fig:cnch-opening {fig=f9-cnch-opening width=0.95}
Một bảng có $\omega_2$ hàng và $\omega$ cột. Một điều kiện quyết định hữu hạn ô, ở đây là chín ô. Bộ lọc generic điền đầy bảng, và mỗi hàng trở thành một số thực mới. Hai ô được đánh dấu cho thấy rằng điều kiện này làm cho hai trong số các hàng khác nhau.
:::

@fig:cnch-opening cho thấy đối tượng mà ta thêm vào. Đó là một bảng các số không và số một, và không phần nào của kế hoạch là khó phát biểu. Khó khăn nằm ở từ “$\aleph_2$”. Mô hình lớn hơn có thể có một ánh xạ mới làm cho $\aleph_2$ của mô hình cũ trở nên nhỏ. Khi đó nhiều số thực mới như vậy sẽ không chứng minh được gì.

Mục 6.1 điền đầy bảng và chỉ ra mối nguy hiểm. Mục 6.2 chứng minh một định lý về các tập hữu hạn, là bổ đề hệ Δ. Bổ đề này cho ta một tính chất của poset, là điều kiện xích đếm được. Mục 6.3 chỉ ra rằng một poset như vậy giữ nguyên mọi bản số. Mục 6.4 ghép các phần lại với nhau: ZFC không chứng minh được CH, và cũng không chứng minh được phủ định của CH. Đây là cột mốc của tập sách này. Mục 6.5 tính chính xác continuum của mô hình mới. Mục 6.6 đi theo hướng ngược lại và cưỡng bức CH bằng các điều kiện đếm được. Mục 6.7 nghiên cứu mở rộng bởi một số thực mới, và những gì mở rộng này làm với các số thực cũ. Mục 6.8 dựng một mô hình của ZF mà trong đó tiên đề chọn sai. Mục 6.9 để một chương trình kiểm tra các phần hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

- thêm bao nhiêu số thực tùy ý vào một mô hình bắc cầu đếm được, và chứng minh rằng các số thực này khác nhau và mới;
- tìm các hệ Δ, và chứng minh điều kiện xích đếm được cho các hàm bộ phận hữu hạn;
- chứng minh rằng một poset có điều kiện xích đếm được bảo toàn các bản số và các độ đồng cuối;
- chứng minh rằng CH độc lập với ZFC, và nói chính xác phát biểu này có nghĩa là gì và không có nghĩa là gì;
- tính $2^{\aleph_0}$ trong một mở rộng bằng cách đếm các tên đẹp;
- cưỡng bức CH mà không thêm số thực nào;
- xác định xem một tính chất của số thực có loại trừ các số thực Cohen hay không, và chứng minh rằng các số thực cũ trở thành một tập có độ đo không;
- dùng các tự đẳng cấu của một poset để dựng một mô hình của ZF mà không có tiên đề chọn.

## Kiến thức cần có

Từ Chương 4, bạn cần các poset $\operatorname{Fn}(I, J)$ và $\operatorname{Fn}(I, J, \kappa)$ (@def:fpos-fn), các tập trù mật, và hàm của một bộ lọc generic (@prop:fpos-generic-function). Từ Chương 5, bạn cần các tên, định lý forcing (@thm:fnam-truth, @thm:fnam-definability), các tiên đề trong $M[G]$ (@thm:fnam-zfc) và bước đi từ các mô hình đến tính phi mâu thuẫn (@thm:fnam-consistency). Mục 6.5 và Mục 6.6 còn dùng Mục 5.7. Từ Chương 3, bạn chỉ cần kết quả @thm:gchl-consistency. Mục 6.7 dùng không gian $2^\omega$ của Mục 4.5, và Mục 6.8 dùng các tự đẳng cấu của Mục 4.8. Từ F3, bạn cần các bản số và độ đồng cuối: chặn trên cho hợp (@thm:crd-union-bound), định lý König (@thm:cof-konig) và công thức Hausdorff (@thm:cof-hausdorff).
