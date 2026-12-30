---
title: "Forcing dưới dạng các bó: topos Cohen"
source: content/F10-topos-theory/09-cohen-topos/index.md
source_hash: "fc5095e0"
translator: agent
reviewed_by: ""
---

Một điều kiện là một danh sách hữu hạn các thông tin về một tập con mới của $\mathbb{N}$, chẳng hạn “7 thuộc tập đó và 8 không thuộc tập đó”. Các điều kiện tạo thành một tập sắp thứ tự bộ phận, và các bó trên tập này đối với tôpô của “không không” tạo thành một topos Boole. Trong topos này tập con mới tồn tại. Có nhiều tập con mới như vậy đến mức giả thuyết continuum không đúng. @fig:cotp-opening cho thấy các điều kiện quyết định một mệnh đề như thế nào.

::: figure fig:cotp-opening {fig=f10-cotp-opening width=0.9}
Một cây các điều kiện, mỗi điều kiện là một hàm bộ phận hữu hạn từ $\mathbb{N}$ vào $\{0, 1\}$, với điều kiện rỗng ở đỉnh. Một nút tô đặc gửi 7 đến 1 và cưỡng bức “7 thuộc tập mới”. Một nút để trống gửi 7 đến 0 và cưỡng bức phủ định của mệnh đề đó. Một nút xám không quyết định điều gì. Chương trình kiểm tra rằng mỗi cạnh đi đến một mở rộng, và rằng một mở rộng giữ nguyên một trạng thái đã được quyết định. Nó cũng kiểm tra rằng dưới mỗi nút xám có một nút đã quyết định.
:::

Mục 9.1 cho thấy các điều kiện hoạt động ra sao. Mục 9.2 phát biểu giả thuyết continuum bên trong một topos và kiểm tra phát biểu đó trong $\mathsf{Set}$. Mục 9.3 dựng topos Cohen và tính các giá trị chân lý và các bó hằng của nó. Mục 9.4 dựng vật con generic, một họ các tập con mới của $\mathbb{N}$. Mục 9.5 đếm các phản xích các điều kiện và chứng minh rằng trong topos này các tập có kích thước khác nhau vẫn có kích thước khác nhau. Mục 9.6 chứng minh rằng giả thuyết continuum không đúng trong topos Cohen và rằng tiên đề chọn đúng ở đó. Mục 9.7 dựng một topos thứ hai, trong đó giả thuyết này đúng. Mục 9.8 biến một topos thành một topos có đủ phần tử toàn cục bằng một thương của topos theo bộ lọc (filterquotient). Mục 9.9 ghép các phần lại để được tính độc lập của giả thuyết continuum với ETCS.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu giả thuyết continuum trong ngôn ngữ nội tại của một topos, và kiểm tra rằng trong $\mathsf{Set}$ nó là phát biểu quen thuộc;
- tính các giá trị chân lý và các bó hằng trong các bó đối với “không không” trên một tập sắp thứ tự bộ phận các điều kiện;
- dựng vật con generic của topos Cohen, và chứng minh bằng các lập luận trù mật rằng các tập con mà nó sinh ra đều mới và đôi một khác nhau;
- chứng minh rằng trong topos Cohen các bản số khác nhau vẫn khác nhau, và rằng giả thuyết continuum không đúng trong topos đó;
- dựng một thương của một topos theo bộ lọc, và chứng minh rằng với một siêu lọc thì thương đó là một mô hình của ETCS;
- giải thích vì sao giả thuyết continuum không suy ra được từ ETCS, và chỉ ra những điều mà kết quả này không khẳng định về ZFC.

## Kiến thức cần có

Từ Chương 2 bạn cần tôpô trù mật và các bó (@def:gtop-dense, @def:gtop-matching, @def:gtop-sheaf). Từ Chương 3 bạn cần phép dựng cộng và phép bó hóa (@thm:shfs-plus, @thm:shfs-sheafification). Bạn cũng cần các sàng đóng và bộ phân loại (@lem:shfs-closure, @thm:shfs-classifier), các bó con (@prop:shfs-subsheaves) và các toàn cấu bó (@thm:shfs-epi, @cor:shfs-balanced). Từ Chương 5 bạn cần các vật tập lũy thừa và các hàm tử logic (@def:etop-topos, @def:etop-logical), các ảnh (@lem:etop-epi-stable, @thm:etop-image), các số (@prop:etop-recursion, @prop:etop-nno-grothendieck) và ETCS (@def:etop-etcs, @prop:etop-well-pointed). Từ Chương 6 bạn cần cưỡng bức trên một site (@cor:intl-site-forcing), tính đúng đắn (@thm:intl-soundness) và luật bài trung (@prop:intl-excluded-middle). Bạn cũng cần tiên đề tách (@prop:intl-comprehension), các đơn cấu và toàn cấu qua các công thức (@prop:intl-mono-epi) và tiên đề chọn (@def:intl-choice). Từ Chương 8 bạn cần tôpô phủ định kép (@thm:lawt-double-negation, @ex:lawt-poset-not-not). Từ F3 bạn cần giả thuyết continuum và số học bản số (@def:cof-ch, @thm:crd-hessenberg, @thm:crd-union-bound, @def:crd-beth). Từ F2 bạn cần các bộ lọc, các siêu lọc và tính đúng đắn (@def:bool-filter, @def:bool-ultrafilter, @thm:bool-ultrafilter-lemma, @thm:fnd-soundness). Từ F6 bạn cần các đối giới hạn lọc (@thm:lim-filtered-commute).
